# Pass 12784 round (Claude track)

Baseline 986c37663 (Pass 12783). No new parallel commits during this pass. It executes Pass 12783's five next steps.

## 1. Qutrit quantum links have a Coulomb window: K_c ~ 1.45 (`explore_pass12784_qlink_mc.py`, `_qlink_kc.py`)
A stochastic-matrix-form (generalised Rokhsar-Kivelson) quantum-link Hamiltonian has a ground state whose squared amplitudes are the classical weight exp(-K sum e^2) over divergence-free link configurations. For qutrit links (e in {-1, 0, +1}) K is a genuine loop tension; spin-1/2 links cannot have one, since e^2 is constant. We ran classical Monte Carlo with plaquette moves on L^3 periodic lattices (L = 6, 8, 10, 12, zero winding) and measured the transverse electric structure factor at q = (2pi/L, 0, 0). The longitudinal part vanishes identically, as the Gauss law requires.

| K | S_T(q_min), L = 6 / 8 / 10 / 12 | phase |
|---|---|---|
| 0 | 0.89 / 0.90 / 0.96 / - | Coulomb |
| 1.0 | 0.436 / 0.443 / 0.443 / 0.443 (L-independent) | Coulomb |
| 1.4 | - / 0.154 / - / 0.156 (L-independent) | Coulomb |
| 1.5 | 0.046 / 0.036 / 0.019 / 0.022, with S_T L^2 roughly constant | confined |
| >= 2.0 | S_T L^2 = 0.037, constant | confined (small loops) |

- **K_c ~ 1.45 +- 0.05.** Cold (e = 0) and hot (equilibrated at K = 0) starts agree at every K (e.g. K = 1.4: <e^2> 0.1159 against 0.1158). There is no hysteresis, so the transition is continuous, as expected for a 3D loop gas.
- **Quantum reading.** The generalised-RK qutrit quantum-link Hamiltonian has emergent U(1) Coulomb correlations (pinch points) for loop tension below K_c, and confines above it. This is the first concrete Coulomb window for qutrit links. At the RK-type point the photon is expected to be soft (quadratic); a linear photon needs moving off it into the Coulomb phase, which requires quantum Monte Carlo.

## 2. The left-right scale is robust and brackets the quartic zero (`explore_pass12784_lr_sensitivity.py`)
One-loop beta coefficients, corrected from Pass 12783: b_2L = b_2R = -7/3 with a bidoublet and Delta_L, b_{B-L} = 7 (GUT-normalised), b_3 = -7.

| content (alpha_3 = 0.1169-0.1189) | v_R (GeV) | M_U (GeV) | proton lifetime proxy (yr) |
|---|---|---|---|
| 1 bidoublet + Delta_L (parity-symmetric) | 1.2-1.4e10 | 5-6e15 | **4-8e34** |
| 1 bidoublet, no Delta_L | 5.6-6.8e9 | 4-5e16 | 2-5e38 |
| 2 bidoublets + Delta_L | 3.6-4.1e10 | ~3e15 | 4-7e33 (excluded by Super-K) |
| 2 bidoublets, no Delta_L | 2.3-2.7e10 | 1.5-1.8e16 | 3-7e36 |

- **Every variant gives v_R between 5.6e9 and 4.1e10 GeV,** bracketing the SM quartic zero mu_0 ~ 2.5e10 GeV.
- **The minimal parity-symmetric model predicts p -> e+ pi0 at about 4-8e34 years:** just above Super-K's 2.4e34 and within Hyper-K's reach. The lifetime proxy M_U^4 / (alpha_U^2 m_p^5) is order of magnitude only, with no thresholds and one loop.

## 3. Confinement and caging together: the emergent sector is locked to QCD
In a partially confining colour background each coloured hopping partner, transforming as 3 or 3-bar, is weighted by the Polyakov loop l = <tr P>/3, so C_J(l) = core + (coloured amplitude) l.
- **Threshold.** For the balanced code the emergent Z3 deconfines (R > 2.65) iff **l < l* = (4/2.65 - 1.029)/3.06 ~ 0.157.**
- **Where l* falls.** The continuum renormalised Polyakov loop is of order 0.1 near the QCD crossover and rises steeply above it (Bazavov-Petreczky, arXiv:1301.3943; scheme dependent). So l* lies in the crossover region.
- **Consequence:** the emergent sector deconfines only while QCD confines. In the early universe the two transitions are locked together; in the quark-gluon plasma the coloured partners are unfiltered and the emergent sector is Higgs-side.
- **Assumption:** colour fluctuations are fast enough that the hopping sees the averaged holonomy.

## 4. Neutrino masses at v_R ~ 1e10 GeV
Heavy Majorana masses M_N = f v_R <~ 1e10 GeV sit just above the standard thermal-leptogenesis (Davidson-Ibarra) bound of order 1e9 GeV. Type-I seesaw with M_N ~ 1e10 needs Dirac Yukawas ~ 4e-3 for 0.05 eV. The left-right completion therefore carries seesaw leptogenesis at the quartic-zero scale, the same ingredient as completion A of the decision map (axion at f_a ~ mu_0 with seesaw leptogenesis).

## 5. Two ternary routes to light, compared

| | spin-1 (qutrit) quantum links | Z9 (two qutrits per link) |
|---|---|---|
| qudits per link | 1 qutrit | 2 qutrits |
| Coulomb phase | generalised-RK ground state Coulomb for K < 1.45 (section 1); off-RK linear photon needs QMC | 4D Z_N has a Coulomb phase for N >= 5 (classical, established) |
| matter charges | +-1 = the code's 2X | 3c (code's Z3 embedded) |
| code features kept | colour filtering, caging (Z3 phases) | the same, unchanged |
| cost | must stay below the loop-tension threshold | twice the link qudits |

The qutrit link is the more economical route and now has a measured window; Z9 has the more established Coulomb phase.

## Corrections
- **Pass 12783 beta coefficients** (b_2L = -3, b_{B-L} = 11/2) are replaced by -7/3 and 7. The parity-symmetric v_R moves from 6e9 to 1.3e10 GeV; the conclusion that v_R coincides with the quartic zero is unchanged and now robust across variants.

> Corrected in Pass 12788: the 'emergent sector locked to QCD' statement presumes an un-Higgsed code sector at Lambda_QCD, which the left-right completion (Delta_R condensation at v_R) excludes.
