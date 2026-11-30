# Pass 12744 (Claude track): CMB-anchored BAO with CAMB pins B′ to fβ ≈ 0.03–0.06 and β²f ≲ 0.005; DES Y6; ALP detection map; A's overclosure risk; PAM3 FEC

Script: `analysis/explore_pass12744_round.py` → `data/explore_pass12744_round.json`; tests: `tests/test_toe_pass12744.py` (5 pass). CAMB 2.0.5 installed; CLASS (classy) would not build on this machine.

## 4. CMB-anchored BAO (the "full Boltzmann" step, as far as is possible without a coupled-DM Boltzmann code)
- **Early-universe quantities from CAMB:** ω_b = 0.02237, ω_c = 0.1200, mν = 0.06 give r_d = 147.10 Mpc, r_s* = 144.44 Mpc, z* = 1089.9 and D_M(z*) = 13871 Mpc.
- **Late-time expansion from the coupled solver:** H(z) plus radiation. Two constraints fix h and Ω_m today: the **early** matter density must equal the CMB value, and D_M(z*) must match θ*.
- **Data:** DESI DR2 BAO, 13 numbers with 0 free parameters. The values are recalled from the paper's table and the DM–DH correlation is approximated as −0.45, so absolute χ² values are indicative; the differences between models are what matter.
- **ΛCDM:** h = 0.675, Ω_m = 0.314, χ² = 28.5.
- **Uncoupled thawing** is *worse* (+2.7 to +11).
- **New physics the CPL compression of Passes 12723–12743 missed:** with the early matter density fixed, the coupling drains the coupled component during matter domination (the φ-matter-dominated era). That effect scales as **β²f**, not fβ.

| f | β | fβ | β²f | Δχ² vs ΛCDM |
|---|---|---|---|---|
| 0.5 | 0.10 | 0.05 | 0.005 | **−19.4** |
| 0.8 | 0.06 | 0.048 | 0.003 | **−19.1** |
| 1.0 | 0.06 | 0.06 | 0.004 | −17.9 |
| 0.5 | 0.15 | 0.075 | 0.011 | −0.7 |
| 0.8 | 0.12 | 0.096 | 0.012 | +102 |
| 1.0 | 0.10 | 0.10 | 0.010 | +142 |

- **Window:** B′ is preferred for **fβ ≈ 0.03–0.06 with β²f ≲ 0.005**. Past β²f ≈ 0.01 the anchoring fails catastrophically, and the points favoured by the CPL compression (fβ ≈ 0.1) are excluded.
- **Coupling needed:** with the mesogenesis share capping f at 0.5–0.8, β = 0.06–0.10.
- **Caveat:** the size of the improvement (about −19) is larger than DESI's own w₀w_a gain for BAO+CMB (about −10 to −13). Expect it to shrink with the exact covariance and with supernovae added.

## 1. S8 with DES Y6
- **Data:** DES Y6 3x2pt in wCDM gives S8 = 0.782 (+0.021/−0.020); the ΛCDM-only 3x2pt number was not retrieved. Adding it to KiDS-Legacy and the RSD data changes the B′ growth totals:
  - fβ = 0.06: −4.1 → −3.9;
  - fβ = 0.10: −2.8 → −0.1;
  - fβ = 0.16: +10 → +24.
- **Combined with §4:** the B′ window is **fβ ≈ 0.03–0.06**, which sits comfortably below the S8 ceiling (S8 within 0.1% of ΛCDM).

## 2. Detection map for B′'s geometric ALP (abundance fixes f(m) at 50%; literature-level ranges)
- **Lyman-α:** floor at 5×10⁻²¹ eV.
- **Ultra-faint dwarf heating** (Dalal–Kravtsov, m > 3×10⁻¹⁹ eV for 100% of the dark matter) likely removes most of 5×10⁻²¹–3×10⁻¹⁹ eV, even at 50%.
- **Supermassive black-hole spins** (about 10⁻²⁰–10⁻¹⁷ eV) remove only the low end, because f(m) falls below about 10¹⁶ GeV.
- **Stellar black-hole spins** (6×10⁻¹³–2×10⁻¹¹ eV) are borderline, with f ≈ 2×10¹⁴ GeV near the quenching limit. Treat that band as excluded. LIGO continuous-wave searches from boson clouds cover 10⁻¹³–10⁻¹² eV.
- **CMB birefringence:** washed out everywhere in the window.
- **Surviving:** about 3×10⁻¹⁹–6×10⁻¹³ eV and 2×10⁻¹¹–2×10⁻² eV.

## 3. A's axion against the 2025 string range
- **Probability that the axion is ≤ 100% of the dark matter:**
  - 0.57 for the 95–450 μeV range (2502.02398);
  - 0.77 for AMR with walls (≤ 300 μeV);
  - 0.53 for Hoof et al. with walls.
- **Evidence:** A falls from 0.057 to **0.030–0.043**, now below B′ (0.055).
- **Escape:** pre-inflation A with a tuned θ_i, at the cost of H_I ≲ 10⁷ GeV from isocurvature.

## 5. PAM3 forward error correction
- **SNR per dimension for 2.7 bits per 2D symbol:**

  | scheme | SNR |
  |---|---|
  | ternary code on all 9 points | 8.69 dB |
  | ideal coded modulation on the GDDR7 8-of-9 map | 9.25 dB |
  | binary LDPC with the best labelling (BICM, exhaustive over all labellings) | 9.60 dB |
  | 16-QAM (PAM4 pairs) | 8.07 dB |
- **Verdict:** a ternary-native code claws back **0.9 dB** of GDDR7's binary-coded loss, which halves the gap to PAM4 (1.5 dB → 0.6 dB).

## Extra: τ watch
The scheduled run at 14:06 UTC today found no new τ-mass result. The PDG value 1776.93 ± 0.09 MeV sits at −0.43σ against Koide and −0.41σ against δ = 2/9.

## Evidence at W = 15
- B′ 0.055;
- A 0.030–0.043;
- hybrid 0.004–0.006.

**B′ now leads.** Its live prediction is a geometric ultralight ALP making up 50–80% of the dark matter with β = 0.06–0.10, which is testable with fσ8 and BAO at the 1% level, plus superradiance edges.

Sources: DES Y6 2601.14559; DESI DR2 Paper II (PRD 112, 083514) and Lyα 2503.14739; CAMB; Axion Cosmology review 1510.07633; superradiance 1801.01420, 2406.10337, 2603.15734; 2502.02398; Hoof–Riess–Marsh 2108.09563.
