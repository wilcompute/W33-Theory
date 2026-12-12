# Pass 12905: the hybrid's 54 cubic coupling hits a Landau pole below M_Pl unless κ < 0.51, so only 11–13% of its earlier coupling prior is perturbative, and those vacua unify 37–41% of the time (F ≈ 0.27–0.30); the orbifold doublet–triplet threshold pushes them the wrong way (F ≈ 0.24); a computed short-distance factor (A_S ≈ 2.5–2.6) reproduces the review normalisation and puts hybrid e⁺π⁰ at ≥ 4×10³⁶ yr; no Z_M × Z_N (gcd > 1, ≤ 12) rescues Dimopoulos–Wilczek splitting

Claude track. Follows Pass 12904. **Not a theory of everything.**
- Scripts: `analysis/toe_pass12905_hybrid.py` (≈5 s) and `analysis/toe_pass12905_zmzn.py` (≈4 min).
- Certificates: `data/toe_pass12905_hybrid.json` and `data/toe_pass12905_zmzn.json`.
- Tests: `tests/test_toe_pass12905.py`, 5 tests passing, plus 12904's 5.
- Cross-track note: `CROSS_TRACK_12905_650_COUPLINGS_REQUEST.md`.

## (1) Are the hybrid's couplings perturbative up to M_Pl?
**Method:**
- **RGEs:** one-loop SUSY running above the heavy scale (Martin–Vaughn): γ_R = (p_R/2 − 2g²C(R))/16π², with β_λ = λ(2γ₄₅ + γ₅₄) and β_κ = 3κγ₅₄.
- **Coupling sums:** these come from the Pass 12904 tensors (computed): **p₄₅ = 19.2λ², p₅₄ = 8λ² + 100.8κ²** per component. Each is constant on its irrep, with no cross term.
- **Gauge running:** SO(10) above M_GUT with b = +7.
- **Criterion:** the largest anomalous dimension must stay below 1/2 up to the cutoff.

| cutoff | κ limit (λ = 0.3) | λ limit (κ = 0.1) | perturbative share of the 600 vacua | \|δ\| < 0.5 among them (Goldstones light / heavy) |
|---|---|---|---|---|
| M_Pl | **0.51** | 1.25 | 68 (11%) | **38% / 37%** |
| 10 M_heavy | 0.57 | 1.41 | 80 (13%) | 41% / 40% |
| (none: Pass 12904, couplings ≤ 1) | — | — | 125 | 51% / 53% |

**Reading:**
- **The cubic tr S³ of the 54 is strongly coupled.** Its coupling sum is 100.8κ², so κ = 1 already hits a Landau pole within one e-fold.
- **Most of the old prior was non-perturbative.** The 12902 prior (κ up to 3) was 87–89% non-perturbative, and Pass 12904's "couplings ≤ 1" cut was not strict enough.
- **The honest figure:** with perturbative couplings, the pseudo-Goldstone hybrid unifies in **37–41%** of vacua.

## (2) The orbifold doublet–triplet threshold on the 4D vacuum
**Method.** Pass 12904 closed 4D Dimopoulos–Wilczek splitting, so the orbifold of Passes 12729–12731 is the remaining route. Its literature threshold shifts δ by −(6/7) ln(ΛR)/2π, and the consistent window is ΛR ≈ 10–14 (Goldstone protection needs ΛR ≥ 9.8).

**Assumption (model-dependent):** the 45 + 54 + 16 + 16̄ sector sits where SO(10) is intact, and the bulk only splits the Higgs multiplets.

| ΛR | shift | perturbative vacua with \|δ\| < 0.5 |
|---|---|---|
| — | 0 | 38% / 37% |
| 10 | −0.31 | 32% / 32% |
| 14 | −0.36 | 34% / 34% |
| 100 | −0.63 | 24% / 24% |

- **Why it hurts here:** the orbifold threshold was introduced to cancel the +0.26 of the original hybrid reference. The perturbative 4D vacua already have median δ = +0.02, so the always-negative orbifold shift moves them away from zero.
- **The two pieces do not compound:** each fixes unification on its own, and together they cost about 5 points of success.

## (3) Proton decay with a computed short-distance factor
**Method:**
- **A_S:** computed as exp ∫ Σ γᵢαᵢ/4π d ln μ from M_Z to M_X with the hybrid's own running: SM + Q + U (1.74 TeV) up to M_SS = 8.4×10⁹ GeV, then MSSM + Q + U.
- **Anomalous dimensions:** γ_SM = (11/10 | 23/10, 9/2, 4), and γ_SUSY = (11/15 | 23/15, 3, 8/3), the MSSM literature exponents 4/9, −3/2, −1/18.
- **Control:** pure SM running to 10¹⁵ GeV gives A_S = 2.37/2.24 in both the closed form and the integral, reproducing the SM exponents 2/7, 27/38 and −11/82.
- **Hadronic input:** A_L = 1.25, with lattice W₀ and its errors from 2111.01608.

**Results:**
- **Hybrid A_S** at M_X = 4.1×10¹⁶: 2.64 (e^c-type) and 2.48 (e-type). Using SM anomalous dimensions throughout would give 3.10/2.86 instead.
- **Cross-check on the running:** the hybrid's own α⁻¹(M_X) = 23.5, 24.2, 24.0, consistent with the α_G⁻¹ = 23.16 used in the threshold work.
- **SU(5)-limit normalisation:** τ(e⁺π⁰) = **1.3×10³⁵ yr** at M_X = 10¹⁶ GeV. This independently confirms the review value 1×10³⁵ ([2202.01404](https://arxiv.org/pdf/2202.01404)) behind Pass 12904's erratum. The old 12717 normalisation was too short by a factor of about 9.6, so Pass 12904's adopted 6.25 was conservative, as intended.

**Hybrid, all 400 stored Pass 12902 vacua:**

| | value |
|---|---|
| shortest τ(e⁺π⁰) among unifying vacua | **5.8×10³⁶ yr** (lattice W₀ band 3.9–9.6×10³⁶) |
| … with couplings ≤ 1 | 7.9×10³⁶ yr |
| median | 1.4×10³⁸ yr |
| below Super-K (2.4×10³⁴), all vacua | 1.2% (all non-unifying) |
| inside Hyper-K's 10-year reach (7.8×10³⁴) | 2.0% (all non-unifying) |

**The hybrid's dimension-6 proton decay lies 50–120× beyond Hyper-K.**

## (4) The unification factor and the evidence
| realisation | F(σ = 0.3) |
|---|---|
| 4D, perturbative to M_Pl | **0.27** |
| 4D, perturbative to 10 M_heavy | 0.30 |
| 4D + orbifold, ΛR = 10–14 | 0.23–0.24 |

**Evidence update:**
- **Hybrid:** at W = 15 GeV its evidence before the unification factor is 0.004–0.006 (Pass 12744), which becomes **0.0009–0.0018**.
- **Comparison with Pass 12903:** the earlier 0.0009–0.0034 used F = 0.21–0.57 over priors that were mostly non-perturbative.
- **The others:** B′ (0.055) and A (0.025–0.039) are unchanged, and so is the ranking.

## (5) Non-cyclic discrete symmetries for Dimopoulos–Wilczek splitting
**Search space.** All 32 groups Z_M × Z_N with gcd(M, N) > 1 and M ≤ N ≤ 12, under the conditions of Pass 12904. These include Z₃ × Z₃, the abelianisation of Δ(27), which therefore covers Δ(27) whenever every field sits in a one-dimensional representation.

| | count |
|---|---|
| assignments passing all non-quality conditions | 327,528 |
| … reaching harmful dimension ≥ 11 without X insertions (control) | 27,744 (max 12) |
| … with X insertions | **0** (max 10) |

**Dimopoulos–Wilczek splitting with Goldstone protection is closed for every abelian symmetry tried:**
- single Z_N up to 40;
- Z₂ × Z_N up to 30;
- Z_M × Z_N up to 12;
- no Z_N^R;
- U(1) forces 10·10′ to be allowed.

**Not covered:** fields in higher-dimensional representations of non-abelian groups, such as a Δ(27)-triplet X.

## (6) Cross-track
`CROSS_TRACK_12905_650_COUPLINGS_REQUEST.md` asks the other track for the canonical kinetic normalisation and the 650 superpotential couplings of its 3+2 vacuum. It summarises what is already computed: A = 6Y, the vector and 27-pair thresholds, and singlet-only light states.

## Status (W = 15 GeV)
- **Evidence:** B′ 0.055; A 0.025–0.039; hybrid **0.0009–0.0018**.
- **The hybrid's open problems:**
  - a perturbative-coupling realisation unifies only 37–41% of the time;
  - doublet–triplet splitting needs the orbifold, which costs a further ~5 points;
  - proton decay is unobservable.

## Prior art
- **RGEs and two-loop coefficients:** Martin–Vaughn ([hep-ph/9311340](https://arxiv.org/abs/hep-ph/9311340)).
- **Orbifold threshold:** Contino–Pilo–Rattazzi–Trincherini, via Passes 12729–12731.
- **SUSY d = 6 enhancement exponents:** the standard MSSM values, as used for instance in [2202.01404](https://arxiv.org/pdf/2202.01404).
- **Lattice:** [2111.01608](https://arxiv.org/abs/2111.01608).
- **Upstream passes:** the DW theorem and search are Passes 12719 and 12904.
