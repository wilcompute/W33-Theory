# Pass 12793 round (Claude track)

Baseline 2a692189c (Pass 12792). Literature:
- Cossu, Hatanaka, Hosotani and Noaki, PRD 89, 094509 (2014): phases of SU(3) with adjoint fermions on R^3 x S^1;
- Schmitt, nucl-th/0412033, and Pang, Brauner and Wang, arXiv:1010.1986: colour-spin locking in spin-one colour superconductors;
- Pace et al., PRL 127, 117205 (2021).

## 1. A photon-Jastrow guide removes the guide bias (`explore_pass12793_jastrow.py`)
- **Guide:** psi_T = exp(-(1/2) sum_k (b/|k|) |E_k|^2 - (Kl/2) sum e^2), the exact weak-coupling ground state when b = g^2. The plaquette-flip ratio needs phi = K * e on four links plus the constant 2(K(0) - K(1)). phi is rebuilt per walker each generation and updated in O(N) per move.
- **Energies are lower than with every local guide.**
  - S = 1, U/J = 0.125: -2.905 against -2.893.
  - S = 1, U = 0: -3.018 against -2.811, so the local guide was badly biased there.
  - S = 2: -4.158 against -4.146.
  - S = 3: -4.862 against -4.831.
  - S = 4: -5.292 against -5.282.
- **g^2(q) is flat in q (a free photon) and the shape is exactly linear,** for example 0.50, 0.85, 1 against 2 sin(q/2): 0.50, 0.87, 1.
- **Guide-independent:** two Jastrow strengths agree within errors for every S, and the energy-optimal b ~ g^2, as weak-coupling theory requires.

Bare g^2 = sqrt(U/2J) = 0.25 (U = 0.5, J = 4), L = 6, pure estimators:

| S | g^2 (q = pi/3, 2pi/3, pi) | alpha | <e^2>/link |
|---|---|---|---|
| 1 | 1.76, 1.81, 1.78 (b 1.5) | 1/7.1 | 0.445 |
| 1, U = 0 (ring exchange only) | 1.76, 1.87, 1.83 (b 1.4) | 1/6.9 | 0.452 |
| 1, L = 8 (q = pi/4 ... pi) | 1.69, 1.78, 1.91, 1.89 | 1/7.0 | 0.433 |
| 2 | 1.01, 1.04, 1.02 (b 0.9) | 1/12.3 | 0.807 |
| 3 | 0.73, 0.74, 0.74 (b 0.75) | 1/17 | 1.129 |
| 4 | 0.56, 0.58, 0.57 (b 0.6) | 1/22 | 1.417 |
| 8 | 0.38, 0.38, 0.36 (b 0.4) | 1/34 | 2.160 |

- **Fit:** g^2(S) = 0.16 + 1.67/S (chi^2 = 4.4 for 3 degrees of freedom).
- **Large-S limit:** of order the bare 0.25. The intercept 0.16 suggests higher-order 1/S terms.
- **Self-consistency:** at S = 8 the free-photon <e^2> for g^2 = 0.373 is 2.1 per link, against 2.16 measured.
- **For S = 1 the coupling does not depend on U** (U = 0: 1.8; U/J = 0.125: 1.78). The truncation generates U_eff = g^2 c of several J, which a bare U of 0.5 barely changes.
- **Finite size is small:** L = 8 agrees with L = 6.

**Corrections:**
- Pass 12791: the local-guide values g^2 = 1.15-1.42 (alpha ~ 1/10) were biased low. Spin-1 links have alpha ~ 1/7, still below the confinement bound alpha_c ~ 0.2 and of the same order as spin-1/2 quantum spin ice (~0.08). The Pass 12791 "floor" (g^2 insensitive to U at S = 1) is correct.
- Pass 12792:
  - "Floor overstated" is withdrawn: its U = 0 point was guide-biased.
  - The infrared weakening of g^2 at small q was also a guide artefact; g^2 is flat.
  - g^2(S = 2) = 0.77 becomes 1.02.
  - "~1.4/S" becomes 0.16 + 1.67/S.
- Rough scaling estimate, not a result: alpha = 1/137 needs g^2 = 0.092, i.e. 1.67/S + g^2_inf(U/J) <~ 0.09: S >~ 20 together with U/J <~ 0.01.

## 2. The parallel track's spin-2 collective links
- **Their model is stoquastic.** 116f3ac0d / e8b42995f use normalised spin-2 links with H = sum e^2/6 - J sum (U_p + U_p^dag), plus lambda^-2 corrections that keep the hops non-positive. In our units that is S = 2, U/J = 1/3 (bare g^2 = 0.41).
- **Result:**
  - b-scan at L = 6: b = 0.9 and 1.05 give the lowest, equal energies (E0 = -3.834) and agree, g^2 = 1.05-1.14 and 1.07-1.10;
  - b = 1.2 (-3.832) also agrees; b = 1.6 is higher (-3.719) and biased;
  - L = 8 (b = 1.1): 1.05, 1.14, 1.11, 1.04, with a linear shape (0.385, 0.645, 0.862, 1 against 0.383, 0.707, 0.924, 1);
  - so **g^2 = 1.09 +- 0.03, alpha = 1/11.5.**
- **This replaces their non-converging adaptive basis.** See `COORDINATION_NOTE_spin2_gfmc.md`.

## 3. Colour holonomies as spin-1 rotations; disclinations; adjoint QCD on a circle (`explore_pass12793_rotation.py`)
**Rotations.** Read the three colours as the helicity states m = +1, 0, -1 of a colour spin-1 (code basis = spherical basis). A rotation by theta about the quantisation axis is then diag(e^{i theta}, 1, e^{-i theta}), and the closed form gives C_J(theta) = |A0 + A1 (1 + 2 cos 2theta)|:

| theta | 0 | 45 | 60 | 75 | 90 | 120 | 180 |
|---|---|---|---|---|---|---|---|
| C_J | 4.092 | 2.050 | 1.029 (filter) | 0.282 | 0.0083 (cage) | 1.029 (filter) | 4.092 |

Real rotations in the code's Cartesian colour basis preserve sum_a q_a q_a (U^T U = 1) and never filter, so the spherical identification is essential.

**Disclinations under colour-spin locking.** In a colour-spin-locked medium (as in the spin-one colour-superconductor CSL phase, where colour and spin rotations lock), a disclination with Frank angle theta carries a colour holonomy of the above form.
- Triangular or hexagonal disclinations (60 or 120 degrees) filter.
- Square or cubic disclinations (90 degrees) cage the code sector almost completely (1/120).
- Gravity cross-link: this refines Pass 12779's caging-curvature link by lattice type. Equilateral (Niven-allowed) curvature filters; cubic curvature cages.

**Adjoint QCD on R^3 x S^1.** Class sum at the effective-potential minima of Cossu et al. (Table I):

| phase | Wilson-line phases | tr U | tr U^2 | C_J |
|---|---|---|---|---|
| X confined | Haar | 0 | <0> | neutral core, on average (annealed) |
| A deconfined | (0,0,0), (2pi/3)x3 | 3, 3omega | 3, 3omega^2 | 4.09, 2.70 |
| B split | (0,pi,pi), (2pi/3,-pi/3,-pi/3) | -1, e^{-i pi/3} | 3, 3omega^2 | 4.09, 2.70 |
| **C reconfined** | **(0, 2pi/3, -2pi/3)** | **0** | **0** | **1.029: exact static filtering** |

- **Exact static filtering at weak coupling.** The reconfined phase occurs at small circle size, so a centre-symmetric holonomy is produced perturbatively, and the class sum is filtered exactly and statically.
  - This resolves the Pass 12788 tension (QCD confinement filters only near Lambda_QCD): with adjoint matter on a small circle, filtering is available at high scales.
  - Cheeky corollary: gauginos (adjoint Majorana fermions) on a small circle also produce a centre-symmetric holonomy, so supersymmetric colour on R^3 x S^1 would filter the code at weak coupling.
- **Split phase B: a prediction.** ⟨tr P⟩ = -1 there, yet tr P^2 = 3, so it does not filter. Filtering tracks the double-winding loop: lattice studies measuring ⟨tr P^2⟩ alongside ⟨tr P⟩ test which phases filter.
- **Caging:** none of the phases reaches tr U^2 = -1.

## 4. RK approach at L = 10 (provisional)
S = 1, U = 0, V/J = 0.9, local guide Kg = 0 (exact at the RK point itself). At q = 2pi n/10, n = 1-5, g^2(q) = 0.60, 0.75, 1.06, 1.18, 1.18 (+-0.05-0.06): the coupling drops at small q, as expected if alpha -> 0 near the RK point, below the crossover k* ~ c, with an RK-flat regime above it.
- **Caveat:** the local guide produced a similar spurious small-q drop at V = 0 (Pass 12792, withdrawn here). This is provisional until an L = 8 cross-check with both guide types (running) agrees.

## 5. Status of the alpha programme
Emergent photons from small-spin links are strongly coupled: alpha ~ 1/7 (S = 1), 1/12 (S = 2), 1/22 (S = 4), and spin-1/2 ice ~1/12. The coupling falls roughly as 1/S toward a bare value set by U/J. A QED-like alpha needs many electric states per link (or fine-tuning near the RK point, where alpha -> 0 at the cost of a slow photon).

> **Addendum (Pass 12794).** The RK drop is confirmed. At L = 8, V/J = 0.9, the local uniform guide is energy-optimal (E0 -0.2550 against -0.2503 and -0.1842 for the Jastrow guides), and it gives g^2 = 0.74, 0.91, 1.13, 1.19, consistent with L = 10.
