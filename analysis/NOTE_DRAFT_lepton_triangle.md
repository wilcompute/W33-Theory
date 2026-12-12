# A single circulant relation for the charged-lepton masses: "flux = Koide ratio", its precision, its look-elsewhere cost, and its failure modes

*Draft note (Claude track, Passes 12734–12737). All numbers are reproducible with `analysis/explore_pass1273{4,5,6,7}_round.py`. The blind-test list was committed (e6b3e9f13) before it was evaluated.*

## Abstract
- **The parametrisation:** we write the square roots of the charged-lepton pole masses as the spectrum of a Hermitian circulant matrix, i.e. a three-site ring with on-site term A, hopping AB/2 and flux Φ = 3δ: √m_n = A(1 + B cos(δ + 2πn/3)). Koide's ratio is Q = (1 + B²/2)/3.
- **The relation:** we impose the single relation Φ = Q, putting in no value for Q, and fit it to m_e/m_μ alone. This returns Q = 2/3 − 1.1×10⁻⁷ and m_τ = 1776.967 MeV, which is +0.4σ from the PDG 2024 average 1776.93 ± 0.09 MeV.
- **Significance:** a Monte Carlo look-elsewhere estimate gives p ≈ 2×10⁻⁷ (z ≈ 5.1) for the joint closeness of (Q, δ) to (2/3, 2/9). This is an a posteriori figure. A pre-registered blind test on 13 natural hadron and boson trios finds no comparable hit.
- **Exactness:** the relation is not exact. It misses m_e/m_μ by 9.8×10⁻⁶, while that ratio is measured to 2×10⁻⁸.
- **No mechanism:** it holds only for pole masses (MS-bar masses give Q = 0.6678, a 230× larger deviation). No gauge-invariant function of the ring Hamiltonian can produce Φ = Q at an extremum.
- **Predictions:** applied to neutrinos, the relation predicts normal ordering with Σmν = 70.5 ± 0.5 meV, against 59.3 meV for Q = 2/3 imposed directly. It is already in mild tension with DESI DR2 in ΛCDM.

## 0. Prior art (referee pass, Pass 12738)
These are **not new**:
- **The Z₃ parametrisation and δ ≈ 2/9:** Brannen and Rosen; Żenczykowski 1301.4143, who also proposes δ_L = 3δ_D/2 = 3δ_U = 2/9 for quark pseudo-masses.
- **The circulant with equal-trace diagonal and off-diagonal parts:** our "equipartition". Strumia 2610.10696 gives exactly this texture K₁, with φ ≈ 2/9. He also writes Koide and Alikhanov as Q_N = (N+1)/2N.
- **The 9.83×10⁻⁶ residual in m_e/m_μ:** Shulga 2605.10245 states it explicitly, as the finite matching correction needed by a 2/9 benchmark derived from a compact family cycle.

As far as our literature search goes, these are **new**:
1. The single relation Φ = 3δ = Q, which returns Q = 2/3 to 10⁻⁷ from m_e/m_μ alone.
2. Its zero-parameter neutrino prediction (normal ordering, Σ = 70.5 meV) and its DESI likelihood.
3. The no-go result for extremum origins.
4. The pre-registered blind tests, of both Q and the Φ = Q rule.
5. The look-elsewhere numbers with their prior sensitivity.

## 1. Set-up
- **Eigenvalues:** the circulant H = A·1 + (AB/2)(e^{iδ}C + e^{−iδ}C†), where C is the cyclic shift, has eigenvalues A(1 + B cos(δ + 2πn/3)).
- **Koide's ratio:** Q ≡ Σm/(Σ√m)² = tr H²/(tr H)² = (1 + B²/2)/3.
- **Equipartition:** Q = 2/3 ⇔ B² = 2 ⇔ tr(on-site²) = tr(hopping²).
- **Completeness:** a three-site ring has exactly three real parameters, so any three masses fit. The content is entirely in the values of (B², δ).
- **How the flux enters:** symmetric functions depend on δ only through cos 3δ. For example det H/A³ = 1 − 3B²/4 + (B³/4) cos 3δ, so δ encodes the product of the masses.
- **Zero mode:** at B² = 2 there is a zero mode at 3δ = π/4. The physical electron is the small detuning from it: √m_e/A = 0.0404 against π/12 − δ = 0.0396.

## 2. Precision (PDG 2024 masses)

| quantity | value | deviation |
|---|---|---|
| Q | 0.66666446 | −2.2×10⁻⁶ ± 5.1×10⁻⁶ (−0.43σ) |
| δ | 0.2222248 | 2/9 + 2.5×10⁻⁶ ± 6.3×10⁻⁶ |
| δ* (B² = 2 imposed, from m_e/m_μ only) | 0.222222047 | 2/9 − 1.75×10⁻⁷ |
| Φ = Q fit to m_e/m_μ | Q = 0.66666656 | 2/3 − 1.1×10⁻⁷ |
| m_τ predicted | 1776.967 MeV | +0.41σ (PDG); −0.9σ (Belle II 2023); +0.3σ (BESIII 2014) |
| m_μ predicted from m_e, m_τ | 105.6562 ± 0.0052 MeV | −0.41σ |

## 3. Look-elsewhere and blind calibration
- **Q:** among random hierarchical triplets (ratios log-uniform in 10–1000), the probability that Q lies within 5.1×10⁻⁶ of some p/q (q ≤ 10) is 3.6×10⁻⁴. It is 1.3×10⁻³ for any of four formula variants.
- **δ:** given B² = 2, the probability that δ* lies within 1.75×10⁻⁷ of one of the 16 simple phases in its window (p/q, pπ/q) is 1.9×10⁻⁵.
- **Joint:** with about 9 effective trials, p ≈ 2×10⁻⁷ (z ≈ 5.1). The definition of "simple" and the trial count move z by about ±0.3.
- **Caveat:** both 2/9 (Brannen) and the form Φ = Q were noticed in the data, so this is not a prediction.
- **Pre-registered blind test:** 13 trios (heavy-light mesons, quarkonia, isoscalar pseudoscalars, light vectors, octet and heavy baryons, electroweak bosons) gave 0 hits for Q and 0 for δ.
- **The Φ = Q rule on the same 13 trios:** fit to the two lighter masses, predict the heaviest. It **fails all 13**, by 3% to 780%, i.e. 500 to 2×10⁵σ. The rule is specific to the leptons. For the leptons it has a second root (Q = 0.712, m_τ = 1947 MeV), which the data exclude.
- **Prior sensitivity:** the probability for Q ranges over 1.6×10⁻⁴ to 4.0×10⁻⁴ across ratio priors (10–1000, 3–3000, 30–300, 100–10⁴). That moves z by about ±0.2.
- **Lattice quark sectors (FLAG 2024 ratios):**
  - up: Q = 0.8876 ± 0.0005, δ = 0.052;
  - down: Q = 0.7489 ± 0.0006, δ = 0.0996.

  Neither shares the pattern.

## 4. Failure modes
1. **Not exact.** (B² = 2, δ = 2/9) gives m_e/m_μ low by 9.8×10⁻⁶ (about 500σ). Natural candidates for the residual include (α/π)·m_e/m_μ (ratio 1.14) and (α/π)²π²/6 (ratio 0.90). With 12 candidate forms, two landing within 20% is expected, so the residual cannot be identified from its size.
2. **Scheme.** One-loop QED gives m̄(μ) = m_pole[1 − (α/π)(1 + (3/2) ln(μ/m))]. Its non-universal ln m term shifts Q by +1.2×10⁻³ at every μ, so the relation holds only for pole masses. Sumino's U(3) family gauge bosons cancel the logarithm if α_F·c = 2α. Lepton data allow such bosons above about 1–2 TeV, and Mu3e phase II probes 30–100 TeV (mixing-dependent).
3. **No extremum principle, and no natural flux stiffness.**
   - The Dirac-sea energy Σ|λ_n| = 3A does not depend on Φ at all while every eigenvalue is positive.
   - In a toy V = (κ/2)(Φ − Q)² + V_CW, the Coleman–Weinberg pull reproduces the residual only for κ/c ≈ 1.7×10⁹, which matches no natural size.
   
   The no-go itself: Every gauge-invariant function of H (tr H², tr H³, tr H⁴, det H) is stationary in Φ only at 0 or π. Φ = Q therefore requires an explicit flux action, for example S = Φ²/2 − QΦ, which treats Q as a background charge, or a tuned Chern–Simons level.
4. **No ternary phase.** Φ = 2/3 rad is not a Z₃ flux (2π/3) nor a qutrit Clifford-hierarchy phase (2π/9).

## 5. Predictions and tests
- **m_τ:** 1776.967 MeV (Φ = Q) or 1776.969 MeV (Q = 2/3); the two differ by 2.5 keV.
  - If the PDG central value holds, a 10 keV measurement (STCF class) excludes the relation at 3.9σ.
  - BESIII's planned 50 keV reaches 0.8σ.
- **Neutrinos, Φ = Q:** the unique solution is normal ordering with m = (7.88, 11.70, 50.90) meV. That gives Σ = 70.5 ± 0.5 meV, m_β = 11.8 meV and m_ββ = 0.7–10.0 meV.
  - This is disfavoured by DESI DR2 + CMB in ΛCDM (Σ < 64 meV, 95%) and allowed in w₀w_aCDM (Σ < 163 meV).
  - Using the Kıbrıs–Elbers ΛCDM likelihood (m_ν,eff = −0.075 +0.039/−0.053 eV), Φ = Q is Δχ² = 2.1 worse than the minimal normal-ordering spectrum, while Koide-2/3 is 0.08 worse.
  - In w₀w_a the penalty is Δχ² = 0.2.
  - Every normal-ordering spectrum sits at about 3.4σ in this ΛCDM likelihood.
- **Neutrinos, Q = 2/3 instead:** m₁ = 0.363 meV and Σ = 59.3 meV (normal ordering, one negative root). The 11 meV difference between the two variants is within reach of next-generation cosmology.
- **Killers:**
  - for both neutrino variants: inverted ordering at JUNO;
  - for both neutrino variants: Σ < 58.9 meV at high significance, which removes all of normal ordering;
  - for the Φ = Q variant only: a 0νββ signal above about 10 meV;
  - for the leptons: an m_τ more than 3σ from 1776.968 MeV at 10 keV precision.

## 6. Status
- **What the relation is:** a precise (10⁻⁵–10⁻⁷), statistically notable (z ≈ 5 a posteriori), non-exact and mechanism-free regularity of the charged-lepton pole masses.
- **Outlook:** it makes sharp near-term predictions for m_τ and Σmν. We do not claim it is a law. We publish it with its pre-registered blind test and failure modes so it can be killed cleanly.

## 6a. Status update (December 2026)
- **m_τ:** no new measurement since this draft. The weekly τ-mass watch (cloud task, Mondays) checks arXiv and the web. Its arXiv listing was repaired on 2026-12-12 after silently timing out.

  | value | pull vs Q = 2/3 (1776.969) | pull vs Φ = Q / δ = 2/9 (1776.9665) |
  |---|---|---|
  | PDG 2024, 1776.93 ± 0.09 MeV | −0.43σ | −0.41σ |
  | Belle II 2023, 1777.09 ± 0.08 ± 0.11 MeV ([arXiv:2305.19116](https://arxiv.org/abs/2305.19116)) | +0.89σ | +0.91σ |

  The two measurements straddle the prediction. BESIII's threshold scan aims at 50 keV; an August 2026 talk gives no value yet. The two rules differ by 2.5 keV, which only a ~1 keV measurement can separate. Both stay alive at every currently planned precision.
- **Neutrinos:**
  - JUNO's first result (Nature, June 2026) is not yet a mass-ordering measurement.
  - An exploratory combination with its first data ([arXiv:2601.09791](https://arxiv.org/abs/2601.09791), not a collaboration result) gives p(IO) = 2–2.6%. That favours the normal ordering both variants require.
  - The DESI ΛCDM penalty on Φ = Q (Δχ² = 2.1) is unchanged.
- **Unchanged:** the relation stays a precise, non-exact, mechanism-free regularity. The decisive tests are still STCF-class m_τ at ~10 keV, JUNO's ordering and cosmological Σmν near 59–71 meV.

## References
- Y. Koide, Lett. Nuovo Cim. 34 (1982) 201.
- C. A. Brannen (2006), the δ = 2/9 observation.
- Y. Sumino, JHEP 0905 (2009) 075 [0812.2090].
- Y. Koide, T. Yamashita, PLB 711 (2012) 384.
- A. Rivero, arXiv:2606.10060.
- P. Żenczykowski, PRD 87 (2013) 077302 [1301.4143].
- A. Strumia, arXiv:2610.10696.
- K. Shulga, arXiv:2605.10245.
- G. Kıbrıs, W. Elbers, arXiv:2605.21456.
- W. Elbers et al., arXiv:2503.14744.
- I. Alikhanov, arXiv:2601.18781.
- Belle II, PRD 108 (2023) 032006 [2305.19116].
- BESIII, PRD 90 (2014) 012001.
- FLAG Review 2024.
- DESI DR2 neutrino-mass analyses.
- JUNO 2025 first results.
- NuFIT 6.1.
