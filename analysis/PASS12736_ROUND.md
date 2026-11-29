# Pass 12736: one relation, "total flux = Koide ratio" (3δ = Q), fitted to m_e/m_μ alone, returns Q = 2/3 to 1×10⁻⁷ and m_τ = 1776.967 MeV. Given Q = 2/3, m_e/m_μ pins δ to 2/9 within 1.8×10⁻⁷, giving look-elsewhere z ≈ 5.1 (a posteriori). As exact laws the two rules are excluded: they miss m_e by 1×10⁻⁵, while m_e/m_μ is measured to 2×10⁻⁸. Lattice quark triangles do not share the pattern. A tau-mass watcher has been added.

Claude track. **Not a theory of everything.**
- Script: `explore_pass12736_round.py`.
- Watcher: `analysis/tau_mass_watch.py`.
- Tests: `tests/test_toe_pass12736.py`, 4 tests passing.

## (1) The triangle is complete; what δ really encodes
- **No room for extra terms:** a 3-site circulant has exactly three real parameters (A, B, δ). On a triangle every pair of sites is nearest-neighbour, so a "next-neighbour" correction does not exist.
- **What depends on δ:** every symmetric function depends on δ only through cos 3δ: det H/A³ = 1 − 3B²/4 + (B³/4) cos 3δ.
- **With B² = 2:** √(m_e m_μ m_τ)/A³ = −1/2 + cos(3δ)/√2. This is 0.055707, against 0.055706 from 3δ = 2/3. So δ = 2/9 is a statement about the product of the three masses, i.e. about the electron.
- **The τ/μ gap:** m_τ/m_μ runs from 13.9 at the zero mode (δ = π/12) to 16.8 at δ = 2/9, a smooth function of the same δ. No extra physics is needed for the 13.9 → 16.8 gap.

## (6) One principle instead of two
- **The fit:** impose only that **the total flux through the triangle equals its Koide ratio** (3δ = Q, B² = 6Q − 2, with no 2/3 put in). Fitting A and Q to m_e/m_μ gives **Q = 0.66666656** (Q − 2/3 = −1.1×10⁻⁷) and **m_τ = 1776.967 MeV** (+0.41σ from PDG).
- **Caveat:** the form 3δ = Q was noticed from the data (Pass 12734), so it is not an independent test. It is the most compact statement of the coincidence.

## (7) Conditional precision (sharpens Pass 12734)
- **What changes:** with B² = 2, m_e/m_μ alone (no m_τ) fixes δ* = 0.222222047, which is 2/9 − 1.75×10⁻⁷.
- **Chance:** the probability that δ lands that close to one of the 16 simple phases in its window is 1.9×10⁻⁵. Combined with Q (1.3×10⁻³ across formulas) and about 9 effective trials, **global p ≈ 2×10⁻⁷, z ≈ 5.1**.
- **Why Pass 12734 was too conservative:** its δ tolerance of 6.3×10⁻⁶ came from m_τ, while δ is really fixed far more tightly by m_e/m_μ once Q is fixed.
- **Caveats:**
  1. 2/9 was found a posteriori (Brannen 2006). The choice of phase set and the trial count move z by about ±0.3.
  2. **The rules are not exact:** together they predict m_e 1×10⁻⁵ low, against a measurement precision of 2×10⁻⁸. Exactness is excluded by a factor of about 500, so any law must carry a 10⁻⁵ correction.
  3. Radiative (QED) shifts are 10⁻³ (Pass 12734), so no known mechanism protects a 10⁻⁵–10⁻⁷ match.

## (2) Quark triangles from scheme-independent lattice ratios (FLAG 2024)
- **Fits** (68% bands):

  | Sector | Q | B² | δ |
  |---|---|---|---|
  | up | 0.8876 [0.8871, 0.8881] | 3.33 | 0.0518 |
  | down | 0.7489 [0.7483, 0.7495] | 2.49 | 0.0996 [0.0992, 0.0999] |

- **No universal triangle:** neither sector has B² = 2, the lepton flux or the zero mode. Q_up misses 8/9 by 2.6σ and Q_down misses 3/4 by 2σ. δ_down ≈ 1/10 holds at 1σ but at the 4×10⁻³ level, which is chance (p ≈ 0.04).

## (3) Lepton flavour violation from Koide–Yamashita family bosons
- **Contact estimate of BR(μ→3e)** (α_F = 2α, lepton mixing θ):
  - at 10 TeV: 6×10⁻¹¹ (θ = 0.1) and 6×10⁻¹³ (θ = 0.01);
  - at 100 TeV: 6×10⁻¹⁵ and 6×10⁻¹⁷.
- **Reach:** SINDRUM excludes M ≲ 10 TeV at θ = 0.1. **Mu3e phase II (10⁻¹⁶) reaches about 100 TeV at θ = 0.1, or about 30 TeV at θ = 0.01**, the low end of Sumino's window.

## (4) Random-triangle ensemble (Gaussian Hermitian with a positive shift)
- **Results:**
  - P(|B² − 2| < 0.01) = 0.002 (density 0.11 per unit B²);
  - P(near-zero mode) = 0.05;
  - P(zero mode | B² ≈ 2) = 0.12.
- **Reading:** equipartition plus a near-massless state is not rare at percent level. Only the 10⁻⁵–10⁻⁷ precision is rare. Under this prior, Q alone within 3×10⁻⁵ has p ≈ 7×10⁻⁶ (stricter than the log-uniform prior of Pass 12734).

## (5) Tau-mass watcher
- **Script:** `analysis/tau_mass_watch.py` lists new arXiv hep-ex/hep-ph tau-mass papers and computes the pulls of any new value against 1776.9690 (Q) and 1776.9665 (δ). Today: −0.43σ and −0.41σ.
- **Schedule:** a weekly cloud scheduled task runs it (Mondays 09:00 New York).

## Status
- **Strongest form:** "flux through the lepton triangle = its Koide ratio" with m_e/m_μ outputs Q = 2/3 (10⁻⁷) and m_τ (0.4σ).
- **Significance:** z ≈ 5 against chance (a posteriori), not exact (10⁻⁵ residual), and no mechanism (QED 10⁻³).
- **Quarks:** do not share it.
- **Decisive:** m_τ at 10 keV, and a mechanism that produces a 10⁻⁵ residual.
