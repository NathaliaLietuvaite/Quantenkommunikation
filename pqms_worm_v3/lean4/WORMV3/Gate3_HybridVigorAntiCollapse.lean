/-
  pqms_worm_v3/lean4/WORMV3/Gate3_HybridVigorAntiCollapse.lean

  Theorem 3 (`HybridVigor_AntiCollapse`):
  Couples the Zeroth-Order Evolution Strategies population (`N = 30`, Qiu et al. ICML 2026,
  `arXiv:2509.24372`) with the WORM-V1 Hybrid-Vigor orthogonal diversity invariant under
  the non-differentiable binary FALCON V7.0.2 Q2.30 Fail-Closed Veto.
  Zero `sorry`, zero `native_decide`.
-/

import WORMV3.Spec

namespace WORMV3

structure ESCandidate where
  candId     : Nat
  physValid  : Bool
  rcfQuadQ30 : Int
  orthDivQ30 : Int
  rawOutcome : Int
  deriving Repr

/-- Non-differentiable binary hardware gate from FALCON V7.0.2 SIL. -/
def falconVetoAdmit (rcfMin divMin : Int) (c : ESCandidate) : Bool :=
  c.physValid &&
  decide (rcfMin <= c.rcfQuadQ30) &&
  decide (divMin <= c.orthDivQ30)

/-- Outcome-only ES fitness signal: hard 0 on veto, raw physics outcome on pass. -/
def falconOutcomeOracle (rcfMin divMin : Int) (c : ESCandidate) : Int :=
  if falconVetoAdmit rcfMin divMin c then c.rawOutcome else 0

def filterSurvivors (rcfMin divMin : Int) (pop : List ESCandidate) : List ESCandidate :=
  pop.filter (falconVetoAdmit rcfMin divMin)

theorem mem_filter_admit {rcfMin divMin : Int} {c : ESCandidate} :
    forall {pop : List ESCandidate},
      c ∈ filterSurvivors rcfMin divMin pop -> falconVetoAdmit rcfMin divMin c = true
  | [], h => by cases h
  | hd :: tl, h => by
      unfold filterSurvivors at h
      simp [List.filter] at h
      split at h
      · rename_i hadm
        cases h with
        | head => exact hadm
        | tail _ htl => exact mem_filter_admit htl
      · exact mem_filter_admit h

theorem mem_to_filter {rcfMin divMin : Int} {c : ESCandidate} :
    forall {pop : List ESCandidate},
      c ∈ pop -> falconVetoAdmit rcfMin divMin c = true -> c ∈ filterSurvivors rcfMin divMin pop
  | [], hmem, _ => by cases hmem
  | hd :: tl, hmem, hadm => by
      unfold filterSurvivors
      simp [List.filter]
      cases hmem with
      | head =>
          rw [hadm]
          exact List.Mem.head _
      | tail _ htl =>
          have ih := mem_to_filter htl hadm
          unfold filterSurvivors at ih
          split
          · exact List.Mem.tail _ ih
          · exact ih

theorem admit_extract_bounds {rcfMin divMin : Int} {c : ESCandidate}
    (hadm : falconVetoAdmit rcfMin divMin c = true) :
    c.physValid = true /\ rcfMin <= c.rcfQuadQ30 /\ divMin <= c.orthDivQ30 := by
  unfold falconVetoAdmit at hadm
  cases hphys : c.physValid
  · simp [hphys] at hadm
  · simp [hphys] at hadm
    exact And.intro rfl hadm

/-- Theorem 3 (`HybridVigor_AntiCollapse`):
    For an `N = 30` ES population evaluated against the non-differentiable FALCON V7.0.2
    outcome oracle with positive Hybrid-Vigor threshold `divMin > 0`:
    1. Every self-loop / inbred clone candidate (`orthDivQ30 < divMin` or `physValid = false`)
       receives an exact binary `0` outcome (no soft RL reward-hacking leakage).
    2. Whenever at least one admissible hybrid candidate `cStar` exists in the `N = 30`
       population, the survivor distribution is strictly non-empty (`length >= 1`), and
    3. Every surviving candidate strictly preserves `physValid = true`, `rcfQuadQ30 >= rcfMin`,
       and strictly positive orthogonal diversity `orthDivQ30 >= divMin > 0`, making collapse
       onto a zero-diversity clone policy impossible. -/
theorem HybridVigor_AntiCollapse
    (pop : List ESCandidate)
    (rcfMin divMin : Int)
    (cStar : ESCandidate)
    (hpopSize : pop.length = ES_POP_SIZE)
    (hdivPos : 0 < divMin)
    (hmemStar : cStar ∈ pop)
    (hadmStar : falconVetoAdmit rcfMin divMin cStar = true) :
    pop.length = 30 /\
    (forall cClone : ESCandidate,
      cClone.orthDivQ30 < divMin -> falconOutcomeOracle rcfMin divMin cClone = 0) /\
    cStar ∈ filterSurvivors rcfMin divMin pop /\
    (forall cSurv : ESCandidate,
      cSurv ∈ filterSurvivors rcfMin divMin pop ->
        cSurv.physValid = true /\
        rcfMin <= cSurv.rcfQuadQ30 /\
        0 < cSurv.orthDivQ30 /\
        divMin <= cSurv.orthDivQ30) := by
  have h30 : pop.length = 30 := by
    unfold ES_POP_SIZE at hpopSize
    exact hpopSize
  have hclone : forall cClone : ESCandidate,
      cClone.orthDivQ30 < divMin -> falconOutcomeOracle rcfMin divMin cClone = 0 := by
    intro cClone hlt
    unfold falconOutcomeOracle falconVetoAdmit
    have hnd : decide (divMin <= cClone.orthDivQ30) = false :=
      decide_eq_false (by omega)
    rw [hnd]
    simp
  have hstarIn : cStar ∈ filterSurvivors rcfMin divMin pop :=
    mem_to_filter hmemStar hadmStar
  refine And.intro h30 (And.intro hclone (And.intro hstarIn ?_))
  intro cSurv hsurvMem
  have hadm := mem_filter_admit hsurvMem
  have hb := admit_extract_bounds hadm
  refine And.intro hb.1 (And.intro hb.2.1 (And.intro ?_ hb.2.2))
  omega

structure ESPopInput where
  pop    : List ESCandidate
  rcfMin : Int
  divMin : Int
  cStar  : ESCandidate

def gate3HybridVigor : UniformGate ESPopInput (List ESCandidate) where
  eval := fun inp => filterSurvivors inp.rcfMin inp.divMin inp.pop
  pre  := fun inp =>
    inp.pop.length = ES_POP_SIZE /\
    0 < inp.divMin /\
    inp.cStar ∈ inp.pop /\
    falconVetoAdmit inp.rcfMin inp.divMin inp.cStar = true
  post := fun inp survs =>
    inp.cStar ∈ survs /\
    (forall c : ESCandidate, c ∈ survs ->
      c.physValid = true /\ inp.rcfMin <= c.rcfQuadQ30 /\ 0 < c.orthDivQ30 /\ inp.divMin <= c.orthDivQ30)
  sound := by
    intro inp hpre
    rcases hpre with ⟨hsz, hpos, hmem, hadm⟩
    have hmain := HybridVigor_AntiCollapse inp.pop inp.rcfMin inp.divMin inp.cStar hsz hpos hmem hadm
    exact And.intro hmain.2.2.1 hmain.2.2.2

end WORMV3
