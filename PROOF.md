# Trapped loops outside black holes: a vacuum counterexample to Dotti's conjecture

Cyrus White (whiteshade15), 31 December 2026.
Status marks: [P] proved here; [C] cited, source read; [S] assumed or only partly read.

## 1. Statement

Conventions are those of Dotti [D]. For a compact spacelike submanifold S without boundary, H = -tr (∇_X Y)^⊥. S is *trapped* if H is timelike and future pointing everywhere on S. A *trapped loop* is the case dim S = 1. B = M \ J⁻(I⁺) is the black hole region.

**Conjecture 1 of [D]** (arXiv 2606.10910v2, 23 Dec 2026). In an asymptotically flat (n+1)-dimensional spacetime satisfying the null convergence condition ("together with other possible conditions"), every compact trapped submanifold of dimension 1 ≤ k ≤ n-1 lies in B.

**Theorem 1.** Let M > 0. There is a globally hyperbolic, one-ended asymptotically flat solution of the Einstein *vacuum* equations in 3+1 dimensions, of the type constructed by Kehle and Unger [KU, Corollary 1 with a = 0], such that
- I⁺ is complete, the black hole region B is not empty, and for all late advanced times the domain of outer communication and its horizon are exactly those of Schwarzschild of mass M;
- there is a trapped loop contained in J⁻(I⁺), hence disjoint from B.

**Theorem 2.** Let R > 2M > 0, with R/M as large as desired. There is a globally hyperbolic, one-ended asymptotically flat vacuum spacetime that is exactly Schwarzschild of mass M near spatial infinity, and that contains a trapped loop of length as close as desired to 2πR in J⁻(I⁺). (Nothing is claimed about the completeness of I⁺ or about the late future.)

So the conjecture is false for k = 1, n = 3. For n = 3 the only other case is k = 2, the classical theorem on trapped surfaces, which is not affected. "False" means: as printed, and with any extra condition that these spacetimes satisfy. The metrics are C² away from a region near the bottom sphere of the construction, in particular near the loop (regularity of [KU, Remark 4.1]); the loops are C² curves.

**Complement (stability).** H at a point of a fixed curve depends continuously on the metric and its first derivatives, and the curve is compact. So the loop stays trapped for every metric close enough in C¹ near it. No global symmetry is needed, and none is assumed.

**Idea.** On a sphere crossed by a short pulse of ingoing gravitational radiation, the outgoing shear can be much larger than the outgoing expansion, while the area of the sphere hardly changes. Lengths then shrink in one direction and grow in the other. A closed curve along the shrinking direction is trapped, although the sphere is not.

## 2. A pointwise criterion [P]

Let S be a spacelike 2-surface with future null normals e₃, e₄, g(e₃,e₄) = -2, and χ(X,Y) = g(∇_X e₄,Y), χ̲(X,Y) = g(∇_X e₃,Y).

**Lemma 1.** Let γ ⊂ S be a closed curve that is a geodesic of S, with unit tangent e. Then its mean curvature vector is
H = -½ χ(e,e) e₃ - ½ χ̲(e,e) e₄.
In particular γ is a trapped loop if and only if χ(e,e) < 0 and χ̲(e,e) < 0 along γ.

*Proof.* ∇_e e has no component tangent to S. Write ∇_e e = a e₃ + b e₄. Then -2a = g(∇_e e,e₄) = -χ(e,e), and likewise b = ½χ̲(e,e). So a = ½χ(e,e), and H = -a e₃ - b e₄ is future timelike iff a < 0 and b < 0. ∎

## 3. The pulse

We use the double null notation and the construction of [KU, Sections 2.1.3 and 3.1]. On C = [0,1]_v × S², Ω = 1, L = ∂_v = e₄, κ = tr χ, κ̲ = tr χ̲, and D is the Lie derivative along L. γ is the round unit metric, (θ,φ) polar angles. The induced metric is written g̸ = Φ² ĝ. The boost b_δ multiplies χ by δ⁻¹ and χ̲ by δ. s_{M,R} is the Schwarzschild sphere data, in the normalisation tr χ = (2/R)(1-2M/R), tr χ̲ = -2/R.

**Free data.** Let ψ ∈ C_c^∞(0,½), ψ ≥ 0, ψ not identically zero, ψ₀(v) = ψ(v), ψ₁(v) = ψ(v-½). Let β(θ) be smooth, equal to 0 for |θ-π/2| ≤ π/8 and to π/2 for |θ-π/2| ≥ π/4, and f₀ = cos β, f₁ = sin β. These are smooth functions on S² with f₀²+f₁² = 1. f₀ vanishes near the poles and f₁ vanishes near the equator. Let
- T₀ = e_θ⊗e^θ - e_φ⊗e^φ, for the γ-orthonormal polar frame, smooth away from the poles;
- T₁ = E₁⊗E¹ - E₂⊗E², for a smooth γ-orthonormal frame on the two discs where f₁ ≠ 0 (enlarged a little). Discs have such frames.

Put h = ψ₀ f₀ T₀ + ψ₁ f₁ T₁ and ĝ = γ exp(λh), 0 ≤ λ ≤ δ^{1/4}.

This h is smooth, γ-traceless, γ-symmetric, and compactly supported in 0 < v < 1. The endomorphisms h(v), h(v') commute for v, v' close, since the two terms have disjoint supports in v. Hence det ĝ = det γ, D ĝ is traceless, and
e := ⅛ ĝ^{AB}ĝ^{CD}∂_vĝ_{AC}∂_vĝ_{BD} = (λ²/8) tr((∂_v h)²) = (λ²/4)(ψ₀'² f₀² + ψ₁'² f₁²),
∫₀¹ e dv = (λ²/4) ∫ψ'² dv, *the same for every direction on the sphere.*   (1)

**Remark.** [KU] use the same form with two charts and also take f₁²+f₂² = 1. Our only change is the choice of the frames, so that the shrinking direction of the first pulse has a closed integral curve, the equator.

**Remaining data.** At v = 1: g̸ = R²γ, κ = δ(2/R)(1-2M/R), κ̲ = -2/(δR), and χ̂, χ̲̂, η, α, α̲, ω̲, Dω̲ all zero (D̲ω̲ in the notation of [KU]). This is b_δ⁻¹ of s_{M,R}. Φ solves ∂_v²Φ + eΦ = 0 backwards from v = 1.

**Proposition 3 (= [KU, Prop. 3.1] plus a trapped loop).** Let 0 ≤ M* < M, R ≥ 2M, m ≥ 0, ε > 0. For every small enough δ > 0 there is λ = λ(δ) with λ ≈ δ^{1/2} such that the null data x on C determined by the above solve the null structure and Bianchi equations and satisfy
(a) b_δ(x(1)) = s_{M,R};
(b) ‖b_δ(x(0)) - s_{M*,R}‖_{X^m} < ε;
(c) there is v* ∈ (0,½), independent of δ, such that the equator E of S_{v*} is a geodesic of (S_{v*}, g̸) and χ(e_φ,e_φ) < 0, χ̲(e_φ,e_φ) < 0 along E. Its length tends to 2πR as δ → 0.

*Proof of (a), (b).* This is the proof of [KU, Lemmas 3.2 to 3.8]. It uses of h only: smoothness, tracelessness, symmetry, the commutation above, compact support in (0,1), property (1), and ∫e₁dv > 0 with e = λ²e₁. All hold here. We recall the steps that (c) needs. Constants C, c > 0 do not depend on δ or v; ∇̸^j-derivatives of all orders are controlled in the same way.

(i) From ∂_vΦ(v) = δ(1-2M/R) + ∫_v^1 Φe and e ≤ Cλ²: |∇̸^j(Φ-R)| + |∇̸^j∂_vΦ| ≤ C(δ+λ²).
(ii) At a fixed point of the sphere, Raychaudhuri's equation ∂_vκ = -2e - ½κ² gives κ(0) = κ(1) + 2∫e + ½∫κ². One chooses λ so that κ(0) = δ(2/R)(1-2M*/R) at that point. κ(0) is continuous in λ, below the target for λ = 0 and above it for λ = δ^{1/4}, δ small, so such a λ exists. It satisfies λ²·½∫ψ'² = 4(M-M*)δ/R² - ½∫κ² with ∫κ² ≤ C(δ+λ²)², so λ ≈ δ^{1/2} (this is [KU, Lemma 3.6]). By (1), ∇̸κ(0) = O(δ²), so the choice of the point does not matter.
(iii) So, for all j and uniformly in v,
|∇̸^j(Φ-R)| + |∇̸^jκ| ≤ Cδ, |∇̸^jχ̂| ≤ Cδ^{1/2}, |∇̸^jK| ≤ C.   (2)
These are the inputs of [KU, Lemma 3.8], which gives (b).

*Proof of (c).* With Ω = 1 on C (so η̲ = -η) the null structure equations give

∂_vη + κη = div̸ χ̂ - ½∇̸κ,   (3)
∂_vκ̲ + κκ̲ = -2K - 2 div̸ η + 2|η|²,   (4)
Dχ̲̂ = (χ̂,χ̲̂)g̸ + ½κχ̲̂ - ½κ̲χ̂ - ∇̸⊗̂η + η⊗̂η.   (5)

(Script `check_geometry.py` checks (3)-(5) exactly, signs included, at one random metric. In (4) the coefficient of |η|² is 2; [KU, p. 19] prints 1, which changes nothing in the estimates.) By (2), (3) and Grönwall, |∇̸^jη| ≤ Cδ^{1/2}. By (4), κ̲ is O(1/δ), and κκ̲ = O(1), so
κ̲ = -2/(δR) + O(1) uniformly on C.   (6)
In (5) the source -½κ̲χ̂ is O(δ⁻¹·δ^{1/2}) and the others are O(δ^{1/2}); as χ̲̂(1) = 0,
|χ̲̂| ≤ Cδ^{-1/2} uniformly on C.   (7)
So for every unit vector e tangent to S_v, χ̲(e,e) ≤ -1/(δR) + C + Cδ^{-1/2} < 0 for δ small. This is the ingoing half.

*The outgoing half.* In the strip |θ-π/2| < π/8 we have f₁ = 0, f₀ = 1, so h = ψ₀(v)T₀. There e depends only on v, hence so does Φ (its data at v = 1 are constant), and
g̸ = Φ(v)² ( e^{λψ₀(v)} dθ² + e^{-λψ₀(v)} sin²θ dφ² ).   (8)
The equator θ = π/2 is fixed by the local isometry θ ↦ π-θ, so it is a geodesic of S_v. Its length is 2πΦe^{-λψ₀/2} → 2πR. Since D g̸ = 2χ,
χ(e_φ,e_φ) = ½∂_v ln g̸_φφ = ∂_vΦ/Φ - ½λψ₀'(v).   (9)
Choose v* ∈ (0,½) with ψ'(v*) > 0; it exists as ψ ≥ 0 has compact support and is not zero. By (2) and λ ≥ cδ^{1/2}, χ(e_φ,e_φ) ≤ Cδ - c'δ^{1/2} < 0 for δ small. ∎

By Lemma 1, in any C² vacuum spacetime that induces these data on a null hypersurface C, the equator of S_{v*} is a trapped loop. (The signs of χ(e,e), χ̲(e,e) do not depend on boosts.)

Numerical illustration (`equator_ode.py`, not used in the proof): with the explicit bump ψ of the script, M* = 10⁻³M, M = 1, R = 2, δ = 10⁻³: λ = 0.398 δ^{1/2}, χ(e,e) = -1.8 δ^{1/2} and χ̲(e,e) = -0.50/δ at v* = 0.068.

## 4. The spacetimes

**Gluing [C].** [KU, Theorem A] is deduced from Prop. 3.1 by applying the obstruction-free gluing theorem of Czimek and Rodnianski [CR, Theorem 2.9; KU, Theorem 5] between a sphere close to a round Minkowski sphere and the sphere x(0). The deduction uses only (a) and (b), with M* small. So with Proposition 3 in place of Prop. 3.1, for each R ≥ 2M we get C² null data on a cone segment C₋ ∪ C, from a sphere in Minkowski space to the Schwarzschild sphere of mass M and radius R, and the part C is the data of Section 3 (up to a constant boost). It contains the loop.

**Spacetime [C].** We repeat the proof of [KU, Corollary 1], which uses only these data and not the choice of h. Let {u = 0} be the outgoing cone consisting of C₋ ∪ C (v ≤ 1) and of the outgoing Schwarzschild cone from S₁ (v ≥ 1). The parts of the spacetime are: Schwarzschild for u ≤ 0, v ≥ 1; Minkowski inside the ingoing cone from the bottom sphere, u ≥ 0; a region u ≥ 0 and a region -u₀ ≤ u ≤ 0 next to C₋ ∪ C, by local existence for the characteristic problem [L], the second one solved to the past from the data on C₋ ∪ C and on the ingoing Schwarzschild cone {v = 1, u ≤ 0}; and a neighbourhood of the rest of a Cauchy surface by Cauchy stability near the bottom sphere. (The pasting follows [KU2, Prop. 3.1]; the Cauchy stability step follows [KU2, Lemma 5.1], adapted to this regularity in [KU, Section 4, Lemma 4.1].) The metric is C² near C. The spacetime is the maximal development of asymptotically flat data that are exactly Schwarzschild outside a compact set. The Cauchy surface Σ is chosen through the slab -u₀ ≤ u ≤ 0 so that it meets the points with v = v* at values u < -u₁, for some 0 < u₁ < u₀. Then the spheres S_{-s,v*} with 0 ≤ s < u₁ are in the future domain of dependence of Σ, hence in the maximal development.

- If R = 2M, {u = 0, v ≥ 1} is the Schwarzschild horizon, u < 0, v ≥ 1 is the Schwarzschild exterior, and the properties of B and I⁺ in Theorem 1 are those of [KU, Corollary 1].
- If R > 2M, the region u ≤ 0, v ≥ 1 is a part of the Schwarzschild exterior that contains a neighbourhood of spatial infinity and the part u ≤ 0 of I⁺. Nothing in the construction of the previous paragraph used R = 2M.

**The loop is in J⁻(I⁺) [P].** Let E be the equator of S_{0,v*}. Let E_s be its image under the flow of the ingoing null vector field, for the parameter u = -s, 0 < s < u₁. As the metric is C² near C, H of E_s tends uniformly to H of E, which is timelike and future. So E_s is a trapped loop for s small. Every point of E_s lies on a sphere S_{-s,v*}. The outgoing null geodesic generator of {u = -s} through this point stays in the region -u₀ ≤ u ≤ 0 until v = 1, where it reaches S_{-s,1}, which lies in the Schwarzschild exterior with area radius r > R ≥ 2M. (Along the ingoing cone v = 1, r increases to the past.) From there the outgoing radial null geodesic reaches I⁺. Hence E_s ⊂ J⁻(I⁺), and E_s ∩ B = ∅. The length of E_s is as close as desired to 2πR. ∎ (Theorems 1 and 2)

Note for Theorem 1: the loop E itself, at u = 0, is on the event horizon, so in B. It is the displacement to u < 0 that puts it outside.

## 5. What this does and does not say

- The hypotheses are more than those of the conjecture: vacuum, global hyperbolicity and, in Theorem 1, complete I⁺ and a late state exactly Schwarzschild. So the usual energy conditions, or completeness of I⁺, do not save the statement. A true version must exclude such pulses. They can have a small amplitude (λ → 0) and a small M/R, but they vary fast. Stationarity, symmetry, genericity and C^∞ smoothness are not tested by our example. The results of [D] for the Kerr-Newman family and for symmetric collapse are not affected.
- Trapped loops are therefore not, by themselves, a signature of a black hole.
- The loop is trapped only during the pulse. This does not contradict Galloway and Senovilla, because their condition, (5) of [D], fails along the outgoing generators from E: there x = χ(e_φ,e_φ) satisfies ∂_vx = -x² - α(e_φ,e_φ). If α(e_φ,e_φ) ≥ 0 held from v* on, x would stay negative, but at v = ½, where h = 0, x = κ/2 ≥ 0. (e_φ is parallel along these generators, since η_φ = 0 in the strip, and α(e_φ,e_φ) is the left side of (5) of [D] for N = e₄.) By continuity the condition also fails for E_s, s small.
- Not treated: smooth (C^∞) metrics, dimensions n ≥ 4, and loops that stay trapped after the wave has passed.

## 6. Dependencies and weakest point

- Everything rests on [KU] (published, Adv. Math. 2024) and [CR] (arXiv preprint, theorem read, proof not checked by us), on [KU2], and on [L] and the related work of Luk and Rodnianski, through [KU] and [CR] [S]. We did not check the proofs of these papers.
- Lean 4 (folder `lean/`): the algebra of Lemma 1 (given the decomposition of ∇_e e), the existence of v*, the differentiation in (9), and the two signs in Proposition 3(c), given estimates (2), (6), (7) and λ ≥ cδ^{1/2}. Not in Lean: these estimates, the geometry behind Lemma 1 and (9), the gluing theorems, the spacetimes.
- Weakest point: the claim that the proofs of [KU, Prop. 3.1, Theorem A, Corollary 1] go through with our choice of h, and for R > 2M in Corollary 1. We reproduced the estimates needed for the loop, and listed what the rest uses.
- What would change our mind: a use, in those proofs, of a property of h that ours lacks.

## References

- [D] G. Dotti, Convex foliations and trapped submanifolds, arXiv 2606.10910v2 (2026).
- [KU] C. Kehle, R. Unger, Event horizon gluing and black hole formation in vacuum: the very slowly rotating case, Adv. Math. (2024), article 109816, arXiv 2304.08455.
- [KU2] C. Kehle, R. Unger, Gravitational collapse to extremal black holes and the third law of black hole thermodynamics, J. Eur. Math. Soc. (2025), arXiv 2211.15742 (cited through [KU]) [S].
- [CR] S. Czimek, I. Rodnianski, Obstruction-free gluing for the Einstein equations, arXiv 2210.09663 (2022).
- [L] J. Luk, On the local existence for the characteristic initial value problem in general relativity, IMRN 2012 (cited through [KU]). [CR, Remark 3 after Theorem 2.9] use the well-posedness results of Luk and Rodnianski for the same step.
