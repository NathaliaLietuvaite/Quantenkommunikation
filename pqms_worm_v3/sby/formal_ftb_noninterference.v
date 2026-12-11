// =============================================================================
// pqms_worm_v3/sby/formal_ftb_noninterference.v
// SymbiYosys Property 1: FTB_NonInterference (Two-Run Relational Miter)
// Proves on the UNMODIFIED frozen RTL (`jedi_coherence_tile.v`,
// `jedi_kagome_reducer_768d.v`, `jedi_gnc_tmr_tai.v`) that arbitrary cognitive
// payloads, Kagome neighbor XOR traffic, faults, or hangs on Tiles 0..7 have
// ZERO functional or timing interference with reserved 4D-FTB Anchor Tiles 8..11,
// plus BLUE_SCOUT physical clock-gate isolation (`tile_clk_en[11:8] == 4'b0000`).
// =============================================================================
`timescale 1ns/1ps
`default_nettype none

module formal_ftb_noninterference (
    input  wire               clk,
    // Shared control & 4D-FTB inputs (Tiles 8..11)
    input  wire        [3:0]  ftb_clk_en_i,
    input  wire        [3:0]  ftb_start_i,
    input  wire               clear_sticky_i,
    input  wire        [3:0]  ftb_vec_valid_i,
    input  wire signed [31:0] x8_i,  input wire signed [31:0] w8_i,
    input  wire signed [31:0] x9_i,  input wire signed [31:0] w9_i,
    input  wire signed [31:0] x10_i, input wire signed [31:0] w10_i,
    input  wire signed [31:0] x11_i, input wire signed [31:0] w11_i,
    input  wire               od_probe_en_i,
    input  wire               dock_attached_i,
    input  wire               tile11_hang_inj_i,
    input  wire               eval_arm_i,
    input  wire               eval_clear_i,
    input  wire               mode_dmr_i,
    input  wire               q214_mode_i,
    input  wire               born_mode_i,
    input  wire               born_pass_i,
    input  wire        [31:0] delta_e_q30_i,
    // Arbitrary DIVERGING adversary signals from Cognitive Zone Tiles 0..7 (Run A vs Run B)
    input  wire        [31:0] kag_t0_e_A, input wire [31:0] kag_t0_e_B,
    input  wire        [31:0] kag_t2_n_A, input wire [31:0] kag_t2_n_B,
    input  wire        [31:0] kag_t3_n_A, input wire [31:0] kag_t3_n_B,
    input  wire        [31:0] kag_t3_d_A, input wire [31:0] kag_t3_d_B,
    input  wire        [31:0] kag_t4_n_A, input wire [31:0] kag_t4_n_B,
    input  wire        [31:0] kag_t4_d_A, input wire [31:0] kag_t4_d_B,
    input  wire        [31:0] kag_t5_n_A, input wire [31:0] kag_t5_n_B,
    input  wire        [31:0] kag_t5_d_A, input wire [31:0] kag_t5_d_B,
    input  wire        [31:0] kag_t6_d_A, input wire [31:0] kag_t6_d_B,
    input  wire        [7:0]  cog_done_A,  input wire [7:0]  cog_done_B,
    input  wire        [7:0]  cog_fault_A, input wire [7:0]  cog_fault_B,
    input  wire signed [74:0] dot0_A, input wire signed [74:0] dot0_B,
    input  wire signed [74:0] dot1_A, input wire signed [74:0] dot1_B,
    input  wire signed [74:0] dot2_A, input wire signed [74:0] dot2_B,
    input  wire signed [74:0] dot3_A, input wire signed [74:0] dot3_B,
    input  wire signed [74:0] dot4_A, input wire signed [74:0] dot4_B,
    input  wire signed [74:0] dot5_A, input wire signed [74:0] dot5_B,
    input  wire signed [74:0] dot6_A, input wire signed [74:0] dot6_B,
    input  wire signed [74:0] dot7_A, input wire signed [74:0] dot7_B,
    // Scout early-reject inputs for wave-controller clock-gate check
    input  wire               eval_req_i,
    input  wire               tile0_done_i,
    input  wire               scout_valid_i,
    input  wire               scout_reject_npu_i
);
    localparam L_HEX  = "/home/nathalia/vmax_workspace/repos/PQMS-SOVEREIGN-CORE-ANDROID-APP/rtl/rom/l_vec_q2_30.hex";
    localparam G3_HEX = "/home/nathalia/vmax_workspace/repos/PQMS-SOVEREIGN-CORE-ANDROID-APP/rtl/rom/g3_vec_q2_30.hex";

    reg [1:0] rst_cnt = 2'd0;
    wire rst_n = (rst_cnt == 2'd2);
    always @(posedge clk) begin
        if (rst_cnt < 2'd2) rst_cnt <= rst_cnt + 2'd1;
    end

    // Clock-enable synchronous model: evaluate un-gated synchronous core clock
    // (jedi_icg_cell passes clk when tile_clk_en_i == 1; we also test gnc_tile_clk_en directly)
    wire signed [31:0] x_arr [8:11];
    wire signed [31:0] w_arr [8:11];
    assign x_arr[8] = x8_i;   assign w_arr[8] = w8_i;
    assign x_arr[9] = x9_i;   assign w_arr[9] = w9_i;
    assign x_arr[10] = x10_i; assign w_arr[10] = w10_i;
    assign x_arr[11] = x11_i; assign w_arr[11] = w11_i;

    // Exact Kagome mesh topology from vmax_v6_jedi_top.v lines 303..305:
    // gt=8:  N=2, E=9,  D=3
    // gt=9:  N=3, E=10, D=4
    // gt=10: N=4, E=11, D=5
    // gt=11: N=5, E=0,  D=6
    wire [31:0] kag_e_A [8:11], kag_e_B [8:11];
    wire [31:0] kag_n_A [8:11], kag_n_B [8:11];
    wire [31:0] kag_d_A [8:11], kag_d_B [8:11];

    wire [3:0] busy_A, busy_B;
    wire [3:0] done_A, done_B;
    wire [3:0] flt_A,  flt_B;
    wire signed [74:0] dot_ftb_A [8:11];
    wire signed [74:0] dot_ftb_B [8:11];
    wire [1:0] em_A [8:11], em_B [8:11];
    wire [2:0] st_A [8:11], st_B [8:11];

    wire [31:0] n_in_A [8:11], n_in_B [8:11];
    wire [31:0] e_in_A [8:11], e_in_B [8:11];
    wire [31:0] d_in_A [8:11], d_in_B [8:11];

    assign n_in_A[8] = kag_t2_n_A; assign e_in_A[8] = kag_e_A[9];  assign d_in_A[8] = kag_t3_d_A;
    assign n_in_A[9] = kag_t3_n_A; assign e_in_A[9] = kag_e_A[10]; assign d_in_A[9] = kag_t4_d_A;
    assign n_in_A[10]= kag_t4_n_A; assign e_in_A[10]= kag_e_A[11]; assign d_in_A[10]= kag_t5_d_A;
    assign n_in_A[11]= kag_t5_n_A; assign e_in_A[11]= kag_t0_e_A;  assign d_in_A[11]= kag_t6_d_A;

    assign n_in_B[8] = kag_t2_n_B; assign e_in_B[8] = kag_e_B[9];  assign d_in_B[8] = kag_t3_d_B;
    assign n_in_B[9] = kag_t3_n_B; assign e_in_B[9] = kag_e_B[10]; assign d_in_B[9] = kag_t4_d_B;
    assign n_in_B[10]= kag_t4_n_B; assign e_in_B[10]= kag_e_B[11]; assign d_in_B[10]= kag_t5_d_B;
    assign n_in_B[11]= kag_t5_n_B; assign e_in_B[11]= kag_t0_e_B;  assign d_in_B[11]= kag_t6_d_B;

    genvar g;
    generate
        for (g = 8; g < 12; g = g + 1) begin : g_ftb_miter
            jedi_coherence_tile #(.L_ROM_HEX(L_HEX), .G3_ROM_HEX(G3_HEX)) u_tile_A (
                .clk_i              (clk),
                .rst_n_i            (rst_n),
                .tile_clk_en_i      (1'b1),
                .start_i            (ftb_start_i[g-8] & ftb_clk_en_i[g-8]),
                .clear_sticky_i     (clear_sticky_i),
                .vec_valid_i        (ftb_vec_valid_i[g-8] & ftb_clk_en_i[g-8]),
                .x_word_i           (x_arr[g]),
                .w_word_i           (w_arr[g]),
                .od_probe_en_i      (od_probe_en_i),
                .tier_mode_i        (2'b10),
                .dock_attached_i    (dock_attached_i),
                .tile_fault_inj_i   (1'b0),
                .tile_hang_inj_i    ((g == 11) ? tile11_hang_inj_i : 1'b0),
                .kag_north_in_i     (n_in_A[g]),
                .kag_east_in_i      (e_in_A[g]),
                .kag_diag_in_i      (d_in_A[g]),
                .kag_north_out_o    (kag_n_A[g]),
                .kag_east_out_o     (kag_e_A[g]),
                .kag_diag_out_o     (kag_d_A[g]),
                .tile_busy_o        (busy_A[g-8]),
                .tile_done_sticky_o (done_A[g-8]),
                .tile_fault_o       (flt_A[g-8]),
                .dot_out_o          (dot_ftb_A[g]),
                .v5_egress_mode_o   (em_A[g]),
                .v5_dkm_state_o     (st_A[g])
            );

            jedi_coherence_tile #(.L_ROM_HEX(L_HEX), .G3_ROM_HEX(G3_HEX)) u_tile_B (
                .clk_i              (clk),
                .rst_n_i            (rst_n),
                .tile_clk_en_i      (1'b1),
                .start_i            (ftb_start_i[g-8] & ftb_clk_en_i[g-8]),
                .clear_sticky_i     (clear_sticky_i),
                .vec_valid_i        (ftb_vec_valid_i[g-8] & ftb_clk_en_i[g-8]),
                .x_word_i           (x_arr[g]),
                .w_word_i           (w_arr[g]),
                .od_probe_en_i      (od_probe_en_i),
                .tier_mode_i        (2'b10),
                .dock_attached_i    (dock_attached_i),
                .tile_fault_inj_i   (1'b0),
                .tile_hang_inj_i    ((g == 11) ? tile11_hang_inj_i : 1'b0),
                .kag_north_in_i     (n_in_B[g]),
                .kag_east_in_i      (e_in_B[g]),
                .kag_diag_in_i      (d_in_B[g]),
                .kag_north_out_o    (kag_n_B[g]),
                .kag_east_out_o     (kag_e_B[g]),
                .kag_diag_out_o     (kag_d_B[g]),
                .tile_busy_o        (busy_B[g-8]),
                .tile_done_sticky_o (done_B[g-8]),
                .tile_fault_o       (flt_B[g-8]),
                .dot_out_o          (dot_ftb_B[g]),
                .v5_egress_mode_o   (em_B[g]),
                .v5_dkm_state_o     (st_B[g])
            );
        end
    endgenerate

    // Two-run miter on 768D Kagome Reducer under 4D-FTB Anchor Mask (12'hF00)
    wire red_en_A, red_en_B, wd_A, wd_B, flt_any_A, flt_any_B, dmr_A, dmr_B, up_A, up_B;
    wire signed [75:0] dot76_A, dot76_B;
    wire [31:0] rcf_A, rcf_B, bfid_A, bfid_B;
    wire npu_A, npu_B, tai_A, tai_B, bvld_A, bvld_B;

    jedi_kagome_reducer_768d u_red_A (
        .clk_i(clk), .rst_n_i(rst_n), .eval_arm_i(eval_arm_i), .eval_clear_i(eval_clear_i),
        .mode_dmr_i(mode_dmr_i), .q214_mode_i(q214_mode_i), .born_mode_i(born_mode_i),
        .born_pass_i(born_pass_i), .dmr_seu_inj_i(1'b0),
        .active_tile_mask_i(12'hF00),
        .tile_done_sticky_i({done_A, cog_done_A}),
        .tile_fault_vec_i({flt_A, cog_fault_A}),
        .delta_e_q30_i(delta_e_q30_i),
        .dot_t00_i(dot0_A), .dot_t01_i(dot1_A), .dot_t02_i(dot2_A), .dot_t03_i(dot3_A),
        .dot_t04_i(dot4_A), .dot_t05_i(dot5_A), .dot_t06_i(dot6_A), .dot_t07_i(dot7_A),
        .dot_t08_i(dot_ftb_A[8]), .dot_t09_i(dot_ftb_A[9]),
        .dot_t10_i(dot_ftb_A[10]), .dot_t11_i(dot_ftb_A[11]),
        .reducer_eval_en_o(red_en_A), .watchdog_trip_o(wd_A), .any_tile_fault_o(flt_any_A),
        .dmr_divergence_o(dmr_A), .upper_guard_ok_o(up_A), .tree_even_o(), .tree_odd_o(),
        .dot76_o(dot76_A), .rcf_quad_q30_o(rcf_A), .npu_tier_ok_o(npu_A),
        .tai_tier_ok_o(tai_A), .born_valid_o(bvld_A), .born_fidelity_q30_o(bfid_A)
    );

    jedi_kagome_reducer_768d u_red_B (
        .clk_i(clk), .rst_n_i(rst_n), .eval_arm_i(eval_arm_i), .eval_clear_i(eval_clear_i),
        .mode_dmr_i(mode_dmr_i), .q214_mode_i(q214_mode_i), .born_mode_i(born_mode_i),
        .born_pass_i(born_pass_i), .dmr_seu_inj_i(1'b0),
        .active_tile_mask_i(12'hF00),
        .tile_done_sticky_i({done_B, cog_done_B}),
        .tile_fault_vec_i({flt_B, cog_fault_B}),
        .delta_e_q30_i(delta_e_q30_i),
        .dot_t00_i(dot0_B), .dot_t01_i(dot1_B), .dot_t02_i(dot2_B), .dot_t03_i(dot3_B),
        .dot_t04_i(dot4_B), .dot_t05_i(dot5_B), .dot_t06_i(dot6_B), .dot_t07_i(dot7_B),
        .dot_t08_i(dot_ftb_B[8]), .dot_t09_i(dot_ftb_B[9]),
        .dot_t10_i(dot_ftb_B[10]), .dot_t11_i(dot_ftb_B[11]),
        .reducer_eval_en_o(red_en_B), .watchdog_trip_o(wd_B), .any_tile_fault_o(flt_any_B),
        .dmr_divergence_o(dmr_B), .upper_guard_ok_o(up_B), .tree_even_o(), .tree_odd_o(),
        .dot76_o(dot76_B), .rcf_quad_q30_o(rcf_B), .npu_tier_ok_o(npu_B),
        .tai_tier_ok_o(tai_B), .born_valid_o(bvld_B), .born_fidelity_q30_o(bfid_B)
    );

    // BLUE_SCOUT Clock-Gate Isolation check on frozen jedi_gnc_tmr_tai.v
    wire [11:0] gnc_clken_w, gnc_start_w, gnc_mask_w;
    wire        gnc_scout_aborted_w;
    jedi_gnc_tmr_tai u_gnc (
        .clk_in_raw_i(clk), .rst_n_raw_i(rst_n),
        .therm_82_n_raw_i(1'b1), .therm_105_n_raw_i(1'b1), .therm_122_n_raw_i(1'b1),
        .cap_good_raw_i(1'b1), .veto_n_raw_i(1'b1), .gear1_allow_raw_i(1'b0),
        .clk_core_i(clk), .gear_en_pulse_o(), .gear_stat_o(), .boot_kat_trial_o(),
        .gear1_lockout_sticky_o(), .kat_pass_o(),
        .eval_req_i(eval_req_i), .eval_clear_i(eval_clear_i),
        .mode_dmr_i(1'b0), .scout_bypass_i(1'b0), .born_mode_i(1'b0),
        .canary_trip_i(1'b0), .kat_run_req_i(1'b0), .kat_done_i(1'b0),
        .kat_dot76_i(76'sd0), .kat_100m_fail_inj_i(1'b0),
        .tile0_done_i(tile0_done_i), .scout_valid_i(scout_valid_i),
        .scout_reject_npu_i(scout_reject_npu_i),
        .reducer_eval_en_i(red_en_A), .watchdog_trip_i(wd_A),
        .any_tile_fault_i(flt_any_A), .dmr_divergence_i(dmr_A),
        .npu_tier_ok_i(npu_A), .tai_tier_ok_i(tai_A),
        .epoch_reset_i(1'b0),
        .max_cycles_i(32'h00FF_FFFF), .max_tokens_i(32'h00FF_FFFF),
        .max_pulses_i(32'h00FF_FFFF), .max_energy_uj_i(32'h00FF_FFFF),
        .inc_cycles_i(32'd209), .inc_tokens_i(32'd1), .inc_energy_uj_i(32'd1),
        .commit_cost_i(1'b0),
        .active_spec_hash_i(256'd0), .expected_spec_hash_i(256'd0),
        .tmr_fault_inj_i(3'b000),
        .tile_clk_en_o(gnc_clken_w), .tile_start_o(gnc_start_w),
        .active_tile_mask_o(gnc_mask_w), .eval_arm_reducer_o(),
        .scout_aborted_o(gnc_scout_aborted_w),
        .egress_mode_o(), .npu_egress_en_o(), .costbound_trip_o(),
        .epoch_ack_o(), .act_en_p_o(), .act_en_n_o(), .tai_heartbeat_o()
    );

    always @(posedge clk) begin
        if (rst_n) begin
            // 1. Tile 8..11 Datapath, Timing & Tier-0/V5 State Non-Interference
            assert(busy_A == busy_B);
            assert(done_A == done_B);
            assert(flt_A  == flt_B);
            assert(dot_ftb_A[8]  == dot_ftb_B[8]);
            assert(dot_ftb_A[9]  == dot_ftb_B[9]);
            assert(dot_ftb_A[10] == dot_ftb_B[10]);
            assert(dot_ftb_A[11] == dot_ftb_B[11]);
            assert(em_A[8] == em_B[8] && em_A[9] == em_B[9] && em_A[10] == em_B[10] && em_A[11] == em_B[11]);
            assert(st_A[8] == st_B[8] && st_A[9] == st_B[9] && st_A[10] == st_B[10] && st_A[11] == st_B[11]);

            // 2. 768D Reducer Subspace & Fault Non-Interference on FTB Mask 12'hF00
            assert(red_en_A  == red_en_B);
            assert(wd_A      == wd_B);
            assert(flt_any_A == flt_any_B);
            assert(dmr_A     == dmr_B);
            assert(up_A      == up_B);
            assert(dot76_A   == dot76_B);
            assert(rcf_A     == rcf_B);
            assert(npu_A     == npu_B);
            assert(tai_A     == tai_B);
            assert(bvld_A    == bvld_B);
            assert(bfid_A    == bfid_B);

            // 3. BLUE_SCOUT Early Reject keeps FTB Anchor Tiles 8..11 clock-gated OFF
            if (gnc_scout_aborted_w && !eval_req_i) begin
                assert(gnc_clken_w[11:8] == 4'b0000);
                assert(gnc_start_w[11:8] == 4'b0000);
            end
        end
    end
endmodule
`default_nettype wire
