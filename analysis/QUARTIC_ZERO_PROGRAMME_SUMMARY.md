# The Higgs quartic-zero programme, Passes 12684–12944: summary

Claude track. One page for whoever picks this up: the parallel track, a later session, or an outside reader. The details are in the `PASS129xx_ROUND.md` files, `analysis/TOE_DECISION_TABLE.md`, the generated `analysis/TOE_LEDGER.md`, and the prediction table `data/toe_pass12943_tables.json`.

## The starting fact

The SM Higgs quartic λ vanishes at μ₀ ≈ 3.3×10¹⁰ GeV for the combined M_t = 172.71 ± 0.23 GeV and α_s = 0.1180. Log₁₀ μ₀ moves by about 1.46 per GeV of M_t.
- Our running is **NNLO-calibrated**: μ₀ = 2.4 Λ_V against Buttazzo's Λ_λ ≈ 2Λ_V, and M_t,crit = 170.98 against 171.00 (Pass 12940).
- The linear Buttazzo fit underestimates μ₀ by 0.06–0.79 dex below M_t ≈ 173 GeV (Pass 12941).

## Established

**The completions.** Three fit current data, with evidence against the SM (ledger, today):

| completion | evidence |
|---|---|
| A: QCD axion with f_a ≈ μ₀ | 0.026–0.041 |
| B′: dark dimension with a TeV top partner | 0.0048–0.048 (radion charged) |
| C-DM: gravity-only dark sector, conformal Higgs | 0.003–0.105 (prescription posterior) |

- **A : B′ = 1.27** (sweep median 3.5).
- Naturalness and strong CP are kept outside the evidence by convention.

**Derivations of λ(μ₀) = 0 exist.** The one that works is SUSY at μ₀ with tan β = 1, which gives M_SS ≤ μ₀ (prior art: Ibáñez–Valenzuela, Hebecker et al., Unwin). Two built models are consistent but cost more than they gain:
- the U(1)′ axion, A-U1′, at 0.000–0.014;
- the sequestered-LVS string corner, A-LVS, at 0.0002–0.016.

**The string corner is self-consistent.** It has:
- the Green–Schwarz axion (α_A⁻¹ ≈ 150–220, FI = 0);
- the modulus made harmless by A's own isocurvature bound;
- a pNGB inflaton with cold reheating;
- Affleck–Dine baryogenesis;
- the prediction Σm_ν = 0.0588 eV (Passes 12937–12942).

**The regularisation question.** The gravitational Higgs-mass shift is −ξ·STr M⁴/(32π²M̄²) in prescription I and zero in prescription II (Pass 12924). The data favour I by BF 0.3–41 depending on the n_s data set, and by 68–418 if the 2–3σ neutrino-mass tension is real. The next CMB generation decides it with P ≤ 0.03 (0.21 if the neutrino tension persists).

## Ruled out or withdrawn

**As explanations of μ₀:**
- the √(v M_P) coincidence (convention-ambiguous);
- asymptotic safety;
- metastability or criticality selection (BF ≲ 4);
- a gravity-only threshold for λ;
- scale invariance;
- instanton/Froggatt–Nielsen Yukawa patterns (an artefact).

**Look-elsewhere:** a random μ₀ lands near one of the 12 compared scales with P = 0.52. **μ₀'s coincidences carry no evidence.**

**Model routes closed:**
- minimal scale-invariant (Higgs-dilaton) cosmology without new physics at M_P/ξ (5–7σ);
- the DFSZ route under tan β = 1;
- unsequestered LVS (dark radiation 1.8, proton decay);
- the hybrid SUSY E₆/SO(10) completion.

**Corrections made along the way (not silently):**
- T_rh for C-DM (Passes 12924 → 12925 → 12926);
- the A quality charge (12937, reverted in 12938);
- the U(1)′ m_a band from non-minimal charges (12934 → 12935);
- Λ_I versus Λ_V (12939 → 12940);
- the GS m_a band missing N_DW (12937 → 12941).

## Open

- **Why μ₀ is where it is.** No mechanism, and no evidence that it needs one.
- **The prescription question.** It hinges on the DESI-era n_s and the neutrino-mass tension.
- **The corner's tunings:** the inflaton curvature (3×10⁻⁷–10⁻²) and the stop mixing.

## What decides it, by information per year

| test | bits/yr |
|---|---|
| broadband axion searches to 1.5 meV (~2045) | 0.041 |
| Belle II 50 ab⁻¹ (~2042) | 0.036 |
| haloscopes in A's band (~2033) | 0.024 |
| FCC-hh top partner | 0.016 |
| FCC-ee M_t | 0.007 |

Also:
- Σm_ν at σ ≈ 0.015 eV (~2030) tests m_ν1 ≳ 0.03 eV, though not exact masslessness;
- CMB-S4 ΔN_eff and r.

## Addendum (Passes 12948–12950): the finite-unification closure

**What it does.** Finite SU(5)'s g_t² = (8/5)g², combined with tan β = 1 SUSY at μ₀, predicts M_t = 172.68 (172.53–172.85), against the measured 172.71 ± 0.23.
- Of four published gauge–Yukawa relations, only this one works. Look-elsewhere ≈ 0.05.
- The parallel track's Spin(8) ratio 7/8 fails.

**What breaks it.** The same model's b–τ unification fails structurally: y_b/y_τ = 0.77 at M_SS from SM running, and no states at or above M_SS reach 1. **It is a coincidence-level top hit, not a model.**

## Open-questions update (Pass 12951)

**Settled:**
- "Derive λ(μ₀) = 0" is solved by tan β = 1 SUSY at μ₀.
- That corner is incompatible with every published finite theory's third-generation relations (b = τ or t = b need tan β ≈ 50), and with b–τ unification in general (y_b/y_τ = 0.77 is set below M_SS).
- The finite-SU(5) top relation works only at tan β ≈ 1: M_t = 172.68 ± 0.30, coincidence-level.

**Next open question:** a UV principle that fixes tan β = 1 and y_t/g ≈ 1.27 at M_X without fixing b = τ or t = b.
