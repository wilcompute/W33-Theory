# Pass 12734: change of direction. Koide's lepton relation read as a triangle with flux. Two ~10⁻⁵ coincidences (Q = 2/3, δ = 2/9 = Q/3) agree on m_τ to 3 keV. Look-elsewhere gives z ≈ 2.3 for Q alone and z ≈ 4.5 for both (a posteriori). They hold only for pole masses (running masses break them 230×). Neutrino Koide gives Σ = 59.3 meV.

Claude track. **Not a theory of everything.**
- Script: `explore_pass12734_round.py`.
- Tests: `tests/test_toe_pass12734.py`, 4 tests passing.
- Page: [Quartic Zero Decision Map](https://claude.ai/artifact/P7DdJZNBnjeSPJgFZ4Wnoc), version 12, adds the "lepton triangle" section.

## The picture: a triangle with flux (the ternary/Z3 idea made concrete)
- **Setup:** take the circulant (Z3-hopping) matrix H = A·1 + (AB/2)(e^{iδ}C + h.c.), where C is the cyclic shift on three sites. Its eigenvalues are A(1 + B cos(δ + 2πn/3)), and these are the √m of the three charged leptons. The total flux through the triangle is 3δ.
- **What Q measures:** Q = (1 + B²/2)/3. So **Koide Q = 2/3 is exactly B² = 2, i.e. tr(on-site²) = tr(hopping²):** equal weight on the sites and on the bonds.
- **Fit:** the matrix reproduces all three masses with A² = 313.85 MeV, B² = 1.9999868 and δ = 0.2222248 ± 6.3×10⁻⁶.

## (1)+(2) Precision with today's data

| m_τ source | Q − 2/3 | pull | δ − 2/9 |
|---|---|---|---|
| PDG 2024, 1776.93 ± 0.09 | −2.2×10⁻⁶ ± 5.1×10⁻⁶ | −0.43σ | +2.5×10⁻⁶ (+0.41σ) |
| Belle II 2023, 1777.09 ± 0.14 | +6.8×10⁻⁶ | +0.86σ | — |
| BESIII 2014, 1776.91 ± 0.17 | −3.3×10⁻⁶ | −0.35σ | — |

- **Two independent rules, one m_τ:** Q = 2/3 predicts m_τ = 1776.969 MeV, and δ = 2/9 predicts **1776.967 MeV**. They agree to 2.5 keV.
- **What the agreement means:** with B² = 2 and δ = 2/9, m_μ alone predicts m_e = 0.510994 MeV against the measured 0.510999 (−1×10⁻⁵).
- **Flux equals Q:** the total flux 3δ = 0.66667 equals Q.
- **Prior art:** δ = 2/9 is Brannen's observation (2006); the circulant form follows Koide/Brannen. New here are the equipartition reading, the joint m_τ split and the look-elsewhere numbers.

## (3) Look-elsewhere (Monte Carlo, 2×10⁵–4×10⁵ random hierarchical triplets with each ratio log-uniform in 10–1000)
- **Q alone:** P(Q lies within 5.1×10⁻⁶ of some p/q with q ≤ 10) = 3.6×10⁻⁴. Across four formula variants it is 1.3×10⁻³. Across about 9 effective trials (leptons, 4 quark triplets, the scale coincidence and similar) it is **p = 0.011, z ≈ 2.3**: suggestive only.
- **δ:** P(δ lies within 6.3×10⁻⁶ of one of 111 simple phases, p/q or pπ/q) = 3.0×10⁻⁴.
- **Q and δ together:** about 9×10⁻⁸ per triplet, giving **global z ≈ 4.5**.
- **Caveat:** 2/9 was found after looking. The definition of "simple" sets the trial factor, which is uncertain by about 10×, so z ranges from about 4.2 to 4.8.

## (4) The radiative puzzle (Sumino), quantified
- **One-loop QED:** the pole to MS-bar conversion m̄(μ) = m_pole[1 − (α/π)(1 + (3/2) ln(μ/m))] is not universal; it carries a ln m term. So **Q(MS-bar) = 0.66784 at m_τ, M_Z and 1 TeV alike**, which is +1.2×10⁻³, or 231× the precision of the pole-mass relation.
- **Running masses at M_Z** (Huang–Zhou) give B² = 2.007 and 3δ = 0.663: both rules fail at 10⁻³.
- **So the relation is a property of the physical (pole) masses.** There are two options:
  - an exact cancellation of the QED logarithm, as in Sumino's U(3) family gauge bosons at 10²–10³ TeV (anomaly issues; Koide–Yamashita fix);
  - an infrared or emergent origin acting on the physical masses;
  - otherwise it is a coincidence at z ≈ 2.3–4.5.
- The 2026 sum-rule review (Rivero, 2606.10060) does not address this.

## (5) Neutrinos with Q = 2/3
- **Inputs:** JUNO 2025 Δm²₂₁ = 7.50×10⁻⁵ eV² and NuFIT 6.1 Δm²₃₁ = 2.529×10⁻³ eV².
- **Normal ordering:** a solution exists only with a negative √m₁ (Brannen's sign). It gives **m = (0.363, 8.668, 50.29) meV, Σ = 59.32 meV, m_β = 8.85 meV**.
- **Inverted ordering:** gives Σ = 102.3 meV, which is excluded by DESI DR2 in ΛCDM (Σ < 64 meV).
- **Brannen's phase rule δ_ν = δ_ℓ + π/12 = 0.4840:** the Koide solution has δ_ν = 0.4752–0.4819 over the 1σ Δm² box. The rule is **disfavoured at about 2σ**.
- **Comparison:** Alikhanov 2601.18781 (m₁ = 0) gives Σ = 58.95 meV, which differs from Koide by 0.37 meV and cannot be separated by cosmology. Both survive DESI's Bayesian 64 meV bound and both fail the Feldman–Cousins 53 meV bound, as all normal-ordering spectra do.

## (6) Other sectors (no clean pattern)
- **Running masses at M_Z:** up (B² = 3.33, Q = 0.888) and down (B² = 2.49, Q = 0.748, δ = 0.100). The near-simple values (8/9, 3/4, 1/10) hold only at the 10⁻³–10⁻² level, within quark-mass errors, which is what chance looks like.
- **Scale:** A² = 313.85 MeV against m_p/3 = 312.76 (0.35%), which is not significant.

## Data (2026)
- No new m_τ in 2026. BESIII plans 50 keV and STCF about 5 keV; at 5 keV, m_τ tests both rules at 2×10⁻⁶ and the pole-versus-running question.
- LHCb B⁰ → μμ evidence (2611.00230) agrees with the SM.

## Status
- **Leptons:** the lepton masses fit a triangle with flux 2/3 and equipartition. The match is strong but a posteriori (z about 2.3 for Q alone, about 4.5 for both rules).
- **Scheme:** it holds only for pole masses, which is the key theoretical obstacle.
- **Falsifiers:** m_τ ≠ 1776.968 ± 0.01 MeV at STCF precision, or Σmν < 58.9 meV (all normal ordering, including neutrino Koide).
