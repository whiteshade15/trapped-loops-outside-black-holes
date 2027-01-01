# Trapped loops outside black holes

Cyrus White (whiteshade15), 2026-12-31.

A closed curve is a *trapped loop* if its length decreases to first order along every future causal direction. G. Dotti conjectured ([arXiv 2606.10910](https://arxiv.org/abs/2606.10910), Conjecture 1) that in an asymptotically flat spacetime obeying the null convergence condition, compact trapped submanifolds of every codimension ≥ 2, trapped loops included, lie inside the black hole region.

**Result.** The conjecture, as printed, is false for loops in 3+1 dimensions, already in vacuum.

1. There are vacuum spacetimes that form a black hole, have a complete future null infinity and settle to exactly Schwarzschild, and that contain a trapped loop outside the black hole region.
2. For every R > 2M there are asymptotically flat vacuum spacetimes, exactly Schwarzschild of mass M near spatial infinity, with a trapped loop of length close to 2πR in J⁻(I⁺). R/M can be as large as desired.

**Idea.** While a short pulse of gravitational waves crosses a sphere, the shear can beat the expansion: lengths shrink in one direction, grow in the other, and the area hardly changes. A closed curve along the shrinking direction is then trapped, although the sphere is not. We build the pulse so that an equator is such a curve. The spacetimes are those of the gluing construction of C. Kehle and R. Unger ([arXiv 2304.08455](https://arxiv.org/abs/2304.08455)), with another choice of the free data.

Full statement and proof: [PROOF.md](PROOF.md).

## Reserves

- The existence of the spacetimes rests on published or posted theorems whose proofs we did not check: Kehle-Unger (two papers), Czimek-Rodnianski ([arXiv 2210.09663](https://arxiv.org/abs/2210.09663)), Luk. What we prove is that their construction accepts our data and that the loop is trapped and visible from infinity.
- Weakest point: that the proofs of Kehle and Unger go through unchanged with our data, and for R > 2M.
- The metrics are C² near the loop, not C^∞. Dimensions above 3+1, stationary spacetimes and genericity are not treated. Dotti's results for Kerr-Newman and for symmetric collapse are not affected, nor is the theorem on trapped surfaces.
- Reviewed twice by one separate AI agent with its own programs ([review/](review/)), not by a human expert. The work was done with AI assistance (Claude).
- We found no earlier counterexample on 2026-12-31, nor in a wider search on 2027-01-01 (arXiv, citing papers, OpenAlex, zbMATH Open, Zenodo titles and abstracts through DataCite, GitHub, isitsolved.com page addresses, web). The full text of Zenodo files was not searched. This does not establish novelty. Closed trapped curves without a black hole were already known outside the setting of the conjecture, for instance in cylindrically symmetric fluid spacetimes that are not asymptotically flat (Senovilla, [gr-qc/0311005](https://arxiv.org/abs/gr-qc/0311005)) and in Misner space in 2+1 dimensions (Bengtsson, [arXiv 1112.5318](https://arxiv.org/abs/1112.5318)).

## Reproduce

Python 3 with sympy, numpy, scipy, from `scripts/`:

    python3 check_geometry.py   # exact check of the geometric identities, about 10 s
    python3 equator_ode.py      # numerical illustration on the equator

Lean v4.37.1 with Mathlib, from `lean/`: `lake exe cache get`, then `lake build`. It covers the sign argument, not the existence theorems (PROOF.md, section 6).

## Licence

Text CC BY 4.0, code MIT.
