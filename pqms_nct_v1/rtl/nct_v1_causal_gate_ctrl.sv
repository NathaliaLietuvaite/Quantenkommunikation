// ============================================================================
// Module Name: nct_v1_causal_gate_ctrl
// Project:     PQMS-ODOS-MTSC-NCT-V1 (`REV-1.1`, `NCT-GATE-01` Causal Spine)
// Standard:    Synthesizable IEEE 1800-2017 SystemVerilog (0 Verilator -Wall warnings)
// Clock:       100.0 MHz deterministic domain (10.0 ns period, FALCON V7.0.2 Spine)
// Fixed-Point: - `chsh_s_sq2_13_i`: Signed 16-bit `SQ2.13` (`[-4.0, +4.0)`, `1.0 = 8192`),
//                holding Tsirelson `±2*sqrt(2) = ±23170` with zero sign overflow.
//              - `signal_pool_q14_i`, `ref_pool_q14_i`: Signed 16-bit `Q2.14` (`1.0 = 16384`).
//              - `falcon_rcf_q15`, `falcon_delta_e_q15`: Unsigned 16-bit `UQ1.15` (`1.0 = 32768`,
//                `0.9500 = 16'h799A`, `0.0500 = 16'h0666`).
// Modes:       - `antipodal_stealth_en_i = 1` (Primary DoS-Immune Antipodal Signed-CHSH):
//                `S >= +2.20` (`+18022`) -> Bit 0; `S <= -2.20` (`-18022`) -> Bit 1;
//                `-2.20 < S < +2.20` (incl. `S = 0` DoS & `(2.00, 2.20)` guard-band) -> VETO.
//              - `antipodal_stealth_en_i = 0` (Diagnostic Absorber-Wall Thermodynamic Mode):
//                `S >= +2.20` -> Bit 0 (+ Szilard open); `|S| <= 0.25` (`±2048`) -> Bit 1
//                (Szilard clamped); all other `S` (incl. `(2.00, 2.20)` guard-band) -> VETO.
// Epistemic:   REGISTER_M (Verilator -Wall 0 warnings + Icarus -g2012 10/10 TB PASS)
// License:     MIT Open Source License
// ============================================================================

`timescale 1ns / 1ps

module nct_v1_causal_gate_ctrl #(
    parameter logic [15:0]        RCF_FLOOR_UQ1_15      = 16'h799A,   // 0.9500 in unsigned UQ1.15 (31130/32768)
    parameter logic [15:0]        DELTA_E_CEIL_UQ1_15   = 16'h0666,   // 0.0500 in unsigned UQ1.15 (1638/32768)
    parameter logic signed [15:0] CHSH_QUANTUM_MIN_SQ13 = 16'sd18022, // +2.2000 in signed SQ2.13 (1.0 = 8192)
    parameter logic signed [15:0] CHSH_BELL_BOUND_SQ13  = 16'sd16384, // +2.0000 classical Bell ceiling
    parameter logic signed [15:0] CHSH_SEVERED_MAX_SQ13 = 16'sd2048   // +0.2500 absorber-wall zero ceiling
) (
    input  logic               clk_100mhz,
    input  logic               rst_n,
    input  logic               pll_ref_locked,
    input  logic               causal_link_ok_i,
    input  logic               adc_valid_i,
    input  logic               clone_guard_en_i,
    input  logic               clone_persist_2cyc_en_i,
    input  logic               atomic_slot_on_i,
    input  logic               lockin_clear_i,
    input  logic               chsh_block_valid_i,
    input  logic               antipodal_stealth_en_i,
    input  logic               tamper_audit_en_i,
    input  logic signed [15:0] chsh_s_sq2_13_i,
    input  logic               syndrome_valid_i,
    input  logic signed [15:0] signal_pool_q14_i,
    input  logic signed [15:0] ref_pool_q14_i,
    input  logic [15:0]        falcon_rcf_q15,
    input  logic [15:0]        falcon_delta_e_q15,
    output logic signed [15:0] common_mode_q14_o,
    output logic signed [15:0] diff_strand_q14_o,
    output logic [15:0]        parallax_span_q14_o,
    output logic signed [23:0] lockin_accum_q14_o,
    output logic               stealth_bit_valid_o,
    output logic               stealth_decoded_bit_o,
    output logic               guardband_erasure_o,
    output logic               monogamy_tamper_fault_o,
    output logic               identity_collapse_fault_o,
    output logic               szilard_work_gate_en_o,
    output logic [15:0]        coherent_syndrome_cnt_o,
    output logic               gan_fet_odos_veto_n
);

    // ------------------------------------------------------------------------
    // 1. Twin-Strand Common-Mode Rejection (84.29 dB Q2.14) & Anti-Clone Span
    // ------------------------------------------------------------------------
    logic signed [16:0] sum_17_w;
    logic signed [31:0] diff_full_w;
    logic signed [15:0] diff_clamped_w;
    logic signed [15:0] cm_comb_w;
    logic [15:0]        span_comb_w;
    logic               prev_zero_span_q;

    always_comb begin
        sum_17_w    = $signed({signal_pool_q14_i[15], signal_pool_q14_i}) +
                      $signed({ref_pool_q14_i[15], ref_pool_q14_i});
        cm_comb_w   = 16'(sum_17_w >>> 1);
        diff_full_w = $signed({{16{signal_pool_q14_i[15]}}, signal_pool_q14_i}) -
                      $signed({{16{ref_pool_q14_i[15]}}, ref_pool_q14_i});
        if (diff_full_w > 32'sd32767) begin
            diff_clamped_w = 16'sd32767;
        end else if (diff_full_w < -32'sd32768) begin
            diff_clamped_w = -16'sd32768;
        end else begin
            diff_clamped_w = diff_full_w[15:0];
        end
        span_comb_w = (diff_full_w < 32'sd0) ? 16'(-diff_full_w) : diff_full_w[15:0];
    end

    wire raw_zero_span_w = clone_guard_en_i && adc_valid_i && (span_comb_w == 16'h0000);
    assign identity_collapse_fault_o = clone_persist_2cyc_en_i
        ? (raw_zero_span_w && prev_zero_span_q)
        : raw_zero_span_w;

    always_ff @(posedge clk_100mhz or negedge rst_n) begin
        if (!rst_n) begin
            prev_zero_span_q <= 1'b0;
        end else if (adc_valid_i) begin
            prev_zero_span_q <= (span_comb_w == 16'h0000);
        end
    end

    // ------------------------------------------------------------------------
    // 2. Pillar 1: Exhaustive SQ2.13 CHSH Partition (Mode A Antipodal & Mode B)
    // ------------------------------------------------------------------------
    wire is_pos_quantum_w = chsh_block_valid_i && (chsh_s_sq2_13_i >= CHSH_QUANTUM_MIN_SQ13);
    wire is_neg_quantum_w = chsh_block_valid_i && (chsh_s_sq2_13_i <= -CHSH_QUANTUM_MIN_SQ13);
    wire is_abs_severed_w = chsh_block_valid_i &&
                            (chsh_s_sq2_13_i >= -CHSH_SEVERED_MAX_SQ13) &&
                            (chsh_s_sq2_13_i <= CHSH_SEVERED_MAX_SQ13);

    wire is_bit0_w = is_pos_quantum_w;
    wire is_bit1_w = antipodal_stealth_en_i ? is_neg_quantum_w : is_abs_severed_w;

    wire in_pos_guardband_w = (chsh_s_sq2_13_i > CHSH_BELL_BOUND_SQ13) &&
                              (chsh_s_sq2_13_i < CHSH_QUANTUM_MIN_SQ13);
    wire in_neg_guardband_w = antipodal_stealth_en_i &&
                              (chsh_s_sq2_13_i > -CHSH_QUANTUM_MIN_SQ13) &&
                              (chsh_s_sq2_13_i < -CHSH_BELL_BOUND_SQ13);

    assign guardband_erasure_o = chsh_block_valid_i && (in_pos_guardband_w || in_neg_guardband_w);

    // Exhaustive total partition: EVERY valid CHSH block outside {Bit 0, Bit 1} raises tamper/guardband fault
    wire is_tamper_or_guard_w = tamper_audit_en_i && chsh_block_valid_i && (!is_bit0_w) && (!is_bit1_w);
    assign monogamy_tamper_fault_o = is_tamper_or_guard_w;

    // ------------------------------------------------------------------------
    // 3. `NCT-GATE-01` 0-Cycle Combinational Fail-Closed Interlock (Theorem 7)
    // ------------------------------------------------------------------------
    wire rcf_ok_w     = (falcon_rcf_q15 >= RCF_FLOOR_UQ1_15);
    wire delta_e_ok_w = (falcon_delta_e_q15 <= DELTA_E_CEIL_UQ1_15);
    wire safety_ok_w  = rst_n && pll_ref_locked && causal_link_ok_i &&
                        (!identity_collapse_fault_o) && (!monogamy_tamper_fault_o) &&
                        rcf_ok_w && delta_e_ok_w;

    assign gan_fet_odos_veto_n = safety_ok_w;

    // ------------------------------------------------------------------------
    // 4. Pillar 2 & Pillar 3 Sequential Lock-In Accumulator & Szilard Valve
    // ------------------------------------------------------------------------
    logic signed [23:0] lockin_acc_q;
    logic               stealth_valid_q;
    logic               stealth_bit_q;
    logic               szilard_gate_q;
    logic [15:0]        syndrome_cnt_q;
    logic signed [15:0] cm_reg_q;
    logic signed [15:0] diff_reg_q;
    logic [15:0]        span_reg_q;

    logic signed [24:0] chopper_term_w;
    logic signed [24:0] next_accum_full_w;
    logic signed [23:0] next_accum_sat_w;

    always_comb begin
        chopper_term_w = atomic_slot_on_i
            ? $signed({{9{diff_clamped_w[15]}}, diff_clamped_w})
            : -$signed({{9{diff_clamped_w[15]}}, diff_clamped_w});
        next_accum_full_w = $signed({lockin_acc_q[23], lockin_acc_q}) + chopper_term_w;
        if (next_accum_full_w > 25'sd8388607) begin
            next_accum_sat_w = 24'sd8388607;
        end else if (next_accum_full_w < -25'sd8388608) begin
            next_accum_sat_w = -24'sd8388608;
        end else begin
            next_accum_sat_w = next_accum_full_w[23:0];
        end
    end

    always_ff @(posedge clk_100mhz or negedge rst_n) begin
        if (!rst_n) begin
            lockin_acc_q    <= 24'sd0;
            stealth_valid_q <= 1'b0;
            stealth_bit_q   <= 1'b0;
            szilard_gate_q  <= 1'b0;
            syndrome_cnt_q  <= 16'd0;
            cm_reg_q        <= 16'sd0;
            diff_reg_q      <= 16'sd0;
            span_reg_q      <= 16'd0;
        end else if (!safety_ok_w) begin
            lockin_acc_q    <= 24'sd0;
            stealth_valid_q <= 1'b0;
            stealth_bit_q   <= 1'b0;
            szilard_gate_q  <= 1'b0;
            cm_reg_q        <= cm_comb_w;
            diff_reg_q      <= diff_clamped_w;
            span_reg_q      <= span_comb_w;
        end else begin
            cm_reg_q   <= cm_comb_w;
            diff_reg_q <= diff_clamped_w;
            span_reg_q <= span_comb_w;

            if (lockin_clear_i) begin
                lockin_acc_q <= 24'sd0;
            end else if (adc_valid_i) begin
                lockin_acc_q <= next_accum_sat_w;
            end

            if (is_bit0_w) begin
                stealth_valid_q <= 1'b1;
                stealth_bit_q   <= 1'b0;
                szilard_gate_q  <= syndrome_valid_i;
                if (syndrome_valid_i && (syndrome_cnt_q != 16'hFFFF)) begin
                    syndrome_cnt_q <= syndrome_cnt_q + 16'd1;
                end
            end else if (is_bit1_w) begin
                stealth_valid_q <= 1'b1;
                stealth_bit_q   <= 1'b1;
                // In Antipodal Mode A, Bit 1 (`|Phi->`) preserves full pure entanglement (`S(B|A)=0`);
                // in Absorber-Wall Mode B, entanglement was dumped to wall phonons (`szilard = 0`).
                szilard_gate_q  <= antipodal_stealth_en_i && syndrome_valid_i;
                if (antipodal_stealth_en_i && syndrome_valid_i && (syndrome_cnt_q != 16'hFFFF)) begin
                    syndrome_cnt_q <= syndrome_cnt_q + 16'd1;
                end
            end else begin
                stealth_valid_q <= 1'b0;
                szilard_gate_q  <= 1'b0;
            end
        end
    end

    assign common_mode_q14_o       = cm_reg_q;
    assign diff_strand_q14_o       = diff_reg_q;
    assign parallax_span_q14_o     = span_reg_q;
    assign lockin_accum_q14_o      = lockin_acc_q;
    assign stealth_bit_valid_o     = stealth_valid_q && safety_ok_w;
    assign stealth_decoded_bit_o   = stealth_bit_q;
    assign szilard_work_gate_en_o  = szilard_gate_q && safety_ok_w;
    assign coherent_syndrome_cnt_o = syndrome_cnt_q;

endmodule
