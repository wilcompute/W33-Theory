# Pass 12789 round (Claude track)

Baseline 6e743aa6a (Pass 12788). No new parallel commits during this pass.

## 1. First sign-free quantum Monte Carlo of qutrit links off the RK point (`explore_pass12789_gfmc.py`, `_extrap.py`)
H = (U/2) sum e^2 - J sum_p (U_p + U_p^dag), with spin-1 matrix elements, is stoquastic in the electric-flux basis. We used continuous-time Green's-function Monte Carlo with importance sampling: no time step, guide psi_T = exp(-K sum e^2 / 2) at K = U (the exact ground state of the stochastic-matrix-form point), population control by resampling.
- **Validation** (L = 2, U = J = 1, against exact diagonalisation): E0 per plaquette -3.093 against -3.134 (1.3%, population-control bias at 200 walkers). The mixed <e^2> of 0.332 against 0.441 shows the guide bias of mixed estimators for observables that do not commute with H.
- **Discriminant:** the transverse structure factor S_T(q). It is flat at the RK point (omega ~ q^2), proportional to |q| for a quantum Coulomb phase with a linear photon, and proportional to q^2 in the confined phase.

L = 6, shape S_T(q)/S_T(pi) at q = pi/3, 2pi/3, pi:

| U/J | guide (classical RK) | GFMC mixed | extrapolated 2 mixed - guide | <e^2>/link |
|---|---|---|---|---|
| 0.5 | 1.04, 1.06, 1 | 0.71, 0.93, 1 | **0.36, 0.80, 1** | 0.448 |
| 1.0 | 0.97, 0.98, 1 | 0.90, 1.04, 1 | 0.83, 1.09, 1 | 0.328 |
| 2.0 | 0.27, 0.74, 1 | 0.29, 0.79, 1 | 0.30, 0.80, 1 | 0.007 |

Reference shapes: linear photon 0.50, 0.87, 1; confined (q^2) 0.25, 0.75, 1.

- **The RK flatness is broken off the RK point.** At U/J = 0.5 the structure factor bends toward zero at small q while electric fluctuations stay large, the precursor a linear photon requires.
- **Not yet decisive.** The extrapolated shape lies between linear and q^2, and the linear extrapolation tends to over-correct, so L = 6 with mixed estimators cannot separate a linear photon from a small gap. Next: pure estimators (forward walking), L >= 8, more walkers.
- **The confined side (U/J = 2) reproduces the q^2 shape exactly,** a method check.
- **U/J = 1 stays nearly RK-flat:** the RK-type state is a good approximation there.

## 2. Engineered colour filtering and the photon window coexist
Caging phases act only on the matter-link hopping drive, while the photon window is set by the pure-link terms (U and the ring exchange J). They live in different parts of the Hamiltonian, so engineering one does not move the other at this level. Above v_R the code sector can be colour-filtered and in its Coulomb window at once.

## 3. The matter-parity dark-matter candidate
Delta_R (B-L = 2) leaves matter parity P_M = (-1)^{3(B-L)} exact. In SO(10) with a 126, all 16-fields are P_M-odd and the small Higgs representations are even, so the unique low-energy dark-matter candidates are P_M-odd complex scalar singlets or inert doublets from a 16_H, testable at the LHC through invisible Higgs decays H -> DM DM (Kadastik, Kannike and Raidal, arXiv:0903.2475; 0912.2729; 0907.1894). The code + left-right completion inherits this sector.

## 4. Is v_R above mu_0? Undetermined: the portal-sign prediction is conditional
- **mu_0 ~ 2.5e10 GeV** for M_t = 172.80 +- 0.26 GeV. With a sensitivity of about -0.5 dex per GeV, mu_0 ~ (1.9-3.4)e10 GeV at 1 sigma.
- **Two-loop v_R ~ (2.5-3.0)e10 GeV** for alpha_3 = 0.1179 +- 0.001.

The ranges overlap, so the sign of lambda_SM(v_R), and with it the Pass 12788 positive-portal requirement, is not yet decided. A top-mass determination at the ~0.1 GeV level (the FCC-ee ttbar threshold scan, already the decisive measurement on the quartic-zero map) would decide it.

## 5. Predictions of the code + left-right picture

| observable | prediction | status / test |
|---|---|---|
| proton decay p -> e+ pi0 | ~1e34-1e35 yr (minimal SO(10) completions; generic thresholds put ~40% above Super-K) | Hyper-K |
| left-right scale v_R | (0.6-4)e10 GeV in all variants; two-loop 2.75e10, at the quartic zero | indirect (unification, stability) |
| Phi-Delta_R portal sign | positive, if v_R > mu_0 | conditional; FCC-ee top mass |
| heavy right-handed neutrinos | M_N <~ 1e10 GeV; thermal leptogenesis viable | indirect |
| cosmic strings (Z2, matter parity) | G mu ~ 1e-18 to 5e-18 | below LISA; DECIGO/BBO class |
| dark matter | matter-parity-odd scalar singlet / inert doublet from a 16_H | LHC invisible Higgs decays, direct detection |
| light code remnants | none (Delta_R Higgses the code sector: no light anyons, no extra photon) | absence |
| flavour | no new flavour-changing contact operators (code-level MFV) | flavour factories: null result |
| baryon triality, N_c, N_gen | code selection: triality-protected contact operators; 3 colours, 3 generations minimal | structural |

> Revised in Pass 12790: the predictions-table entry 'positive portal if v_R > mu_0' is disfavoured (P ~ 0.05 given Super-K); v_R is a factor of a few below the quartic zero in the minimal picture.
