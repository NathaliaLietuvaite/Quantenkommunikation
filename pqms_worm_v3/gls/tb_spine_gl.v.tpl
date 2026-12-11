`timescale 1ns/1ps
module tb_spine_gate38a_gl;
  reg [63:0] mem_x [0:__MEM_WORDS_M1__];
  reg [63:0] mem_w [0:__MEM_WORDS_M1__];
  reg [31:0] mem_c [0:__CFG_WORDS_M1__];
  reg CLK_IN = 0, RST_N = 0, GEAR1_ALLOW_I = 0, MODE_DMR_I = 0, TEST_EN_I = 0;
  reg DBG_SCK_I = 0, DBG_MOSI_I = 0, DBG_CS_N_I = 1;
  wire DBG_MISO_O, OSPI_RDY_O, OSPI_IRQ_N_O, BANK_ACTIVE_O;
  wire ACT_EN_P, ACT_EN_N, TAI_HEARTBEAT_O, DMR_FAULT_O, COSTBOUND_TRIP_O, EPOCH_ACK_O, KAT_PASS_O;
  wire CLK_MON_O, TILE_FAULT_O;
  wire [1:0] GEAR_STAT;
  wire [7:0] OSPI_IO = 8'h00;
  wire SPARE_IO = 1'b0;
  vmax_v6_jedi_top dut (
    .OSPI_IO(OSPI_IO), .OSPI_CLK_I(1'b0), .OSPI_CS_N_I(1'b1),
    .OSPI_RDY_O(OSPI_RDY_O), .OSPI_IRQ_N_O(OSPI_IRQ_N_O),
    .DBG_SCK_I(DBG_SCK_I), .DBG_MOSI_I(DBG_MOSI_I), .DBG_MISO_O(DBG_MISO_O), .DBG_CS_N_I(DBG_CS_N_I),
    .THERM_82_N(1'b1), .THERM_105_N(1'b1), .THERM_122_N(1'b1), .CAP_GOOD_I(1'b1),
    .GEAR1_ALLOW_I(GEAR1_ALLOW_I), .CLK_IN(CLK_IN), .RST_N(RST_N),
    .MODE_DMR_I(MODE_DMR_I), .SCOUT_BYPASS_I(1'b1), .BANK_ACTIVE_O(BANK_ACTIVE_O),
    .ACT_EN_P(ACT_EN_P), .ACT_EN_N(ACT_EN_N), .TAI_HEARTBEAT_O(TAI_HEARTBEAT_O), .VETO_N(1'b1),
    .DMR_FAULT_O(DMR_FAULT_O), .COSTBOUND_TRIP_O(COSTBOUND_TRIP_O),
    .EPOCH_ACK_O(EPOCH_ACK_O), .KAT_PASS_O(KAT_PASS_O),
    .CLK_MON_O(CLK_MON_O), .GEAR_STAT(GEAR_STAT), .TILE_FAULT_O(TILE_FAULT_O),
    .TEST_EN_I(TEST_EN_I), .SPARE_IO(SPARE_IO)
  );
  always #5.0 CLK_IN = ~CLK_IN;
  task wait_clks(input integer n); integer i; begin for (i=0; i<n; i=i+1) @(posedge CLK_IN); end endtask
  task spi_write(input [6:0] addr, input [31:0] data);
    reg [39:0] fr; integer b;
    begin
      fr = {1'b1, addr, data}; DBG_CS_N_I = 0; #12.0;
      for (b = 39; b >= 0; b = b - 1) begin DBG_MOSI_I = fr[b]; #8.0; DBG_SCK_I = 1; #8.0; DBG_SCK_I = 0; end
      #12.0; DBG_CS_N_I = 1; wait_clks(6);
    end
  endtask
  task spi_read(input [6:0] addr, output [31:0] rdata);
    reg [39:0] fr; integer b;
    begin
      fr = {1'b0, addr, 32'd0}; rdata = 32'd0; DBG_CS_N_I = 0; #12.0;
      for (b = 39; b >= 0; b = b - 1) begin
        DBG_MOSI_I = fr[b]; #8.0; DBG_SCK_I = 1; #4.0;
        if (b < 32) rdata[b] = DBG_MISO_O;
        #4.0; DBG_SCK_I = 0;
      end
      #12.0; DBG_CS_N_I = 1; wait_clks(3);
    end
  endtask
  task boot_100mhz;
    begin
      RST_N = 0; GEAR1_ALLOW_I = 0; MODE_DMR_I = 0; TEST_EN_I = 0; wait_clks(8);
      RST_N = 1; wait_clks(80); GEAR1_ALLOW_I = 1; wait_clks(6);
      spi_write(7'h01, 32'h0000_0008); wait_clks(320);
    end
  endtask
  integer v, a, c; reg [31:0] st0, rcf, d_lo, d_md, d_hi, cfg, de;
  initial begin
    $readmemh("__X_HEX__", mem_x);
    $readmemh("__W_HEX__", mem_w);
    $readmemh("__C_HEX__", mem_c);
    boot_100mhz();
    for (v = 0; v < __N_VEC__; v = v + 1) begin
      if (GEAR_STAT != 2'b00) boot_100mhz();
      cfg = mem_c[2*v]; de = mem_c[2*v + 1];
      MODE_DMR_I = cfg[16]; TEST_EN_I = cfg[8];
      spi_write(7'h03, de);
      spi_write(7'h09, {24'd0, cfg[7:0]});
      for (a = 0; a < 384; a = a + 1) begin
        if (!BANK_ACTIVE_O) begin
          dut.u_sram_west_a_lo.mem[a] = mem_x[v*384 + a];
          dut.u_sram_west_a_hi.mem[a] = mem_w[v*384 + a];
        end else begin
          dut.u_sram_east_b_lo.mem[a] = mem_x[v*384 + a];
          dut.u_sram_east_b_hi.mem[a] = mem_w[v*384 + a];
        end
      end
      spi_write(7'h01, 32'h0000_0010);
      spi_write(7'h01, 32'h0000_0001);
      c = 0; while (OSPI_IRQ_N_O && c < 2000) begin @(posedge CLK_IN); c = c + 1; end
      wait_clks(8);
      spi_read(7'h10, st0); spi_read(7'h11, rcf);
      spi_read(7'h13, d_lo); spi_read(7'h14, d_md); spi_read(7'h15, d_hi);
      $display("SPINE_GL v=%0d st0=%08x rcf=%08x dhi=%08x dmd=%08x dlo=%08x actp=%0d actn=%0d gear=%0d tflt=%0d dflt=%0d",
               v, st0, rcf, d_hi, d_md, d_lo, ACT_EN_P, ACT_EN_N, GEAR_STAT, TILE_FAULT_O, DMR_FAULT_O);
    end
    $finish;
  end
endmodule
