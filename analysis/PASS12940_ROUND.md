# Pass 12940 — The string corner priced (it does not beat A); its weak point is the inflaton; our μ₀ running is NNLO-calibrated; a Yukawa "pattern" was an artefact

Claude track. Script `analysis/toe_pass12940_round.py`. Data `data/toe_pass12940_round.json`. Test `tests/test_toe_pass12940.py`. The ledger gains the row "A-LVS". A : B′ is unchanged at 1.10.

## 1. The string corner as one ledger row (A-LVS)

**Factors:**
- A's factors (top mass, axion DM, overclosure, ordering, baryogenesis), with the 1/8 coincidence replaced by the derived structure. That is tan β = 1 SUSY at μ₀ plus the GS axion, f_a ≈ μ₀/(g_A q).
- Its costs:
  - structural prior 0.067–0.20 (Pass 12936);
  - sequestering, 0.5;
  - stop mixing |X_t| ≲ 0.5 M_SS, 0.25–1;
  - a separate low-scale inflaton with n_s ≈ 0.97, 0.1–0.5 (§2).

**Result: A-LVS = 0.0002–0.016, against A = 0.026–0.041.** Deriving λ(μ₀) = 0 and f_a ≈ μ₀ does not pay for the structure needed to do it. This follows the pattern of A-U1′ (0.000–0.014). The derivation is a theory gain but not an evidence gain.

## 2. The inflaton is the corner's weak point

- **From the modulus alone:** for m_V ≈ μ₀ to stay subdominant before decaying at T_d ≈ 1.7×10⁵ GeV, its displacement must be ≲ 1.4×10⁻⁵ M_P, i.e. **H_inf ≲ 1.3×10⁸ GeV**. A's isocurvature bound is stronger: H_inf ≲ 3.5–7.8×10⁶ GeV.
- **Kähler-moduli or volume inflation in the same sequestered compactification** has H ~ m_soft ~ μ₀/√3 ≈ 2×10¹⁰ GeV. That is **excluded by both bounds.** Sequestered inflection-point volume inflation sits at H ~ 10¹⁰ GeV ([1509.07748](https://arxiv.org/pdf/1509.07748)).
- **So the inflaton must be a separate low-scale field.** Low-scale string inflation needs a tuned inflection point ([0912.2324](https://arxiv.org/pdf/0912.2324)), and none with n_s ≈ 0.97 at H < 10⁸ GeV was found in the literature search.
- **Exception:** if the PQ field sits at large values during inflation (a negative Hubble-induced mass), the axion isocurvature bound relaxes by f_I/f_a. The modulus bound, H ≲ 10⁸ GeV, remains either way.

## 3. Instanton Yukawas from the parallel track's vanishing cubics: no pattern (artefact caught)

The idea: if perturbative Yukawas vanish (the parallel track's tetraquadric result), Yukawas come from instantons, y_f = e^(−S_f). That suggests testing whether S_f = n_f·S₀ for integer n_f, which has Froggatt–Nielsen form (known prior art).

**The nominal fit and its control:**
- With rough Yukawas at 10¹⁰ GeV, the best common unit is S₀ = 0.67 (ε = 0.51).
- Against a random-exponent control it gives p = 0.01.

**Robustness (vary the sample):** under ±20% perturbations of the inputs (running uncertainty), the median p is 0.52 (10–90%: 0.09–0.85), and only 5% of trials reach p < 0.05. **That is an artefact of the nominal inputs. There is no regularity beyond chance.**

## 4. μ₀ is NNLO-calibrated (resolves a worry; corrects a label in Pass 12939)

Buttazzo et al. ([1307.3536](https://arxiv.org/abs/1307.3536)) Eq. (67) fits **Λ_V**, the barrier height. The MS-bar zero is Λ_λ ≈ 2Λ_V, and Λ_I is a different, gauge-dependent scale.
- **Barrier relation:** our μ₀ = 2.4 Λ_V at their reference point, against their ≈ 2.
- **Stability boundary:** their Eq. (64) at our inputs (M_h = 125.2, α_s = 0.1180) gives **M_t,crit = 171.00, against our 170.98.**

**Result:** the two-loop running behind every μ₀ in this programme agrees with NNLO to ~0.02 GeV in M_t-equivalent. The NNLO "factor 2 lower" of Degrassi et al. ([1205.6497](https://ar5iv.arxiv.org/html/1205.6497)) is relative to NLO, and is already in the agreement. The linearisation finding of Pass 12939 (the fit's slope −1.0 against our −1.46 at today's M_t, and the Unwin correction) stands. The fit is linear in M_t, and log μ₀ diverges as M_t → 171.

## 5. Neutrino masses

Affleck–Dine with m_ν1 ≈ 0 gives Σm_ν = 0.0588 eV, the normal-ordering minimum and the least-tension NO point. Against DESI DR2 ([2503.14744](https://arxiv.org/abs/2503.14744v2)):
- **ΛCDM:** inside the Bayesian 95% bound (< 0.0642), but above the Feldman–Cousins bound (0.053).
- **w₀w_a:** the bound becomes < 0.163 and the tension goes away.

This is not differential across the completions (all prefer NO). If the cosmological neutrino-mass tension firms up in ΛCDM, it points to evolving dark energy, which bears on the prescription question (Passes 12929–12934).

## Net

**What survives:** the quartic-zero string corner is consistent, and our μ₀ machinery is NNLO-calibrated.

**What is honestly negative:**
- the corner is not favoured by evidence (A-LVS < A);
- it needs a separate tuned low-scale inflaton;
- the instanton Yukawa pattern was noise.
