# Pass 12926 — Completion C-DM, second round: inflationary production, inflation, stability, the λ threshold, and what experiments are worth

Claude track. Script `analysis/toe_pass12926_cdm2.py`. Data `data/toe_pass12926_cdm2.json`. Test `tests/test_toe_pass12926.py`. The ledger C-DM row now reads this pass, and the ledger gains a three-model information table. Cross-track note: `CROSS_TRACK_12926_TO_E6_SERIES.md`.

**Status:**
- (1) and (4) are derivations or estimates with stated inputs.
- (2) corrects Pass 12925. This is the second correction of the C-DM reheating temperature in two passes; the earlier one, in Pass 12925, corrected Pass 12924.
- Ledger: the C-DM factors were revised under the Pass 12915 rule (b), which allows a change for new literature input (1109.2524). A : B′ is unchanged at 1.10.

## 1. Can the gravity-only carrier set λ(M) = 0? No: δλ ~ 10⁻³³

**The calculation:** the φ⁴ coefficient of the Einstein-frame one-loop potential, in prescription I with the Jordan-frame cosmological constant tuned (sympy). For a Dirac fermion, δλ = −5ξ²M⁴/(8π²M̄⁴), which is about 10⁻³³ at ξ = −1/6 and M ≈ 5×10¹⁰ GeV. Moving λ to zero near μ₀ needs about 10⁻².

**Gravitational running of λ at μ₀:** of order (μ₀/M̄)² ~ 4×10⁻¹⁶.

**Combined with Pass 12925 §5,** which found that known derivations need Higgs-coupled states:
- In C-DM, λ(M) = 0 cannot be produced by any ingredient of the model. It is a coincidence, or a selection effect such as near-criticality.
- The 1/8 trials factor is the right treatment, and it stays.

## 2. Relic abundance: inflationary production dominates (corrects Pass 12925)

**Production rule** ([Chung, Everett, Yoo, Zhou, arXiv:1109.2524](https://arxiv.org/abs/1109.2524), Eq. 28): Ωh² ~ 3 (m/10¹¹ GeV)² (T_rh/10⁹ GeV).
- It covers fermion plus antifermion and holds for H_e ≫ m > H_rh.
- The authors give it to "a factor of a few", agreeing with numerical results to a factor of 10, so we scan ×0.1 to ×10.

**Results:**

| fermion dof | M (GeV) | T_rh for Ωh² = 0.12 (GeV) | thermal share | overproduction at T_rh = 1.2×10¹³ |
|---|---|---|---|---|
| 4 | 6.9×10¹⁰ | 8.5×10⁶ – 8.5×10⁸ (central 8.5×10⁷) | 2×10⁻¹⁶ | ×10⁵ |
| 16 | 4.8×10¹⁰ | 1.7×10⁷ – 1.7×10⁹ | 10⁻¹⁵ | ×7×10⁴ |
| 64 | 3.4×10¹⁰ | 3.4×10⁷ – 3.4×10⁹ | 8×10⁻¹⁵ | ×4×10⁴ |

**Consequences:**
- **T_rh ~ 10⁸ GeV.** It must stay low because a higher T_rh overproduces dark matter.
- **Baryogenesis:** standard thermal leptogenesis (T ≳ 10⁹ GeV) is marginal-to-excluded. A non-thermal route, such as inflaton → N decay, is needed.
- **Inflation:** it still has to be high-scale, H_e ≫ M.
- **Isocurvature:** none expected. Fermion production happens at H ~ m after inflation, not from super-horizon fluctuations. This is reasoned, not computed.

## 3. Inflation (Starobinsky as the reference model)

**Method:** e-folds for k = 0.05 Mpc⁻¹, with w = 0 reheating.

**Results:**

| case | T_rh (GeV) | N | n_s | r |
|---|---|---|---|---|
| C-DM central | 8.5×10⁷ | 50.1 | 0.9601 | 0.0048 |
| instant reheating | 10¹⁵ | 55.5 | 0.9639 | 0.0039 |

**Comparison with data** ([2512.05108](https://arxiv.org/html/2512.05108v2): n_s = 0.9679 ± 0.0033 from CMB-SPA, 0.9726 ± 0.0028 adding DESI DR2):
- C-DM + Starobinsky sits 2.4σ below CMB-SPA and 4.5σ below CMB-SPA+DESI.
- C-DM's low T_rh worsens the existing Starobinsky tension by about 0.004 in n_s.
- Inflation models with larger n_s at fixed N remain allowed. The ledger charges 0.3–1.

**Tensor modes:** H_e ≳ 10M needs only r ≳ 10⁻⁵, so there is no tensor test.

## 4. Stability

A dimension-n Planck-suppressed decay operator gives Γ ~ M^(2n−7)/(8πM̄^(2n−8)). A lifetime above 10²⁷ s needs **n ≥ 9**, or an exact gauged discrete symmetry (Krauss–Wilczek), which quantum gravity is expected to respect. This is a model-building requirement, not a test.

## 5. Ledger (revised C-DM row) and information per experiment

**C-DM evidence: 0.0021–0.053.** The band widened because of the dark-matter, baryogenesis and inflation factors.
- Midpoint posterior weights are A 0.37, B′ 0.33, C-DM 0.30.
- The A : B′ odds are unchanged at 1.10.

**Expected bits per experiment, three models:**

| experiment | bits |
|---|---|
| FCC-hh top partner to ~10 TeV | 0.92 |
| broadband axion search to 1.5 meV by ~2045 | 0.85 |
| Belle II inclusive, 50 ab⁻¹ | 0.66 |
| **FCC-ee M_t inside the C-DM band** | **0.19** |
| haloscopes by ~2035 | 0.18 |

**Lesson:** FCC-ee M_t is a weak discriminator. A and B′ also place M_t in the C-DM band with probability ~0.45 under today's measurement. **C-DM is mainly tested by elimination: null results in the A- and B′-specific searches.** This is a structural weakness of C-DM, and it is stated as such.

## 6. Cross-track (other track's Tian–Yau/E6 series)

See `CROSS_TRACK_12926_TO_E6_SERIES.md`. Two points:
- their high-scale SUSY receives no constraint from the gravitational shift (Pass 12925 §6);
- a question: does their spectrum contain an SM-singlet, fermion-heavy sector at (3–7)×10¹⁰ GeV with an exact discrete symmetry? If it does, it is a ready-made C-DM carrier.

## Where C-DM stands

Every quantitative check C-DM could fail has now been run, and it fails none outright. It does carry four costs:
- a low reheating temperature, with non-thermal leptogenesis;
- n_s pressure on attractor models;
- an exact stabilising symmetry;
- λ(M) = 0 as an unexplained coincidence.

Its weakest property is testability: it shows up mainly through the absence of A's and B′'s signals.
