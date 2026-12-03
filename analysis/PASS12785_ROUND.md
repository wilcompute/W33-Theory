# Pass 12785 round (Claude track)

Baseline 66a8f2d0b (Pass 12784). No new parallel commits during this pass.

## 1. The qutrit-link photon at the generalised-RK point (`explore_pass12785_sma.py`)
For the stochastic-matrix-form qutrit quantum-link Hamiltonian (ground state sqrt(pi), pi ~ exp(-K sum e^2), plaquette amplitudes W = sqrt(pi(C')/pi(C))), the transverse probe O = e_y(q) has first moment M1(q) = (1/2) sum_C pi(C) sum_C' W |Delta O|^2. The single-mode bound is omega(q) <= M1/S. We measured it by Monte Carlo on L = 12 at q = 2 pi n/12, n = 1..4:

| K | omega_SMA / (2 sin(q/2))^2, n = 1..4 | reading |
|---|---|---|
| 0 | 0.36, 0.34, 0.33, 0.34 | omega ~ q^2: soft RK photon |
| 0.5 | 0.52, 0.57, 0.55, 0.50 | omega ~ q^2 |
| 1.0 | 0.69, 0.76, 0.73, 0.73 | omega ~ q^2 |
| 1.4 | 1.15, 1.31, 1.04, 1.06 | omega ~ q^2, stiffest |
| 1.6 | 23.6, 6.9, 4.6, 3.7 | omega(q -> 0) finite: **gapped** |
| 2.0 | 141, 36, 18, 13 | strongly gapped |

- **Coulomb window:** the photon is the soft RK photon omega = rho(K) q^2, with rho rising from 0.34 to about 1.1 as K -> K_c ~ 1.45.
- **Confined phase:** a gap opens, independently confirming the structure-factor transition (Pass 12784).
- **Cross-check:** at K = 0 our spin-1 rho ~ 0.34 lies inside the other track's spin-1/2 quantum-ice range (0.32-0.42).
- **Still open:** the linear photon requires leaving the RK point (quantum Monte Carlo).

## 2. Two-loop SM running: v_R lands on the quartic zero; proton decay becomes marginal (`explore_pass12785_lr2loop.py`)
The SM segment uses two-loop gauge running with top-Yukawa feedback; the left-right segment stays at one loop (parity-symmetric minimal content).

| running | v_R (GeV) | M_U (GeV) | tau_p proxy (yr) |
|---|---|---|---|
| all one-loop | 1.30e10 | 5.7e15 | 5.8e34 |
| **two-loop SM below v_R** | **2.75e10** | 3.1e15 | **4.9e33** |

- **v_R moves to within 10% of the quartic zero** (mu_0 ~ 2.5e10 GeV).
- **The proton prediction drops below Super-K's 2.4e34 yr.** GUT-scale threshold corrections (not included; commonly a factor of about 1.5 in M_U, i.e. about 5 in tau) and two-loop left-right running decide it.
- **The minimal parity-symmetric model sits at the proton-decay frontier:** in tension now, or Hyper-K's to find. Either outcome is a sharp test.

## 3. Higgs quartic positivity through mu_0 (analytic, on the established quartic-zero numbers)
With tree-level matching lambda_1 = lambda_SM(v_R) + alpha^2/(4 rho) (Kobakhidze and Spencer-Smith, arXiv:1305.7283), the bidoublet quartic above v_R is positive whenever lambda_SM(v_R) >= 0, i.e. whenever v_R <= mu_0.

- **One-loop parity-symmetric (v_R ~ 1.3e10 < mu_0):** satisfied with no portal needed.
- **Two-loop and two-bidoublet variants (v_R ~ 2.5-4e10, at or just above mu_0):** they start from lambda_SM(v_R) ~ -(1-5)e-4, which the tree threshold lifts for any alpha^2 > 4 rho |lambda_SM|.
- **Every variant can be stabilised.** Positivity of the full 17-parameter left-right potential up to M_U (Chauhan, arXiv:1907.07153) is not checked here.

## 4. Early-universe hook: the emergent transition locked to QCD
The emergent Z3 deconfines only while QCD confines (Pass 12784), and the emergent crossover is in the weakly first-order 3D Potts class.
- **Where the signal would sit.** A transition at T* ~ 150 MeV (g* ~ 17) gives a sound-wave peak near f ~ 2e-8 Hz x (beta/H), which is in the pulsar-timing band for beta/H <~ 5.
- **Literature status.** QCD-scale and secluded dark-sector first-order transitions at 10-100s of MeV are live candidates for the NANOGrav 15-year signal (arXiv:2306.16219 and later fits); supermassive black hole binaries remain sufficient.
- **The missing number** is the emergent sector's latent heat relative to radiation, so this is a hook, not a prediction.

## 5. One effective Lagrangian for the pieces
Below M_U, the minimal completion suggested by Passes 12777-12785 is

L = L_LR[SU(3)_c x SU(2)_L x SU(2)_R x U(1)_{B-L}; Phi(2,2,0), Delta_R(1,3,2), Delta_L(3,1,2); 3 x 16 incl. nu^c] + L_code[emergent Z3 / U(1)_X links, matter of 2X = +-1]

with these ingredients:
- **Left-right sector.** <Delta_R> = v_R ~ 1-3e10 GeV, at the SM quartic zero, with tree portal thresholds keeping the bidoublet quartic positive (section 3); seesaw leptogenesis with M_N ~ f v_R.
- **Code sector.** X = T3_L + T3_R couples to the emergent links. It is anomaly-free only with nu^c (Pass 12782), and Q = X + (B-L)/2 identifies electromagnetism with the left-right combination. In the qutrit-link realisation, the photon of X is in a Coulomb window for loop tension K < 1.45 (soft at the RK point, gapped above K_c).
- **Selection rules.** The code's checks make every allowed contact operator flavour-diagonal (minimal flavour violation) and baryon-triality-preserving: proton decay arises only from the gauge sector at M_U, not from code-allowed contact operators.
- **Coupling to QCD.** The coloured hopping partners are weighted by the Polyakov loop, so the code sector is deconfined only below the QCD crossover.

**Open in this Lagrangian:** how the code-sector X photon mixes with the left-right sector's own neutral gauge bosons (one emergent and one fundamental copy of T3_L + T3_R would double-count unless one is identified with the other), the two-loop left-right segment, and the code sector's latent heat.

## References
- Kobakhidze, Spencer-Smith, arXiv:1305.7283; Chauhan, arXiv:1907.07153
- NANOGrav 15-year new-physics search, arXiv:2306.16219; QCD-matter transition fits, arXiv:2312.01824; dark-sector transitions, arXiv:2602.16822, 2502.18693, 2602.09092, 2501.15649, 2306.17086, 2501.11619
