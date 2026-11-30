# Pass 12741 (Claude track): one axion?, the light-axino cost, B′ light boson vs DESI and streams, ternary levels vs SNR

Script: `analysis/explore_pass12741_round.py` → `data/explore_pass12741_round.json`; tests: `tests/test_toe_pass12741.py` (5 pass).

## 1. Can A's axion be B′'s coupled boson? Not generically.
- **Heavy sector, not the light field, sets naturalness.** Pass 12740 bounded the light field's mass. Whatever sector makes m depend on φ also feeds β²Λ⁴/16π² into the quintessence potential, so Λ < 0.021 eV (β = 0.1).
  - A field-theory PQ radial mode at μ0 overshoots by about 2×10⁸⁴.
  - A φ-dependent Λ_QCD overshoots by about 8×10³⁹, and it would also break the equivalence principle through the nucleon masses.
- **Hidden ALPs fail too.** An ALP with m = Λ_h²/f and Λ_h under the cap has f ≤ Λ_h²/m. Its maximum misalignment abundance is at most 10⁻¹⁶ of the dark matter anywhere in the window.
- **Loophole:** a *geometric* decay constant f(φ) set by the quintessence modulus itself, with no radial mode. Then ρ = m n ∝ n/f(φ), which is safe for the equivalence principle.
- **Abundance cost:** at f_a = μ0, pre-inflation misalignment needs θ_i = 0.77π for 19% and 0.94π for 50%.
- **Verdict:** unification needs B′'s quintessence to be the modulus that sets f_a. That is a model-building requirement, not a free merger.

## 2. Why would the axino be light? It costs the hybrid its gain.
- **Heavy gravitino:** soft masses of 10¹⁰ GeV with M_mess ≥ √F force m₃/₂ ≥ 2.3×10⁶ GeV for any mediation. The gravitino decays at about 2 μs, which is harmless.
- **Sequestering:** an axino at 0.75 MeV needs the PQ sector sequestered to ε ≤ 3×10⁻¹⁰.
- **Small KSVZ Yukawa:** the loop mass y²m_soft/16π² requires y ≤ 3.4×10⁻⁶, so the KSVZ quarks must be lighter than about 85 TeV. That is a coloured state far below the soft scale (testable in principle at 100 TeV colliders).
- **Evidence cost:** a log prior on y between the LHC floor and 1 gives P ≈ 0.23, so hybrid+axino evidence falls from 0.034 to **0.0078**, back next to hybrid+bino (0.006).

## 3. B′ with a light boson against DESI
- **Fit:** the Pass 12725 partially-coupled solver gives best χ² values (CPL Gaussian; ΛCDM 6.33) of:
  - f = 0.5: 1.81 (β = 0.2);
  - f = 0.19: 2.33 (β = 0.45);
  - f = 1: 1.81 (β = 0.1).
- **σ8:** stays within 1–4% of ΛCDM.
- **Wave suppression:** it starts at k_J ≥ 490 h/Mpc for m ≥ 5×10⁻²¹ eV, so it never reaches S8 scales. The light-boson identity leaves the fit unchanged.

## 4. Streams against the DESI-preferred coupling
- **Force on the coupled fraction:** the dark-sector-only force between coupled particles is 2β² G. The host halo's extra pull on a coupled particle is about f·2β².
- **Bound:** Kesden–Kamionkowski exclude about 10% (Sagittarius leading arm), with about 4% sensitivity in simulation. Keselman et al. dispute the strong-force regime.
- **Trade-off:** the DESI gain tracks fβ, while the stream force is 2(fβ)²/f. Smaller fractions therefore need larger forces for the same fit.
- **Survivors** (χ² < 4 and force ≤ 4%):
  - (f, β) = (1, 0.1), χ² = 1.81;
  - (0.5, 0.1), χ² = 3.34;
  - (0.19, 0.3), χ² = 3.17, at 3.4%.
- **The tension:** the best f = 0.5 point (β = 0.2) sits exactly at the 4% sensitivity line. A 19% axion-fraction version needs about 8% for its best fit.
- **Verdict:** streams prefer a large coupled fraction with β ≈ 0.1. That pushes B-mesogenesis toward a minor share of the dark matter.

## 5. Ternary: optimal radix vs signal-to-noise
- **SNR needed for a symbol error rate of 10⁻¹² (uncoded PAM):**

  | levels | SNR |
  |---|---|
  | 2 | 16.9 dB |
  | 3 | 21.3 dB |
  | 4 | 24.0 dB |
  | 8 | 30.3 dB |
  | 16 | 36.3 dB |
- **Where ternary wins:** three levels are the best choice only in a 2.7 dB SNR window.
- **Real hardware:** GDDR7's PAM3 (3 bits per 2 symbols, 94.6% of log₂3) lives in that window. Flash, with higher effective SNR plus ECC, uses 8–16 levels.
- **Ternary weights:** they pack 5 trits per byte at 99.1% efficiency, so native ternary memory gives almost no density advantage for BitNet-style weights.
- **Verdict:** ternary is a noise-window optimum, not a universal one.

## Extra
- **Dark-dimension species scale vs μ0:** M* = (M_Pl²/2πR)^{1/3} gives 2×10⁸ to 1×10⁹ GeV for 1/R = 0.01–1 eV. That is 25–100 times below μ0, and matching μ0 needs 1/R ≈ 16 keV. The two scales are not a coincidence.
- **Evidence at W = 15:**
  - A 0.057;
  - B′ 0.055;
  - hybrid+axino 0.008 (light-axino cost);
  - hybrid+bino 0.006.

Sources: Kesden & Kamionkowski astro-ph/0608095; Kesden 0903.4458; Keselman et al. 0902.3452; Bae-Chun-Im 1108.2282 / 1204.5495 (axino mass); AnandTech GDDR7 PAM3; Rambus PAM3; coupled quintessence vs DESI DR2 2509.09624, 2609.05660.
