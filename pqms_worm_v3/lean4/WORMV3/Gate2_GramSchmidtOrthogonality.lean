/-
  pqms_worm_v3/lean4/WORMV3/Gate2_GramSchmidtOrthogonality.lean

  Theorem 2 (`GramSchmidt_Orthogonality_Bound`):
  Preservation of basis invariants and bounded norm expansion under orthogonal
  representation updates Z_{t+1} = Z_t + ΔZ_{t+1} (cf. Buehler/MIT Nullspace Wall).
  Zero `sorry`, zero `native_decide`.
-/

import WORMV3.Spec

namespace WORMV3

theorem dotVec_comm : forall (u v : List Int), dotVec u v = dotVec v u
  | [], [] => rfl
  | [], _ :: _ => rfl
  | _ :: _, [] => rfl
  | x :: xs, y :: ys => by
      simp [dotVec]
      have ih := dotVec_comm xs ys
      have hm : x * y = y * x := Int.mul_comm x y
      omega

theorem dotVec_add_left : forall (u v w : List Int),
    u.length = v.length -> dotVec (addVec u v) w = dotVec u w + dotVec v w
  | [], [], _ => by simp [addVec, dotVec]
  | _ :: _, [], _ => by intro h; cases h
  | [], _ :: _, _ => by intro h; cases h
  | x :: xs, y :: ys, [] => by intro _; simp [addVec, dotVec]
  | x :: xs, y :: ys, z :: zs => by
      intro hlen
      simp [List.length] at hlen
      simp [addVec, dotVec]
      have ih := dotVec_add_left xs ys zs hlen
      rw [Int.add_mul]
      omega

theorem dotVec_add_right (w u v : List Int) (hlen : u.length = v.length) :
    dotVec w (addVec u v) = dotVec w u + dotVec w v := by
  rw [dotVec_comm w (addVec u v)]
  rw [dotVec_add_left u v w hlen]
  rw [dotVec_comm u w, dotVec_comm v w]

theorem addVec_length : forall (u v : List Int),
    u.length = v.length -> (addVec u v).length = u.length
  | [], [], _ => rfl
  | _ :: _, [], h => by cases h
  | [], _ :: _, h => by cases h
  | x :: xs, y :: ys, h => by
      simp [List.length] at h
      simp [addVec, addVec_length xs ys h]

theorem normSq_expand (z dz : List Int) (hlen : z.length = dz.length) :
    normSqVec (addVec z dz) = normSqVec z + 2 * dotVec z dz + normSqVec dz := by
  unfold normSqVec
  rw [dotVec_add_left z dz (addVec z dz) hlen]
  rw [dotVec_add_right z z dz hlen]
  rw [dotVec_add_right dz z dz hlen]
  have hsym : dotVec dz z = dotVec z dz := dotVec_comm dz z
  omega

/-- Theorem 2 (`GramSchmidt_Orthogonality_Bound`):
    For an orthogonal update `Z_{t+1} = Z_t + ΔZ_{t+1}` where `ΔZ_{t+1}` has bounded
    quantized inner product `|⟨Z_t, ΔZ_{t+1}⟩| <= eps` and is orthogonal to every
    retained subspace basis vector `u ∈ U_parallel` (`⟨u, ΔZ_{t+1}⟩ = 0`):
    1. Every retained projection `⟨u, Z_{t+1}⟩ = ⟨u, Z_t⟩` is preserved with 0 drift.
    2. If exact orthogonality holds (`eps = 0`), Pythagorean energy `||Z_{t+1}||^2 = ||Z_t||^2 + ||ΔZ||^2` holds exactly.
    3. Under Q2.30 quantization residual `eps >= 0`, `||Z_{t+1}||^2` stays tightly bounded within `± 2 * eps`. -/
theorem GramSchmidt_Orthogonality_Bound
    (uBasis z dz : List Int) (eps : Int)
    (hlen : z.length = dz.length)
    (_heps : 0 <= eps)
    (horthBasis : dotVec uBasis dz = 0)
    (horthQuant : -eps <= dotVec z dz /\ dotVec z dz <= eps) :
    dotVec uBasis (addVec z dz) = dotVec uBasis z /\
    normSqVec z + normSqVec dz - 2 * eps <= normSqVec (addVec z dz) /\
    normSqVec (addVec z dz) <= normSqVec z + normSqVec dz + 2 * eps := by
  have hproj : dotVec uBasis (addVec z dz) = dotVec uBasis z := by
    rw [dotVec_add_right uBasis z dz hlen]
    omega
  have hexp := normSq_expand z dz hlen
  refine And.intro hproj (And.intro ?_ ?_)
  · omega
  · omega

structure OrthUpdateInput where
  uBasis : List Int
  z      : List Int
  dz     : List Int
  eps    : Int

def gate2GramSchmidt : UniformGate OrthUpdateInput (List Int) where
  eval := fun inp => addVec inp.z inp.dz
  pre  := fun inp =>
    inp.z.length = inp.dz.length /\
    0 <= inp.eps /\
    dotVec inp.uBasis inp.dz = 0 /\
    (-inp.eps <= dotVec inp.z inp.dz /\ dotVec inp.z inp.dz <= inp.eps)
  post := fun inp zNext =>
    dotVec inp.uBasis zNext = dotVec inp.uBasis inp.z /\
    normSqVec inp.z + normSqVec inp.dz - 2 * inp.eps <= normSqVec zNext /\
    normSqVec zNext <= normSqVec inp.z + normSqVec inp.dz + 2 * inp.eps
  sound := by
    intro inp hpre
    rcases hpre with ⟨hlen, heps, hbasis, hquant⟩
    exact GramSchmidt_Orthogonality_Bound inp.uBasis inp.z inp.dz inp.eps hlen heps hbasis hquant

end WORMV3
