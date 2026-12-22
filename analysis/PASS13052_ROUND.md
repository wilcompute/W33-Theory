# Pass 13052: the decisive test fails. A non-Hermitian partner mass with the near-fixed-point structure cannot fit the data (χ² ≥ 624), so the S-hierarchy mechanism of Passes 13050–51 is excluded; the size of a rotation-breaking shape shift (ε ≈ 0.36/N) is natural for heterotic field contents

Claude track, 21 December 2026. Follows [Pass 13051](PASS13051_ROUND.md). Scripts: `research/flavour_check/nonherm.py`,
`research/flavour_check/nonherm_global.py`, `analysis/toe_pass13052.py`; data `research/flavour_check/nonherm_*.json`,
`data/toe_pass13052.json`. No new parallel commits.

## 1. Refit with the non-Hermitian S (the decisive test of Pass 13051)

The near-fixed-point mechanism forces S = Σ s_k l_k r_k† with:
- s₀ mapping a vector of the charge-degenerate (1,2) block to e₃;
- s₁ mapping e₃ into the block;
- s₂ acting within the block.

The block angles are O(1). I used the fit's tree-level mode, light C = n v′ x² M⁻¹, valid for any M. The baseline uses the same
approximation.

| fit | best χ² |
|---|---|
| Hermitian S (baseline), local and 40 global starts | **3.38** (control: the optimiser finds the minimum from random starts) |
| structured non-Hermitian S, 20 random angle draws, 4 starts each | 650 to 1e7 |
| same, 4 draws with 40 global starts each | 726, 1025, 8014, 9360 |
| same, **all four angles free** (14 parameters, 13 observables, overfitted) | **624** |

**Even with every angle free the fit fails by Δχ² ≈ 620.** The structure the rotation charges impose, where the heaviest partner pairs
the degenerate block with the third direction, is incompatible with the quark and lepton data. The running corrections omitted at tree
level cannot close a gap of this size. **The S-hierarchy mechanism of Passes 13050–51 is excluded, and with it the lepton δ prediction
tied to the hierarchy.** The hierarchy of S remains unexplained.

## 2. How large is a rotation-breaking shift of the shape?

The question remains physical: any field that breaks the rotation shifts the shape and feeds the lepton δ term. One field with a single
Z2 character pushes the shape with |∇E| = 8.68 at ω (Pass 13035). Each neutral hypermultiplet with the Z3 R twist restores it with
curvature k_p − k_3 = 23.93 (second derivatives; Pass 13036's ring values were half of these). The balance is

  **ε ≈ 0.36 / N**, with N = H₀ − T − V₀ − 3, up to an O(1) factor for the twisted multiplet.

For the E6 heterotic contents of Pass 13044, N = 21 to 318 gives ε = 1.1e−3 to 1.7e−2.

So a single rotation-breaking hypermultiplet among about 100–300 neutral ones shifts the shape by about 10⁻³. The lepton δ term is then
0.74ε ≈ (0.8 to 2.7) × 10⁻³, around its bound of 2 × 10⁻³. This is a constraint on the field content, not evidence. Any explicit rotation
breaking needs N ≳ 130 to stay below the bound. One content (N = 102) would reproduce the old hierarchy step. That is a selection among
15 contents and, after section 1, irrelevant to S.

## 3. Corrections

Pointers appended to Passes 13050 and 13051.

## Status

- **Excluded:** the near-fixed-point S hierarchy (χ² ≥ 624 with all its freedom).
- **Unexplained, again:** S (step ratio 0.973 ± 0.007 from Pass 13049).
- **New constraint:** explicit rotation breaking requires N ≳ 130 neutral hypers to respect the lepton bound.
- **Not done:** dark-dimension link, baryon asymmetry, neutrinos.

This is not a theory of everything.
