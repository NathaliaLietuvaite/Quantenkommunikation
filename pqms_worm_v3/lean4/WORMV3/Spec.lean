/-
  pqms_worm_v3/lean4/WORMV3/Spec.lean

  PQMS-ODOS-MTSC-WORM-V3 (Proof-Carrying Silicon Specification):
  Frozen FALCON V7.0.2 (12x jedi_coherence_tile + 1x jedi_central_spine Mode B @ 100 MHz)
  8+4 Partitioning Constants, Vector Operations, and Compositional Uniform Gate Contract.

  Rules:
  - 0 `sorry`, 0 `native_decide`, pure Lean 4 core only (zero external axioms).
-/

namespace WORMV3

-- =============================================================================
-- 1. Frozen FALCON V7.0.2 & WORM-V3 Constants (Bit-Exact Parity with RTL)
-- =============================================================================

def Q2_30_SCALE       : Int := 1073741824               -- 2^30
def ROUND_HALF_Q30    : Int := 536870912                -- 2^29
def I32_MIN           : Int := -2147483648              -- -2^31
def I32_MAX           : Int := 2147483647               -- 2^31 - 1
def I32_MAG_BOUND     : Int := 2147483648               -- 2^31
def PROD64_BOUND      : Int := 4611686018427387904      -- 2^62
def I64_MIN           : Int := -9223372036854775808     -- -2^63
def I64_MAX           : Int := 9223372036854775807      -- 2^63 - 1
def TILE_DOT_BOUND    : Int := 64 * PROD64_BOUND        -- 2^68
def I75_MIN           : Int := -(2 ^ 74)
def I75_MAX           : Int := (2 ^ 74) - 1
def REDUCER_DOT_BOUND : Int := 12 * TILE_DOT_BOUND      -- 12 * 2^68 = 3 * 2^70
def I76_MIN           : Int := -(2 ^ 75)
def I76_MAX           : Int := (2 ^ 75) - 1

-- 19-hex Upper Guard from rtl_v6/jedi_kagome_reducer_768d.v: 76'sh000_1001_0000_0000_0000
def UPPER_GUARD_Q230  : Int := 0x1001 * (2 ^ 48)
def RCF_QUAD_NPU_Q30  : Int := 0x1D97F62B               -- 0.68^2 in Q2.30
def RCF_QUAD_TAI_Q30  : Int := 0x3EB9F55A               -- 0.99^2 in Q2.30
def DELTA_E_TAI_MAX   : Int := 0x00A3D70A               -- 0.01 in Q2.30

-- Architecture & ES-at-Scale (arXiv:2509.24372) Structural Constants
def N_TILES           : Nat := 12
def COG_TILES         : Nat := 8
def FTB_TILES         : Nat := 4
def TILE_DIM          : Nat := 64
def COG_DIM           : Nat := COG_TILES * TILE_DIM     -- 512
def FTB_DIM           : Nat := FTB_TILES * TILE_DIM     -- 256
def TOTAL_DIM         : Nat := N_TILES * TILE_DIM       -- 768
def MODE_B_CYCLES     : Nat := 209
def ES_POP_SIZE       : Nat := 30

-- =============================================================================
-- 2. Fixed-Point Range Predicates & Reducer Model
-- =============================================================================

def inI32 (x : Int) : Prop :=
  I32_MIN <= x /\ x <= I32_MAX

def inI64 (p : Int) : Prop :=
  I64_MIN <= p /\ p <= I64_MAX

def inI75 (d : Int) : Prop :=
  I75_MIN <= d /\ d <= I75_MAX

def inI76 (s : Int) : Prop :=
  I76_MIN <= s /\ s <= I76_MAX

def inTileDotBound (d : Int) : Prop :=
  -TILE_DOT_BOUND <= d /\ d <= TILE_DOT_BOUND

def reducerGateAdmit (dot76 deltaEQ30 : Int) : Bool :=
  decide (0 < dot76) &&
  decide (dot76 <= UPPER_GUARD_Q230) &&
  decide (deltaEQ30 <= DELTA_E_TAI_MAX)

-- =============================================================================
-- 3. Integer Vector Space Primitives (Arbitrary Dimension & 512D + 256D = 768D)
-- =============================================================================

def dotVec : List Int -> List Int -> Int
  | [], _ => 0
  | _, [] => 0
  | x :: xs, y :: ys => x * y + dotVec xs ys

def addVec : List Int -> List Int -> List Int
  | [], _ => []
  | _, [] => []
  | x :: xs, y :: ys => (x + y) :: addVec xs ys

def zeroVec : Nat -> List Int
  | 0 => []
  | n + 1 => 0 :: zeroVec n

def normSqVec (v : List Int) : Int :=
  dotVec v v

-- =============================================================================
-- 4. Compositional Uniform Gate Contract (cf. arXiv:2612.11578)
-- =============================================================================

structure UniformGate (α β : Type) where
  eval  : α -> β
  pre   : α -> Prop
  post  : α -> β -> Prop
  sound : forall x : α, pre x -> post x (eval x)

def composeGates {α β γ : Type}
    (g1 : UniformGate α β)
    (g2 : UniformGate β γ)
    (hlink : forall x : α, g1.pre x -> g2.pre (g1.eval x)) :
    UniformGate α γ where
  eval := fun x => g2.eval (g1.eval x)
  pre  := g1.pre
  post := fun x z => g1.post x (g1.eval x) /\ g2.post (g1.eval x) z
  sound := by
    intro x hpre
    have h1 : g1.post x (g1.eval x) := g1.sound x hpre
    have h2pre : g2.pre (g1.eval x) := hlink x hpre
    have h2 : g2.post (g1.eval x) (g2.eval (g1.eval x)) := g2.sound (g1.eval x) h2pre
    exact And.intro h1 h2

end WORMV3
