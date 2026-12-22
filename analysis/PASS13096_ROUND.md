# Pass 13096: up-type masses on the tangent bundle, and a relativistic tower with step 2 pi

Scripts `analysis/toe_pass13096_{up,fermat,ladder}.py`; test `tests/test_toe_pass13096.py`; paper v0.4.

## 1. Up-type masses without a partner

W = tr(Q lambda Q^c) + det(lambda), with S = l33, H_L = l23 = v, H_R = l32 = v'.
- Unbroken supersymmetry: phi_22 = v v'/S, phi_11 = 0. The up quark is massless and the one-family down determinant is also zero (lambda has rank one, so nothing new is broken).
- With a trilinear term A: phi_11 = -A k v v'/m^2. Up-type masses appear. The top needs m^2/A near v'.

**Cost.** Up masses no longer share S with M_D, so the equal-step fit does not apply. Two versions now exist: with an up-type partner (predictive, no geometry) and from the tangent bundle (geometry, no mass prediction yet).

Without the 45s, one bidoublet, D and Delta masses kept from the old fit: inverse couplings 39.9, 42.3, 42.4 at 3e16 GeV (3/5 rule), agreement to 6%. The SO(10) vector thresholds of Pass 13095 belong to the other version; the script also lists them here, for comparison only.

## 2. Vacuum values

Singlet values are flat directions of the cubic superpotential, so nothing fixes them at this order. At the most symmetric point (sum x^3, sum y^3, bilinear) each single value gives the 7x7 D matrix rank 5 to 7, with one entry per row. The hierarchy does not come from symmetry alone. Not settled: the three net families after the mirrors decouple.

## 3. Fit of all masses to the geometry

Not run, because it cannot fail at present: 6 (up) + 6 + 3 (D) free real numbers against 10 quark data, and the kinetic terms are unknown. It becomes a test once the kinetic terms and vacuum values are computed.

## 4. Ladder model

Ladder gap equation, solved numerically: steps equal pi/sqrt(alpha/alpha_c - 1) to four decimals from the first level on. Data need alpha/alpha_c = 1.251 +- 0.002; 5/4 gives 2 pi. The heaviest level lies a factor 102 below the cutoff, so 1.5e17 GeV gives a cutoff of 1.5e19 GeV, near the Planck mass (order-one accuracy only).
Prior art: Blumhofer and Hutter, hep-ph/9605393 (1997), families from an improved gap equation with ratios near e^pi and e^(2 pi). Open: what fixes 5/4, a coupling constant over seven decades, stability. Found after seeing the data.

## 5. Reading

- W33 book, about the first 8 pages: clear about its status; it says that no Standard Model quantity is derived from the geometry alone.
- Holonet book, abstract and contents: the abstract claims "no fitted parameters", tri-bimaximal neutrino mixing and n_s = 29/30. Exact tri-bimaximal mixing has theta_13 = 0, which is excluded by experiment (about 8.6 degrees). The abstract contradicts the status box of the W33 book and should be revised by the author.
- Parallel 05443ab81, 278515484: a local, gapped selector for the allowed genera; a proof that E8 and eight copies of A1 with equal index are not graded contractions of each other. No direct input to the paper.
