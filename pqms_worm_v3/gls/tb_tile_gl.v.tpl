`timescale 1ns/1ps
module tb_tile_gl;
  reg [31:0] stim [0:__TOTAL_WORDS_M1__];
  reg clk = 0, rst_n = 0, clken = 0, start = 0, clr = 0, vld = 0, flt_inj = 0;
  reg signed [31:0] xw = 0, ww = 0;
  wire busy, done_st, flt_o;
  wire signed [74:0] dot_o;
  jedi_coherence_tile dut (
    .clk_i(clk), .rst_n_i(rst_n), .tile_clk_en_i(clken), .start_i(start),
    .clear_sticky_i(clr), .vec_valid_i(vld), .x_word_i(xw), .w_word_i(ww),
    .od_probe_en_i(1'b0), .tier_mode_i(2'b10), .dock_attached_i(1'b0),
    .tile_fault_inj_i(flt_inj), .tile_hang_inj_i(1'b0),
    .kag_north_in_i(32'hA5A5_5A5A), .kag_east_in_i(32'h5A5A_A5A5), .kag_diag_in_i(32'hDEAD_BEEF),
    .kag_north_out_o(), .kag_east_out_o(), .kag_diag_out_o(),
    .tile_busy_o(busy), .tile_done_sticky_o(done_st), .tile_fault_o(flt_o),
    .dot_out_o(dot_o), .v5_egress_mode_o(), .v5_dkm_state_o()
  );
  always #5.0 clk = ~clk;
  integer c, k, ptr;
  initial begin
    $readmemh("__STIM_HEX__", stim);
    repeat (4) @(negedge clk);
    rst_n = 1; clken = 1;
    repeat (4) @(negedge clk);
    ptr = 0;
    for (c = 0; c < __TOTAL_CASES__; c = c + 1) begin
      flt_inj = stim[ptr][0]; ptr = ptr + 1;
      clr = 1; @(negedge clk); clr = 0; start = 1; @(negedge clk); start = 0;
      for (k = 0; k < 64; k = k + 1) begin
        vld = 1; xw = stim[ptr]; ww = stim[ptr + 1]; ptr = ptr + 2;
        @(negedge clk);
      end
      vld = 0; xw = 0; ww = 0;
      repeat (6) @(negedge clk);
      $display("TILE_GL case=%0d done=%0d flt=%0d dot_hi=%08x dot_md=%08x dot_lo=%08x",
               c, done_st, flt_o, {21'd0, dot_o[74:64]}, dot_o[63:32], dot_o[31:0]);
    end
    $finish;
  end
endmodule
