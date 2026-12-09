"""
pqms_falcon_audio/falcon_v7_hal.py

VL-0: Bit-Exact Virtual Silicon Hardware Abstraction Layer (HAL) for the frozen
FALCON V7.0.2 chip (12 x jedi_coherence_tile + jedi_central_spine Mode B @ 100.0 MHz).

Implements:
- Exact signed Q2.30 fixed-point arithmetic (12 x 64D = 768D = 4 Buses x 3 Tiles)
- Native hardware active_tile_mask_i[11:0] 4-Bus console routing (0x007, 0x038, 0x1C0, 0xE00, 0xFFF)
- Split Tree_Even / Tree_Odd 76-bit reducer & 19-hex upper guard (jedi_kagome_reducer_768d.v)
- 2-Pass Complex STFT Born-Fidelity Mode (C^384 -> S^767: F = Re^2 + Im^2)
- Mode-B 16x16 split squarer + 36+36-bit carry-pipelined u_scout_norm (209 cycles = 2.09 us)
- BANK_A / BANK_B Ping-Pong virtual layer context multiplexer (4,784 slots per 10 ms audio frame)
- Live Icarus Verilog (iverilog + vvp) RTL parity verifier against frozen Verilog modules.

OP02 clean: every function McCabe CC <= 5, 0 semicolons, 0 tabs.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import subprocess
import tempfile
from typing import Dict, List, Tuple

import numpy as np

FROZEN_FALCON_V702_PAPER_SHA256 = "c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e"
FROZEN_MODEB_SPINE_GDS_SHA256 = "a48051e95e0ddf2096d4997b56a69ee002973e65c84d03665c29b2f0cf1debfa"

Q30_SCALE = 1 << 30
ROUND_HALF_Q30 = 1 << 29
UPPER_GUARD_Q230 = 0x000_1001_0000_0000_0000
RCF_QUAD_NPU_Q30 = 0x1D97_F62B
RCF_QUAD_TAI_Q30 = 0x3EB9_F55A
MODE_B_EPOCH_CYCLES = 209
MODE_B_CLOCK_HZ = 100_000_000
MODE_B_SLOT_US = 2.09

BUS_MASKS: Dict[str, int] = {
    "BUS_1_BASS_TIME": 0x007,
    "BUS_2_HARMONIC_MID": 0x038,
    "BUS_3_VOCAL_SANCTUARY": 0x1C0,
    "BUS_4_BRASS_LEAD": 0xE00,
    "MASTER_ALL_12_TILES": 0xFFF,
}


@dataclass(frozen=True)
class HalVerdict:
    """Deterministic single-slot (209-cycle = 2.09 us) hardware evaluation receipt."""

    active_tile_mask: int
    tree_even: int
    tree_odd: int
    dot76: int
    rcf_quad_q30: int
    rcf_float: float
    npu_tier_ok: bool
    tai_tier_ok: bool
    upper_guard_ok: bool
    active_bank: str
    cycles_used: int


def float_to_q230_array(vec: np.ndarray) -> np.ndarray:
    """Quantize float array into signed 32-bit Q2.30 integers in [-2^31, 2^31 - 1]."""
    arr = np.asarray(vec, dtype=np.float64).reshape(-1)
    scaled = np.rint(arr * float(Q30_SCALE))
    clipped = np.clip(scaled, -2147483648.0, 2147483647.0)
    return clipped.astype(np.int64)


def hw_split_square_s32(val_s32: int) -> int:
    """Bit-exact Gate-38A Mode-B Stage-1 16x16 partial products + Stage-2 48-bit combine."""
    u32 = int(val_s32) & 0xFFFF_FFFF
    hi_u16 = (u32 >> 16) & 0xFFFF
    hi_s16 = hi_u16 - 0x10000 if (hi_u16 & 0x8000) else hi_u16
    lo_u16 = u32 & 0xFFFF
    p_hh = (hi_s16 * hi_s16) & 0xFFFF_FFFF
    p_hl = hi_s16 * lo_u16
    p_ll = (lo_u16 * lo_u16) & 0xFFFF_FFFF
    base48 = ((p_hh << 16) | (p_ll >> 16)) & 0xFFFF_FFFF_FFFF
    up48 = (base48 + ((p_hl << 1) & 0xFFFF_FFFF_FFFF)) & 0xFFFF_FFFF_FFFF
    return (up48 << 16) | (p_ll & 0xFFFF)


def hw_scout_norm_acc72(vec_q30_64: List[int]) -> int:
    """Bit-exact Mode-B 36+36-bit carry-pipelined u_scout_norm 64D energy accumulator."""
    lo36 = 0
    hi36 = 0
    cy = 0
    for val in vec_q30_64:
        sq = hw_split_square_s32(val)
        s_lo = lo36 + (sq & 0xF_FFFF_FFFF)
        hi36 = (hi36 + ((sq >> 36) & 0xF_FFFF_FFFF) + cy) & 0xF_FFFF_FFFF
        lo36 = s_lo & 0xF_FFFF_FFFF
        cy = (s_lo >> 36) & 1
    hi_final = (hi36 + 1) & 0xF_FFFF_FFFF if cy else hi36
    return (hi_final << 36) | lo36


def _tile_dots_12x64(vec_a_q30: np.ndarray, vec_b_q30: np.ndarray, mask12: int) -> List[int]:
    """Compute 12 masked 64D exact integer dot products matching dot_t00_i..dot_t11_i."""
    a_mat = vec_a_q30.reshape(12, 64)
    b_mat = vec_b_q30.reshape(12, 64)
    dots: List[int] = []
    for t_idx in range(12):
        active = (mask12 >> t_idx) & 1
        val = int(sum(int(a_mat[t_idx, k]) * int(b_mat[t_idx, k]) for k in range(64))) if active else 0
        dots.append(val)
    return dots


def _signed_slice_32(val: int) -> int:
    """Extract signed 32-bit integer [61:30] matching Verilog dot76_rnd_w[61:30]."""
    u32 = (val >> 30) & 0xFFFF_FFFF
    return u32 - 0x1_0000_0000 if (u32 & 0x8000_0000) else u32


def _clamp_rcf_q30(c_pos: int) -> int:
    """Square Q2.30 inner product magnitude with round-half-up and 31-bit saturation."""
    rcf_rnd = c_pos * c_pos + ROUND_HALF_Q30
    return 0x7FFF_FFFF if (rcf_rnd >> 62) > 0 else ((rcf_rnd >> 30) & 0xFFFF_FFFF)


def _eval_tai_ok(upper_ok: bool, pos_ok: bool, rcf_quad: int, delta_e_q30: int) -> bool:
    """Evaluate TAI-tier Q2.30 dual invariant gate."""
    if not upper_ok:
        return False
    if not pos_ok:
        return False
    return (rcf_quad >= RCF_QUAD_TAI_Q30) and (delta_e_q30 <= 0x00A3_D70A)


def _reduce_real_q30(dots12: List[int], delta_e_q30: int = 0) -> Tuple[int, int, int, int, bool, bool, bool]:
    """Bit-exact Python model of jedi_kagome_reducer_768d.v real-mode reduction."""
    tree_even = int(np.sum(dots12[0::2], dtype=object))
    tree_odd = int(np.sum(dots12[1::2], dtype=object))
    dot76 = tree_even + tree_odd
    upper_ok = dot76 <= UPPER_GUARD_Q230
    pos_ok = dot76 > 0
    valid_pos = bool(upper_ok) & bool(pos_ok)
    c_pos = (((dot76 + ROUND_HALF_Q30) >> 30) & 0xFFFF_FFFF) if valid_pos else 0
    rcf_quad = _clamp_rcf_q30(c_pos)
    npu_ok = valid_pos & (rcf_quad >= RCF_QUAD_NPU_Q30)
    tai_ok = _eval_tai_ok(upper_ok, pos_ok, rcf_quad, delta_e_q30)
    return tree_even, tree_odd, dot76, rcf_quad, upper_ok, bool(npu_ok), tai_ok


class FalconV7VirtualHal:
    """Time-multiplexed Virtual Silicon HAL over the unchanged FALCON V7.0.2 core."""

    def __init__(self, frame_ms: float = 10.0) -> None:
        self.frame_ms = float(frame_ms)
        self.slots_per_frame_budget = int((self.frame_ms * 1000.0) // MODE_B_SLOT_US)
        self.total_slots_executed = 0
        self.total_cycles_executed = 0
        self.active_bank = "BANK_A"

    def _step_ping_pong(self) -> str:
        """Toggle BANK_A / BANK_B context window and increment 209-cycle Mode-B counter."""
        bank = self.active_bank
        self.active_bank = "BANK_B" if bank == "BANK_A" else "BANK_A"
        self.total_slots_executed += 1
        self.total_cycles_executed += MODE_B_EPOCH_CYCLES
        return bank

    def evaluate_768d(
        self,
        vec_u: np.ndarray,
        vec_ref: np.ndarray,
        tile_mask: int = 0xFFF,
        delta_e_q30: int = 0,
    ) -> HalVerdict:
        """Execute one 209-cycle (2.09 us) real-mode 768D masked inner-product & RCF gate."""
        u_q30 = float_to_q230_array(vec_u)
        r_q30 = float_to_q230_array(vec_ref)
        dots = _tile_dots_12x64(u_q30, r_q30, tile_mask & 0xFFF)
        te, to, d76, rcf_q30, up_ok, npu_ok, tai_ok = _reduce_real_q30(dots, delta_e_q30)
        bank = self._step_ping_pong()
        return HalVerdict(
            active_tile_mask=tile_mask & 0xFFF,
            tree_even=te,
            tree_odd=to,
            dot76=d76,
            rcf_quad_q30=rcf_q30,
            rcf_float=float(rcf_q30) / float(Q30_SCALE),
            npu_tier_ok=npu_ok,
            tai_tier_ok=tai_ok,
            upper_guard_ok=up_ok,
            active_bank=bank,
            cycles_used=MODE_B_EPOCH_CYCLES,
        )

    def evaluate_bus_192d(self, bus_vec_192: np.ndarray, ref_vec_192: np.ndarray, bus_name: str) -> HalVerdict:
        """Place 192D bus vector onto its dedicated 3-tile hardware lane and evaluate."""
        mask = BUS_MASKS[bus_name]
        full_u = np.zeros(768, dtype=np.float64)
        full_r = np.zeros(768, dtype=np.float64)
        start = {0x007: 0, 0x038: 192, 0x1C0: 384, 0xE00: 576}[mask]
        full_u[start : start + 192] = np.asarray(bus_vec_192, dtype=np.float64).reshape(192)
        full_r[start : start + 192] = np.asarray(ref_vec_192, dtype=np.float64).reshape(192)
        return self.evaluate_768d(full_u, full_r, tile_mask=mask)

    def evaluate_complex_stft_384c(
        self,
        spec_a: np.ndarray,
        spec_b: np.ndarray,
        tile_mask: int = 0xFFF,
    ) -> Tuple[int, float]:
        """Execute 2-Pass Complex Born-Fidelity (Re^2 + Im^2) over 384 complex STFT bins."""
        a = np.asarray(spec_a, dtype=np.complex128).reshape(384)
        b = np.asarray(spec_b, dtype=np.complex128).reshape(384)
        re_u = np.concatenate([a.real, a.imag])
        re_b = np.concatenate([b.real, b.imag])
        im_b = np.concatenate([-b.imag, b.real])
        u_q30 = float_to_q230_array(re_u)
        dots_re = _tile_dots_12x64(u_q30, float_to_q230_array(re_b), tile_mask)
        dots_im = _tile_dots_12x64(u_q30, float_to_q230_array(im_b), tile_mask)
        c_re = _signed_slice_32(sum(dots_re) + ROUND_HALF_Q30)
        c_im = _signed_slice_32(sum(dots_im) + ROUND_HALF_Q30)
        self._step_ping_pong()
        self._step_ping_pong()
        sum65 = (c_re * c_re) + (c_im * c_im) + ROUND_HALF_Q30
        fid_q30 = 0x7FFF_FFFF if (sum65 >> 62) > 0 else int((sum65 >> 30) & 0xFFFF_FFFF)
        return fid_q30, float(fid_q30) / float(Q30_SCALE)

    def utilization_report(self, num_frames: int) -> Dict[str, float | int]:
        """Report time-multiplex slot budget usage vs. 100.0 MHz Mode-B capacity."""
        frames = max(1, int(num_frames))
        slots_per_frame = self.total_slots_executed / float(frames)
        pct = 100.0 * slots_per_frame / float(self.slots_per_frame_budget)
        return {
            "total_slots_executed": self.total_slots_executed,
            "total_cycles_executed": self.total_cycles_executed,
            "slots_per_10ms_frame_budget": self.slots_per_frame_budget,
            "avg_slots_used_per_frame": round(slots_per_frame, 3),
            "chip_time_multiplex_utilization_pct": round(pct, 4),
        }


def _fmt_verilog_s75(val: int) -> str:
    """Format signed 75-bit Verilog integer literal for Python 3.10 compatibility."""
    return f"-75'sd{abs(val)}" if val < 0 else f"75'sd{val}"


def _build_reducer_cosim_tb(dots12: List[int], mask12: int) -> str:
    """Generate minimal Verilog testbench probing frozen jedi_kagome_reducer_768d.v."""
    assigns = "\n".join(
        f"    wire signed [74:0] d{i:02d} = {_fmt_verilog_s75(v)};"
        for i, v in enumerate(dots12)
    )
    ports = ", ".join(f".dot_t{i:02d}_i(d{i:02d})" for i in range(12))
    return (
        "`timescale 1ns/1ps\nmodule tb_hal_parity;\n"
        "    reg clk = 0;\n    reg rst_n = 0;\n    reg arm = 0;\n"
        f"{assigns}\n"
        "    wire [31:0] rcf_q30;\n    wire signed [75:0] dot76;\n    wire npu_ok, tai_ok;\n"
        f"    jedi_kagome_reducer_768d dut (.clk_i(clk), .rst_n_i(rst_n), .eval_arm_i(arm),\n"
        "        .eval_clear_i(1'b0), .mode_dmr_i(1'b0), .q214_mode_i(1'b0),\n"
        "        .born_mode_i(1'b0), .born_pass_i(1'b0), .dmr_seu_inj_i(1'b0),\n"
        f"        .active_tile_mask_i(12'd{mask12}), .tile_done_sticky_i(12'hFFF),\n"
        f"        .tile_fault_vec_i(12'd0), .delta_e_q30_i(32'd0), {ports},\n"
        "        .reducer_eval_en_o(), .watchdog_trip_o(), .any_tile_fault_o(),\n"
        "        .dmr_divergence_o(), .upper_guard_ok_o(), .tree_even_o(), .tree_odd_o(),\n"
        "        .dot76_o(dot76), .rcf_quad_q30_o(rcf_q30), .npu_tier_ok_o(npu_ok),\n"
        "        .tai_tier_ok_o(tai_ok), .born_valid_o(), .born_fidelity_q30_o());\n"
        "    initial begin\n        #5 rst_n = 1; #5 clk = 1; #5 clk = 0;\n"
        "        arm = 1; #5 clk = 1; #5 clk = 0; arm = 0; #5 clk = 1; #5 clk = 0;\n"
        "        $display(\"RTL_RCF_Q30=%0d\", rcf_q30);\n        $finish;\n    end\nendmodule\n"
    )


def verify_rtl_reducer_parity(repo_root: Path, vec_u: np.ndarray, vec_ref: np.ndarray, mask12: int = 0xFFF) -> Dict[str, int | bool]:
    """Co-simulate FalconV7VirtualHal against frozen rtl_v6/jedi_kagome_reducer_768d.v via iverilog."""
    hal = FalconV7VirtualHal()
    py_res = hal.evaluate_768d(vec_u, vec_ref, tile_mask=mask12)
    dots = _tile_dots_12x64(float_to_q230_array(vec_u), float_to_q230_array(vec_ref), mask12)
    rtl_file = repo_root / "rtl_v6" / "jedi_kagome_reducer_768d.v"
    home = Path.home()
    env = dict(**subprocess.os.environ)
    oss_bin = home / ".local" / "oss-cad-suite" / "bin"
    if oss_bin.is_dir():
        env["PATH"] = f"{oss_bin}:{env.get('PATH', '')}"
    with tempfile.TemporaryDirectory() as td:
        tb_p = Path(td) / "tb_hal_parity.v"
        vvp_p = Path(td) / "tb_hal_parity.vvp"
        tb_p.write_text(_build_reducer_cosim_tb(dots, mask12), encoding="utf-8")
        subprocess.run(["iverilog", "-g2012", "-o", str(vvp_p), str(rtl_file), str(tb_p)], env=env, check=True)
        out = subprocess.check_output(["vvp", str(vvp_p)], env=env, text=True)
    rtl_q30 = int(out.strip().split("RTL_RCF_Q30=")[1].splitlines()[0])
    return {
        "python_rcf_q30": py_res.rcf_quad_q30,
        "rtl_rcf_q30": rtl_q30,
        "lsb_diff": abs(py_res.rcf_quad_q30 - rtl_q30),
        "bit_exact_match": py_res.rcf_quad_q30 == rtl_q30,
    }
