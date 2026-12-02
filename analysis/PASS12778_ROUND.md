# Pass 12778 round (Claude track)

Baseline 2c8a22624 (the other track's 2026-12-01e pass and later). We reviewed that track's 136 commits from 2026-12-01. They independently reproduced the Pass 12777 class sums: balanced15 C_J = 491/120, R = 0.9776; local 8+6 C_J = 53/80, R = 6.0377. They also derived the fifth-order mixed term J -> J(1 - 11.6 g^2) for the local code, which is used in section 3.

## 1. Aharonov-Bohm caging of the Higgs hopping: independent confirmation and extensions (`explore_pass12778_cage.py`, `_chiral.py`)
**Priority.** The other track found this first: commits 6faf537cd, 135f10ced and 73202a02e, documented in `2026-12-01e_*` section 3, were posted the evening before ours. They gave the exhaustive Z3 character enumeration (minima 7/240 balanced, sqrt(103)/80 local), exact hopping-only quotients, and continuous phases cancelling both the leading and the mixed g^2 h^3 coefficients for the balanced code (about 390x). We arrived at the idea independently in this pass.
- **Cross-check.** Our exact two-block |J| reproduces theirs for the balanced code to 1e-9-1e-15, unphased and phased, from independently written solvers.
- **Local 8+6 code.** Choosing among the degenerate leading-order Z3 minima by the exact J gives |J| 2-8x below their stored pattern (5.4e-4 vs 4.4e-3 at g/Delta = 0.2).
- **What is new here:** exact g_m/|J| ratios with the exact matter coupling; the original SM code; phase-noise robustness; the chiral-flux torus check that answers their caveat ("complex J phase changes with h, cannot reuse real-coupling crossover uncritically"); and the 3-sublattice static realisation.

J is a sum over the representatives of the hopping logical class, and those representatives differ by X-type stabilizers. Give the link drive a Z3 phase per site, -h sum_i (omega^{k_i} X_i^A X_i^B^dag + h.c.). Each representative v then picks up omega^{k.sigma(v)}, so the class amplitudes interfere. The matter class has a single representative and g_m is untouched.

The phases are physical. For k in Z3 they are equivalent to putting one block's X stabilizers in a nontrivial eigenvalue sector, which is a Pauli-frame or Hamiltonian choice. On the triangular lattice, a 3-sublattice sector assignment (kappa_v = colour(v) k) realises the pattern +-k on every link without any drive phases: -k gives the conjugate amplitude, and 3k = 0 around each triangle.

**Method.** Patterns come from a discrete local search over the leading-order class sum. Among degenerate minima we pick the one with the best exact ratio. The exact two-block J uses Peierls phases on the coset graph, with |J| taken from the Fourier component of the three momentum levels. Without phases the solver reproduces Pass 12777 exactly.

| code | hopping reps | leading C_J: none -> Z3 | exact g_m/abs(J), g/Delta = 0.05 ... 0.3, no phases | same, Z3 phases | with 0.3 rad phase noise |
|---|---|---|---|---|---|
| original SM (15, dA=3, dB=7) | 25 | 14.08 -> 0.083 | 0.00 ... 0.22 | 0.02, 0.76, 2.47, **6.6, 15.7, 16.8** | 0 ... 4.3 (needs < 0.05 rad at g = 0.2) |
| balanced 15-qutrit (other track) | 16 | 4.09 -> 0.029 | 0.58-1.05 | **131, 98, 76, 76, 77, 55** | 11-25 |
| local 8+6 | 4 | 0.663 -> 0.127 | 5.8 ... 0.99 | **50, 80, 140, 299, 775, 71** | 53-88 |

- **No ancillas are needed.** Every SM-labelled code here deconfines once the link phases are chosen, including the original code with no added check (for g/Delta >= 0.16).
- **Robustness.** The 15-qutrit and 8+6 codes stay deconfined under 0.3 rad Gaussian phase noise. The original code is sensitive: about 0.05 rad keeps it deconfined at g/Delta = 0.2, and about 0.15 rad at g/Delta = 0.25-0.3.
- **Residual flux.** Caged J carries a phase arg J not in 2pi/3 Z, which acts as a background flux, so the effective model is a chiral clock model. On 3x3 and 3x4 tori the nine topological sectors stay degenerate to 0.0003-0.015 J at g/J = 20-50 for every flux tested. At g/J = 2.65 the flux *reduces* the sector spread from 10-13 J to 0.3-1.4 J: frustration helps deconfinement.
- **Caveats.** The search is leading order and the minima are degenerate (exact ratios differ between patterns by up to about 5x). The phases enter the dynamical microscopic link terms and the mixed g^2 h^3 term, which we did not recompute.

## 2. Frontier: deconfinement margin vs SM structure (`explore_pass12778_frontier.py`)
We scanned every bipartition of the 14-site check r = c - a (8177 splits, 16 qutrits) plus 1235 random 3-piece splits, using class-sum R at equal penalties.

| holomorphic invariants kept at weight 3 | best R (bipartitions) | hopping class size | R > 2.65 |
|---|---|---|---|
| 0 | 32.7 | 1 | 840/1725 |
| 1 | 29.1 | 1 | 1399/3446 |
| 2 | 14.6 | 2 | 666/2304 |
| 3 | 9.7 | 3 | 131/633 |
| 4 | **6.04 (the 8+6 split)** | 4 | 7/57 |

Best R x class size stays at roughly 29-33: each invariant kept costs one more hopping representative. **The 8+6 split is the optimum among all bipartitions keeping all four invariants.** No 3-piece split that keeps all four is deconfined (best 2.35).

**Other track's split codes, re-evaluated with class sums** (they quoted per-representative ranges):

| code | qutrits | hopping class | R (class sum) |
|---|---|---|---|
| cap 3 | 28 | 1 | 10.67, deconfined |
| cap 4 | 19 | 4 | **1.39**, not deconfined; their 2x2 gauge-Higgs run used g_m/J = 4 |
| cap 5 | 17 | 8 | 0.34 |
| cap 6 | 17 | 9 | 0.20 |

Section 1 makes this trade-off largely moot: caging restores the margin at any class size.

**Penalty asymmetry (tinker).** Scaling every hopping-side (S_A) penalty by kappa gives R -> R kappa^(dA-1). The bare 15-qutrit code then needs kappa >= 1.65; exact couplings confirm deconfinement at kappa = 1.6 for g/Delta <= 0.15. The original code is not rescued: the exact maximum is 0.9 even at kappa = 2. Per-check optimisation is never better than uniform scaling, and the other track's onsite_scale knob is the same lever.

## 3. The 8+6 code end to end (`explore_pass12778_endtoend.py`)
The chain runs: exact separate couplings, then the other track's mixed fifth-order term, then the vertex-lattice Z3 clock model on 3x3 and 3x4 tori, read out as the twist-sector splitting r = Delta_tw / classical cost. With separate couplings, the 3x4 torus keeps its topological degeneracy for g/Delta <= 0.20 (r <= 0.014) and loses it by 0.25 (r = 0.80). The g_m/J = 2.65 edge is at g/Delta = 0.227.

The mixed term only raises g_m/J. It is trustworthy only for 11.6 g^2 < 0.5 (g/Delta < 0.21), where it cannot move the edge, so 0.23 is a conservative edge. With caging (section 1), g_m/J stays above 50 through g/Delta = 0.3. The literal microscopic simulation (4 x 16 qutrits = 3^64 states) is out of reach.

## 4. Baryon protection is baryon triality; lepton number is not protected (`explore_pass12778_lepton.py`)
- **The electroweak check carries baryon number mod 3.** On all 18327 gauge-neutral operators, Delta B = Q_4 (mod 3) identically, where Q_4 is the electroweak-bit check. It is equivalent to the generation-blind Z3 with charges (Q, u^c, d^c, L, e^c) = (0, 1, 2, 1, 1), up to hypercharge mixing. That allows LLe^c and LQd^c and forbids u^c d^c d^c: the Ibanez-Ross **baryon triality** pattern.
- **The colour checks only remove the residual Delta B = +-3.** Dropping any one of them admits only Delta B = +-3 operators, 18 each, the smallest with ten fields. Dropping Q_4 admits Delta B = +-1, +-2. Colour *twists* break the protection because they move c off the electroweak bit.
- **Lepton number is not protected.** N's power is fixed mod 3 by the logical charge. 714 allowed operators have Delta L != 0 (mod 3), and neither L nor B - L is a combination of checks. The code therefore behaves like a baryon-triality model: the proton is stable while lepton-number violation, and so Majorana neutrino masses, is allowed.
- **Anomalies.** The linear Ibanez-Ross conditions give Z3-SU(3)^2: 0 + 1 + 2 = 3, which cancels. Z3-SU(2)^2 gives 1 per generation, which cancels only for N_gen = 0 mod 3, independent of the hypercharge mixing. This matches the known result that baryon triality's Dai-Freed anomaly requires a multiple of three generations (Garcia-Etxebarria & Montero, JHEP 08 (2019) 003, arXiv:1808.00009).

## 5. Potts transition order (`explore_pass12778_dmrg.py`)
The 2+1D Z3 clock model is in the 3D 3-state Potts class, whose transition is weakly first order with correlation length xi ~ 10 lattice spacings on the cubic lattice (Janke & Villanova, hep-lat/9612008). Our largest torus (L = 5) and the DMRG cylinders (W = 3) are about 2x below that scale. The falling steepness with V seen in Passes 12775-12777 is therefore the expected pre-asymptotic behaviour, not evidence of a continuous transition.

DMRG results (TeNPy iDMRG, triangular cylinders, Z3 conserved): W = 3, chi = 100. The correlation length (in columns) rises monotonically with g/J, with no peak yet: 2.0: 0.55, 2.1: 0.59, 2.2: 0.63, 2.3: 0.67, 2.4: 0.73, 2.5: 0.78, 2.6: 0.85, 2.7: 0.92, 2.8: 1.01, 2.9: 1.12, 3.0: 1.24. The entanglement entropy stays near ln 3 (Z3 cat). Width 4 (chi = 160) was stopped: under shared CPU it could not finish a single point, and W = 4 << xi ~ 10 cannot settle the order anyway. Resolving the first-order jump directly needs W of about 20.

## 6. Protocol cost (`explore_pass12778_hscan.py`)
Transverse-field scan of t_ab(h) with the exact Loewdin H_eff: h = 0.3 reproduces t_ab = -1.14e-3 (21 partners, bare 243-state max P_b 0.565). The h = 0.4-0.6 points are running and will follow as an addendum. In the meantime the bound: any scheme simulating the microscopic model pays gates >~ E_max / |t_ab| = 2e4 at h = 0.3, because the ratio of energy scales (not the Trotter order) sets the cost. Qubitization (lambda t ~ 15 x 1740) does not beat it.

- **Chirped transfer fails.** A Landau-Zener sweep of a link field across the f_a/f_b resonance reaches P_b <= 0.48 in the 243-state H_eff. The field also detunes 186 other flat states, so the sweep runs through many crossings. Isolation has to come first.
- **Reverse caging can't help.** Every f_a -> f_b path flips the same four links once each, so all paths share one phase and there is nothing to interfere.

## Corrections
- **Pass 12777, section 2 ("drop one colour check and Q-bar Q-bar d^c becomes allowed").** Wrong. Dropping a colour check admits only Delta B = +-3. The Delta B = 1 operators appear under colour *twists*, which move c. Baryon number mod 3 is carried by the electroweak-bit check Q_4.
- **Other track, split codes.** The 19-site code's quoted ratio of 4-10.7 is per representative; the class sum is 1.39, not deconfined.
