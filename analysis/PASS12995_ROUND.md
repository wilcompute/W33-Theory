# Pass 12995 — All CP violation from one triangle: 14 settings for 18 fermion numbers, and an 8D home for the families that is stable

Claude track. Scripts: `analysis/toe_pass12995_{real,joint,nufit7,control,near,eight}.py`. Data: `data/toe_pass12995_*.json`. Test: `tests/test_toe_pass12995.py`.

## 1. The test fixed before running

**Hypothesis:** CP is broken only by the positions of the three CP² points of Pass 12994. Then every size is real, including the Majorana sizes of the neutrino partners. The neutrino sector then has 2 settings (two size ratios, with signs) for 4 numbers (three angles, splitting ratio).

**Rule set in advance:** χ² < 6 on the points of sign choice 12. **Result: 5.2, pass.** Within the quark input errors it reaches 0. Random point triples pass in 10% of cases.

## 2. Joint fit

Three points with the two patterns of Pass 12994 (equal down sizes at points 1 and 2, right angle at point 2), all sizes real: 3 + 5 + 3 + 3 = **14 settings for 18 measured numbers** (6 + 3 masses, 2 splittings, 4 + 3 mixings).

| neutrino input | sign choice 12 | 4 | 3 | 11 |
|---|---|---|---|---|
| older values (as in Pass 12994) | **χ² 3.0** / 4 | 4.2 | 22 | 14 |
| [NuFIT 7.0](https://arxiv.org/abs/2612.27390) (December 2026), smaller errors | **χ² 5.7** / 4 | 6.0 | 22 | 32 |

No charged-lepton or quark number is off by more than 1.5σ with sign choice 12. Sizes (inverse partner weights): down (507, 507, 46), up (−1.8·10⁵, −1.6·10³, 40), charged lepton (3552, −121, 31), neutrino ∝ (0.13, 0.31, −1).

Leaving out one neutrino number at a time gives s₁₂² = 0.334 ± 0.013 (0.304 measured), s₁₃² = 0.0158 ± 0.0021 (0.0224), s₂₃² = 0.490 ± 0.007 (0.480), ratio 0.0357 ± 0.0029 (0.0296). Three of these four are 2–3σ off; the errors are linear estimates.

**How surprising is it?** Same joint fit, real neutrino numbers replaced by random ones:

| random neutrino data | as good as the real data |
|---|---|
| fully random mixing, ratio 0.01–0.1 | 0 of 60 (best 1% at χ² ≈ 59) |
| **near the measured values** (s₁₂² 0.15–0.5, s₁₃² 0.005–0.05, s₂₃² 0.3–0.7, ratio 0.015–0.06) | **13 of 120 (11%)** |

With the quark-only points held fixed and the new small errors, χ² = 30, and 17% of the nearby random sets do as well. The structure prefers the observed region of neutrino mixing, but within that region the agreement is only mildly special.

## 3. Predictions (sign choice 12; sign choice 4 agrees within errors)

| quantity | value |
|---|---|
| Σm_ν | **59.4 ± 0.1 meV** (normal ordering assumed) |
| lightest mass | 0.54 ± 0.04 meV |
| m_ββ | **2.8 ± 0.1 meV** |
| δ_CP | **+14.6° ± 0.7°** if leptons are family triplets like quarks, **−14.6° (345°)** if they are antitriplets |

Errors are from the fit only; running and alternative solutions are not included. The sign of δ is tied to the sign of CP violation in quarks.

**This is in tension with data.** NuFIT 7.0 has δ = 207° (+24/−38), 3σ range 117°–406°; with the Super-Kamiokande and IceCube tables 211° and 128°–366°. The value 345° lies inside both 3σ ranges. The value 14.6° (= 374.6°) lies inside the first and outside the second. The joint T2K–NOvA 3σ range for normal ordering, [−1.38π, +0.30π] ([arXiv:2510.19888](https://arxiv.org/abs/2510.19888)), contains both. If DUNE or Hyper-Kamiokande confirm δ near 200°, the real-size version is dead.

## 4. Eight dimensions

Einstein–Maxwell theory on M₄ × CP² with flux F = fJ. In flat 4D the background needs Ric = k g with k = f².

- **Families.** A fermion of charge q (half-integer) has (q² − ¼)/2 zero modes. At q = +5/2 they form the 3 of SU(3). **At q = −5/2 the same 8D chirality gives 3 left-handed modes in the 3̄.** So Q with +5/2 and Q^c with −5/2 give exactly the Q ~ 3, Q^c ~ 3̄ that parity and the partner masses need. The Higgs is neutral, its lowest mode is constant, and the coupling is universal.
- **Stability (derived here; the original literature was not found).** Squared masses in units of k:

  | modes | m² |
  |---|---|
  | radius | 2/3 |
  | built from functions with eigenvalue λ = ⅔p(p+2) | roots of 3x³ − (9λ+8)x² + (9λ²+6λ+4)x − λ(λ−2)(3λ+4) = 0 (two roots for λ = 2); lowest 1.75 |
  | built from transverse vectors with eigenvalue μ | μ + 1 ± √(2μ+1) |
  | pure metric modes | positive, because CP² is a stable Einstein space (Koiso, quoted) |

  **No tachyon and no unfixed modulus.** Check: the same derivation on S² gives λ + ½ ± ½√(12λ+1), the form I recall for the 6D theory of Randjbar-Daemi, Salam and Strathdee. The cosmological constant is tuned to give flat space, as in 6D.
- **Anomalies.** With opposite charges for left and right multiplets, the whole 8D anomaly is (tr F_L² − tr F_R²) × X₆, checked exactly. One Green–Schwarz two-form cancels it. That field is odd under parity. Its axion-like coupling has not been studied.
- **The unwanted universal partner mass.** No symmetry can forbid it in 4D (Pass 12986). In 8D a ℤ₄ can, if it is broken only at the points: locality does the work.
- **Size.** The heaviest partner is near 1.2·10¹⁶ GeV, so 1/R must be above that. The unification scale 6·10¹⁶ GeV allows it.

**Two consequences of CP² not being a spin manifold:**
- Neutral fermions do not exist on it. So gauginos, gravitinos and the 10D fermions of heterotic strings (neutral Cartan components) are excluded: **this model is non-supersymmetric and not a heterotic compactification, on CP² or on S² × CP².**
- Every fermion must carry the flux charge, and quarks and leptons need the same |q|. Charges from B−L and hypercharge alone cannot do that (leptons get −3 times the quark flux). An extra U(1) of fermion-number type is needed, with the two-form above.

## 5. Origin of the two patterns: partly

- An energy depending only on distances between points leaves the turning angle flat. The one-loop partner energy prefers 0° or 180°: no CP violation.
- An energy that treats a point and its mirror image through point 2 alike, and is convex in the overlap, has its minimum at exactly **90°**. This would break CP spontaneously. An actual ℤ₂ orbifold would remove one or two families, so the symmetry must be a property of the potential only. Its origin is open.
- Equal down sizes: no mechanism found.
- **No third pattern is claimed.** The remaining shape numbers are θ₂₃ = 12.2° ± 0.5° and f = 0.677 ± 0.011. θ₂₃ = θ₁₂/2 is allowed, but simple values are dense at this precision.

## 6. Two qutrits

If a family is one qutrit, the three points could be one state hit by two Pauli operators. **They are not:** the best such triple misses an overlap by 0.06 (commuting operators) or 0.37 (non-commuting). Nearly parallel points cannot come from non-commuting shifts. As a two-qutrit state, the universal coupling Q_i X̄_i is the maximally entangled (singlet) state and each point contributes a product state. This is a restatement, not a result about W(3,3).

## 7. Status

Derived given the model: universal coupling, three families from one flux number, stability, anomaly cancellation. Fitted: 14 numbers. Not explained: the sizes, the equal pair, the light Higgs, the vacuum energy. 4D gravity comes from the 8D Einstein term, and its quantum completion is open.
