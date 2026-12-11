// =============================================================================
// pqms_worm_v3/sby/formal_upperguard_q230_bounds.v
// SymbiYosys Property 3: UpperGuard_Q230_Bounds (BMC + Unbounded k-Induction)
// Proves on the UNMODIFIED frozen `rtl_v6/jedi_kagome_reducer_768d.v`:
// 1. Exact 80-bit-equivalent non-overflowing summation across all 12 Q14.60 tiles
//    within physical 64-word Q2.30*Q2.30 range (`|dot_tk| <= 2^68`),
// 2. Strict fail-closed veto on any 76-bit Upper-Guard violation or non-positive
//    dot product (zero unmonitored overflow or wrap-around admission),
// 3. 31-bit RCF saturation (`rcf_quad_q30_o <= 32'h7FFF_FFFF`) and dual TAI gate.
// =============================================================================
`timescale 1ns/1ps
`default_nettype none

module formal_upperguard_q230_bounds (
    input  wire               clk,
    input  wire               eval_arm_i,
    input  wire               eval_clear_i,
    input  wire               mode_dmr_i,
    input  wire               q214_mode_i,
    input  wire               born_mode_i,
    input  wire               born_pass_i,
    input  wire               dmr_seu_inj_i,
    input  wire        [11:0] active_tile_mask_i,
    input  wire        [11:0] tile_done_sticky_i,
    input  wire        [11:0] tile_fault_vec_i,
    input  wire        [31:0] delta_e_q30_i,
    input  wire signed [74:0] dot_t00_i,
    input  wire signed [74:0] dot_t01_i,
    input  wire signed [74:0] dot_t02_i,
    input  wire signed [74:0] dot_t03_i,
    input  wire signed [74:0] dot_t04_i,
    input  wire signed [74:0] dot_t05_i,
    input  wire signed [74:0] dot_t06_i,
    input  wire signed [74:0] dot_t07_i,
    input  wire signed [74:0] dot_t08_i,
    input  wire signed [74:0] dot_t09_i,
    input  wire signed [74:0] dot_t10_i,
    input  wire signed [74:0] dot_t11_i
);
    localparam signed [74:0] TILE_PHYS_MAX = 75'sh010_0000_0000_0000_0000; // 2^68
    localparam signed [75:0] UPPER_Q230    = 76'sh000_1001_0000_0000_0000;
    localparam signed [75:0] UPPER_Q214    = 76'sh000_1008_0000_0000_0000;

    reg [1:0] rst_cnt = 2'd0;
    wire rst_n = (rst_cnt == 2'd2);
    always @(posedge clk) begin
        if (rst_cnt < 2'd2) rst_cnt <= rst_cnt + 2'd1;
    end

    wire red_en_w, wd_w, flt_w, dmr_div_w, upper_ok_w, npu_ok_w, tai_ok_w, b_vld_w;
    wire signed [74:0] te_w, to_w;
    wire signed [75:0] dot76_w;
    wire        [31:0] rcf_q30_w, b_fid_w;

    jedi_kagome_reducer_768d dut (
        .clk_i(clk), .rst_n_i(rst_n), .eval_arm_i(eval_arm_i), .eval_clear_i(eval_clear_i),
        .mode_dmr_i(mode_dmr_i), .q214_mode_i(q214_mode_i), .born_mode_i(born_mode_i),
        .born_pass_i(born_pass_i), .dmr_seu_inj_i(dmr_seu_inj_i),
        .active_tile_mask_i(active_tile_mask_i), .tile_done_sticky_i(tile_done_sticky_i),
        .tile_fault_vec_i(tile_fault_vec_i), .delta_e_q30_i(delta_e_q30_i),
        .dot_t00_i(dot_t00_i), .dot_t01_i(dot_t01_i), .dot_t02_i(dot_t02_i), .dot_t03_i(dot_t03_i),
        .dot_t04_i(dot_t04_i), .dot_t05_i(dot_t05_i), .dot_t06_i(dot_t06_i), .dot_t07_i(dot_t07_i),
        .dot_t08_i(dot_t08_i), .dot_t09_i(dot_t09_i), .dot_t10_i(dot_t10_i), .dot_t11_i(dot_t11_i),
        .reducer_eval_en_o(red_en_w), .watchdog_trip_o(wd_w), .any_tile_fault_o(flt_w),
        .dmr_divergence_o(dmr_div_w), .upper_guard_ok_o(upper_ok_w),
        .tree_even_o(te_w), .tree_odd_o(to_w), .dot76_o(dot76_w),
        .rcf_quad_q30_o(rcf_q30_w), .npu_tier_ok_o(npu_ok_w), .tai_tier_ok_o(tai_ok_w),
        .born_valid_o(b_vld_w), .born_fidelity_q30_o(b_fid_w)
    );

    // Wide 80-bit exact mathematical reference sum (cannot overflow 80 bits!)
    wire signed [79:0] e00 = active_tile_mask_i[0]  ? {{5{dot_t00_i[74]}}, dot_t00_i} : 80'sd0;
    wire signed [79:0] e01 = active_tile_mask_i[1]  ? {{5{dot_t01_i[74]}}, dot_t01_i} : 80'sd0;
    wire signed [79:0] e02 = active_tile_mask_i[2]  ? {{5{dot_t02_i[74]}}, dot_t02_i} : 80'sd0;
    wire signed [79:0] e03 = active_tile_mask_i[3]  ? {{5{dot_t03_i[74]}}, dot_t03_i} : 80'sd0;
    wire signed [79:0] e04 = active_tile_mask_i[4]  ? {{5{dot_t04_i[74]}}, dot_t04_i} : 80'sd0;
    wire signed [79:0] e05 = active_tile_mask_i[5]  ? {{5{dot_t05_i[74]}}, dot_t05_i} : 80'sd0;
    wire signed [79:0] e06 = active_tile_mask_i[6]  ? {{5{dot_t06_i[74]}}, dot_t06_i} : 80'sd0;
    wire signed [79:0] e07 = active_tile_mask_i[7]  ? {{5{dot_t07_i[74]}}, dot_t07_i} : 80'sd0;
    wire signed [79:0] e08 = active_tile_mask_i[8]  ? {{5{dot_t08_i[74]}}, dot_t08_i} : 80'sd0;
    wire signed [79:0] e09 = active_tile_mask_i[9]  ? {{5{dot_t09_i[74]}}, dot_t09_i} : 80'sd0;
    wire signed [79:0] e10 = active_tile_mask_i[10] ? {{5{dot_t10_i[74]}}, dot_t10_i} : 80'sd0;
    wire signed [79:0] e11 = active_tile_mask_i[11] ? {{5{dot_t11_i[74]}}, dot_t11_i} : 80'sd0;

    wire phys_bounded =
        (dot_t00_i >= -TILE_PHYS_MAX && dot_t00_i <= TILE_PHYS_MAX) &&
        (dot_t01_i >= -TILE_PHYS_MAX && dot_t01_i <= TILE_PHYS_MAX) &&
        (dot_t02_i >= -TILE_PHYS_MAX && dot_t02_i <= TILE_PHYS_MAX) &&
        (dot_t03_i >= -TILE_PHYS_MAX && dot_t03_i <= TILE_PHYS_MAX) &&
        (dot_t04_i >= -TILE_PHYS_MAX && dot_t04_i <= TILE_PHYS_MAX) &&
        (dot_t05_i >= -TILE_PHYS_MAX && dot_t05_i <= TILE_PHYS_MAX) &&
        (dot_t06_i >= -TILE_PHYS_MAX && dot_t06_i <= TILE_PHYS_MAX) &&
        (dot_t07_i >= -TILE_PHYS_MAX && dot_t07_i <= TILE_PHYS_MAX) &&
        (dot_t08_i >= -TILE_PHYS_MAX && dot_t08_i <= TILE_PHYS_MAX) &&
        (dot_t09_i >= -TILE_PHYS_MAX && dot_t09_i <= TILE_PHYS_MAX) &&
        (dot_t10_i >= -TILE_PHYS_MAX && dot_t10_i <= TILE_PHYS_MAX) &&
        (dot_t11_i >= -TILE_PHYS_MAX && dot_t11_i <= TILE_PHYS_MAX);

    wire signed [79:0] ref_even80 = e00 + e02 + e04 + e06 + e08 + e10;
    wire signed [79:0] ref_odd80  = e01 + e03 + e05 + e07 + e09 + e11;
    wire signed [79:0] ref_sum80  = mode_dmr_i ? ref_even80 : (ref_even80 + ref_odd80);
    wire signed [75:0] lim_w      = q214_mode_i ? UPPER_Q214 : UPPER_Q230;

    always @(posedge clk) begin
        if (rst_n) begin
            // 1. Zero wrap-around in 75-bit trees & 76-bit reducer across physical Q14.60 domain
            if (phys_bounded && !dmr_seu_inj_i) begin
                assert({{5{te_w[74]}}, te_w}       == ref_even80);
                assert({{5{to_w[74]}}, to_w}       == ref_odd80);
                assert({{4{dot76_w[75]}}, dot76_w} == ref_sum80);
            end

            // 2. Strict Upper-Guard & Non-Positive Fail-Closed Veto (holds even for arbitrary 75-bit inputs!)
            if ((dot76_w > lim_w) || (dot76_w <= 76'sd0)) begin
                assert(rcf_q30_w == 32'd0);
                assert(npu_ok_w  == 1'b0);
                assert(tai_ok_w  == 1'b0);
            end

            // 3. 31-bit non-negative real-mode Q2.30 saturation, Born gate guard & strict TAI hierarchy
            assert(rcf_q30_w[31] == 1'b0);
            if (!b_vld_w) begin
                assert(b_fid_w == 32'd0);
            end
            if (!upper_ok_w) begin
                assert(b_vld_w == 1'b0);
            end
            if (tai_ok_w) begin
                assert(npu_ok_w == 1'b1);
                assert(upper_ok_w == 1'b1);
                assert(dot76_w > 76'sd0);
                assert(rcf_q30_w >= 32'h3EB9_F55A);
                assert(delta_e_q30_i <= 32'h00A3_D70A);
                assert(flt_w == 1'b0);
                assert(dmr_div_w == 1'b0);
                assert(wd_w == 1'b0);
                assert(born_mode_i == 1'b0);
            end
        end
    end
endmodule
`default_nettype wire
