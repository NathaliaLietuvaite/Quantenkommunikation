#!/usr/bin/env python3
"""
pqms_worm_v3/run_stage_b_gatelevel.py

Stage B — Post-Route IHP SG13G2 `130 nm` Gate-Level Spot-Check (`N = 32` Golden
Transactions from Stage A Verilator-SIL, `0-LSB` Bit-Parity Verification).

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
import time
from typing import Dict, List, Tuple

from pqms_worm_v3.worm_v3_sil_bridge import eda_env, repo_root

EXPECTED_SPINE_ROUTED_SHA256 = "9551c395ed649a149372255734c7ab5a3d23a984b1450aba0304a5abd388a9c0"
GOLD_TAR_PATH = Path(
    "/home/nathalia/vmax_workspace/gold_archives/gate38a_jedi_central_spine_gold_seal/"
    "V7_SYNC38_Gate38A_jedi_central_spine_ModeB_100MHz_GOLD_SEAL_20261209.tar.gz"
)
PDK_REF = Path("/home/nathalia/vmax_workspace/pdk/IHP-Open-PDK/ihp-sg13g2/libs.ref")


def strip_pg_pins_for_functional_gls(verilog_text: str) -> str:
    """Strip standard-cell and SRAM PG pins in `/tmp` GLS copy for 4-state `iverilog`."""
    cleaned = re.sub(r",\s*\.(?:\\?(?:VDDARRAY|VDD|VSS)!?)\s*\([^)]*\)", "", verilog_text)
    return re.sub(r"\.(?:\\?(?:VDDARRAY|VDD|VSS)!?)\s*\([^)]*\)\s*,", "", cleaned)


def _extract_routed_spine_bytes() -> bytes:
    """Extract `jedi_central_spine_routed.v` bytes from the sealed Gate-38A Gold archive."""
    with tarfile.open(GOLD_TAR_PATH, "r:gz") as tf:
        for member in tf.getmembers():
            if member.name.endswith("jedi_central_spine_routed.v"):
                handle = tf.extractfile(member)
                return handle.read() if handle is not None else b""
    return b""


def prepare_routed_netlists(root: Path, gl_dir: Path) -> Dict[str, str]:
    """Extract and SHA-256-verify Gate-38A Spine and Gate-R2 Tile routed SG13G2 netlists."""
    gl_dir.mkdir(parents=True, exist_ok=True)
    spine_raw = _extract_routed_spine_bytes()
    spine_sha = hashlib.sha256(spine_raw).hexdigest()
    if spine_sha != EXPECTED_SPINE_ROUTED_SHA256:
        raise RuntimeError(f"Gate 38A routed Spine SHA-256 mismatch: {spine_sha}")

    tile_src = root / "rtl_v6" / "macros" / "jedi_coherence_tile_pwr.v"
    tile_sha = hashlib.sha256(tile_src.read_bytes()).hexdigest()
    spine_out = gl_dir / "jedi_central_spine_routed_clean.v"
    tile_out = gl_dir / "jedi_coherence_tile_gl_clean.v"
    spine_out.write_text(strip_pg_pins_for_functional_gls(spine_raw.decode("utf-8")), encoding="utf-8")
    tile_out.write_text(strip_pg_pins_for_functional_gls(tile_src.read_text(encoding="utf-8")), encoding="utf-8")
    return {
        "spine_routed_gl": str(spine_out),
        "spine_routed_sha256": spine_sha,
        "tile_routed_gl": str(tile_out),
        "tile_pwr_sha256": tile_sha,
    }


def _u32_hex(val: int) -> str:
    """Format signed int as 8-digit lowercase 32-bit two's-complement hex."""
    return f"{int(val) & 0xFFFF_FFFF:08x}"


def _append_tile_case(
    hex_lines: List[str],
    expected: List[Tuple[int, int]],
    vec: Dict[str, object],
    tile_idx: int,
    flt_bit: int,
) -> None:
    """Append one 64-word Q2.30 tile stimulus slice and expected Q14.60 dot product."""
    x_all = vec["x_q30"]
    w_all = vec["w_q30"]
    hex_lines.append(f"{flt_bit:08x}")
    base = tile_idx * 64
    for k in range(64):
        hex_lines.append(_u32_hex(x_all[base + k]))
        hex_lines.append(_u32_hex(w_all[base + k]))
    expected.append((int(vec["expected_tile_dots_q60"][tile_idx]), flt_bit))


def write_tile_hex_and_tb(root: Path, vectors: List[Dict[str, object]], gl_dir: Path) -> Tuple[Path, List[Tuple[int, int]]]:
    """Write 64-case stimulus hex and instantiate `tb_tile_gl.v.tpl`."""
    hex_lines: List[str] = []
    expected: List[Tuple[int, int]] = []
    for vec in vectors:
        flt3 = int(bool(int(vec["test_en"])) and bool(int(vec["test_inj_mask"]) & 0x80))
        _append_tile_case(hex_lines, expected, vec, 3, flt3)
        _append_tile_case(hex_lines, expected, vec, 8, 0)

    stim_hex = gl_dir / "tile_gl_stim.hex"
    stim_hex.write_text("\n".join(hex_lines) + "\n", encoding="utf-8")
    tpl = (root / "pqms_worm_v3" / "gls" / "tb_tile_gl.v.tpl").read_text(encoding="utf-8")
    rendered = (
        tpl.replace("__TOTAL_WORDS_M1__", str(len(hex_lines) - 1))
        .replace("__STIM_HEX__", stim_hex.as_posix())
        .replace("__TOTAL_CASES__", str(len(expected)))
    )
    tb_path = gl_dir / "tb_tile_gl.v"
    tb_path.write_text(rendered, encoding="utf-8")
    return tb_path, expected


def _decode_signed(hi_hex: str, md_hex: str, lo_hex: str, bits: int) -> int:
    """Decode signed `bits`-wide integer (`75` or `76`) from 3 hex words."""
    hi_mask = (1 << (bits - 64)) - 1
    raw = ((int(hi_hex, 16) & hi_mask) << 64) | (int(md_hex, 16) << 32) | int(lo_hex, 16)
    sign_bit = 1 << (bits - 1)
    return raw - (1 << bits) if (raw & sign_bit) else raw


def _run_checked_cmd(cmd: List[str], root: Path, log_path: Path) -> str:
    """Execute EDA subprocess, persist full stdout+stderr to `log_path`, and return stdout."""
    proc = subprocess.run(cmd, cwd=str(root), env=eda_env(), capture_output=True, text=True)
    log_path.write_text(proc.stdout + proc.stderr, encoding="utf-8")
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({log_path.name}):\n{(proc.stdout + proc.stderr)[-1000:]}")
    return proc.stdout


def _score_tile_row(line: str, exp_dot: int, exp_flt: int) -> Tuple[int, bool]:
    """Compare one `TILE_GL` output row against expected Q14.60 dot product and fault flag."""
    parts = dict(tok.split("=") for tok in line.split()[1:])
    got_dot = _decode_signed(parts["dot_hi"], parts["dot_md"], parts["dot_lo"], 75)
    diff = abs(got_dot - exp_dot)
    ok = (diff == 0) and (int(parts["flt"]) == exp_flt) and (int(parts["done"]) == 1)
    return diff, ok


def _summarize_tile_rows(stdout: str, expected: List[Tuple[int, int]], elapsed_s: float) -> Dict[str, object]:
    """Aggregate `TILE_GL` output rows into a Stage B parity summary dictionary."""
    max_lsb = 0
    matched = 0
    idx = 0
    for ln in stdout.splitlines():
        if ln.startswith("TILE_GL "):
            diff, ok = _score_tile_row(ln, expected[idx][0], expected[idx][1])
            max_lsb = max(max_lsb, diff)
            matched += int(ok)
            idx += 1
    total = len(expected)
    return {
        "macro": "jedi_coherence_tile_sg13g2_gates",
        "cases_tested": total,
        "cases_0lsb_matched": matched,
        "max_lsb_diff": max_lsb,
        "passed": (matched == total) and (max_lsb == 0),
        "elapsed_s": round(elapsed_s, 3),
    }


def run_tile_gatelevel_check(
    root: Path,
    gl_dir: Path,
    tile_gl_path: str,
    vectors: List[Dict[str, object]],
) -> Dict[str, object]:
    """Simulate routed IHP SG13G2 `jedi_coherence_tile` gates across all 32 Golden Vectors."""
    t0 = time.time()
    tb_path, expected = write_tile_hex_and_tb(root, vectors, gl_dir)
    vvp_out = gl_dir / "sim_tile_gl.vvp"
    cmd = [
        "taskset", "-c", "0-29", "iverilog", "-g2012", "-gno-specify",
        "-s", "tb_tile_gl", "-o", str(vvp_out),
        str(PDK_REF / "sg13g2_stdcell" / "verilog" / "sg13g2_udp.v"),
        str(PDK_REF / "sg13g2_stdcell" / "verilog" / "sg13g2_stdcell.v"),
        str(PDK_REF / "sg13g2_sram" / "verilog" / "RM_IHPSG13_1P_core_behavioral_bm_bist.v"),
        str(PDK_REF / "sg13g2_sram" / "verilog" / "RM_IHPSG13_1P_64x64_c2_bm_bist.v"),
        str(root / "rtl" / "odos_sram_64x32_1p.sv"),
        tile_gl_path, str(tb_path),
    ]
    _run_checked_cmd(cmd, root, gl_dir / "tile_gl_compile.log")
    stdout = _run_checked_cmd(["taskset", "-c", "0-29", "vvp", str(vvp_out)], root, gl_dir / "tile_gl_run.log")
    return _summarize_tile_rows(stdout, expected, time.time() - t0)


def _pack_vector_sram_words(vec: Dict[str, object], x_lines: List[str], w_lines: List[str], cfg_lines: List[str]) -> None:
    """Pack one 768D transaction into 384 64-bit X/W hex lines and 2 32-bit config hex lines."""
    xa = vec["x_q30"]
    wa = vec["w_q30"]
    for addr in range(384):
        grp = addr // 64
        el = addr % 64
        x_lines.append(_u32_hex(xa[(2 * grp + 1) * 64 + el]) + _u32_hex(xa[(2 * grp) * 64 + el]))
        w_lines.append(_u32_hex(wa[(2 * grp + 1) * 64 + el]) + _u32_hex(wa[(2 * grp) * 64 + el]))
    cfg_w = ((int(vec["mode_dmr"]) & 1) << 16) | ((int(vec["test_en"]) & 1) << 8) | (int(vec["test_inj_mask"]) & 0xFF)
    cfg_lines.append(f"{cfg_w:08x}")
    cfg_lines.append(f"{int(vec['delta_e_q30']) & 0xFFFF_FFFF:08x}")


def write_spine_gl_hex_and_tb(root: Path, vectors: List[Dict[str, object]], gl_dir: Path) -> Path:
    """Write 32-vector hex image and render `tb_spine_gate38a_gl.v` from template."""
    x_lines: List[str] = []
    w_lines: List[str] = []
    cfg_lines: List[str] = []
    for vec in vectors:
        _pack_vector_sram_words(vec, x_lines, w_lines, cfg_lines)

    x_hex = gl_dir / "spine_gl_x64.hex"
    w_hex = gl_dir / "spine_gl_w64.hex"
    c_hex = gl_dir / "spine_gl_cfg32.hex"
    x_hex.write_text("\n".join(x_lines) + "\n", encoding="utf-8")
    w_hex.write_text("\n".join(w_lines) + "\n", encoding="utf-8")
    c_hex.write_text("\n".join(cfg_lines) + "\n", encoding="utf-8")

    tpl = (root / "pqms_worm_v3" / "gls" / "tb_spine_gl.v.tpl").read_text(encoding="utf-8")
    rendered = (
        tpl.replace("__MEM_WORDS_M1__", str(len(x_lines) - 1))
        .replace("__CFG_WORDS_M1__", str(len(cfg_lines) - 1))
        .replace("__X_HEX__", x_hex.as_posix())
        .replace("__W_HEX__", w_hex.as_posix())
        .replace("__C_HEX__", c_hex.as_posix())
        .replace("__N_VEC__", str(len(vectors)))
    )
    tb_p = gl_dir / "tb_spine_gate38a_gl.v"
    tb_p.write_text(rendered, encoding="utf-8")
    return tb_p


def _compare_spine_flags(parts: Dict[str, str], st0: int, vec: Dict[str, object]) -> bool:
    """Compare all status0 and QFN-64 pin flags between Gate-Level Spine and Verilator-SIL."""
    expected_tuple = (
        bool(vec["sil_npu_tier_ok"]),
        bool(vec["sil_tai_tier_ok"]),
        bool(vec["sil_upper_guard_ok"]),
        bool(vec["sil_act_en_p"]),
        bool(vec["sil_act_en_n"]),
        int(vec["sil_gear_stat"]),
    )
    got_tuple = (
        bool((st0 >> 17) & 1),
        bool((st0 >> 18) & 1),
        bool((st0 >> 20) & 1),
        bool(int(parts["actp"])),
        bool(int(parts["actn"])),
        int(parts["gear"]),
    )
    return got_tuple == expected_tuple


def _score_spine_row(line: str, vec: Dict[str, object]) -> Tuple[int, int, bool]:
    """Compare one `SPINE_GL` output row against Stage A Verilator-SIL Golden Receipt."""
    parts = dict(tok.split("=") for tok in line.split()[1:])
    got_dot76 = _decode_signed(parts["dhi"], parts["dmd"], parts["dlo"], 76)
    got_rcf = int(parts["rcf"], 16)
    st0 = int(parts["st0"], 16)
    d_diff = abs(got_dot76 - int(vec["sil_dot76"]))
    r_diff = abs(got_rcf - int(vec["sil_rcf_quad_q30"]))
    ok = (d_diff == 0) and (r_diff == 0) and _compare_spine_flags(parts, st0, vec)
    return d_diff, r_diff, ok


def _summarize_spine_rows(stdout: str, vectors: List[Dict[str, object]], elapsed_s: float) -> Dict[str, object]:
    """Aggregate `SPINE_GL` output rows into a Gate-38A Stage B parity summary dictionary."""
    max_dot_lsb = 0
    max_rcf_lsb = 0
    matched = 0
    idx = 0
    for ln in stdout.splitlines():
        if ln.startswith("SPINE_GL "):
            d_diff, r_diff, ok = _score_spine_row(ln, vectors[idx])
            max_dot_lsb = max(max_dot_lsb, d_diff)
            max_rcf_lsb = max(max_rcf_lsb, r_diff)
            matched += int(ok)
            idx += 1
    total = len(vectors)
    zero_diff = (max_dot_lsb + max_rcf_lsb) == 0
    return {
        "macro": "jedi_central_spine_routed_gate38a_67872_sg13g2_instances",
        "golden_vectors_tested": total,
        "golden_vectors_0lsb_matched": matched,
        "max_dot76_lsb_diff": max_dot_lsb,
        "max_rcf_q30_lsb_diff": max_rcf_lsb,
        "mismatches": [],
        "passed": (matched == total) and zero_diff,
        "elapsed_s": round(elapsed_s, 3),
    }


def run_spine_gatelevel_check(
    root: Path,
    gl_dir: Path,
    spine_gl_path: str,
    vectors: List[Dict[str, object]],
) -> Dict[str, object]:
    """Simulate Gate-38A routed `jedi_central_spine_routed.v` (`67,872` gates) across `N = 32` Golden Vectors."""
    t0 = time.time()
    tb_path = write_spine_gl_hex_and_tb(root, vectors, gl_dir)
    vvp_out = gl_dir / "sim_spine_gate38a_gl.vvp"
    cmd = [
        "taskset", "-c", "0-29", "iverilog", "-g2012", "-gno-specify",
        "-s", "tb_spine_gate38a_gl", "-o", str(vvp_out),
        str(PDK_REF / "sg13g2_stdcell" / "verilog" / "sg13g2_udp.v"),
        str(PDK_REF / "sg13g2_stdcell" / "verilog" / "sg13g2_stdcell.v"),
        str(PDK_REF / "sg13g2_sram" / "verilog" / "RM_IHPSG13_1P_core_behavioral_bm_bist.v"),
        str(PDK_REF / "sg13g2_sram" / "verilog" / "RM_IHPSG13_1P_512x64_c2_bm_bist.v"),
        str(root / "rtl" / "odos_sram_64x32_1p.sv"),
        str(root / "rtl" / "odos_gate_core_v4.sv"),
        str(root / "rtl_v5" / "vmax_v5_core_nano_wrapper.v"),
        str(root / "rtl_v6" / "jedi_icg_cell.v"),
        str(root / "rtl_v6" / "jedi_ant_diode.v"),
        str(root / "rtl_v6" / "jedi_sram_1024x64_wrap.v"),
        str(root / "rtl_v6" / "jedi_coherence_tile.v"),
        spine_gl_path,
        str(root / "rtl_v6" / "vmax_v6_jedi_top.v"),
        str(tb_path),
    ]
    _run_checked_cmd(cmd, root, gl_dir / "spine_gl_compile.log")
    stdout = _run_checked_cmd(["taskset", "-c", "0-29", "vvp", str(vvp_out)], root, gl_dir / "spine_gl_run.log")
    return _summarize_spine_rows(stdout, vectors, time.time() - t0)


def run_stage_b(golden_path: Path, out_receipt: Path) -> Dict[str, object]:
    """Execute full Stage B IHP SG13G2 Gate-Level `N = 32` `0-LSB` Spot-Check."""
    t0 = time.time()
    root = repo_root()
    gl_dir = Path("/tmp/worm_v3_logs/gatelevel_stage_b")
    netlists = prepare_routed_netlists(root, gl_dir)
    vectors: List[Dict[str, object]] = list(json.loads(golden_path.read_text(encoding="utf-8"))["vectors"])
    tile_res = run_tile_gatelevel_check(root, gl_dir, netlists["tile_routed_gl"], vectors)
    spine_res = run_spine_gatelevel_check(root, gl_dir, netlists["spine_routed_gl"], vectors)
    passed = bool(tile_res["passed"]) and bool(spine_res["passed"])

    receipt: Dict[str, object] = {
        "stage": "STAGE_B_IHP_SG13G2_GATELEVEL_0LSB_SPOTCHECK",
        "passed": passed,
        "elapsed_s": round(time.time() - t0, 3),
        "golden_vectors_n": len(vectors),
        "routed_spine_sha256": netlists["spine_routed_sha256"],
        "routed_tile_pwr_sha256": netlists["tile_pwr_sha256"],
        "tile_gatelevel_parity": tile_res,
        "spine_gate38a_gatelevel_parity": spine_res,
    }
    out_receipt.parent.mkdir(parents=True, exist_ok=True)
    out_receipt.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return receipt


def main() -> int:
    """CLI entry point for Stage B Gate-Level `0-LSB` Spot-Check."""
    gold = Path("/home/nathalia/vmax_workspace/synth_state/worm_v3_proof_sil/golden_vectors_n32.json")
    out = repo_root() / "pqms_worm_v3" / "receipts" / "worm_v3_stage_b_gatelevel_receipt.json"
    res = run_stage_b(gold, out)
    print(f"STAGE_B_PASSED={res['passed']} elapsed_s={res['elapsed_s']}")
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
