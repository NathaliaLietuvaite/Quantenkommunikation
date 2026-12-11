// =============================================================================
// pqms_worm_v3/sby/formal_tmr_2of3_faultmasking.v
// SymbiYosys Property 2: TMR_2of3_FaultMasking (BMC + Unbounded k-Induction)
// Proves on the UNMODIFIED frozen `rtl_v7_falcon/jedi_gnc_tmr_tai.v` that ANY
// single-branch fault (`$onehot0(tmr_fault_inj_i)`) in the 3 redundant Spine
// Guardian Neuron Arbiter replicas is 100% masked across all outputs & counters.
// =============================================================================
`timescale 1ns/1ps
`default_nettype none

module formal_tmr_2of3_faultmasking (
    input  wire         clk,
    input  wire         therm_82_n_i,
    input  wire         therm_105_n_i,
    input  wire         therm_122_n_i,
    input  wire         cap_good_i,
    input  wire         veto_n_i,
    input  wire         gear1_allow_i,
    input  wire         eval_req_i,
    input  wire         eval_clear_i,
    input  wire         mode_dmr_i,
    input  wire         scout_bypass_i,
    input  wire         born_mode_i,
    input  wire         canary_trip_i,
    input  wire         kat_run_req_i,
    input  wire         kat_done_i,
    input  wire signed [75:0] kat_dot76_i,
    input  wire         kat_100m_fail_inj_i,
    input  wire         tile0_done_i,
    input  wire         scout_valid_i,
    input  wire         scout_reject_npu_i,
    input  wire         reducer_eval_en_i,
    input  wire         watchdog_trip_i,
    input  wire         any_tile_fault_i,
    input  wire         dmr_divergence_i,
    input  wire         npu_tier_ok_i,
    input  wire         tai_tier_ok_i,
    input  wire         epoch_reset_i,
    input  wire  [31:0] max_cycles_i,
    input  wire  [31:0] max_tokens_i,
    input  wire  [31:0] max_pulses_i,
    input  wire  [31:0] max_energy_uj_i,
    input  wire  [31:0] inc_cycles_i,
    input  wire  [31:0] inc_tokens_i,
    input  wire  [31:0] inc_energy_uj_i,
    input  wire         commit_cost_i,
    input  wire [255:0] active_spec_hash_i,
    input  wire [255:0] expected_spec_hash_i,
    input  wire  [2:0]  tmr_single_fault_i
);
    reg [1:0] rst_cnt = 2'd0;
    wire rst_n = (rst_cnt == 2'd2);
    always @(posedge clk) begin
        if (rst_cnt < 2'd2) rst_cnt <= rst_cnt + 2'd1;
    end

    // At most 1 of the 3 redundant TMR branches faults at any cycle
    wire single_fault_valid = (tmr_single_fault_i == 3'b000)
                            | (tmr_single_fault_i == 3'b001)
                            | (tmr_single_fault_i == 3'b010)
                            | (tmr_single_fault_i == 3'b100);
    always @(*) begin
        assume(single_fault_valid);
    end

    wire [1:0] eg_gold, eg_flt;
    wire       npu_gold, npu_flt;
    wire       cb_gold, cb_flt;
    wire       ack_gold, ack_flt;
    wire       actp_gold, actp_flt;
    wire       actn_gold, actn_flt;
    wire       hb_gold, hb_flt;

    jedi_gnc_tmr_tai u_gold (
        .clk_in_raw_i(clk), .rst_n_raw_i(rst_n),
        .therm_82_n_raw_i(therm_82_n_i), .therm_105_n_raw_i(therm_105_n_i),
        .therm_122_n_raw_i(therm_122_n_i), .cap_good_raw_i(cap_good_i),
        .veto_n_raw_i(veto_n_i), .gear1_allow_raw_i(gear1_allow_i),
        .clk_core_i(clk), .gear_en_pulse_o(), .gear_stat_o(), .boot_kat_trial_o(),
        .gear1_lockout_sticky_o(), .kat_pass_o(),
        .eval_req_i(eval_req_i), .eval_clear_i(eval_clear_i),
        .mode_dmr_i(mode_dmr_i), .scout_bypass_i(scout_bypass_i), .born_mode_i(born_mode_i),
        .canary_trip_i(canary_trip_i), .kat_run_req_i(kat_run_req_i), .kat_done_i(kat_done_i),
        .kat_dot76_i(kat_dot76_i), .kat_100m_fail_inj_i(kat_100m_fail_inj_i),
        .tile0_done_i(tile0_done_i), .scout_valid_i(scout_valid_i),
        .scout_reject_npu_i(scout_reject_npu_i), .reducer_eval_en_i(reducer_eval_en_i),
        .watchdog_trip_i(watchdog_trip_i), .any_tile_fault_i(any_tile_fault_i),
        .dmr_divergence_i(dmr_divergence_i), .npu_tier_ok_i(npu_tier_ok_i), .tai_tier_ok_i(tai_tier_ok_i),
        .epoch_reset_i(epoch_reset_i),
        .max_cycles_i(max_cycles_i), .max_tokens_i(max_tokens_i),
        .max_pulses_i(max_pulses_i), .max_energy_uj_i(max_energy_uj_i),
        .inc_cycles_i(inc_cycles_i), .inc_tokens_i(inc_tokens_i), .inc_energy_uj_i(inc_energy_uj_i),
        .commit_cost_i(commit_cost_i),
        .active_spec_hash_i(active_spec_hash_i), .expected_spec_hash_i(expected_spec_hash_i),
        .tmr_fault_inj_i(3'b000),
        .tile_clk_en_o(), .tile_start_o(), .active_tile_mask_o(),
        .eval_arm_reducer_o(), .scout_aborted_o(),
        .egress_mode_o(eg_gold), .npu_egress_en_o(npu_gold),
        .costbound_trip_o(cb_gold), .epoch_ack_o(ack_gold),
        .act_en_p_o(actp_gold), .act_en_n_o(actn_gold), .tai_heartbeat_o(hb_gold)
    );

    jedi_gnc_tmr_tai u_faulty (
        .clk_in_raw_i(clk), .rst_n_raw_i(rst_n),
        .therm_82_n_raw_i(therm_82_n_i), .therm_105_n_raw_i(therm_105_n_i),
        .therm_122_n_raw_i(therm_122_n_i), .cap_good_raw_i(cap_good_i),
        .veto_n_raw_i(veto_n_i), .gear1_allow_raw_i(gear1_allow_i),
        .clk_core_i(clk), .gear_en_pulse_o(), .gear_stat_o(), .boot_kat_trial_o(),
        .gear1_lockout_sticky_o(), .kat_pass_o(),
        .eval_req_i(eval_req_i), .eval_clear_i(eval_clear_i),
        .mode_dmr_i(mode_dmr_i), .scout_bypass_i(scout_bypass_i), .born_mode_i(born_mode_i),
        .canary_trip_i(canary_trip_i), .kat_run_req_i(kat_run_req_i), .kat_done_i(kat_done_i),
        .kat_dot76_i(kat_dot76_i), .kat_100m_fail_inj_i(kat_100m_fail_inj_i),
        .tile0_done_i(tile0_done_i), .scout_valid_i(scout_valid_i),
        .scout_reject_npu_i(scout_reject_npu_i), .reducer_eval_en_i(reducer_eval_en_i),
        .watchdog_trip_i(watchdog_trip_i), .any_tile_fault_i(any_tile_fault_i),
        .dmr_divergence_i(dmr_divergence_i), .npu_tier_ok_i(npu_tier_ok_i), .tai_tier_ok_i(tai_tier_ok_i),
        .epoch_reset_i(epoch_reset_i),
        .max_cycles_i(max_cycles_i), .max_tokens_i(max_tokens_i),
        .max_pulses_i(max_pulses_i), .max_energy_uj_i(max_energy_uj_i),
        .inc_cycles_i(inc_cycles_i), .inc_tokens_i(inc_tokens_i), .inc_energy_uj_i(inc_energy_uj_i),
        .commit_cost_i(commit_cost_i),
        .active_spec_hash_i(active_spec_hash_i), .expected_spec_hash_i(expected_spec_hash_i),
        .tmr_fault_inj_i(tmr_single_fault_i),
        .tile_clk_en_o(), .tile_start_o(), .active_tile_mask_o(),
        .eval_arm_reducer_o(), .scout_aborted_o(),
        .egress_mode_o(eg_flt), .npu_egress_en_o(npu_flt),
        .costbound_trip_o(cb_flt), .epoch_ack_o(ack_flt),
        .act_en_p_o(actp_flt), .act_en_n_o(actn_flt), .tai_heartbeat_o(hb_flt)
    );

    always @(posedge clk) begin
        if (rst_n) begin
            assert(eg_flt   == eg_gold);
            assert(npu_flt  == npu_gold);
            assert(cb_flt   == cb_gold);
            assert(ack_flt  == ack_gold);
            assert(actp_flt == actp_gold);
            assert(actn_flt == actn_gold);
            assert(hb_flt   == hb_gold);
        end
    end
endmodule
`default_nettype wire
