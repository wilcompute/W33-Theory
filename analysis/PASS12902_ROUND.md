# Pass 12902: the hybrid's thresholds work in the pseudo-Goldstone SO(10) realisation (|δ| < 0.5 in 59%), which then predicts no e⁺π⁰ at Hyper-K; corrected 650 + 78 weights leave 1 of 23 vacua; A prefers normal ordering 2.4–630 to 1; an inverted-ordering A is fully inside LEGEND-1000/nEXO reach

> **Erratum (Pass 12904).** Every proton lifetime here used the unsourced Pass 12717 normalisation 1.6×10³⁴ yr (M_X/10¹⁶)⁴. The review value ([arXiv:2202.01404](https://arxiv.org/pdf/2202.01404)) is 1×10³⁵, and a direct lattice estimate is longer still. All lifetimes are therefore ≥ 6.25× longer than stated (the conservative direction), and no hybrid channel comes near Hyper-K. See `PASS12904_ROUND.md`. Also, the "seven vacua excluded by Super-K" below miscounts the certificate, which lists eight; after the correction it is seven.


Claude track. **Not a theory of everything.** All results are one-loop SUSY threshold estimates or approximate likelihoods, and are labelled as such.

**Files**
- **Scripts:**
  - `toe_pass12902_so10.py` (about 1 min);
  - `toe_pass12902_e6.py` (about 17 min; reproduces Pass 12706's vacua);
  - `toe_pass12902_lepto.py` (about 2 min).
- **Certificates:** `data/toe_pass12902_so10.json`, `data/toe_pass12902_e6.json`, `data/toe_pass12902_lepto.json`.
- **Tests:** `tests/test_toe_pass12902.py`, 5 tests.
- **Cross-track note:** `CROSS_TRACK_12902_E6_THRESHOLD_REQUEST.md`.

## (1) Thresholds of the pseudo-Goldstone hybrid (gauged SO(10), Passes 12714–12718)
**Model.** Two sectors with no cross-couplings:
- **Σ sector:** 45 + 54 with W = m tr Σ² + μ tr S² + λ tr(Σ²S) + κ tr S³, at the analytic B−L vacuum of Pass 12717.
- **H sector:** 16 + 16̄ with an SU(5)-singlet VEV v_H.

**Heavy chiral states.** These are the nonzero eigenvalues of the 99×99 Σ-sector Hessian; its 30 zero modes are the Goldstones. The H sector's massive states are SM singlets, or a degenerate 5 + 5̄ if they are lifted at all. Both are universal at one loop and drop out of δ.

**Heavy vectors.** All 33 come from
- the Σ VEVs: [T, Σ] and [T, S];
- the H VEVs: ρ(T)h and ρ(T)h̄.

The spinor representation ρ is built from a Jordan–Wigner Clifford algebra and checked in three ways:
- the commutator homomorphism holds;
- the index of the 16 is 2;
- there is exactly one SU(5) singlet in the 16 and one in the 16̄.

**Light states.** The uneaten Goldstone combinations are the TeV Q + U that the hybrid reference already contains (δ₀ = +0.26, M₁₂ = 4.1×10¹⁶ GeV).

**Checks.**
- The Dynkin indices of the 45 and 54 come out as 8 and 12.
- The heavy plus light Σ-sector states are universal, and so are the heavy plus SM vectors (to 10⁻¹⁴).

**The Pass 12717 benchmark point fails.** At (m, μ, λ, κ) = (1, −1.3, 1, 0.5) with v_H = a, the shift is +1.29, so **δ = +1.55**.
- **Why:** the colour octets at 2.3m and 7.9m and the coloured (3̄,1) states at 5.6m pull α₃.
- **Coupling dependence:**
  - g ×0.5 or ×2 changes the shift by only ∓0.05;
  - v_H/a from 0.03 to 30 moves it between 2.08 and 1.20.

**Scan of 3000 vacua.**
- **Priors:** λ log-uniform on [0.1, 3]; μ and κ uniform on [−3, 3], keeping a² > 0; v_H/a log-uniform on [0.03, 30].

| quantity | value |
|---|---|
| δ median (IQR) | −0.19 (−0.45 to +0.29) |
| δ range | −6.5 to +8.1 |
| **\|δ\| < 0.5** | **59%** (58–60% in every v_H/a decade) |
| strongest Spearman correlations | κ +0.38, ln(v_H/a) −0.31 |
| τ(p → e⁺π⁰) median | 2×10³⁷ yr |
| τ below Super-K (2.4×10³⁴ yr) | 3% |
| **lowest τ among \|δ\| < 0.5** | **1.4×10³⁵ yr** |
| δ of the 173 points with τ < 10³⁵ yr | −6.5 to −0.9 (median −2.1) |
| Spearman correlation of log τ with δ | +0.73 |

**Result.** In this realisation the GUT thresholds help rather than hurt: about 60% of the parameter space keeps the hybrid's unification.
- **Proton decay is anticorrelated with unification.** Every vacuum light enough to put e⁺π⁰ inside Hyper-K's ~10³⁵ yr reach misses unification.
- **Prediction:** **no e⁺π⁰ signal at Hyper-K**, with τ ≥ 1.4×10³⁵ yr, within the usual factor-10 hadronic uncertainty.
- **This supersedes Pass 12717's τ ≈ 4×10³⁶ yr**, which was computed at a benchmark that fails the threshold test.

**Scope.**
- One-loop thresholds only.
- The H sector's couplings to the Σ sector are absent by construction; this is the protection of Passes 12716–12718.
- The τ formula uses the (3,2)₋₅/₆ vectors only.

## (2) Erratum to Pass 12901, and proton decay at the 650 + 78 vacua
**Erratum.**
- **The error:** in `toe_pass12901_e6.py`, the `S27` hypercharge weights of the SU(2)-singlet colour triplets were too small by the colour factor 3: D was 1/15 instead of 1/5, u^c was 4/15 instead of 4/5, and d^c/D^c was 1/15 instead of 1/5. Each singular value of a 27 block is a whole SM multiplet.
- **How it was found:** the corrected table sums to index (3, 3, 3) for a 27; the old one gives s₁ = 2.07.
- **What it affects:** only the "+27 pair" variants. The 650 + 78 numbers were universality-checked and stand.
- **Corrected result:** the "+27 pair" fraction with |δ| < 0.5 drops from 3/23 to **1/23**. The largest change at any vacuum is 0.89.

**Proton decay.** τ(p → e⁺π⁰) uses the 12 (3,2)₋₅/₆ vector states after the α₁ = α₂ scale fit.
- **Across the 23 vacua:** τ ranges from 2.5×10¹⁸ to 1.5×10⁵⁰ yr, median 2×10³⁷.
- **Seven vacua are already excluded by Super-K.** They are the strongly negative-δ ones.
- **The 3 survivors (δ = +0.16, +0.44, −0.36) have M_X = 1.1×10¹⁸, 1.7×10¹⁷ and 2.9×10¹⁸ GeV.** That gives τ = 10³⁹–10⁴⁴ yr, so no signal, but one survivor's X sits above the reduced Planck mass. That is a further strike against the route.

**Matter-27 exotics.** Each generation carries a D + D^c pair at M_D and a doublet pair at M_H. Together they form a full 5 + 5̄, which is universal when M_D = M_H.
- **The test:** the ratio R = M_D/M_H, common to all three generations with geometric mean at M_X, that cancels each vacuum's δ.
- **Result:** R exists for 22 of 23 vacua, with median 0.06 and range 10⁻⁶ to 5×10⁷. It lies within a factor 10 of 1 in only 14%.
- **Conclusion:** cancelling the 650 + 78 shift needs large doublet–triplet splits in the matter 27s, which is another tuning.

**Verdict.** The 650 + 78 route stays disfavoured, more strongly than in Pass 12901. The pseudo-Goldstone SO(10) realisation of (1) is the hybrid's live option.

## (3) Completion A: normal versus inverted ordering against current data
A is resonant leptogenesis with two N, so the lightest neutrino is massless; Σm_ν is 58.6 meV for normal ordering and 99.3 meV for inverted. Pass 12901's scans are rerun at Λ = f_a, keeping m_ββ for every successful point.

**Likelihood factors.**

| factor | value (IO relative to NO) | basis |
|---|---|---|
| leptogenesis success | 0.123 / 0.090 = 1.37 | fraction of A's prior volume with η_B ≥ observed |
| DESI DR2 + CMB, ΛCDM | 0.050 | Σ < 0.0642 eV (95%), half-Gaussian; [arXiv:2503.14744](https://arxiv.org/abs/2503.14744) |
| DESI DR2 + CMB, w₀wₐ | 0.63 | Σ < 0.163 eV (95%), same paper |
| KamLAND-Zen | 0.49 | T½ > 3.8×10²⁶ yr, m_ββ < 28–122 meV, NME-averaged; [arXiv:2406.11438](https://arxiv.org/abs/2406.11438) |
| oscillations, with SK atmospheric | e^(−6.1/2) | NuFIT 6.0; [arXiv:2410.05380](https://arxiv.org/abs/2410.05380) |
| oscillations, without SK atmospheric | 1 | NuFIT 6.0 |

**Posterior odds NO : IO for A.**

| | with SK atmospheric | without SK atmospheric |
|---|---|---|
| ΛCDM | 630 | 30 |
| w₀wₐ | 50 | **2.4** |

Normal ordering is preferred in every combination. The weakest case (w₀wₐ cosmology without SK atmospheric) still leaves P(IO) = 0.30.

**Future reach.** The inverted-ordering version of A lies above both the LEGEND-1000 reach (9–21 meV, [arXiv:2107.11462](https://arxiv.org/abs/2107.11462)) and the nEXO reach (4.7–20.3 meV, [arXiv:2106.16243](https://arxiv.org/abs/2106.16243)) for 98% of its successful points, even with pessimistic nuclear matrix elements. It is already above the most optimistic KamLAND-Zen limit (28 meV) for 93% of them.

**So A's inverted-ordering version is decided by the next generation of 0νββ experiments independently of JUNO, while its normal-ordering version predicts no signal.**

**Scope.** The likelihoods are approximations: a half-Gaussian for cosmology, and for 0νββ a rate likelihood with its best fit at zero. The DESI ΛCDM numbers are close to DESI's own P(NO) = 0.91.

## (4) Cross-track
`CROSS_TRACK_12902_E6_THRESHOLD_REQUEST.md` does three things:
- **Request:** it asks the other track for the VEV of its non-universal "3 + 2" pure-650 vacuum (`2026-12-01_pure650_quantum_perfect_VM_noise_trinification.md`), whose threshold is not universal, so that this track's full-spectrum routine, with heavy vectors, can be run on it.
- **Offer:** it offers that routine to the other track.
- **Erratum:** it records the 27-weight correction from (2).

## Prior art and relation
- **One-loop matching:** the standard heavy-threshold formula (Hall 1981; Weinberg 1980).
- **SO(10) "Goldstones instead of fine tuning":** cited in Passes 12714–12716.
- **E₆ threshold estimates:** [arXiv:1602.04271](https://arxiv.org/pdf/1602.04271), [Bajc–Susič](https://ar5iv.arxiv.org/html/1310.4422), [arXiv:2403.20278](https://arxiv.org/pdf/2403.20278).
- **New here:**
  - the vacuum-by-vacuum threshold distribution, with heavy vectors, for the specific two-sector pseudo-Goldstone construction;
  - the δ–τ anticorrelation within it;
  - A's ordering odds.

## Superseded
- **Pass 12717 (3):** τ ≈ 4×10³⁶ yr at the benchmark is superseded by the threshold-consistent bound τ ≥ 1.4×10³⁵ yr from (1).
- **Pass 12901 (6):** the "+27 pair" numbers are superseded by the corrected ones in (2).
