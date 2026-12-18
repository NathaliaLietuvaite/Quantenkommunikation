`timescale 1ns / 1ps

module tb_nct_v1_causal_gate_ctrl;

    logic               clk_100mhz = 1'b0;
    logic               rst_n = 1'b0;
    logic               pll_ref_locked = 1'b1;
    logic               causal_link_ok_i = 1'b1;
    logic               adc_valid_i = 1'b0;
    logic               clone_guard_en_i = 1'b1;
    logic               clone_persist_2cyc_en_i = 1'b0;
    logic               atomic_slot_on_i = 1'b0;
    logic               lockin_clear_i = 1'b0;
    logic               chsh_block_valid_i = 1'b0;
    logic               antipodal_stealth_en_i = 1'b1;
    logic               tamper_audit_en_i = 1'b1;
    logic signed [15:0] chsh_s_sq2_13_i = 16'sd0;
    logic               syndrome_valid_i = 1'b0;
    logic signed [15:0] signal_pool_q14_i = 16'sd1200;
    logic signed [15:0] ref_pool_q14_i = 16'sd1000;
    logic [15:0]        falcon_rcf_q15 = 16'h7C00;     // 0.9688 >= 0.9500 (UQ1.15)
    logic [15:0]        falcon_delta_e_q15 = 16'h0400; // 0.03125 <= 0.0500 (16'h0666 UQ1.15)

    logic signed [15:0] common_mode_q14_o;
    logic signed [15:0] diff_strand_q14_o;
    logic [15:0]        parallax_span_q14_o;
    logic signed [23:0] lockin_accum_q14_o;
    logic               stealth_bit_valid_o;
    logic               stealth_decoded_bit_o;
    logic               guardband_erasure_o;
    logic               monogamy_tamper_fault_o;
    logic               identity_collapse_fault_o;
    logic               szilard_work_gate_en_o;
    logic [15:0]        coherent_syndrome_cnt_o;
    logic               gan_fet_odos_veto_n;

    always #5.0 clk_100mhz = ~clk_100mhz; // 100.0 MHz (10.0 ns)

    nct_v1_causal_gate_ctrl dut (
        .clk_100mhz               (clk_100mhz),
        .rst_n                    (rst_n),
        .pll_ref_locked           (pll_ref_locked),
        .causal_link_ok_i         (causal_link_ok_i),
        .adc_valid_i              (adc_valid_i),
        .clone_guard_en_i         (clone_guard_en_i),
        .clone_persist_2cyc_en_i  (clone_persist_2cyc_en_i),
        .atomic_slot_on_i         (atomic_slot_on_i),
        .lockin_clear_i           (lockin_clear_i),
        .chsh_block_valid_i       (chsh_block_valid_i),
        .antipodal_stealth_en_i   (antipodal_stealth_en_i),
        .tamper_audit_en_i        (tamper_audit_en_i),
        .chsh_s_sq2_13_i          (chsh_s_sq2_13_i),
        .syndrome_valid_i         (syndrome_valid_i),
        .signal_pool_q14_i        (signal_pool_q14_i),
        .ref_pool_q14_i           (ref_pool_q14_i),
        .falcon_rcf_q15           (falcon_rcf_q15),
        .falcon_delta_e_q15       (falcon_delta_e_q15),
        .common_mode_q14_o        (common_mode_q14_o),
        .diff_strand_q14_o        (diff_strand_q14_o),
        .parallax_span_q14_o      (parallax_span_q14_o),
        .lockin_accum_q14_o       (lockin_accum_q14_o),
        .stealth_bit_valid_o      (stealth_bit_valid_o),
        .stealth_decoded_bit_o    (stealth_decoded_bit_o),
        .guardband_erasure_o      (guardband_erasure_o),
        .monogamy_tamper_fault_o  (monogamy_tamper_fault_o),
        .identity_collapse_fault_o(identity_collapse_fault_o),
        .szilard_work_gate_en_o   (szilard_work_gate_en_o),
        .coherent_syndrome_cnt_o  (coherent_syndrome_cnt_o),
        .gan_fet_odos_veto_n      (gan_fet_odos_veto_n)
    );

    integer pass_cnt = 0;

    task automatic check(input bit cond, input string msg);
        if (!cond) begin
            $display("[FAIL] %s", msg);
            $fatal(1);
        end else begin
            pass_cnt = pass_cnt + 1;
            $display("[PASS %0d] %s", pass_cnt, msg);
        end
    endtask

    initial begin
        // A1: Reset fail-closed
        #2;
        check(gan_fet_odos_veto_n == 1'b0, "A1: Reset forces 0-cycle gan_fet_odos_veto_n = 0");

        @(posedge clk_100mhz);
        #1;
        rst_n = 1'b1;
        #1;
        check(gan_fet_odos_veto_n == 1'b1, "A2: Nominal causal + UQ1.15 RCF/DeltaE state releases veto_n = 1");

        // A3: 0-cycle INV-NCT-01 causal-link interlock
        causal_link_ok_i = 1'b0;
        #1;
        check(gan_fet_odos_veto_n == 1'b0, "A3: Missing causal_link_ok_i drops gan_fet_odos_veto_n in 0 cycles");
        causal_link_ok_i = 1'b1;
        #1;

        // A4: Mode A (Antipodal Signed-CHSH) Bit 0 (+2.77 -> +22692 in SQ2.13)
        antipodal_stealth_en_i = 1'b1;
        chsh_block_valid_i     = 1'b1;
        chsh_s_sq2_13_i        = 16'sd22692;
        syndrome_valid_i       = 1'b1;
        @(posedge clk_100mhz);
        #1;
        check(stealth_bit_valid_o == 1'b1 && stealth_decoded_bit_o == 1'b0 &&
              szilard_work_gate_en_o == 1'b1 && coherent_syndrome_cnt_o == 16'd1,
              "A4: Mode A Signed-CHSH S=+2.77 decodes Bit 0 and opens Szilard valve");

        // A5: Mode A (Antipodal Signed-CHSH) Bit 1 (-2.77 -> -22692 in SQ2.13, zero overflow!)
        chsh_s_sq2_13_i = -16'sd22692;
        @(posedge clk_100mhz);
        #1;
        check(stealth_bit_valid_o == 1'b1 && stealth_decoded_bit_o == 1'b1 &&
              szilard_work_gate_en_o == 1'b1 && coherent_syndrome_cnt_o == 16'd2,
              "A5: Mode A Signed-CHSH S=-2.77 decodes Bit 1 coherently without SQ2.13 overflow");

        // A6: Mode A DoS-Immunity check — S = 0.04 (+328 in SQ2.13) triggers immediate 0-cycle VETO!
        chsh_s_sq2_13_i = 16'sd328;
        #1;
        check(monogamy_tamper_fault_o == 1'b1 && gan_fet_odos_veto_n == 1'b0,
              "A6: Mode A catches S=0.04 channel depolarization/DoS with 0-cycle VETO (no Bit-1 spoof)");

        // A7: Closed (2.00, 2.20) Guard-Band check — S = +2.10 (+17203 in SQ2.13) asserts guardband_erasure_o + VETO!
        chsh_s_sq2_13_i = 16'sd17203;
        #1;
        check(guardband_erasure_o == 1'b1 && monogamy_tamper_fault_o == 1'b1 && gan_fet_odos_veto_n == 1'b0,
              "A7: Guard-band S=+2.10 in (2.00, 2.20) raises guardband_erasure_o and 0-cycle VETO");
        chsh_block_valid_i = 1'b0;
        #1;

        // A8: Mode B (Absorber-Wall Severance Mode) Bit 1 (S = +0.08 -> +655 in SQ2.13) clamps Szilard valve
        antipodal_stealth_en_i = 1'b0;
        chsh_block_valid_i     = 1'b1;
        chsh_s_sq2_13_i        = 16'sd655;
        @(posedge clk_100mhz);
        #1;
        check(stealth_bit_valid_o == 1'b1 && stealth_decoded_bit_o == 1'b1 &&
              szilard_work_gate_en_o == 1'b0 && coherent_syndrome_cnt_o == 16'd2,
              "A8: Mode B Absorber-Wall S=+0.08 decodes Bit 1 and clamps Szilard valve");
        chsh_block_valid_i = 1'b0;
        syndrome_valid_i   = 1'b0;

        // A9: Pillar 2 Atomic-clock chopper lock-in + 84.29 dB CMRR common-mode cancellation
        lockin_clear_i = 1'b1;
        @(posedge clk_100mhz);
        #1;
        lockin_clear_i = 1'b0;
        adc_valid_i       = 1'b1;
        atomic_slot_on_i  = 1'b1;
        signal_pool_q14_i = 16'sd5240;
        ref_pool_q14_i    = 16'sd5000;
        @(posedge clk_100mhz);
        #1;
        signal_pool_q14_i = -16'sd2960;
        ref_pool_q14_i    = -16'sd3000;
        atomic_slot_on_i  = 1'b0;
        @(posedge clk_100mhz);
        #1;
        check(common_mode_q14_o == -16'sd2980 && diff_strand_q14_o == 16'sd40 &&
              lockin_accum_q14_o == 24'sd200,
              "A9: Chopper lock-in isolates true 200-LSB pulse across 8000-LSB common-mode swing");

        // A10: 0-cycle stuck-bus anti-clone guard
        signal_pool_q14_i = 16'sd4444;
        ref_pool_q14_i    = 16'sd4444;
        #1;
        check(identity_collapse_fault_o == 1'b1 && gan_fet_odos_veto_n == 1'b0,
              "A10: 0-LSB stuck/cloned dual-strand bus triggers 0-cycle identity_collapse_fault_o");

        $display("ALL 10/10 NCT_V1 REV-1.1 SYSTEMVERILOG HARDWARE ASSERTIONS PASSED");
        $finish;
    end

endmodule
