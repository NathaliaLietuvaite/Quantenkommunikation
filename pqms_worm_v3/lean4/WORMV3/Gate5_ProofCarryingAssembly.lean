/-
  pqms_worm_v3/lean4/WORMV3/Gate5_ProofCarryingAssembly.lean

  Theorem 5 (`ProofCarrying_Assembly`):
  Compositional assembly of the four Uniform Gate invariants (`Spec.lean`):
  1. `Q2_30_NoOverflow` (768D fixed-point & 19-hex Upper-Guard safety),
  2. `GramSchmidt_Orthogonality_Bound` (basis preservation under Z_t ⊕ ΔZ_{t+1}),
  3. `HybridVigor_AntiCollapse` (ES N=30 diversity invariant under binary FALCON veto),
  4. `FTB_4D_Sync_Bound` (8+4 non-interference & M-node 4D spatiotemporal coherence).
  Zero `sorry`, zero `native_decide`.
-/

import WORMV3.Spec
import WORMV3.Gate1_Q230NoOverflow
import WORMV3.Gate2_GramSchmidtOrthogonality
import WORMV3.Gate3_HybridVigorAntiCollapse
import WORMV3.Gate4_FTB4DSyncBound

namespace WORMV3

structure FTB4DInput where
  xCog1     : List Int
  xCog2     : List Int
  xFtb      : List Int
  wFtb      : List Int
  refAnchor : Anchor4D
  nodes     : List Anchor4D
  numNodes  : Nat
  dPosMax   : Int
  dTauMax   : Int

def gate4FTB4D : UniformGate FTB4DInput Int where
  eval := fun inp => dotVec (inp.xCog1 ++ inp.xFtb) (zeroVec COG_DIM ++ inp.wFtb)
  pre  := fun inp =>
    inp.xCog1.length = COG_DIM /\
    inp.xCog2.length = COG_DIM /\
    inp.nodes.length = inp.numNodes /\
    0 <= inp.dPosMax /\
    0 <= inp.dTauMax /\
    (forall n : Anchor4D, n ∈ inp.nodes ->
      withinAnchorWindow inp.refAnchor n inp.dPosMax inp.dTauMax)
  post := fun inp ftbDot =>
    ftbDot = dotVec inp.xFtb inp.wFtb /\
    ftbDot = dotVec (inp.xCog2 ++ inp.xFtb) (zeroVec COG_DIM ++ inp.wFtb) /\
    (forall ni nj : Anchor4D, ni ∈ inp.nodes -> nj ∈ inp.nodes ->
      pairwise4DConsistent ni nj (2 * inp.dPosMax) (2 * inp.dTauMax))
  sound := by
    intro inp hpre
    rcases hpre with ⟨hc1, hc2, hm, hp, ht, hsync⟩
    have h4 := FTB_4D_Sync_Bound inp.xCog1 inp.xCog2 inp.xFtb inp.wFtb
      inp.refAnchor inp.nodes inp.numNodes inp.dPosMax inp.dTauMax
      hc1 hc2 hm hp ht hsync
    exact And.intro h4.2.1 (And.intro h4.2.2.1 h4.2.2.2)

structure WORMV3BundleInput where
  g1 : Reducer12Input
  g2 : OrthUpdateInput
  g3 : ESPopInput
  g4 : FTB4DInput

structure WORMV3BundleOutput where
  dot76     : Int
  zNext     : List Int
  survivors : List ESCandidate
  ftbAnchor : Int

def gate5SystemAssembly : UniformGate WORMV3BundleInput WORMV3BundleOutput where
  eval := fun b => {
    dot76     := gate1Q230Datapath.eval b.g1
    zNext     := gate2GramSchmidt.eval b.g2
    survivors := gate3HybridVigor.eval b.g3
    ftbAnchor := gate4FTB4D.eval b.g4
  }
  pre := fun b =>
    gate1Q230Datapath.pre b.g1 /\
    gate2GramSchmidt.pre b.g2 /\
    gate3HybridVigor.pre b.g3 /\
    gate4FTB4D.pre b.g4
  post := fun b out =>
    gate1Q230Datapath.post b.g1 out.dot76 /\
    gate2GramSchmidt.post b.g2 out.zNext /\
    gate3HybridVigor.post b.g3 out.survivors /\
    gate4FTB4D.post b.g4 out.ftbAnchor
  sound := by
    intro b hpre
    rcases hpre with ⟨hp1, hp2, hp3, hp4⟩
    exact And.intro (gate1Q230Datapath.sound b.g1 hp1)
      (And.intro (gate2GramSchmidt.sound b.g2 hp2)
        (And.intro (gate3HybridVigor.sound b.g3 hp3)
                   (gate4FTB4D.sound b.g4 hp4)))

/-- Theorem 5 (`ProofCarrying_Assembly`):
    End-to-end compositional soundness of the WORM-V3 Proof-Carrying Silicon architecture,
    linking `Spec.lean` with all four verified sub-gate invariants (`Gate 1..4`) and sequential
    `UniformGate` composition (`composeGates`). -/
theorem ProofCarrying_Assembly
    (bundle : WORMV3BundleInput)
    (hpre1 : gate1Q230Datapath.pre bundle.g1)
    (hpre2 : gate2GramSchmidt.pre bundle.g2)
    (hpre3 : gate3HybridVigor.pre bundle.g3)
    (hpre4 : gate4FTB4D.pre bundle.g4) :
    let out := gate5SystemAssembly.eval bundle
    inI76 out.dot76 /\
    ((0 < out.dot76 /\ out.dot76 <= UPPER_GUARD_Q230) ->
      0 <= (out.dot76 + ROUND_HALF_Q30) / Q2_30_SCALE /\
      (out.dot76 + ROUND_HALF_Q30) / Q2_30_SCALE <= I32_MAX) /\
    dotVec bundle.g2.uBasis out.zNext = dotVec bundle.g2.uBasis bundle.g2.z /\
    normSqVec bundle.g2.z + normSqVec bundle.g2.dz - 2 * bundle.g2.eps <= normSqVec out.zNext /\
    normSqVec out.zNext <= normSqVec bundle.g2.z + normSqVec bundle.g2.dz + 2 * bundle.g2.eps /\
    bundle.g3.cStar ∈ out.survivors /\
    (forall c : ESCandidate, c ∈ out.survivors ->
      c.physValid = true /\ bundle.g3.rcfMin <= c.rcfQuadQ30 /\
      0 < c.orthDivQ30 /\ bundle.g3.divMin <= c.orthDivQ30) /\
    out.ftbAnchor = dotVec bundle.g4.xFtb bundle.g4.wFtb /\
    out.ftbAnchor = dotVec (bundle.g4.xCog2 ++ bundle.g4.xFtb) (zeroVec COG_DIM ++ bundle.g4.wFtb) /\
    (forall ni nj : Anchor4D, ni ∈ bundle.g4.nodes -> nj ∈ bundle.g4.nodes ->
      pairwise4DConsistent ni nj (2 * bundle.g4.dPosMax) (2 * bundle.g4.dTauMax)) := by
  have hsound := gate5SystemAssembly.sound bundle (And.intro hpre1 (And.intro hpre2 (And.intro hpre3 hpre4)))
  rcases hsound with ⟨⟨h1a, h1b⟩, ⟨h2a, h2b, h2c⟩, ⟨h3a, h3b⟩, ⟨h4a, h4b, h4c⟩⟩
  exact ⟨h1a, h1b, h2a, h2b, h2c, h3a, h3b, h4a, h4b, h4c⟩

end WORMV3
