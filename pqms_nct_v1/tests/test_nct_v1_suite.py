#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pytest verification suite for `PQMS-ODOS-MTSC-NCT-V1` (`REV-1.1`, `F-NCT.1` .. `F-NCT.6`)."""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from pqms_nct_v1 import (
    HardwareNCTV1CausalGateModel,
    run_pillar1_depot_stealth_benchmark,
    run_pillar2_quantum_illumination_benchmark,
    run_pillar3_szilard_qet_benchmark,
    verify_nct_gate_01_cptp,
)


def test_f_nct_1_cptp_marginal_invariance_and_schur_split() -> None:
    res = verify_nct_gate_01_cptp()
    assert res["nct_gate_01_pass"] is True
    assert res["tested_cptp_channels"] == 5
    assert res["max_bob_trace_drift_ghz4"] < 1e-14
    assert res["max_bob_trace_drift_dual_bell"] < 1e-14
    assert res["quantum_eraser_fringe_given_plus"] == 1.0
    assert res["quantum_eraser_fringe_given_minus"] == -1.0
    assert abs(res["quantum_eraser_fringe_unconditioned"]) < 1e-14
    assert res["gaussian_schur_conditional_var_b_given_a"] < res["gaussian_marginal_var_b"]


def test_f_nct_2_pillar1_antipodal_and_absorber_stealth_and_2lc_accounting() -> None:
    res = run_pillar1_depot_stealth_benchmark()
    assert res["mode_a_bit_error_rate"] == 0.0
    assert res["mode_b_bit_error_rate"] == 0.0
    assert res["mode_a_bit0_s_min"] >= 2.20
    assert res["mode_a_bit1_s_max"] <= -2.20
    assert res["mode_a_dos_depolarization_caught_rate"] == 1.0
    assert res["mode_b_bit1_abs_s_max"] <= 0.25
    assert res["eve_tamper_caught_rate"] == 1.0
    assert res["radio_channel_shannon_entropy_bit0"] > 0.9995
    assert res["radio_channel_shannon_entropy_bit1"] > 0.9995
    assert abs(res["handshake_2lc_eliminated_max_s"] - 2.0 * res["earth_mars_owlt_1lc_max_s"]) < 0.05


def test_f_nct_3_pillar2_quantum_illumination_and_clock_gating() -> None:
    res = run_pillar2_quantum_illumination_benchmark()
    assert res["return_entanglement_survives"] is False
    assert res["atomic_clock_gating_gain_db"] == 30.0
    assert res["twin_q14_cmrr_correlated_drift_db"] == 84.29
    for row in res["scaling_table"]:
        assert row["arm0_isolated_eta0_snr"] == 0.0
        assert row["arm3a_pulsed_qi_opa_snr"] > 1.95 * row["arm2_pulsed_clock_gated_coherent_snr"]
        assert row["arm3b_pulsed_qi_4x_qcb_eff_snr"] == 4.0 * row["arm2_pulsed_clock_gated_coherent_snr"]


def test_f_nct_4_pillar3_landauer_szilard_and_hotta_qet_decomposition() -> None:
    res = run_pillar3_szilard_qet_benchmark()
    assert abs(res["e_landauer_298p11k_zj"] - 2.8529) < 0.001
    assert abs(res["e_landauer_300k_zj"] - 2.8710) < 0.001
    assert res["global_bell_entropy_bits"] == 0.0
    assert abs(res["bob_local_marginal_entropy_bits"] - 1.0) < 1e-12
    assert res["qet_requires_active_vab_coupling"] is True
    assert res["qet_bob_unconditioned_delta_hb"] < 1e-14
    # Site-local field term rises (+0.259892) while interaction V_AB drops (-0.374640):
    assert res["qet_bob_step_delta_local_hb"] > 0.25
    assert res["qet_bob_step_delta_interaction_vab"] < -0.37
    assert res["qet_bob_extracted_energy_units"] > 0.114
    assert res["qet_bob_extracted_energy_units"] <= res["qet_alice_injected_energy_units"]


def test_f_nct_5_python_to_rtl_0lsb_parity_rev11() -> None:
    pkg_dir = Path(__file__).resolve().parents[1]
    rtl_path = pkg_dir / "rtl" / "nct_v1_causal_gate_ctrl.sv"
    iverilog = shutil.which("iverilog") or "/home/nathalia/.local/oss-cad-suite/bin/iverilog"
    vvp = shutil.which("vvp") or "/home/nathalia/.local/oss-cad-suite/bin/vvp"

    vectors = [
        # rst, pll, caus, adcv, cg, cp, slot, clr, chshv, anti, tamp, s_sq13, synv, sig, ref
        (0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1200, 1000),
        (1, 1, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1200, 1000),
        (1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 22692, 1, 5240, 5000),
        (1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, -22692, 1, -2960, -3000),
        (1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 17203, 1, 2100, 2000),
        (1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 655, 1, 3100, 2900),
    ]

    model = HardwareNCTV1CausalGateModel()
    py_lines = []
    sv_stim = []
    for vec in vectors:
        (
            rst_n,
            pll,
            causal,
            adc_v,
            cg_en,
            cp_en,
            slot_on,
            clr,
            chsh_v,
            anti_en,
            tamp_en,
            s_sq13,
            syn_v,
            sig_q14,
            ref_q14,
        ) = vec
        out = model.step(
            rst_n=bool(rst_n),
            pll_ref_locked=bool(pll),
            causal_link_ok=bool(causal),
            adc_valid=bool(adc_v),
            clone_guard_en=bool(cg_en),
            clone_persist_2cyc_en=bool(cp_en),
            atomic_slot_on=bool(slot_on),
            lockin_clear=bool(clr),
            chsh_block_valid=bool(chsh_v),
            antipodal_stealth_en=bool(anti_en),
            tamper_audit_en=bool(tamp_en),
            chsh_s_sq2_13=s_sq13,
            syndrome_valid=bool(syn_v),
            signal_pool_q14=sig_q14,
            ref_pool_q14=ref_q14,
        )
        py_lines.append(
            f"{out['common_mode_q14_o']},{out['diff_strand_q14_o']},{out['parallax_span_q14_o']},"
            f"{out['lockin_accum_q14_o']},{out['stealth_bit_valid_o']},{out['stealth_decoded_bit_o']},"
            f"{out['guardband_erasure_o']},{out['monogamy_tamper_fault_o']},"
            f"{out['szilard_work_gate_en_o']},{out['coherent_syndrome_cnt_o']},{out['gan_fet_odos_veto_n']}"
        )
        sv_stim.append(
            f"        rst_n={rst_n}; pll_ref_locked={pll}; causal_link_ok_i={causal}; adc_valid_i={adc_v}; "
            f"clone_guard_en_i={cg_en}; clone_persist_2cyc_en_i={cp_en}; atomic_slot_on_i={slot_on}; "
            f"lockin_clear_i={clr}; chsh_block_valid_i={chsh_v}; antipodal_stealth_en_i={anti_en}; "
            f"tamper_audit_en_i={tamp_en}; chsh_s_sq2_13_i={s_sq13}; syndrome_valid_i={syn_v}; "
            f"signal_pool_q14_i={sig_q14}; ref_pool_q14_i={ref_q14};\n"
            f"        @(posedge clk); #1;\n"
            f"        $display(\"%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d,%0d\", "
            f"cm_o, diff_o, span_o, acc_o, sbv_o, sdb_o, gb_o, tamp_o, sz_o, cnt_o, veto_n);"
        )

    tb_src = f"""`timescale 1ns/1ps
module tb_parity;
    logic clk = 0;
    always #5 clk = ~clk;
    logic rst_n, pll_ref_locked, causal_link_ok_i, adc_valid_i, clone_guard_en_i, clone_persist_2cyc_en_i;
    logic atomic_slot_on_i, lockin_clear_i, chsh_block_valid_i, antipodal_stealth_en_i, tamper_audit_en_i, syndrome_valid_i;
    logic signed [15:0] chsh_s_sq2_13_i, signal_pool_q14_i, ref_pool_q14_i;
    logic signed [15:0] cm_o, diff_o;
    logic [15:0] span_o, cnt_o;
    logic signed [23:0] acc_o;
    logic sbv_o, sdb_o, gb_o, tamp_o, id_o, sz_o, veto_n;
    nct_v1_causal_gate_ctrl dut (
        .clk_100mhz(clk), .rst_n(rst_n), .pll_ref_locked(pll_ref_locked),
        .causal_link_ok_i(causal_link_ok_i), .adc_valid_i(adc_valid_i),
        .clone_guard_en_i(clone_guard_en_i), .clone_persist_2cyc_en_i(clone_persist_2cyc_en_i),
        .atomic_slot_on_i(atomic_slot_on_i), .lockin_clear_i(lockin_clear_i),
        .chsh_block_valid_i(chsh_block_valid_i), .antipodal_stealth_en_i(antipodal_stealth_en_i),
        .tamper_audit_en_i(tamper_audit_en_i), .chsh_s_sq2_13_i(chsh_s_sq2_13_i),
        .syndrome_valid_i(syndrome_valid_i), .signal_pool_q14_i(signal_pool_q14_i),
        .ref_pool_q14_i(ref_pool_q14_i), .falcon_rcf_q15(16'h7C00), .falcon_delta_e_q15(16'h0400),
        .common_mode_q14_o(cm_o), .diff_strand_q14_o(diff_o), .parallax_span_q14_o(span_o),
        .lockin_accum_q14_o(acc_o), .stealth_bit_valid_o(sbv_o), .stealth_decoded_bit_o(sdb_o),
        .guardband_erasure_o(gb_o), .monogamy_tamper_fault_o(tamp_o), .identity_collapse_fault_o(id_o),
        .szilard_work_gate_en_o(sz_o), .coherent_syndrome_cnt_o(cnt_o), .gan_fet_odos_veto_n(veto_n)
    );
    initial begin
{chr(10).join(sv_stim)}
        $finish;
    end
endmodule
"""
    with tempfile.TemporaryDirectory() as tmp:
        tb_file = Path(tmp) / "tb_parity.sv"
        vvp_file = Path(tmp) / "tb_parity.vvp"
        tb_file.write_text(tb_src, encoding="utf-8")
        subprocess.run([iverilog, "-g2012", "-o", str(vvp_file), str(rtl_path), str(tb_file)], check=True)
        proc = subprocess.run([vvp, str(vvp_file)], check=True, capture_output=True, text=True)
        sv_lines = [ln.strip() for ln in proc.stdout.splitlines() if "," in ln]

    assert sv_lines == py_lines, f"RTL parity mismatch!\nSV: {sv_lines}\nPY: {py_lines}"


def test_f_nct_6_lean4_zero_sorry_and_no_local_path_leak() -> None:
    pkg_dir = Path(__file__).resolve().parents[1]
    lean_dir = pkg_dir / "formal_lean4"
    lean_file = lean_dir / "NCTV1Theorems.lean"
    src = lean_file.read_text(encoding="utf-8")
    no_block = re.sub(r"/-.*?-/", "", src, flags=re.S)
    code_only = "\n".join(ln.split("--")[0] for ln in no_block.splitlines())
    for tok in ("sorry", "admit", "native_decide"):
        assert tok not in code_only, f"Forbidden token {tok} in Lean proof"
    subprocess.run(["/home/nathalia/.elan/bin/lean", "NCTV1Theorems.lean"], cwd=str(lean_dir), check=True)

    paper_file = pkg_dir.parent / "PQMS-ODOS-MTSC-NCT-V1.md"
    if paper_file.exists():
        md_text = paper_file.read_text(encoding="utf-8")
        assert "wsl.localhost" not in md_text, "Local WSL workstation path leaked in manuscript!"
        assert "file:///" not in md_text, "Local file:// URI leaked in GitHub manuscript!"
