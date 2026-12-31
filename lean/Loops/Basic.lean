import Mathlib

/-!
Core of "Trapped loops outside black holes" (PROOF.md, Lemma 1 and Proposition 3(c)).
Checked here: the pointwise criterion, the existence of `v*`, the formula for the logarithmic
derivative of the length, and the sign of both null second fundamental forms for small `δ`,
from the estimates (2), (6), (7) of PROOF.md taken as hypotheses.
NOT checked here: these estimates, the gluing theorems, the spacetime.
-/

open Filter Topology

namespace Loops

/-- Lemma 1. `acc = ∇_e e` lies in the span of the null normals `e₃, e₄`, `g(e₃,e₄) = -2`, and
`g(acc,e₄) = -χ`, `g(acc,e₃) = -χb`. Then `H = -acc = -χ/2 e₃ - χb/2 e₄`, and `H` is timelike and
future (negative product with the future timelike vector `e₃+e₄`) iff `χ < 0` and `χb < 0`. -/
theorem trapped_iff {V : Type*} [AddCommGroup V] [Module ℝ V] (g : LinearMap.BilinForm ℝ V)
    (e3 e4 acc : V) (chi chib a b : ℝ)
    (h33 : g e3 e3 = 0) (h44 : g e4 e4 = 0) (h34 : g e3 e4 = -2) (h43 : g e4 e3 = -2)
    (hacc : acc = a • e3 + b • e4) (h4 : g acc e4 = -chi) (h3 : g acc e3 = -chib) :
    -acc = (-(chi / 2)) • e3 + (-(chib / 2)) • e4 ∧
    ((g (-acc) (-acc) < 0 ∧ g (-acc) (e3 + e4) < 0) ↔ (chi < 0 ∧ chib < 0)) := by
  subst hacc
  simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, smul_eq_mul,
    h33, h44, h34, h43] at h4 h3
  have ha : a = chi / 2 := by linarith
  have hb : b = chib / 2 := by linarith
  subst ha hb
  refine ⟨by module, ?_⟩
  simp only [map_neg, map_add, map_smul, LinearMap.neg_apply, LinearMap.add_apply,
    LinearMap.smul_apply, smul_eq_mul, h33, h44, h34, h43]
  constructor
  · rintro ⟨h1, h2⟩
    have hp : 0 < chi * chib := by nlinarith
    have hs : chi + chib < 0 := by nlinarith
    rcases pos_and_pos_or_neg_and_neg_of_mul_pos hp with h | h
    · linarith [h.1, h.2]
    · exact h
  · rintro ⟨h1, h2⟩
    have := mul_pos_of_neg_of_neg h1 h2
    constructor <;> nlinarith

/-- Existence of `v*`: a differentiable profile that vanishes at `a` and is positive somewhere to
the right of `a` has a point of positive derivative in between. -/
theorem exists_vstar (ψ : ℝ → ℝ) (hd : Differentiable ℝ ψ) (a c : ℝ) (hac : a < c)
    (ha : ψ a = 0) (hc : 0 < ψ c) : ∃ v ∈ Set.Ioo a c, 0 < deriv ψ v := by
  obtain ⟨v, hv, h⟩ := exists_deriv_eq_slope ψ hac hd.continuous.continuousOn
    hd.differentiableOn
  refine ⟨v, hv, ?_⟩
  rw [h, ha, sub_zero]
  exact div_pos hc (sub_pos.2 hac)

/-- Formula (9): logarithmic derivative of `N = Φ exp(-λψ/2)`. -/
theorem length_deriv (Φ ψ : ℝ → ℝ) (Φ' ψ' lam v : ℝ) (hΦ : HasDerivAt Φ Φ' v)
    (hψ : HasDerivAt ψ ψ' v) (hpos : 0 < Φ v) :
    HasDerivAt (fun w => Φ w * Real.exp (-(lam * ψ w) / 2))
      ((Φ' / Φ v - lam * ψ' / 2) * (Φ v * Real.exp (-(lam * ψ v) / 2))) v := by
  have h1 : HasDerivAt (fun w => -(lam * ψ w) / 2) (-(lam * ψ') / 2) v :=
    ((hψ.const_mul lam).neg).div_const 2
  convert hΦ.mul h1.exp using 1
  field_simp
  ring

/-- Proposition 3(c), both signs. `Φ δ`, `dΦ δ` are the conformal factor and its derivative at
`v*`; `p = ψ'(v*) > 0`; hypotheses are the estimates of PROOF.md. For all small `δ > 0` both null
second fundamental forms are negative along the equator. -/
theorem both_negative (R C c p : ℝ) (hR : 0 < R) (hc : 0 < c) (hp : 0 < p)
    (Φ dΦ lam kb shb : ℝ → ℝ)
    (hΦ : ∀ᶠ δ in 𝓝[>] (0 : ℝ), R / 2 ≤ Φ δ)
    (hdΦ : ∀ᶠ δ in 𝓝[>] (0 : ℝ), |dΦ δ| ≤ C * δ)
    (hlam : ∀ᶠ δ in 𝓝[>] (0 : ℝ), c * √δ ≤ lam δ)
    (hkb : ∀ᶠ δ in 𝓝[>] (0 : ℝ), |kb δ + 2 / (δ * R)| ≤ C)
    (hshb : ∀ᶠ δ in 𝓝[>] (0 : ℝ), |shb δ| ≤ C / √δ) :
    ∀ᶠ δ in 𝓝[>] (0 : ℝ),
      dΦ δ / Φ δ - lam δ * p / 2 < 0 ∧ kb δ / 2 + shb δ < 0 := by
  have hs : Tendsto (fun δ : ℝ => √δ) (𝓝[>] 0) (𝓝 0) := by
    have := (Real.continuous_sqrt.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Set.Ioi 0))
    simpa using this
  have h1 : ∀ᶠ δ in 𝓝[>] (0 : ℝ), (2 * C / R) * √δ < c * p / 2 := by
    have := hs.const_mul (2 * C / R)
    rw [mul_zero] at this
    exact this.eventually (gt_mem_nhds (by positivity))
  have h2 : ∀ᶠ δ in 𝓝[>] (0 : ℝ), C / 2 * (√δ * √δ) + C * √δ < 1 / R := by
    have := ((hs.mul hs).const_mul (C / 2)).add (hs.const_mul C)
    simp only [mul_zero, add_zero] at this
    exact this.eventually (gt_mem_nhds (by positivity))
  filter_upwards [hΦ, hdΦ, hlam, hkb, hshb, h1, h2, self_mem_nhdsWithin] with
    δ a1 a2 a3 a4 a5 a6 a7 hδ
  have hδ : 0 < δ := hδ
  have hq : 0 < √δ := Real.sqrt_pos.2 hδ
  have hsq : √δ * √δ = δ := Real.mul_self_sqrt hδ.le
  have hΦ0 : 0 < Φ δ := lt_of_lt_of_le (by positivity) a1
  constructor
  · have hCδ : 0 ≤ C * δ := (abs_nonneg _).trans a2
    have e1 : dΦ δ / Φ δ ≤ C * δ / (R / 2) :=
      (div_le_div_of_nonneg_right ((le_abs_self _).trans a2) hΦ0.le).trans
        (div_le_div_of_nonneg_left hCδ (by positivity) a1)
    have e2 : C * δ / (R / 2) = ((2 * C / R) * √δ) * √δ := by
      rw [mul_assoc, hsq]; field_simp
    have e3 := mul_lt_mul_of_pos_right a6 hq
    have e4 := mul_le_mul_of_nonneg_right a3 hp.le
    nlinarith
  · have f1 := (abs_le.1 a4).2
    have f2 := (abs_le.1 a5).2
    have f3 : (C / 2 * (√δ * √δ) + C * √δ) / δ < 1 / R / δ := div_lt_div_of_pos_right a7 hδ
    have f4 : (C / 2 * (√δ * √δ) + C * √δ) / δ = C / 2 + C / √δ := by
      rw [add_div, hsq]
      congr 1
      · field_simp
      · rw [div_eq_div_iff hδ.ne' hq.ne', mul_assoc, hsq]
    have f5 : 1 / R / δ = (2 / (δ * R)) / 2 := by field_simp
    linarith

end Loops

#print axioms Loops.trapped_iff
#print axioms Loops.exists_vstar
#print axioms Loops.length_deriv
#print axioms Loops.both_negative
