/-
  pqms_worm_v3/lean4/WORMV3/Gate1_Q230NoOverflow.lean

  Theorem 1 (`Q2_30_NoOverflow`):
  Exact fixed-point overflow freedom of the 768D (12 x 64) Q2.30 -> Q14.60 -> 76-bit
  FALCON V7.0.2 datapath and 19-hex Upper-Guard Q2.30 extraction path.
  Zero `sorry`, zero `native_decide`.
-/

import WORMV3.Spec

namespace WORMV3

theorem q230_mul_nonneg_case {x w : Int}
    (hx : -I32_MAG_BOUND <= x /\ x <= I32_MAG_BOUND)
    (hw0 : 0 <= w) (hw1 : w <= I32_MAG_BOUND) :
    -PROD64_BOUND <= x * w /\ x * w <= PROD64_BOUND := by
  have h1 : 0 <= (x + I32_MAG_BOUND) * w := by
    apply Int.mul_nonneg
    · omega
    · exact hw0
  have h2 : 0 <= I32_MAG_BOUND * (I32_MAG_BOUND - w) := by
    apply Int.mul_nonneg
    · omega
    · omega
  have h3 : 0 <= (I32_MAG_BOUND - x) * w := by
    apply Int.mul_nonneg
    · omega
    · exact hw0
  rw [Int.add_mul] at h1
  rw [Int.mul_sub] at h2
  rw [Int.sub_mul] at h3
  have hM : I32_MAG_BOUND * I32_MAG_BOUND = PROD64_BOUND := rfl
  omega

theorem q230_mul_nonpos_case {x w : Int}
    (hx : -I32_MAG_BOUND <= x /\ x <= I32_MAG_BOUND)
    (hw0 : w <= 0) (hw1 : -I32_MAG_BOUND <= w) :
    -PROD64_BOUND <= x * w /\ x * w <= PROD64_BOUND := by
  have hnw : 0 <= -w := by omega
  have h1 : 0 <= (I32_MAG_BOUND - x) * (-w) := by
    apply Int.mul_nonneg
    · omega
    · exact hnw
  have h2 : 0 <= I32_MAG_BOUND * (I32_MAG_BOUND + w) := by
    apply Int.mul_nonneg
    · omega
    · omega
  have h3 : 0 <= (x + I32_MAG_BOUND) * (-w) := by
    apply Int.mul_nonneg
    · omega
    · exact hnw
  rw [Int.sub_mul, Int.mul_neg, Int.mul_neg] at h1
  rw [Int.mul_add] at h2
  rw [Int.add_mul, Int.mul_neg, Int.mul_neg] at h3
  have hM : I32_MAG_BOUND * I32_MAG_BOUND = PROD64_BOUND := rfl
  omega

/-- Single Q2.30 x Q2.30 product fits strictly within [-2^62, 2^62] subset of signed 64-bit. -/
theorem q230_product_no_overflow (x w : Int) (hx : inI32 x) (hw : inI32 w) :
    -PROD64_BOUND <= x * w /\ x * w <= PROD64_BOUND /\ inI64 (x * w) := by
  unfold inI32 I32_MIN I32_MAX at hx hw
  have hxb : -I32_MAG_BOUND <= x /\ x <= I32_MAG_BOUND := by
    unfold I32_MAG_BOUND
    omega
  by_cases hsign : 0 <= w
  · have hwb : w <= I32_MAG_BOUND := by unfold I32_MAG_BOUND; omega
    have hp := q230_mul_nonneg_case hxb hsign hwb
    refine And.intro hp.1 (And.intro hp.2 ?_)
    unfold inI64 I64_MIN I64_MAX PROD64_BOUND at *
    omega
  · have hw0 : w <= 0 := by omega
    have hw1 : -I32_MAG_BOUND <= w := by unfold I32_MAG_BOUND; omega
    have hp := q230_mul_nonpos_case hxb hw0 hw1
    refine And.intro hp.1 (And.intro hp.2 ?_)
    unfold inI64 I64_MIN I64_MAX PROD64_BOUND at *
    omega

/-- Inductive step for 64-word Q14.60 accumulation inside jedi_coherence_tile.v. -/
theorem tile_accum_step_no_overflow (k : Nat) (acc x w : Int)
    (hk : k < TILE_DIM)
    (hacc : -((k : Int) * PROD64_BOUND) <= acc /\ acc <= (k : Int) * PROD64_BOUND)
    (hx : inI32 x) (hw : inI32 w) :
    -(((k + 1 : Nat) : Int) * PROD64_BOUND) <= acc + x * w /\
    acc + x * w <= ((k + 1 : Nat) : Int) * PROD64_BOUND /\
    inI75 (acc + x * w) := by
  have hp := q230_product_no_overflow x w hx hw
  unfold TILE_DIM at hk
  unfold inI75 I75_MIN I75_MAX PROD64_BOUND at *
  omega

/-- Theorem 1 (`Q2_30_NoOverflow`):
    Across all 12 tiles (8 cognitive + 4 FTB = 768D), every tile Q14.60 partial inner product
    fits strictly inside signed 75-bit `dot_out_o`, the 12-tile sum `dot76` fits strictly
    inside signed 76-bit `dot76_o` with huge margin (`3*2^70 < 2^75 - 1`), and any vector
    passing `UPPER_GUARD_Q230` extracts into non-negative 32-bit signed Q2.30 without wrap. -/
theorem Q2_30_NoOverflow
    (t0 t1 t2 t3 t4 t5 t6 t7 t8 t9 t10 t11 : Int)
    (h0 : inTileDotBound t0) (h1 : inTileDotBound t1)
    (h2 : inTileDotBound t2) (h3 : inTileDotBound t3)
    (h4 : inTileDotBound t4) (h5 : inTileDotBound t5)
    (h6 : inTileDotBound t6) (h7 : inTileDotBound t7)
    (h8 : inTileDotBound t8) (h9 : inTileDotBound t9)
    (h10 : inTileDotBound t10) (h11 : inTileDotBound t11) :
    let treeEven := (t0 + t2) + (t4 + t6) + (t8 + t10)
    let treeOdd  := (t1 + t3) + (t5 + t7) + (t9 + t11)
    let dot76    := treeEven + treeOdd
    inI75 treeEven /\
    inI75 treeOdd /\
    -REDUCER_DOT_BOUND <= dot76 /\
    dot76 <= REDUCER_DOT_BOUND /\
    inI76 dot76 /\
    ((0 < dot76 /\ dot76 <= UPPER_GUARD_Q230) ->
      0 <= (dot76 + ROUND_HALF_Q30) / Q2_30_SCALE /\
      (dot76 + ROUND_HALF_Q30) / Q2_30_SCALE <= I32_MAX) := by
  unfold inTileDotBound TILE_DOT_BOUND PROD64_BOUND at *
  unfold inI75 I75_MIN I75_MAX inI76 I76_MIN I76_MAX REDUCER_DOT_BOUND TILE_DOT_BOUND PROD64_BOUND
  unfold UPPER_GUARD_Q230 ROUND_HALF_Q30 Q2_30_SCALE I32_MAX
  omega

structure Reducer12Input where
  t0  : Int
  t1  : Int
  t2  : Int
  t3  : Int
  t4  : Int
  t5  : Int
  t6  : Int
  t7  : Int
  t8  : Int
  t9  : Int
  t10 : Int
  t11 : Int

def gate1Q230Datapath : UniformGate Reducer12Input Int where
  eval := fun r =>
    ((r.t0 + r.t2) + (r.t4 + r.t6) + (r.t8 + r.t10)) +
    ((r.t1 + r.t3) + (r.t5 + r.t7) + (r.t9 + r.t11))
  pre := fun r =>
    inTileDotBound r.t0 /\ inTileDotBound r.t1 /\ inTileDotBound r.t2 /\ inTileDotBound r.t3 /\
    inTileDotBound r.t4 /\ inTileDotBound r.t5 /\ inTileDotBound r.t6 /\ inTileDotBound r.t7 /\
    inTileDotBound r.t8 /\ inTileDotBound r.t9 /\ inTileDotBound r.t10 /\ inTileDotBound r.t11
  post := fun _ dot76 =>
    inI76 dot76 /\
    ((0 < dot76 /\ dot76 <= UPPER_GUARD_Q230) ->
      0 <= (dot76 + ROUND_HALF_Q30) / Q2_30_SCALE /\
      (dot76 + ROUND_HALF_Q30) / Q2_30_SCALE <= I32_MAX)
  sound := by
    intro r hpre
    rcases hpre with ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11⟩
    have hmain := Q2_30_NoOverflow r.t0 r.t1 r.t2 r.t3 r.t4 r.t5 r.t6 r.t7 r.t8 r.t9 r.t10 r.t11
      h0 h1 h2 h3 h4 h5 h6 h7 h8 h9 h10 h11
    exact And.intro hmain.2.2.2.2.1 hmain.2.2.2.2.2

end WORMV3
