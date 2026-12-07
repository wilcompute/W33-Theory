# Pass 12800 round (Claude track): non-abelian links, finite size, and the gravity dictionary

## 1. SU(2) quantum links: alpha_s fixed by the SO(5) representation (`explore_pass12800_su2.py`)
In the Brower-Chandrasekharan-Wiese construction the SU(2) link is an SO(5) irrep. The left and right colour-electric fields generate SO(4), and the link components are U_mu = i J_{mu5}/sqrt(n(n+3)).
- **Defect.** For the rank-n symmetric irrep, C2 = n(n+3) and the SO(4) content is (k/2, k/2), k = 0..n. So

  **sum_mu U_mu^2 = 1 - 2(L^2 + R^2)/(n(n+3))**

  The unitarity defect is quadratic in the colour-electric field, exactly as e^2/S^2 for U(1). Verified numerically for n = 1-6 (dimensions, Casimir, and the defect spectrum k(k+2)/(n(n+3))).
- **Induced coupling.** The same plaquette argument gives U_ind = 32J/(n(n+3)) and K = J/2, hence

  **g^2_YM = 8/sqrt(n(n+3)),  alpha_s = 2/(pi sqrt(n(n+3))) ~ 2/(pi n)**

  at pure ring exchange: alpha_s = 0.318, 0.201, 0.150, 0.120 for n = 1-4.
- **Consequence.** If every gauge factor is a finite-link theory with no bare electric term, ratios of couplings are ratios of link representation sizes, e.g. alpha_2/alpha_1 = 4S/sqrt(n(n+3)) at the lattice scale, before running. The weak mixing angle and unification relations would then be statements about link representations. This is noted as structure, not fitted.
- **Not done:** the SU(2) GFMC (the sign structure has not been checked), so this is a harmonic-level prediction.

## 2. Gravity dictionary (proposal)
- **The analogy.** Ashtekar-Barbero gravity uses an SU(2) connection with canonical coupling 8 pi gamma G hbar / a^2. Identifying it with the induced SU(2) quantum-link coupling g^2 = 8/sqrt(n(n+3)) gives gamma (l_p/a)^2 = 1/(pi sqrt(n(n+3))): 0.159 for n = 1 at a = l_p. The black-hole state-counting values are gamma = 0.2375-0.274.
- **Why it is only a dictionary.** Gravity's constraints are not Yang-Mills dynamics. The point is that the parameter LQG fixes by counting representation states has a natural counterpart, the curvature-induced coupling of finite links.
- **The test.** A finite-link (rishon-type) quantisation of the connection should make the gravitational coupling at the lattice scale a function of the link representation.

## 3. A different direction: CP-symmetric hilltop dark energy against DESI DR2 (`explore_pass12800_hilltop_de.py`, `explore_pass12800_coupled_hilltop.py`)
**Data.** DESI DR2 BAO with CMB and SNe prefers evolving dark energy over Lambda at 2.8-4.2 sigma, depending on the SN sample, with w0 ~ -0.75 +- 0.06 and wa ~ -0.86 +- 0.23 (arXiv:2503.14738, 2510.16141). Some SN reanalyses reduce the significance (arXiv:2508.10514, 2511.20757).

**Idea.** Dark energy as a pseudo-Goldstone (axion-like) field, V = Lambda^4 (1 + cos(phi/f)).
- **Starting point forced by CP.** CP symmetry pins the vacuum angle at theta = 0 or pi. The theta = pi point is the top of the potential, so a CP-symmetric universe placed there must roll eventually: dark energy is forced to be dynamical. This links to the Pass 12799 conjecture that half-integer links behave as theta = pi.
- **Why now.** With f ~ M_p, m^2 = Lambda^4/f^2 ~ rho_DE/M_p^2 gives m ~ H0 automatically. This holds for any f ~ M_p pseudo-Goldstone.

**Background solution.** Omega_m = 0.31, with Lambda^4 tuned to H0, and a CPL fit over z < 2.3 weighted by rho_DE. The DESI point is taken with an approximate w0-wa correlation of -0.85.

| f/M_p | displacement delta | w0 | wa | m/H0 | chi^2 to DESI central |
|---|---|---|---|---|---|
| 0.5 | 0.6 | -0.886 | -0.184 | 2.3 | 8.8 |
| 0.7 | 1.0 | -0.857 | -0.222 | 1.8 | 8.9 |
| 1.0 | 1.0 | -0.946 | -0.081 | 1.2 | 12.0 |
| any | small | -> -1 | -> 0 | | 17.5 (Lambda limit) |

- **The thawing line.** Hilltop thawing always gives wa ~ -(1.5-2)(1 + w0) with w >= -1. (Runs whose field overshoots into oscillation, m/H0 >> 1, are excluded.) It cannot reach DESI's central point, which implies phantom crossing. The best chi^2 is ~8.8, against 17.5 for Lambda in the same metric.
- **Coupling to dark matter does not help.** An interaction with dark matter (coupled quintessence, |beta| <= 0.1 as the CMB allows) does not move the fit toward the central point (best chi^2 unchanged). Larger couplings destabilise the matter era.
- **Falsifiable prediction:** wa ~ -(1.5-2)(1 + w0) and no phantom crossing. Confirmation of DESI's central (w0, wa) would exclude the model.

## 4. Hierarchies as link phase-space areas (hypothesis and numerology, flagged)
- **The scale.** The fitted dark-energy scale has ln(M_p^4/Lambda^4) = 277.3. The known e^{-2/alpha} relation gives 274.1, a factor ~25 in rho.
- **New reading.** With 1/alpha = 2 pi S = A/2 (A = 4 pi S, the symplectic area of the link sphere, Pass 12799), the relation reads rho_Lambda ~ M_p^4 e^{-A}: vacuum energy as a tunnelling splitting whose Euclidean action is the link's phase-space area. A single geometric quantity would then set both alpha (2/A) and Lambda (e^{-A}).
- **No dynamics yet.** No dynamical calculation of such a splitting exists yet. Spin-tunnelling splittings scale as e^{-cS} with Hamiltonian-dependent c, so whether c = 4 pi for gauge links is the open test.
- **Numerology table** (not evidence):
  - ln(M_p/H0) = 138.7, against 1/alpha = 137.04 and the d = 45 pure-ring-exchange 1/alpha = 138.2-138.5;
  - ln(M_p^4/rho_Lambda) = 277.3, against 4 pi x 22 = 276.5;
  - ln(M_p/m_H) = 37.5, against 12 pi = 37.7 (12 = W33 vertex degree).

## 5. Lattice addenda (L = 8)
- **Finite size removes the 0.987 offset.** Pure ring exchange at L = 8 gives g^2 S/2 = 0.990 at S = 4 (L = 6: 0.974) and **0.999 at S = 8** (1/alpha = 50.37 against 2 pi S = 50.27, with exactly linear shape). The law alpha = 1/(2 pi S) holds to 0.1% at L = 8.
- **Consequence for the 137 numerology:** with the law exact, d = 45 gives 1/alpha = 138.2 (0.9% high) and d = 44 gives 135.1 (1.4% low). 137.036 needs d = 44.6, so no integer link dimension gives 137, and the L = 6 "bracketing" was a finite-size artefact. The d = 44/45 L = 8 runs are in progress.
- **theta = pi hypothesis disfavoured.** Spin 1 at U = 10 is Coulomb at L = 8 (linear shape 0.35, 0.75, 0.94; alpha ~ 0.27-0.30). The L = 6 run that looked confined was a finite-size or guide artefact. Integer and half-integer links are both photon-like at alpha ~ 0.3, so the Witten-effect idea has no support.
- **d = 44 and 45 at L = 8:**

  | d (S) | g^2 (S_T, 4 momenta) | 1/alpha | law |
  |---|---|---|---|
  | 45 (22) | 0.0919 +- 0.002 | 136.8 +- 3 | 138.2 |
  | 44 (21.5) | 0.0926 +- 0.002 | 135.7 +- 3 | 135.1 |

  Both agree with the law within errors. 137.036 falls between two integers: the law holds and the 137 numerology does not.
- **Spin 1/2 at L = 12:** Coulomb-like shape (0.22, 0.47, 0.75, 0.81, 1.07; linear is 0.26, 0.50, 0.71, 0.87, 0.97). But the smallest-q coupling drifts up with size: g^2(q_min) = 3.75 (L = 8), 3.82 (L = 10), 4.44 +- 0.41 (L = 12). The status is "Coulomb-like through L = 12 with possible slow infrared growth", not a settled Coulomb phase.
