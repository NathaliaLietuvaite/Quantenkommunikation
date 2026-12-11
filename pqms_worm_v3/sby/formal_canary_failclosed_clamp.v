// =============================================================================
// pqms_worm_v3/sby/formal_canary_failclosed_clamp.v
// SymbiYosys Property 4: Canary_FailClosed_Clamp (BMC + Unbounded k-Induction)
// Proves on UNMODIFIED frozen `rtl_v6/jedi_canary_delay_line.v` +
// `rtl_v7_falcon/jedi_gnc_tmr_tai.v`:
// 1. Combinational 0-cycle fail-closed TAI pad clamp (`{act_en_p_o, act_en_n_o} == 2'b00`,
//    `tai_heartbeat_o == 0`) whenever `!rst_n`, `!therm_122_n`, `!cap_good`,
//    `!veto_n`, or `boot_kat_trial_o` holds.
// 2. Enabled Canary delay/fault trigger asserts `canary_trip_o` in 1 clock cycle.
// 3. `canary_trip_o` while in `Gear /1` (`2'b00`) forces deterministic downshift
//    to `Gear /2` (`2'b01`, or `HARD_CUT 2'b11` on simultaneous supervisor trip)
//    on the very next clock edge and latches sticky `gear1_lockout_sticky_o`.
// =============================================================================
`timescale 1ns/1ps
`default_nettype none

module formal_canary_failclosed_clamp (
    input  wire         clk,
    input  wire         rst_pad_n_i,
    input  wire         therm_82_n_i,
    input  wire         therm_105_n_i,
    input  wire         therm_122_n_i,
    input  wire         cap_good_i,
    input  wire         veto_n_i,
    input  wire         gear1_allow_i,
    input  wire         canary_en_i,
    input  wire         canary_inj_i,
    input  wire         eval_req_i,
    input  wire         eval_clear_i,
    input  wire         kat_run_req_i,
    input  wire         kat_done_i,
    input  wire signed [75:0] kat_dot76_i,
    input  wire         kat_100m_fail_inj_i,
    input  wire         npu_tier_ok_i,
    input  wire         tai_tier_ok_i
);
    // Instance A: tests arbitrary async pad drops (including rst_pad_n_i == 0!) for 0-cycle pad clamp
    wire boot_kat_pad_w, act_p_pad_w, act_n_pad_w, hb_pad_w;
    jedi_gnc_tmr_tai u_gnc_pad (
        .clk_in_raw_i(clk), .rst_n_raw_i(rst_pad_n_i),
        .therm_82_n_raw_i(therm_82_n_i), .therm_105_n_raw_i(therm_105_n_i),
        .therm_122_n_raw_i(therm_122_n_i), .cap_good_raw_i(cap_good_i),
        .veto_n_raw_i(veto_n_i), .gear1_allow_raw_i(gear1_allow_i),
        .clk_core_i(clk), .gear_en_pulse_o(), .gear_stat_o(),
        .boot_kat_trial_o(boot_kat_pad_w), .gear1_lockout_sticky_o(), .kat_pass_o(),
        .eval_req_i(eval_req_i), .eval_clear_i(eval_clear_i),
        .mode_dmr_i(1'b0), .scout_bypass_i(1'b1), .born_mode_i(1'b0),
        .canary_trip_i(1'b0), .kat_run_req_i(kat_run_req_i),
        .kat_done_i(kat_done_i), .kat_dot76_i(kat_dot76_i),
        .kat_100m_fail_inj_i(kat_100m_fail_inj_i),
        .tile0_done_i(1'b0), .scout_valid_i(1'b0), .scout_reject_npu_i(1'b0),
        .reducer_eval_en_i(1'b1), .watchdog_trip_i(1'b0),
        .any_tile_fault_i(1'b0), .dmr_divergence_i(1'b0),
        .npu_tier_ok_i(npu_tier_ok_i), .tai_tier_ok_i(tai_tier_ok_i),
        .epoch_reset_i(1'b0),
        .max_cycles_i(32'h00FF_FFFF), .max_tokens_i(32'h00FF_FFFF),
        .max_pulses_i(32'h00FF_FFFF), .max_energy_uj_i(32'h00FF_FFFF),
        .inc_cycles_i(32'd209), .inc_tokens_i(32'd1), .inc_energy_uj_i(32'd1),
        .commit_cost_i(1'b0),
        .active_spec_hash_i(256'd0), .expected_spec_hash_i(256'd0),
        .tmr_fault_inj_i(3'b000),
        .tile_clk_en_o(), .tile_start_o(), .active_tile_mask_o(),
        .eval_arm_reducer_o(), .scout_aborted_o(),
        .egress_mode_o(), .npu_egress_en_o(), .costbound_trip_o(),
        .epoch_ack_o(), .act_en_p_o(act_p_pad_w), .act_en_n_o(act_n_pad_w), .tai_heartbeat_o(hb_pad_w)
    );

    always @(*) begin
        if (!rst_pad_n_i || !therm_122_n_i || !cap_good_i || !veto_n_i || boot_kat_pad_w) begin
            assert({act_p_pad_w, act_n_pad_w} == 2'b00);
            assert(hb_pad_w == 1'b0);
        end
        assert(act_n_pad_w == 1'b0);
    end

    // Instance B: post-reset synchronous operation proving Canary 1-cycle trip & Gearbox /1 -> /2 downshift
    reg [1:0] rst_cnt = 2'd0;
    wire rst_n = (rst_cnt == 2'd2);
    always @(posedge clk) begin
        if (rst_cnt < 2'd2) rst_cnt <= rst_cnt + 2'd1;
    end

    wire canary_trip_w;
    jedi_canary_delay_line u_canary (
        .clk_i           (clk),
        .rst_n_i         (rst_n),
        .enable_i        (canary_en_i),
        .test_trip_inj_i (canary_inj_i),
        .canary_trip_o   (canary_trip_w)
    );

    wire [1:0] gear_stat_w;
    wire       g1_lock_w;
    jedi_gnc_tmr_tai u_gnc_seq (
        .clk_in_raw_i(clk), .rst_n_raw_i(rst_n),
        .therm_82_n_raw_i(therm_82_n_i), .therm_105_n_raw_i(therm_105_n_i),
        .therm_122_n_raw_i(therm_122_n_i), .cap_good_raw_i(cap_good_i),
        .veto_n_raw_i(veto_n_i), .gear1_allow_raw_i(gear1_allow_i),
        .clk_core_i(clk), .gear_en_pulse_o(), .gear_stat_o(gear_stat_w),
        .boot_kat_trial_o(), .gear1_lockout_sticky_o(g1_lock_w), .kat_pass_o(),
        .eval_req_i(eval_req_i), .eval_clear_i(eval_clear_i),
        .mode_dmr_i(1'b0), .scout_bypass_i(1'b1), .born_mode_i(1'b0),
        .canary_trip_i(canary_trip_w), .kat_run_req_i(kat_run_req_i),
        .kat_done_i(kat_done_i), .kat_dot76_i(kat_dot76_i),
        .kat_100m_fail_inj_i(kat_100m_fail_inj_i),
        .tile0_done_i(1'b0), .scout_valid_i(1'b0), .scout_reject_npu_i(1'b0),
        .reducer_eval_en_i(1'b1), .watchdog_trip_i(1'b0),
        .any_tile_fault_i(1'b0), .dmr_divergence_i(1'b0),
        .npu_tier_ok_i(npu_tier_ok_i), .tai_tier_ok_i(tai_tier_ok_i),
        .epoch_reset_i(1'b0),
        .max_cycles_i(32'h00FF_FFFF), .max_tokens_i(32'h00FF_FFFF),
        .max_pulses_i(32'h00FF_FFFF), .max_energy_uj_i(32'h00FF_FFFF),
        .inc_cycles_i(32'd209), .inc_tokens_i(32'd1), .inc_energy_uj_i(32'd1),
        .commit_cost_i(1'b0),
        .active_spec_hash_i(256'd0), .expected_spec_hash_i(256'd0),
        .tmr_fault_inj_i(3'b000),
        .tile_clk_en_o(), .tile_start_o(), .active_tile_mask_o(),
        .eval_arm_reducer_o(), .scout_aborted_o(),
        .egress_mode_o(), .npu_egress_en_o(), .costbound_trip_o(),
        .epoch_ack_o(), .act_en_p_o(), .act_en_n_o(), .tai_heartbeat_o()
    );

    reg       prev_rst_n    = 1'b0;
    reg       prev_can_en   = 1'b0;
    reg       prev_can_inj  = 1'b0;
    reg       prev_can_trip = 1'b0;
    reg [1:0] prev_gear     = 2'b01;
    reg       prev_g1_lock  = 1'b0;

    always @(posedge clk) begin
        if (rst_n && prev_rst_n) begin
            // Canary delay/fault trigger asserts canary_trip_o within 1 clock cycle
            if (prev_can_en && prev_can_inj) begin
                assert(canary_trip_w == 1'b1);
            end

            // Canary trip in Gear /1 (2'b00) deterministically leaves Gear /1 into /2 (2'b01) or HARD_CUT (2'b11)
            if (prev_can_trip && (prev_gear == 2'b00)) begin
                assert((gear_stat_w == 2'b01) || (gear_stat_w == 2'b11));
                if (gear_stat_w == 2'b01) begin
                    assert(g1_lock_w == 1'b1);
                end
            end

            // Sticky Gear /1 lockout never clears without hardware reset
            if (prev_g1_lock) begin
                assert(g1_lock_w == 1'b1);
            end
        end
        prev_rst_n    <= rst_n;
        prev_can_en   <= canary_en_i;
        prev_can_inj  <= canary_inj_i;
        prev_can_trip <= canary_trip_w;
        prev_gear     <= gear_stat_w;
        prev_g1_lock  <= g1_lock_w;
    end
endmodule
`default_nettype wire
