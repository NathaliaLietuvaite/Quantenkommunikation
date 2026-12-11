/-
  pqms_worm_v3/lean4/WORMV3/Gate4_FTB4DSyncBound.lean

  Theorem 4 (`FTB_4D_Sync_Bound`):
  1. Exact algebraic non-interference of the 8+4 partitioning (`512D ⊕ 256D = 768D`):
     arbitrary cognitive payloads `xCog` on `Tiles 0..7` contribute 0 perturbation
     to the `Tiles 8..11` 4D Floating-Time-Bubble (FTB) anchor inner product.
  2. Multi-Node (`M`-chip Ganglion / City-Brain) 4D `(x, y, z, τ_sync)` bounded
     pairwise discrepancy under bounded local clock jitter and spatial tolerance.
  Zero `sorry`, zero `native_decide`.
-/

import WORMV3.Spec

namespace WORMV3

theorem dotVec_zero_right : forall (n : Nat) (xs : List Int),
    xs.length = n -> dotVec xs (zeroVec n) = 0
  | 0, [], _ => rfl
  | 0, _ :: _, h => by cases h
  | _ + 1, [], h => by cases h
  | n + 1, x :: xs, h => by
      simp [List.length] at h
      simp [zeroVec, dotVec]
      exact dotVec_zero_right n xs h

theorem dotVec_append : forall (u1 u2 v1 v2 : List Int),
    u1.length = v1.length ->
    dotVec (u1 ++ u2) (v1 ++ v2) = dotVec u1 v1 + dotVec u2 v2
  | [], u2, [], v2, _ => by simp [dotVec]
  | [], _, _ :: _, _, h => by cases h
  | _ :: _, _, [], _, h => by cases h
  | x :: xs, u2, y :: ys, v2, h => by
      simp [List.length] at h
      simp [dotVec]
      have ih := dotVec_append xs u2 ys v2 h
      omega

theorem zeroVec_length : forall (n : Nat), (zeroVec n).length = n
  | 0 => rfl
  | n + 1 => by simp [zeroVec, zeroVec_length n]

structure Anchor4D where
  x       : Int
  y       : Int
  z       : Int
  tauSync : Int
  deriving Repr

def withinAnchorWindow (ref node : Anchor4D) (dPosMax dTauMax : Int) : Prop :=
  -dPosMax <= node.x - ref.x /\ node.x - ref.x <= dPosMax /\
  -dPosMax <= node.y - ref.y /\ node.y - ref.y <= dPosMax /\
  -dPosMax <= node.z - ref.z /\ node.z - ref.z <= dPosMax /\
  -dTauMax <= node.tauSync - ref.tauSync /\ node.tauSync - ref.tauSync <= dTauMax

def pairwise4DConsistent (a b : Anchor4D) (dPosBound dTauBound : Int) : Prop :=
  -dPosBound <= a.x - b.x /\ a.x - b.x <= dPosBound /\
  -dPosBound <= a.y - b.y /\ a.y - b.y <= dPosBound /\
  -dPosBound <= a.z - b.z /\ a.z - b.z <= dPosBound /\
  -dTauBound <= a.tauSync - b.tauSync /\ a.tauSync - b.tauSync <= dTauBound

/-- Theorem 4 (`FTB_4D_Sync_Bound`):
    1. Across the 8+4 (`512D` cognitive + `256D` FTB = `768D`) die partition, ANY cognitive
       vector `xCog` on `Tiles 0..7` produces exact `0` perturbation on the `Tiles 8..11`
       4D-FTB anchor evaluation (`dotVec (xCog ++ xFtb) (zeroVec 512 ++ wFtb) = dotVec xFtb wFtb`).
    2. Across any `M`-node ganglion (`nodes.length = M`, `M >= 1`, e.g., `M = 1` or `M = 4`),
       if every node passes local 4D-FTB synchronization against `refAnchor` within
       `(dPosMax, dTauMax)`, then every pair of nodes `(ni, nj)` in the ganglion maintains
       4D spatiotemporal consistency within `(2 * dPosMax, 2 * dTauMax)`. -/
theorem FTB_4D_Sync_Bound
    (xCog1 xCog2 xFtb wFtb : List Int)
    (refAnchor : Anchor4D)
    (nodes : List Anchor4D)
    (M : Nat)
    (dPosMax dTauMax : Int)
    (hcog1 : xCog1.length = COG_DIM)
    (hcog2 : xCog2.length = COG_DIM)
    (hm : nodes.length = M)
    (_hpos : 0 <= dPosMax)
    (_htau : 0 <= dTauMax)
    (hsynced : forall n : Anchor4D, n ∈ nodes -> withinAnchorWindow refAnchor n dPosMax dTauMax) :
    nodes.length = M /\
    dotVec (xCog1 ++ xFtb) (zeroVec COG_DIM ++ wFtb) = dotVec xFtb wFtb /\
    dotVec (xCog1 ++ xFtb) (zeroVec COG_DIM ++ wFtb) =
      dotVec (xCog2 ++ xFtb) (zeroVec COG_DIM ++ wFtb) /\
    (forall ni nj : Anchor4D, ni ∈ nodes -> nj ∈ nodes ->
      pairwise4DConsistent ni nj (2 * dPosMax) (2 * dTauMax)) := by
  have hzlen : (zeroVec COG_DIM).length = COG_DIM := zeroVec_length COG_DIM
  have h1 : dotVec (xCog1 ++ xFtb) (zeroVec COG_DIM ++ wFtb) = dotVec xFtb wFtb := by
    rw [dotVec_append xCog1 xFtb (zeroVec COG_DIM) wFtb (by omega)]
    rw [dotVec_zero_right COG_DIM xCog1 hcog1]
    omega
  have h2 : dotVec (xCog2 ++ xFtb) (zeroVec COG_DIM ++ wFtb) = dotVec xFtb wFtb := by
    rw [dotVec_append xCog2 xFtb (zeroVec COG_DIM) wFtb (by omega)]
    rw [dotVec_zero_right COG_DIM xCog2 hcog2]
    omega
  refine And.intro hm (And.intro h1 (And.intro (by omega) ?_))
  intro ni nj hni hnj
  have wi := hsynced ni hni
  have wj := hsynced nj hnj
  unfold withinAnchorWindow at wi wj
  unfold pairwise4DConsistent
  omega

end WORMV3
