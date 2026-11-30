# Pass 12742 (Claude track): streams with a partly coupled halo, the geometric axion, the KSVZ window, mesogenesis floor, coded ternary

Script: `analysis/explore_pass12742_round.py` → `data/explore_pass12742_round.json`; tests: `tests/test_toe_pass12742.py` (5 pass).

## 1. Stream test with partial coupling: streams and DESI measure the same number
- **Scaling:** if a fraction f of the dark matter couples, the host's coupled part pulls the satellite's coupled part. The satellite centre then feels ε = 2β²f², which is **2(fβ)²**. The DESI gain also tracks fβ, so the stream test has no leverage on f by itself (this corrects the f·2β² trade-off of Pass 12741).
- **DESI-preferred points:**

  | (f, β) | ε |
  |---|---|
  | (1, 0.1) | 0.020 |
  | (0.5, 0.2) | 0.020 |
  | (0.5, 0.3) | 0.045 |
  | (0.19, 0.45) | 0.015 |
- **Restricted N-body toy:** 3 seeds × 3000 tracer stars in a 5×10⁹ M☉ Plummer satellite, logarithmic host with v_c = 220 km/s, pericentre about 11 kpc, 4 Gyr.
  - Leading/trailing ratio stays flat within ±5% up to ε = 0.07.
  - It falls 16% at ε = 0.10, 28% at ε = 0.15 and 39% at ε = 0.25.
  - A 25% asymmetry needs ε ≈ 0.14.
- **Toy limitations:** fixed satellite mass, no dynamical friction, and no separate coupled and uncoupled satellite halos.
- **Comparison:** Kesden–Kamionkowski quote about 4% sensitivity with a live satellite.
- **Verdict:** B′ (ε ≈ 0.02) sits at or below the most optimistic stream sensitivity and 7× below this toy's threshold. Streams are not the decisive test; CMB lensing and growth are.

## 2. Geometric-axion loophole (A's axion = B′'s coupled boson)
- **Coupling:** with K = −k ln(S + S̄), f_a ∝ 1/s and the canonical modulus gives β = √(2/k).
- **19% axion fraction (A's post-inflation share), DESI and stream numbers:**

  | k | β | best χ² (ΛCDM 6.33) | σ8 ratio | stream ε | f_a drift |
  |---|---|---|---|---|---|
  | 1 | 1.41 | 2.19 | 1.025 | 0.144 | 15% per 0.1 M_Pl |
  | 3 | 0.82 | 1.98 | 1.016 | 0.048 | 9% per 0.1 M_Pl |
  | 7 | 0.53 | 2.12 | 1.009 | 0.021 | 5% per 0.1 M_Pl |
- **k = 1** is at this toy's stream edge.
- **Verdict:** a single string-modulus axion with k = 3–7 gives fβ ≈ 0.10–0.16, which is the DESI-preferred value, at only the 19% fraction A already predicts. A and B′ can merge, with conditions:
  - the modulus must not set the SM gauge couplings, or α varies and the equivalence principle breaks;
  - f_a = μ0 holds only today, to about 5–9%.

## 3. The KSVZ quark window
- **Stable relic abundance:** Ω h² = 0.05, 1.2, 11 and 85 at 2, 10, 30 and 85 TeV. A stable quark overcloses, so it must mix with SM quarks (hypercharge −1/3 or 2/3).
- **Window:** the axino production rate assumes M_Q > T_R = 10 TeV, leaving a 10–85 TeV window.
- **Evidence:** P(y) = 0.13, so hybrid+axino evidence is **0.0044**, below hybrid+bino. FCC-hh reaches about 10 TeV, the bottom edge.

## 4. Minimum share of B-mesogenesis
- **Floor:** dark baryons must be heavier than about 1 GeV for proton stability, and n_dark = n_B. Together these give Ω_meso ≥ 20% of the dark matter (the kinematic maximum is 86%; Belle caps it at 50%).
- **Consequence:** B′'s coupled fraction lies between 0.50 and 0.80, and fβ ≈ 0.1 needs β = 0.12–0.20.
- **The axion option:** if the coupled part is the 19% geometric axion, the rest of the non-mesogenesis dark matter is uncoupled. That is allowed, since the fit depends only on fβ.

## 5. Coded ternary
- **Ideal codes:** with uniform PAM and ideal codes, more levels never hurt.
- **Ternary band:** the smallest alphabet within 90% of Shannon capacity is 3 levels only for SNR 3.5–7.5 dB. That is low-SNR coded links, against 21.3–24.0 dB uncoded.
- **Above the band:**

  | SNR | smallest alphabet |
  |---|---|
  | 8 dB | 4 |
  | 12 dB | 5 |
  | 16 dB | 7 |
  | 20 dB | 10 |
  | 24 dB | 14 |
- **Verdict:** ternary's niche is two separate SNR windows, one coded and one uncoded. It is never a universal optimum.

## Evidence at W = 15
- A 0.057;
- B′ 0.055;
- hybrid+bino 0.006;
- hybrid+axino 0.004.

The hybrid is effectively retired. The new live idea is **A+B′ merged through a modulus axion (k = 3–7)**.

Sources: Kesden & Kamionkowski astro-ph/0608095; Kesden 0903.4458; Keselman et al. 0902.3452; mesogenesis 2101.02706, PRD bf37-vb8h (≥ 1 GeV dark baryons), 2509.18246, 2603.01723; string axion decay constants 1601.00647, 1011.5877, 2407.03405.
