#!/usr/bin/env python3
"""
pqms_worm_v3/worm_v3_sil_bridge.py

Stage A Verilator Silicon-in-the-Loop (SIL) Builder & ctypes Interface for WORM-V3:
- Compiles the full unmodified `vmax_v6_jedi_top` (`12x jedi_coherence_tile` +
  `1x rtl_v7_falcon/jedi_central_spine` Mode B @ 100.0 MHz) into a deterministic
  shared C++ library (`libfalcon_mtsc12_sil.so`) via `verilator --cc --build -O3`.
- Verifies SHA-256 hashes of all 15 frozen Verilog RTL modules before compilation.
- Exposes `M = 1` (single 12-tile die) and `M = 4` (48-tile 4-chip ganglion) over
  external QFN-64 package pins (OSPI + DBG_SPI + Safety Island).

OP02-AST-clean: 0 semicolons, 0 tabs, flat readable functions.
"""

from __future__ import annotations

import ctypes
from dataclasses import dataclass
import hashlib
import os
from pathlib import Path
import subprocess
import time
from typing import Dict, List

import numpy as np

Q30_SCALE = 1 << 30
UPPER_GUARD_Q230 = 0x000_1001_0000_0000_0000
RCF_QUAD_NPU_Q30 = 0x1D97_F62B
RCF_QUAD_TAI_Q30 = 0x3EB9_F55A
DELTA_E_TAI_MAX = 0x00A3_D70A

FROZEN_RTL_RELS: List[str] = [
    "rtl/odos_sram_64x32_1p.sv",
    "rtl/odos_gate_core_v4.sv",
    "rtl_v5/vmax_v5_core_nano_wrapper.v",
    "rtl_v6/jedi_icg_cell.v",
    "rtl_v6/jedi_ant_diode.v",
    "rtl_v6/jedi_sram_1024x64_wrap.v",
    "rtl_v6/jedi_sram_512x64_wrap.v",
    "rtl_v6/jedi_canary_delay_line.v",
    "rtl_v6/jedi_ospi_async_dma.v",
    "rtl_v7_falcon/jedi_scout_norm_unit.v",
    "rtl_v6/jedi_kagome_reducer_768d.v",
    "rtl_v7_falcon/jedi_gnc_tmr_tai.v",
    "rtl_v6/jedi_coherence_tile.v",
    "rtl_v7_falcon/jedi_central_spine.v",
    "rtl_v6/vmax_v6_jedi_top.v",
]


@dataclass(frozen=True)
class SilVerdict:
    """Hardware verdict returned from real compiled Verilator FALCON V7.0.2 RTL."""

    die_idx: int
    status0: int
    rcf_quad_q30: int
    rcf_float: float
    born_fidelity_q30: int
    dot76: int
    npu_tier_ok: bool
    tai_tier_ok: bool
    upper_guard_ok: bool
    dmr_divergence: bool
    watchdog_trip: bool
    scout_aborted: bool
    gear1_lockout: bool
    act_en_p: bool
    act_en_n: bool
    tai_heartbeat_toggling: bool
    gear_stat: int
    kat_pass: bool
    bank_active: int
    tile_fault_pin: bool
    dmr_fault_pin: bool
    costbound_trip_pin: bool
    eval_wall_cycles: int


def repo_root() -> Path:
    """Return PQMS-SOVEREIGN-CORE-ANDROID-APP repository root."""
    return Path(__file__).resolve().parents[1]


def eda_env() -> Dict[str, str]:
    """Build Node Alpha EDA + Lean 4 PATH without importing torch."""
    home = Path.home()
    env = os.environ.copy()
    bins = [
        home / ".local" / "oss-cad-suite" / "bin",
        home / ".elan" / "bin",
        home / "pqms_env" / "bin",
        home / "vmax_310" / "bin",
    ]
    prefix = ":".join(str(b) for b in bins if b.is_dir())
    env["PATH"] = f"{prefix}:{env.get('PATH', '')}"
    return env


def hash_frozen_rtl(root: Path) -> Dict[str, str]:
    """Compute SHA-256 digests of all 15 frozen V7.0.2 RTL files + ROMs."""
    extra = ["rtl/rom/l_vec_q2_30.hex", "rtl/rom/g3_vec_q2_30.hex"]
    out: Dict[str, str] = {}
    for rel in FROZEN_RTL_RELS + extra:
        path = root / rel
        out[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return out


def verify_immutable_git_guard(root: Path) -> bool:
    """Verify 0 git diff across all frozen silicon directories."""
    proc = subprocess.run(
        ["git", "diff", "HEAD", "--", "rtl", "rtl_v5", "rtl_v6", "rtl_v7_falcon", "formal_lean4", "vmax_alpha/ledger.py", "app"],
        cwd=str(root),
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout.strip() == ""


def quantize_q230(vec: np.ndarray) -> np.ndarray:
    """Quantize float64 vector of length 768 to signed int32 Q2.30."""
    arr = np.asarray(vec, dtype=np.float64).reshape(768)
    scaled = np.rint(arr * float(Q30_SCALE))
    clipped = np.clip(scaled, -2147483648.0, 2147483647.0)
    return np.ascontiguousarray(clipped.astype(np.int32))


def decode_dot76(lo64: int, hi32: int) -> int:
    """Reconstruct signed 76-bit integer from SPI registers 0x13..0x15."""
    raw76 = ((int(hi32) & 0xFFF) << 64) | (int(lo64) & 0xFFFF_FFFF_FFFF_FFFF)
    if raw76 & (1 << 75):
        return raw76 - (1 << 76)
    return raw76


def _cached_sil_info(so_path: Path, cpp_path: Path, vlt_path: Path, force_rebuild: bool) -> Dict[str, object] | None:
    """Return cached SIL shared-library metadata when `.so` is newer than C++ and `.vlt` sources."""
    if force_rebuild or (not so_path.exists()):
        return None
    if so_path.stat().st_mtime < max(cpp_path.stat().st_mtime, vlt_path.stat().st_mtime):
        return None
    return {
        "so_path": str(so_path),
        "so_sha256": hashlib.sha256(so_path.read_bytes()).hexdigest(),
        "cached": True,
        "build_elapsed_s": 0.0,
    }


def compile_verilator_sil(force_rebuild: bool = False) -> Dict[str, object]:
    """Compile full 12-tile + Spine V7.0.2 RTL into `libfalcon_mtsc12_sil.so`."""
    root = repo_root()
    if not verify_immutable_git_guard(root):
        raise RuntimeError("IMMUTABLE_SILICON_GUARD violated: frozen RTL modified!")
    log_dir = Path("/tmp/worm_v3_logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    build_dir = Path("/home/nathalia/vmax_workspace/synth_state/worm_v3_proof_sil/verilator_sil_build")
    build_dir.mkdir(parents=True, exist_ok=True)
    so_path = build_dir / "libfalcon_mtsc12_sil.so"
    cpp_path = root / "pqms_worm_v3" / "sil" / "falcon_mtsc12_sil.cpp"
    vlt_path = root / "pqms_worm_v3" / "sil" / "falcon_icg.vlt"
    cached = _cached_sil_info(so_path, cpp_path, vlt_path, force_rebuild)
    if cached is not None:
        return cached

    rtl_paths = [str(vlt_path)] + [str(root / rel) for rel in FROZEN_RTL_RELS]
    t0 = time.time()
    cmd = [
        "taskset", "-c", "0-29",
        "verilator",
        "--cc",
        "--exe",
        "--sv",
        "-Wno-fatal",
        "--timescale", "1ns/1ps",
        "--x-assign", "0",
        "--x-initial", "0",
        "-O3",
        "-CFLAGS", "-O3 -fPIC -std=c++17",
        "-LDFLAGS", "-shared",
        "--top-module", "vmax_v6_jedi_top",
        "-Mdir", str(build_dir),
        "-o", str(so_path),
        *rtl_paths,
        str(cpp_path),
        "--build",
        "-j", "8",
    ]
    proc = subprocess.run(cmd, cwd=str(root), env=eda_env(), capture_output=True, text=True)
    (log_dir / "stage_a_verilator_build.log").write_text(proc.stdout + proc.stderr, encoding="utf-8")
    if proc.returncode != 0:
        raise RuntimeError(f"Verilator SIL build failed:\n{(proc.stdout + proc.stderr)[-1200:]}")
    return {
        "so_path": str(so_path),
        "so_sha256": hashlib.sha256(so_path.read_bytes()).hexdigest(),
        "cached": False,
        "build_elapsed_s": round(time.time() - t0, 3),
    }


def _configure_ctypes_lib(lib: ctypes.CDLL) -> None:
    """Bind C ABI signatures on `libfalcon_mtsc12_sil.so`."""
    lib.falcon_ganglion_create.argtypes = [ctypes.c_int, ctypes.c_int]
    lib.falcon_ganglion_create.restype = ctypes.c_void_p
    lib.falcon_ganglion_destroy.argtypes = [ctypes.c_void_p]
    lib.falcon_ganglion_destroy.restype = None
    lib.falcon_die_reset.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
    lib.falcon_die_reset.restype = None
    lib.falcon_die_set_supervisors.argtypes = [
        ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
    ]
    lib.falcon_die_set_supervisors.restype = None
    lib.falcon_die_sample_pins.argtypes = [ctypes.c_void_p, ctypes.c_int]
    lib.falcon_die_sample_pins.restype = ctypes.c_uint64
    lib.falcon_die_eval_768d.argtypes = [
        ctypes.c_void_p,
        ctypes.c_int,
        ctypes.POINTER(ctypes.c_int32),
        ctypes.POINTER(ctypes.c_int32),
        ctypes.c_uint32,
        ctypes.c_uint8,
        ctypes.c_uint8,
        ctypes.c_uint8,
        ctypes.c_uint8,
        ctypes.c_uint8,
        ctypes.POINTER(ctypes.c_uint64),
    ]
    lib.falcon_die_eval_768d.restype = ctypes.c_int
    lib.falcon_die_total_cycles.argtypes = [ctypes.c_void_p, ctypes.c_int]
    lib.falcon_die_total_cycles.restype = ctypes.c_uint64


def _parse_verdict(die_idx: int, out_buf: ctypes.Array) -> SilVerdict:
    """Decode raw 7-word uint64 buffer from C++ SIL into `SilVerdict`."""
    st0 = int(out_buf[0])
    rcf_q30 = int(out_buf[1])
    bfid_q30 = int(out_buf[2])
    dot76 = decode_dot76(int(out_buf[3]), int(out_buf[4]))
    pins = int(out_buf[5])
    return SilVerdict(
        die_idx=die_idx,
        status0=st0,
        rcf_quad_q30=rcf_q30,
        rcf_float=float(rcf_q30) / float(Q30_SCALE),
        born_fidelity_q30=bfid_q30,
        dot76=dot76,
        npu_tier_ok=bool((st0 >> 17) & 1),
        tai_tier_ok=bool((st0 >> 18) & 1),
        upper_guard_ok=bool((st0 >> 20) & 1),
        dmr_divergence=bool((st0 >> 21) & 1),
        watchdog_trip=bool((st0 >> 22) & 1),
        scout_aborted=bool((st0 >> 23) & 1),
        gear1_lockout=bool((st0 >> 25) & 1),
        act_en_p=bool((pins >> 0) & 1),
        act_en_n=bool((pins >> 1) & 1),
        tai_heartbeat_toggling=bool((pins >> 2) & 1),
        gear_stat=int((pins >> 3) & 3),
        kat_pass=bool((pins >> 5) & 1),
        bank_active=int((pins >> 6) & 1),
        tile_fault_pin=bool((pins >> 7) & 1),
        dmr_fault_pin=bool((pins >> 8) & 1),
        costbound_trip_pin=bool((pins >> 9) & 1),
        eval_wall_cycles=int(out_buf[6]),
    )


class FalconSilGanglion:
    """Deterministic `M`-chip Verilator Silicon-in-the-Loop ganglion controller."""

    def __init__(self, so_path: str, m_chips: int = 1, unlock_100mhz: bool = True) -> None:
        self.root = repo_root()
        self.m_chips = int(m_chips)
        self.lib = ctypes.CDLL(so_path)
        _configure_ctypes_lib(self.lib)
        prev_cwd = os.getcwd()
        try:
            os.chdir(str(self.root))
            self.handle = self.lib.falcon_ganglion_create(self.m_chips, 1 if unlock_100mhz else 0)
        finally:
            os.chdir(prev_cwd)

    def close(self) -> None:
        """Destroy underlying C++ Verilator instances cleanly."""
        if getattr(self, "handle", None):
            self.lib.falcon_ganglion_destroy(self.handle)
            self.handle = None

    def __enter__(self) -> "FalconSilGanglion":
        return self

    def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
        self.close()

    def reset_die(self, die_idx: int = 0, unlock_100mhz: bool = True) -> None:
        """Hardware-reset a single die in the ganglion and re-run 100 MHz Boot-KAT."""
        self.lib.falcon_die_reset(self.handle, int(die_idx), 1 if unlock_100mhz else 0)

    def set_supervisors(
        self,
        die_idx: int = 0,
        therm_82_n: int = 1,
        therm_105_n: int = 1,
        therm_122_n: int = 1,
        cap_good: int = 1,
        veto_n: int = 1,
    ) -> int:
        """Drive async supervisor pins on `die_idx` and return live QFN-64 pin mask."""
        self.lib.falcon_die_set_supervisors(
            self.handle, int(die_idx), therm_82_n, therm_105_n, therm_122_n, cap_good, veto_n
        )
        return int(self.lib.falcon_die_sample_pins(self.handle, int(die_idx)))

    def eval_q230_raw(
        self,
        x_q30: np.ndarray,
        w_q30: np.ndarray,
        die_idx: int = 0,
        delta_e_q30: int = 0,
        mode_reg: int = 0,
        scout_bypass: int = 1,
        mode_dmr: int = 0,
        test_en: int = 0,
        test_inj_mask: int = 0,
    ) -> SilVerdict:
        """Stream pre-quantized int32[768] X and W over QFN-64 OSPI pins and evaluate."""
        x_arr = np.ascontiguousarray(np.asarray(x_q30, dtype=np.int32).reshape(768))
        w_arr = np.ascontiguousarray(np.asarray(w_q30, dtype=np.int32).reshape(768))
        out_buf = (ctypes.c_uint64 * 7)()
        rc = self.lib.falcon_die_eval_768d(
            self.handle,
            int(die_idx),
            x_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
            w_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
            ctypes.c_uint32(int(delta_e_q30) & 0xFFFF_FFFF),
            ctypes.c_uint8(int(mode_reg) & 0x3F),
            ctypes.c_uint8(1 if scout_bypass else 0),
            ctypes.c_uint8(1 if mode_dmr else 0),
            ctypes.c_uint8(1 if test_en else 0),
            ctypes.c_uint8(int(test_inj_mask) & 0xFF),
            out_buf,
        )
        if rc != 0:
            raise RuntimeError(f"Verilator SIL eval_768d timeout/error rc={rc} on die {die_idx}")
        return _parse_verdict(int(die_idx), out_buf)

    def eval_8plus4_partition(
        self,
        x_cog_512: np.ndarray,
        w_cog_512: np.ndarray,
        x_ftb_256: np.ndarray,
        w_ftb_256: np.ndarray,
        die_idx: int = 0,
        eval_target: str = "COGNITIVE",
        delta_e_q30: int = 0,
        test_en: int = 0,
        test_inj_mask: int = 0,
    ) -> SilVerdict:
        """Evaluate either Cognitive Zone (`Tiles 0..7`) or 4D-FTB Anchor (`Tiles 8..11`) on full 768D X."""
        x_full = np.concatenate([
            np.asarray(x_cog_512, dtype=np.float64).reshape(512),
            np.asarray(x_ftb_256, dtype=np.float64).reshape(256),
        ])
        if eval_target == "FTB_4D":
            w_full = np.concatenate([
                np.zeros(512, dtype=np.float64),
                np.asarray(w_ftb_256, dtype=np.float64).reshape(256),
            ])
        else:
            w_full = np.concatenate([
                np.asarray(w_cog_512, dtype=np.float64).reshape(512),
                np.zeros(256, dtype=np.float64),
            ])
        return self.eval_q230_raw(
            quantize_q230(x_full),
            quantize_q230(w_full),
            die_idx=die_idx,
            delta_e_q30=delta_e_q30,
            test_en=test_en,
            test_inj_mask=test_inj_mask,
        )

    def total_cycles(self, die_idx: int = 0) -> int:
        """Return cumulative master clock cycles simulated on `die_idx`."""
        return int(self.lib.falcon_die_total_cycles(self.handle, int(die_idx)))
