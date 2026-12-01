// No-jump PAM3 4b->4s encoder (Claude track, Pass 12761). Symbols: 2'b00 = low, 2'b01 = mid, 2'b10 = high.
// Every codeword ends at mid and never steps low<->high, so concatenated blocks never make a full-swing transition.
module nojump_pam3_enc(input [3:0] d, output reg [7:0] s);
  always @* begin
    case (d)
      4'd0: s = {2'b01, 2'b01, 2'b01, 2'b01};
      4'd1: s = {2'b00, 2'b00, 2'b00, 2'b01};
      4'd2: s = {2'b00, 2'b00, 2'b01, 2'b01};
      4'd3: s = {2'b00, 2'b01, 2'b01, 2'b01};
      4'd4: s = {2'b01, 2'b00, 2'b00, 2'b01};
      4'd5: s = {2'b01, 2'b00, 2'b01, 2'b01};
      4'd6: s = {2'b01, 2'b01, 2'b00, 2'b01};
      4'd7: s = {2'b01, 2'b01, 2'b10, 2'b01};
      4'd8: s = {2'b01, 2'b10, 2'b01, 2'b01};
      4'd9: s = {2'b01, 2'b10, 2'b10, 2'b01};
      4'd10: s = {2'b10, 2'b01, 2'b01, 2'b01};
      4'd11: s = {2'b10, 2'b10, 2'b01, 2'b01};
      4'd12: s = {2'b10, 2'b10, 2'b10, 2'b01};
      4'd13: s = {2'b00, 2'b01, 2'b00, 2'b01};
      4'd14: s = {2'b00, 2'b01, 2'b10, 2'b01};
      4'd15: s = {2'b10, 2'b01, 2'b00, 2'b01};
      default: s = 8'b01010101;
    endcase
  end
endmodule

module nojump_pam3_dec(input [7:0] s, output reg [3:0] d, output reg err);
  always @* begin
    err = 1'b0;
    case (s)
      {2'b01, 2'b01, 2'b01, 2'b01}: d = 4'd0;
      {2'b00, 2'b00, 2'b00, 2'b01}: d = 4'd1;
      {2'b00, 2'b00, 2'b01, 2'b01}: d = 4'd2;
      {2'b00, 2'b01, 2'b01, 2'b01}: d = 4'd3;
      {2'b01, 2'b00, 2'b00, 2'b01}: d = 4'd4;
      {2'b01, 2'b00, 2'b01, 2'b01}: d = 4'd5;
      {2'b01, 2'b01, 2'b00, 2'b01}: d = 4'd6;
      {2'b01, 2'b01, 2'b10, 2'b01}: d = 4'd7;
      {2'b01, 2'b10, 2'b01, 2'b01}: d = 4'd8;
      {2'b01, 2'b10, 2'b10, 2'b01}: d = 4'd9;
      {2'b10, 2'b01, 2'b01, 2'b01}: d = 4'd10;
      {2'b10, 2'b10, 2'b01, 2'b01}: d = 4'd11;
      {2'b10, 2'b10, 2'b10, 2'b01}: d = 4'd12;
      {2'b00, 2'b01, 2'b00, 2'b01}: d = 4'd13;
      {2'b00, 2'b01, 2'b10, 2'b01}: d = 4'd14;
      {2'b10, 2'b01, 2'b00, 2'b01}: d = 4'd15;
      default: begin d = 4'd0; err = 1'b1; end
    endcase
  end
endmodule
