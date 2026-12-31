# Referee report on PROOF.md (md5 f0eb7c20…), 31 December 2026

**Verdict.** No blocking error found. The counterexample stands, conditional on the cited theorems [KU], [CR], [L], whose proofs were not re-derived. One statement about [KU] is false and must be removed (N1). The other points are wording, overclaims or missing sentences.

## A. Blocking errors
None found.

## B. Non-blocking errors, with corrections

**N1. False claim about [KU] (section 3, Remark).** PROOF says "As printed they take f₁+f₂ = 1 … repaired by changing the normalisation". The PDF (p. 15, proof of Lemma 3.1) prints **f₁²+f₂² = 1**. The text extraction dropped the superscripts. There is nothing to repair. Replace the last two sentences by: "They take f₁²+f₂² = 1, as we do. Our only change is the choice of the frames, so that …".

**N2. Lemma 1, last line of the proof has the wrong sign as written.** With a = ½χ(e,e), b = ½χ̲(e,e), the vector a e₃+b e₄ is ∇_e e, not H. Replace by: "Hence a = ½χ(e,e), b = ½χ̲(e,e) and H = -a e₃ - b e₄, which is future timelike iff a < 0 and b < 0." The statement of the lemma is right.

**N3. "The metrics are C²" (section 1) is too strong.** [KU, Remark 4.1]: g is C² away from the "Cauchy stability" region; there it may fail to be C² and is only known to have the regularity of H^{7/2-}×H^{5/2-} data. Replace by: "The metrics have the regularity of [KU]: C² away from the region called 'Cauchy stability' there, in particular near the loop." Same limit for "C² vacuum" in any abstract.

**N4. "A true version must exclude strong radiation" (section 5) is unproved and misleading.** By Theorem 2, M/R is as small as desired, and the amplitude λ tends to 0. What is large is the v-derivative of the shear relative to 1/R, not the energy. Replace by: "A true version must exclude such pulses, which can have small amplitude and M/R small but vary fast; stationarity, for example, does so."

**N5. "Condition (5) of [D] fails" (section 5) is asserted without proof.** It is true for E and has a short proof; add it. On the equator χ is diagonal, so with x = χ(e_φ,e_φ), ∂_v x = -x² - α(e_φ,e_φ). For one-dimensional P, condition (5) along the e₄ geodesic is α(e_φ,e_φ) ≥ 0 (the η̲ e₄ term in ∇_{e₄}e_φ does not change R(L,·,L,·)). If it held from v* on, x would stay ≤ x(v*) < 0. But after the pulse, at v = ½, x = ½κ ≥ 0. So (5) fails along that generator, hence for E_s by continuity of α from the side u ≤ 0. Otherwise write "need not hold".

**N6. "No energy condition and no censorship hypothesis can save the statement".** Correct for energy conditions, for completeness of I⁺ and for predictability of these solutions. It does not cover a genericity or C^∞ hypothesis, which "other possible conditions" could mean. Add: "This refutes the conjecture as printed and with any extra condition that these spacetimes satisfy. Smoothness, genericity, symmetry and stationarity are not covered." Same caveat after "So the conjecture is false for k = 1, n = 3".

**N7. Missing sentence: the loop lies in the development of the data.** Add in section 4: "Choose the Cauchy surface Σ through the slab -u₀ < u < 0, meeting v = v* at u < -u₁ < 0. For s < u₁, E_s lies to the future of Σ and in its domain of dependence, so it is in the maximal development." Σ of [KU] can be so chosen (it runs outward with v increasing and u decreasing).

**N8. Missing citation.** The proof of [KU, Corollary 1] refers to C. Kehle, R. Unger, arXiv 2211.15742, Proposition 3.1 and Lemma 5.1. Add it to the references and to section 6. Give [KU] as Adv. Math. (2024), 109816. [CR, Remark 3 to Thm 2.9] rests on Luk-Rodnianski for the evolution of the C₋ part; mention it beside [L].

**N9. "None is present globally" (Complement).** Not shown. Write "none is assumed".

**N10. Equation (4) differs from the display in [KU, p. 19]**, which has |η|² where PROOF has 2|η|². PROOF is right (Ricci computation below; also [KU, (A.15)+(A.19)]). Say so in a footnote, or a reader will take it for an error.

**N11. Numerical illustration.** ψ is not stated, and "-56 δ" hides the scaling. Write "χ(e,e) = -56 δ = -1.8 δ^{1/2}" and give ψ and M* of the script.

**N12. (ii), wording.** "the left side is continuous in λ": both sides depend on λ. Write "κ(0) is continuous in λ, is below the target at λ = 0 and above it at λ = δ^{1/4}". The lower bound on λ is right: λ² ≪ δ would make the right side ≈ 4(M-M*)δ/R².

**Optional simplifications.** (a) For the loop, (6) and (7) are needed only in the strip, where everything is axisymmetric. (b) E_s lies in u ≤ 0, so only the one-sided regularity of the slab solution is used; the C² matching across u = 0 is not.

## C. Points checked

| # | Point | Result, method |
|---|---|---|
| 1 | Conjecture, sign of trapped | Read in v2: "asymptotically flat … null convergence condition (together with other possible conditions)", T_k ⊆ B, k = 1..n-1. H = -tr(∇)^⊥, future timelike. Matches. |
| 2 | Lemma 1 | True. By hand, and by Christoffel symbols of a 4-metric (`verif_ricci.py`): H^u = -χ(e,e)/2, H^v = -χ̲(e,e)/2. |
| 3 | Properties of h | See list below. All hold. |
| 4 | (3)-(5) | Re-derived from Ricci = 0: (3) = -R_vθ, (4) = trace of R_AB, (5) = ½ tracefree part, exactly, for a general axisymmetric diagonal sphere metric (enough for the strip). ω̲ drops out. By hand from [KU, (A.9),(A.15),(A.17),(A.19),(A.20)] in general. |
| 4 | (1),(2),(6),(7), λ | By hand, uniform in v: κ = O(δ) on all of [0,1], so κκ̲ = O(1); source of (5) is O(δ^{-1/2}). Numerically, over δ = 10⁻²…10⁻⁶ and R/M = 2, 3, 20, 200: sup|η|/δ^{1/2}, sup|κ̲+2/(δR)|, δ^{1/2} sup|χ̲̂|, supκ/δ are constant to 1 %. |
| 5 | (8), (9), directions, boost | Right. e₄ = ∂_v is outgoing, e₃ ingoing; the radiation crossing C is ingoing. T₀ shrinks e_φ when ψ' > 0. Signs are boost invariant. |
| 5 | Trapping | Own integration with another ψ and M* = 0.01: trapped in all 16 cases. M=1, R=2, δ=10⁻³: χ(e,e) = -1.74 δ^{1/2}, χ̲(e,e) = -0.501/δ, length 0.998·2πR. |
| 6 | Theorem A | Uses only (a), (b), and x_high(0) = 0, true as h = 0 near v = 0. Holds for every R > 0. |
| 6 | Corollary 1, R > 2M | The pasting ([KU22, Prop. 3.1]) and Lemma 5.1 do not use R = 2M. [L, Thm 2] gives existence along the whole length of the cone (0 ≤ u ≤ ε, full v range), so the slab reaches v = 1. The region u ≤ 0, v ≥ 1 contains i⁰ and part of I⁺. |
| 7 | Displaced loop | Right: H uses g and ∂g only, both continuous up to u = 0. |
| 8 | R = 2M | On v = 1, u < 0, r > 2M; the generator of {u = -s} enters the Schwarzschild exterior and reaches I⁺. E itself (u = 0) is in B, as stated. |
| 9 | Excluding conditions | None in the text of [D]. The conclusion says "canonical black hole spacetime" without defining it. For R = 2M all of I⁺ is that of Schwarzschild, so no usual definition of asymptotic flatness fails there. See N6. |
| 10 | Sections 5-6, remark | See N1, N4, N5, N6, N8. |

**Uses of h in [KU, 3.1-3.8].** 3.1: smooth, traceless, symmetric after lowering, h(v) and h(v') commute for v, v' close, h(1) = 0. 3.2: ∫e dv independent of angle; ∇̸^j e = O(λ²). 3.3, 3.5: only the bound on e. 3.4, 3.6: ∫e₁ > 0 at θ₀. 3.7: again 3.2. 3.8: ∇̸^j χ̂ = O(λ); h = 0 near v = 0, for χ̂(0) = α(0) = 0 and K(0) = R⁻² + O(δ). No lemma uses the charts, the poles, or which pulse comes first.
*Smoothness of ours:* f₀T₀ vanishes identically for |θ-π/2| ≥ π/4, so the polar frame is never used at a pole; f₁T₁ vanishes for |θ-π/2| ≤ π/8 and each remaining cap is a disc, so a smooth frame exists; β is locally constant where |θ-π/2| is not smooth. |T₀|² = |T₁|² = 2 and disjoint v-supports give (1). [KU] normalise |h_i| = 1, hence λ²/8 there and λ²/4 here: consistent.

## D. Not verified
- The proofs of [CR, Thm 2.9], [L], [KU22, Lemma 5.1], and the low-regularity Cauchy theory. Only statements and their use were read.
- Lemma 3.8 of [KU] beyond the terms κ, κ̲, χ̲̂, η, K (the β, ρ, σ, β̲, α̲, ω̲ terms were read, not recomputed).
- The spacetime off C was not evolved numerically; the displacement to u < 0 rests on continuity.
- The Lean files, added during this review, were not examined.
- arXiv search is brief. The volume number of [KU] was not confirmed.

## E. Prior work
arXiv (all entries with "trapped loops", "trapped curves", "trapped submanifolds"), web and GitHub: no published counterexample found, and no statement that gravitational waves produce trapped loops outside black holes. Nearest: Daín-Dotti, arXiv 2606.05453 (in vacuum the curvature condition holds for all planes only in the surface case or for flat space), which is consistent with N5. This is absence of evidence from a short search, not proof of novelty.

## F. Files
`verif_ricci.py` (symbolic, 5 s; writes `odes.txt`), `verif_bande.py` (3 s, reads `odes.txt`). Written before reading `scripts/`, which were then run: both pass. PROOF.md and scripts/ were not changed.

---

# Second pass (PROOF.md md5 904c2fd2…, against PROOF-avant-relecture.md)

**Result.** N1 to N12 are all applied, and correctly. No blocking error. Four small text corrections remain (S1 to S4).

## (a) The corrections
- **N1-N4, N6, N8-N12:** correct as now written. "[KU2] J. Eur. Math. Soc. (2025)" is right (doi 10.4171/JEMS/1591).
- **N5, Galloway-Senovilla: correct.** Checked with Christoffel and Riemann symbols (`verif_alpha.py`), with an arbitrary shift, so η_φ ≠ 0 allowed:
  - ∇_{e₄}e₄ = 0 on C, so the generators are affine geodesics.
  - ∇_{e₄}e_φ = -η_φ e₄. In the strip η_φ = 0: the φ-component of (3) is homogeneous there and η(1) = 0. So e_φ **is** parallel. Even if η_φ were not 0, the e₄ term would not change R(e₄,·,e₄,·).
  - In Dotti's convention (R_ac = g^{bd}R_abcd, his eq. (6)), R_abcd N^a N^c P^bd with N = e₄, P = e_φ⊗e_φ equals α(e_φ,e_φ) = -∂_v x - x² exactly. The sign is right.
  - x(v*) < 0 and α ≥ 0 give ∂_v x ≤ 0, so x stays negative; at v = ½, x = κ/2 ≥ κ(1)/2 ≥ 0. Contradiction, so α(e_φ,e_φ) < 0 somewhere on (v*, ½).
- **N7, Cauchy surface: correct.** A spacelike Σ in the slab is a graph u = σ(v) with σ decreasing outward, so u < -u₁ at v = v* is compatible with passing near the bottom sphere. The points with u = -s > -u₁ are then to its future.

## (b) Lean
Source read, not rebuilt. No `sorry`, `axiom` or `native_decide` in the file.
- `trapped_iff`: the algebra of Lemma 1. The decomposition of ∇_e e and g(∇_e e,e₄) = -χ(e,e) are hypotheses. "Future timelike" is g(H,H) < 0 and g(H,e₃+e₄) < 0: right.
- `exists_vstar`: matches, with a = 0 and c in (0,½) such that ψ(c) > 0.
- `length_deriv`: the calculus in (9). The step χ(e_φ,e_φ) = ½∂_v ln g̸_φφ is not in Lean.
- `both_negative`: matches the end of 3(c). Hypotheses are consistent and not vacuous. It also assumes λ ≥ cδ^{1/2}, which comes from step (ii), not from (2), (6), (7).
- Section 6 is honest about what is missing, but slightly generous on two items: see S1.

## (c) Remaining corrections (none blocking)
- **S1, section 6, Lean item.** Replace by: "Lean 4 (folder `lean/`): the algebra of Lemma 1 (given the decomposition of ∇_e e), the existence of v*, the differentiation in (9), and the two signs in Proposition 3(c), given estimates (2), (6), (7) and λ ≥ cδ^{1/2}. Not in Lean: these estimates, the geometry behind Lemma 1 and (9), the gluing theorems, the spacetimes."
- **S2, section 4.** "(The first steps are [KU2, Prop. 3.1 and Lemma 5.1] …)" is inexact: Lemma 5.1 is the last step, and [KU] adapt it to low regularity. Replace by: "(The pasting follows [KU2, Prop. 3.1]; the Cauchy stability step follows [KU2, Lemma 5.1], adapted to this regularity in [KU, Section 4, Lemma 4.1].)"
- **S3, section 5, Galloway-Senovilla.** Add: "(e_φ is parallel along these generators, since η_φ = 0 in the strip, and α(e_φ,e_φ) is the left side of (5) for N = e₄.) By continuity (5) also fails for E_s, s small." The published loop is E_s, not E.
- **S4, section 6, first item.** Add [KU2] and Luk-Rodnianski to the list of dependencies. ETAT.md still says the review is pending.

**Blocking publication:** nothing found on the mathematical side. The result must be presented as conditional on [CR] (unrefereed as far as we know) and on [KU], [KU2], [L]. The limits of section D above still hold: those proofs were not re-derived. A reading by a specialist in characteristic gluing is advisable, but it is not a correction.
