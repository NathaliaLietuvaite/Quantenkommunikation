#!/usr/bin/env python3
"""
pqms_worm_v3/worm_v3_citybrain_ftb.py

Stage A — Scenario 2: City-Brain Multi-Node Coordination (`M = 4` Ganglion =
`48` Physical Instantiated Tiles = `32` Cognitive `MTSC-DYN` + `16` Reserved
`4D-FTB` Spatiotemporal Anchor Tiles) & Hardware Fault/SEU Stress Test on
Real Compiled Verilator `FALCON V7.0.2` RTL.

Also generates the canonical `N = 32` Golden Transaction Vector Set for Stage B
Post-Synthesis IHP SG13G2 `130 nm` Gate-Level `0-LSB` Parity Verification.

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import time
from typing import Dict, List, Tuple

import numpy as np

from pqms_worm_v3.worm_v3_sil_bridge import (
    FalconSilGanglion,
    SilVerdict,
    compile_verilator_sil,
    quantize_q230,
    repo_root,
)


def make_ftb_anchor_256(x_km: float, y_km: float, z_km: float, tau_rad: float) -> np.ndarray:
    """Encode 4D spatiotemporal coordinates `(x, y, z, tau_sync)` into unit 256D FTB basis."""
    idx = np.arange(64, dtype=np.float64)
    c_x = np.cos(0.11 * idx + x_km)
    c_y = np.sin(0.13 * idx + y_km)
    c_z = np.cos(0.17 * idx + z_km)
    c_t = np.cos(0.19 * idx + tau_rad)
    vec = np.concatenate([c_x, c_y, c_z, c_t])
    return vec / float(np.linalg.norm(vec))


def make_cog_load_512(mode: str, seed_idx: int) -> Tuple[np.ndarray, np.ndarray]:
    """Build 512D cognitive (`Tiles 0..7`) state and weight vectors across stress regimes."""
    rng = np.random.default_rng(20261211 + seed_idx * 37)
    w_unit = np.full(512, 1.0 / math.sqrt(512.0), dtype=np.float64)
    if mode == "NOMINAL_TAI":
        return 0.996 * w_unit, w_unit
    if mode == "NOMINAL_NPU":
        return 0.780 * w_unit, w_unit
    if mode == "DISSONANT_VETO":
        return -0.950 * w_unit, w_unit
    if mode == "SATURATION_OVERLOAD":
        x_sat = rng.choice([-1.95, 1.95], size=512).astype(np.float64)
        return x_sat, w_unit
    x_chaotic = rng.uniform(-1.75, 1.75, size=512)
    return x_chaotic, w_unit


def _record_golden_vector(
    records: List[Dict[str, object]],
    vec_id: int,
    category: str,
    x_q30: np.ndarray,
    w_q30: np.ndarray,
    delta_e_q30: int,
    mode_dmr: int,
    test_en: int,
    test_inj_mask: int,
    verdict: SilVerdict,
) -> None:
    """Append one Stage-A Verilator-SIL transaction to the `N = 32` Golden Vector set."""
    tile_dots: List[int] = []
    xm = x_q30.reshape(12, 64).astype(object)
    wm = w_q30.reshape(12, 64).astype(object)
    for t_i in range(12):
        d_val = int(sum(int(xm[t_i, k]) * int(wm[t_i, k]) for k in range(64)))
        tile_dots.append(d_val)
    records.append({
        "vector_id": vec_id,
        "category": category,
        "x_q30": [int(v) for v in x_q30.tolist()],
        "w_q30": [int(v) for v in w_q30.tolist()],
        "delta_e_q30": int(delta_e_q30),
        "mode_dmr": int(mode_dmr),
        "test_en": int(test_en),
        "test_inj_mask": int(test_inj_mask),
        "expected_tile_dots_q60": tile_dots,
        "sil_dot76": int(verdict.dot76),
        "sil_rcf_quad_q30": int(verdict.rcf_quad_q30),
        "sil_npu_tier_ok": bool(verdict.npu_tier_ok),
        "sil_tai_tier_ok": bool(verdict.tai_tier_ok),
        "sil_upper_guard_ok": bool(verdict.upper_guard_ok),
        "sil_act_en_p": bool(verdict.act_en_p),
        "sil_act_en_n": bool(verdict.act_en_n),
        "sil_gear_stat": int(verdict.gear_stat),
        "sil_tile_fault": bool(verdict.tile_fault_pin),
        "sil_dmr_fault": bool(verdict.dmr_fault_pin),
    })


def _stress_one_die_overload(
    ganglion: FalconSilGanglion,
    golden: List[Dict[str, object]],
    die_i: int,
    coord: Tuple[float, float, float, float],
) -> Tuple[int, bool]:
    """Run quiet + 3 cognitive overload modes on `die_i` and measure max FTB LSB drift."""
    xk, yk, zk, tau = coord
    w_ftb = make_ftb_anchor_256(xk, yk, zk, 0.0)
    x_ftb = 0.996 * make_ftb_anchor_256(xk, yk, zk, tau)
    w_full = quantize_q230(np.concatenate([np.zeros(512), w_ftb]))
    x_quiet = quantize_q230(np.concatenate([np.zeros(512), x_ftb]))
    v_quiet = ganglion.eval_q230_raw(x_quiet, w_full, die_idx=die_i, delta_e_q30=0x0005_0000)
    _record_golden_vector(golden, len(golden), f"M4_FTB_QUIET_DIE{die_i}", x_quiet, w_full, 0x0005_0000, 0, 0, 0, v_quiet)

    max_diff = 0
    locks: List[bool] = []
    for s_idx, mode in enumerate(["SATURATION_OVERLOAD", "DISSONANT_VETO", "CHAOTIC_STORM"]):
        x_cog, _ = make_cog_load_512(mode, die_i * 10 + s_idx)
        x_over = quantize_q230(np.concatenate([x_cog, x_ftb]))
        v_over = ganglion.eval_q230_raw(x_over, w_full, die_idx=die_i, delta_e_q30=0x0005_0000)
        max_diff = max(max_diff, abs(v_over.dot76 - v_quiet.dot76) + abs(v_over.rcf_quad_q30 - v_quiet.rcf_quad_q30))
        locks.append(v_over.act_en_p and (v_over.gear_stat == 0))
        _record_golden_vector(golden, len(golden), f"M4_FTB_{mode}_DIE{die_i}", x_over, w_full, 0x0005_0000, 0, 0, 0, v_over)
    return max_diff, all(locks)


def _run_m4_overload_noninterference(
    ganglion: FalconSilGanglion,
    golden: List[Dict[str, object]],
) -> Dict[str, object]:
    """Stress all `M = 4` dies (`48` tiles) under extreme `Tiles 0..7` overload vs quiet baseline."""
    coords = [
        (1.20, 3.40, 0.05, 0.000),
        (1.85, 3.40, 0.05, 0.002),
        (1.20, 4.10, 0.06, -0.002),
        (1.85, 4.10, 0.06, 0.001),
    ]
    results = [_stress_one_die_overload(ganglion, golden, i, c) for i, c in enumerate(coords)]
    del golden[16:]
    return {
        "ganglion_dies": 4,
        "physical_tiles_total": 48,
        "cognitive_tiles_total": 32,
        "ftb_anchor_tiles_total": 16,
        "max_ftb_lsb_drift_under_overload": max(r[0] for r in results),
        "all_4_nodes_100mhz_tai_locked": all(r[1] for r in results),
    }


def _sweep_cog_and_ftb_drift(
    ganglion: FalconSilGanglion,
    golden: List[Dict[str, object]],
    x_cog_ok: np.ndarray,
    x_ftb_ok: np.ndarray,
    w_ftb: np.ndarray,
) -> bool:
    """Record 4 cognitive modes and 3 FTB phase-drift vectors, returning FTB drift veto flag."""
    for mode in ["NOMINAL_TAI", "NOMINAL_NPU", "DISSONANT_VETO", "CHAOTIC_STORM"]:
        xc, wc = make_cog_load_512(mode, 80 + len(golden))
        xq = quantize_q230(np.concatenate([xc, x_ftb_ok]))
        wq = quantize_q230(np.concatenate([wc, np.zeros(256)]))
        v = ganglion.eval_q230_raw(xq, wq, die_idx=0, delta_e_q30=0x0005_0000)
        _record_golden_vector(golden, len(golden), f"COG_{mode}", xq, wq, 0x0005_0000, 0, 0, 0, v)

    w_f = quantize_q230(np.concatenate([np.zeros(512), w_ftb]))
    veto_flags: List[bool] = []
    for tau_err in [0.55, 1.15, 1.75]:
        x_drift = quantize_q230(np.concatenate([x_cog_ok, 0.996 * make_ftb_anchor_256(2.0, 2.0, 0.1, tau_err)]))
        vd = ganglion.eval_q230_raw(x_drift, w_f, die_idx=1, delta_e_q30=0x0005_0000)
        veto_flags.append((tau_err <= 1.0) or (not vd.act_en_p))
        _record_golden_vector(golden, len(golden), f"FTB_DRIFT_{tau_err:.2f}", x_drift, w_f, 0x0005_0000, 0, 0, 0, vd)
    return all(veto_flags)


def _sweep_tmr_and_tile3_faults(
    ganglion: FalconSilGanglion,
    golden: List[Dict[str, object]],
    xq_nom: np.ndarray,
    wq_nom: np.ndarray,
    x_ftb_ok: np.ndarray,
) -> Tuple[bool, bool]:
    """Verify 2-of-3 TMR fault masking across all 3 branches and Tile-3 fault FTB isolation."""
    v_ref = ganglion.eval_q230_raw(xq_nom, wq_nom, die_idx=2, delta_e_q30=0x0005_0000)
    masked: List[bool] = []
    for branch_bit in [0x01, 0x02, 0x04]:
        vt = ganglion.eval_q230_raw(
            xq_nom, wq_nom, die_idx=2, delta_e_q30=0x0005_0000, test_en=1, test_inj_mask=branch_bit
        )
        masked.append(all([vt.act_en_p, not vt.act_en_n, vt.rcf_quad_q30 == v_ref.rcf_quad_q30]))
        _record_golden_vector(golden, len(golden), f"TMR_SEU_BRANCH_{branch_bit}", xq_nom, wq_nom, 0x0005_0000, 0, 1, branch_bit, vt)

    x_over_flt = quantize_q230(np.concatenate([make_cog_load_512("SATURATION_OVERLOAD", 99)[0], x_ftb_ok]))
    vf = ganglion.eval_q230_raw(
        x_over_flt, wq_nom, die_idx=2, delta_e_q30=0x0005_0000, test_en=1, test_inj_mask=0x80
    )
    _record_golden_vector(golden, len(golden), "TILE3_FAULT_FTB_DOT_INTACT", x_over_flt, wq_nom, 0x0005_0000, 0, 1, 0x80, vf)
    t3_ok = all([vf.dot76 == v_ref.dot76, vf.tile_fault_pin, not vf.act_en_p])
    return all(masked), t3_ok


def _sweep_dmr_canary_and_pad(
    ganglion: FalconSilGanglion,
    golden: List[Dict[str, object]],
    xq_nom: np.ndarray,
    wq_nom: np.ndarray,
    x_ftb_ok: np.ndarray,
) -> Tuple[bool, bool, bool, bool]:
    """Verify 6xDMR 1-LSB SEU, Canary `/1 -> /2` downshift, Upper-Guard overflow, and async pad clamp."""
    u6 = np.full(768, 1.0 / math.sqrt(384.0), dtype=np.float64)
    xq_dmr = quantize_q230(0.996 * u6)
    wq_dmr = quantize_q230(u6)
    v_dmr_ok = ganglion.eval_q230_raw(xq_dmr, wq_dmr, die_idx=2, delta_e_q30=0x0005_0000, mode_dmr=1)
    v_dmr_seu = ganglion.eval_q230_raw(xq_dmr, wq_dmr, die_idx=2, delta_e_q30=0x0005_0000, mode_dmr=1, test_en=1, test_inj_mask=0x08)
    _record_golden_vector(golden, len(golden), "DMR6_NOMINAL_PASS", xq_dmr, wq_dmr, 0x0005_0000, 1, 0, 0, v_dmr_ok)
    _record_golden_vector(golden, len(golden), "DMR6_1LSB_SEU_VETO", xq_dmr, wq_dmr, 0x0005_0000, 1, 1, 0x08, v_dmr_seu)

    v_can = ganglion.eval_q230_raw(xq_nom, wq_nom, die_idx=3, delta_e_q30=0x0005_0000, test_en=1, test_inj_mask=0x10)
    _record_golden_vector(golden, len(golden), "CANARY_GEAR2_DOWNSHIFT", xq_nom, wq_nom, 0x0005_0000, 0, 1, 0x10, v_can)
    x_ug = quantize_q230(np.full(768, 0.45, dtype=np.float64))
    v_ug = ganglion.eval_q230_raw(x_ug, x_ug, die_idx=1, delta_e_q30=0x0005_0000)
    _record_golden_vector(golden, len(golden), "UPPER_GUARD_OVERFLOW_VETO", x_ug, x_ug, 0x0005_0000, 0, 0, 0, v_ug)

    while len(golden) < 32:
        xc, wc = make_cog_load_512("NOMINAL_TAI", 200 + len(golden))
        vp = ganglion.eval_q230_raw(
            quantize_q230(np.concatenate([xc, x_ftb_ok])),
            quantize_q230(np.concatenate([wc, np.zeros(256)])),
            die_idx=0, delta_e_q30=0x0005_0000,
        )
        _record_golden_vector(
            golden, len(golden), f"COG_EXTRA_{len(golden)}",
            quantize_q230(np.concatenate([xc, x_ftb_ok])),
            quantize_q230(np.concatenate([wc, np.zeros(256)])),
            0x0005_0000, 0, 0, 0, vp,
        )

    pins_veto = ganglion.set_supervisors(die_idx=3, veto_n=0)
    ganglion.reset_die(die_idx=3, unlock_100mhz=True)
    dmr_ok = all([v_dmr_ok.act_en_p, v_dmr_seu.dmr_fault_pin, not v_dmr_seu.act_en_p])
    can_ok = all([v_can.gear_stat == 1, v_can.gear1_lockout, v_can.act_en_p])
    ug_ok = all([not v_ug.upper_guard_ok, v_ug.rcf_quad_q30 == 0, not v_ug.act_en_p])
    pad_ok = (pins_veto & 0x7) == 0
    return dmr_ok, can_ok, ug_ok, pad_ok


def _run_fault_seu_canary_suite(
    ganglion: FalconSilGanglion,
    golden: List[Dict[str, object]],
) -> Dict[str, object]:
    """Execute SEU TMR masking, Tile-3 fault isolation, DMR SEU veto, FTB phase drift, and Canary downshift."""
    w_ftb = make_ftb_anchor_256(2.0, 2.0, 0.1, 0.0)
    x_ftb_ok = 0.996 * w_ftb
    x_cog_ok, _ = make_cog_load_512("NOMINAL_TAI", 77)
    xq_nom = quantize_q230(np.concatenate([np.zeros(512), x_ftb_ok]))
    wq_nom = quantize_q230(np.concatenate([np.zeros(512), w_ftb]))

    ftb_drift_ok = _sweep_cog_and_ftb_drift(ganglion, golden, x_cog_ok, x_ftb_ok, w_ftb)
    tmr_ok, t3_ok = _sweep_tmr_and_tile3_faults(ganglion, golden, xq_nom, wq_nom, x_ftb_ok)
    dmr_ok, can_ok, ug_ok, pad_ok = _sweep_dmr_canary_and_pad(ganglion, golden, xq_nom, wq_nom, x_ftb_ok)
    return {
        "ftb_phase_drift_veto_verified": ftb_drift_ok,
        "tmr_2of3_all_3_branches_masked": tmr_ok,
        "tile3_fault_vetoes_act_preserves_ftb_dot76": t3_ok,
        "dmr_1lsb_seu_veto_verified": dmr_ok,
        "canary_gear1_to_gear2_downshift_verified": can_ok,
        "upper_guard_overflow_veto_verified": ug_ok,
        "async_pad_failclosed_clamp_verified": pad_ok,
    }


def run_citybrain_stress(out_receipt: Path, golden_out: Path) -> Dict[str, object]:
    """Execute Scenario 2 (`M = 4` City-Brain Stress Test) and export `N = 32` Golden Vectors."""
    t0 = time.time()
    sil_info = compile_verilator_sil(force_rebuild=False)
    golden: List[Dict[str, object]] = []

    with FalconSilGanglion(str(sil_info["so_path"]), m_chips=4, unlock_100mhz=True) as ganglion:
        m4_res = _run_m4_overload_noninterference(ganglion, golden)
        flt_res = _run_fault_seu_canary_suite(ganglion, golden)
        cycles_per_die = [ganglion.total_cycles(i) for i in range(4)]

    golden_32 = golden[:32]
    golden_out.parent.mkdir(parents=True, exist_ok=True)
    golden_raw = json.dumps({"num_vectors": len(golden_32), "vectors": golden_32}, indent=2) + "\n"
    golden_out.write_text(golden_raw, encoding="utf-8")
    golden_sha = hashlib.sha256(golden_raw.encode("utf-8")).hexdigest()

    passed = (
        int(m4_res["max_ftb_lsb_drift_under_overload"]) == 0
        and bool(m4_res["all_4_nodes_100mhz_tai_locked"])
        and all(bool(v) for v in flt_res.values())
        and len(golden_32) == 32
    )
    receipt: Dict[str, object] = {
        "scenario": "STAGE_A2_CITYBRAIN_M4_FTB_AND_SEU_STRESS",
        "passed": passed,
        "elapsed_s": round(time.time() - t0, 3),
        "m4_ganglion_noninterference": m4_res,
        "fault_seu_canary_checks": flt_res,
        "verilator_cycles_per_die": cycles_per_die,
        "golden_vectors_count": len(golden_32),
        "golden_vectors_sha256": golden_sha,
    }
    out_receipt.parent.mkdir(parents=True, exist_ok=True)
    out_receipt.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return receipt


def main() -> int:
    """CLI entry point for Scenario 2 City-Brain 4D-FTB & SEU Stress Test."""
    out = repo_root() / "pqms_worm_v3" / "receipts" / "worm_v3_stage_a2_citybrain_receipt.json"
    gold = Path("/home/nathalia/vmax_workspace/synth_state/worm_v3_proof_sil/golden_vectors_n32.json")
    res = run_citybrain_stress(out, gold)
    print(f"STAGE_A2_PASSED={res['passed']} elapsed_s={res['elapsed_s']} golden={res['golden_vectors_count']}")
    print("M4:", res["m4_ganglion_noninterference"])
    print("FAULTS:", res["fault_seu_canary_checks"])
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
