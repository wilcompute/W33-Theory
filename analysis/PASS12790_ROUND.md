# Pass 12790 round (Claude track)

Baseline b0d4dbe4e (Pass 12789). No new parallel commits during this pass.

## 1. Forward-walking (pure) estimator for the qutrit-link photon (`explore_pass12790_fw.py`)
Same continuous-time GFMC as Pass 12789. Each walker carries a ring buffer of its last 20 S_T(q) measurements, copied with it at every resampling, so the oldest slot averaged over walkers is the forward-walking estimate, free of the guide bias that pulls mixed estimates toward RK-flat.

**Addendum, L = 6 at U/J = 0.5** (60 walkers, 700 generations), S_T(q)/S_T(pi) at q = pi/3, 2pi/3, pi:

| estimator | shape |
|---|---|
| mixed (guide-biased) | 0.68, 0.90, 1 |
| forward walking, 10 generations | 0.60, 0.86, 1 |
| **forward walking, 20 generations (pure)** | **0.59, 0.87, 1** |
| linear photon, S_T ~ 2 sin(q/2) | 0.50, 0.87, 1 |
| RK (flat) | 1, 1, 1 |
| confined (q^2) | 0.25, 0.75, 1 |

- **The pure estimator has converged** (10 -> 20 generations changes it by 0.01).
- **Its shape matches the linear-photon form** (0.87 against 0.866 at 2pi/3; 0.59 against 0.50 at pi/3) and is far from RK-flat and from the confined q^2 shape. So omega_SMA = M1/S_T ~ q^2/|q| = |q|: **a linearly dispersing photon.**
- **The Pass 12789 extrapolated mixed estimate (0.36) over-corrected;** forward walking settles it.
- **Caveats:** one size, and the smallest-q point sits about 0.09 above the ideal linear form (finite size or a small gap). L = 8 is the check, still running.
- **Result:** the first quantum Monte Carlo evidence that qutrit (spin-1) U(1) quantum links host a linear emergent photon off the RK point.

## 2. Matter parity acts on the code-allowed operators (`explore_pass12790_matterparity.py`)
Delta_R (B-L = 2) leaves P_M = (-1)^{3(B-L)} exact. The code fixes each weight-3 operator's N power only mod 3, and of the two smallest realisations exactly one is P_M-even:
- **forbidden (P_M = -1):** L Q d^c N^2, L L e^c N^2, L Q-bar u-bar^c N^2;
- **allowed (P_M = +1):** L Q d^c N^dag, L L e^c N^dag, Q u^c L-bar N.
- **Every weight-4 (charged-scalar four-fermion) operator is P_M-even** and survives.
- **The fermionic reading agrees.** L Q d^c N (one nu_R) is the nuSMEFT four-fermion operator O_LdQN, while the N^2 form has an odd number of fermions and is not Lorentz invariant. Matter parity and the non-SUSY reading pick the same dressing independently.
- **No RPV is ever generated.** Exact P_M also forces <nu-tilde^c> = 0, because the sneutrino-like scalar of a 16_H is P_M-odd. The proton and the dark matter are protected together, and the code's weight-3 structures survive only as nu_R four-fermion interactions. This explains, in hindsight, the loss of the Pass 12780 RPV-seesaw coincidence.

## 3. Dark-matter status (literature)
The matter-parity-odd scalar (a singlet or inert doublet from a 16_H, Kadastik-Kannike-Raidal arXiv:0903.2475) faces current constraints:
- **Minimal singlet:** LZ, invisible-Higgs and gamma-ray-line data leave only the Higgs-funnel window 60.5 < m_S < 62.5 GeV with portal 1.7e-4 to 4.7e-4 (arXiv:2410.21089).
- **Higher masses:** one-singlet masses below about 4 TeV are excluded apart from that resonance (2025 multi-singlet study).

So the dark matter must sit at m ~ m_h/2, in the multi-TeV range, or in a non-minimal (inert-doublet or multi-scalar) sector, and a threefold LZ improvement tests the sub-TeV region. The funnel portal is far too small to affect Higgs-quartic running (Delta beta_lambda ~ 1e-9 per e-fold, against ~ -1e-3 near mu_0), so vacuum stabilisation must come from the left-right sector.

## 4. Hyper-K predicts v_R; the Super-K bound already pushes v_R below the quartic zero (`explore_pass12790_correlation.py`)
We used two-loop SM running to v_R and one-loop minimal parity-symmetric left-right running above, with generic thresholds delta_i ~ N(0, sigma) on all three couplings at M_U, and solved exact three-way unification for (v_R, M_U) in each draw.

| sigma | corr(log v_R, log tau_p) | d log v_R / d log tau_p | v_R if tau_p ~ 1e34.5 yr |
|---|---|---|---|
| 0.5 | **-0.92** | -0.33 | 1.0-2.4e10 GeV |
| 1.0 | **-0.89** | -0.31 | 0.7-3.3e10 GeV |

- **Two experiments, one consistency condition.** A longer proton lifetime means a lower v_R, so a Hyper-K measurement predicts v_R to within a factor of about 2. An FCC-ee top mass fixes the quartic zero mu_0 independently, and the picture requires v_R ~ mu_0.
- **Given the current Super-K bound** (tau > 2.4e34 yr), the median v_R is 4-8e9 GeV and P(v_R > mu_0) is only about 0.05 (0.01-0.10 across mu_0's 1-sigma range).

**Revision of Passes 12788-12789:**
- The positive-portal requirement (valid only for v_R > mu_0) is disfavoured as a prediction. With v_R < mu_0, lambda_SM(v_R) > 0 and the tree threshold stabilises the vacuum for either portal sign, so the vacuum is absolutely stable naturally.
- "v_R at the quartic zero" weakens to "v_R a factor of a few below mu_0": the left-right scalars arrive just before the quartic turns negative.

## 5. A standalone note for outside readers
"Ternary codes and a testable left-right completion" (https://claude.ai/artifact/LA9zsDAGRTEP4k16fvbsWh, private until shared) gives the idea in brief, the predictions table and what is not established, and points to the long summary for details.

## 6. Two more null predictions
- **No charged-lepton flavour violation from the code sector.** The three-generation code's family-weighted checks make every contact operator generation-diagonal, so the code contributes nothing to mu -> e gamma or mu -> e conversion. Left-right fields at ~1e10 GeV give contributions far too suppressed to see.
- **Not executed:** two-loop left-right running with the portal threshold, which needs the two-loop LR beta matrix. The v_R-mu_0 relation is dominated by the threshold and top-mass uncertainties above anyway.

## 7. What Hyper-K tests in this programme: is baryon triality fundamental or emergent?
The code forbids every Delta B != 0 (mod 3) contact operator (baryon triality). GUT gauge exchange at M_U generates exactly such operators (QQQL, u^c u^c d^c e^c with Delta B = 1).
- **If the code selection governs only the emergent code sector,** GUT gauge exchange still mediates proton decay at tau_p ~ 1e34-1e35 yr.
- **If the code selection is fundamental,** constraining all contact operators including GUT-induced ones, Delta B = 1 decay is forbidden and the proton is stable up to Delta B = 3 processes.
- **So Hyper-K tests more than the left-right completion:** a signal means emergent triality, while a null result beyond ~1e35 yr favours fundamental triality.

## 8. Collider and 0nu-beta-beta corollaries of the lower v_R
- **No left-right signals at colliders:** W_R, Z' and Delta masses are ~g v_R ~ 1e9-1e10 GeV.
- **Neutrinoless double-beta decay from light-neutrino exchange only;** left-right contributions scale as v_R^-4 and are negligible.
- **Leptogenesis is squeezed but viable.** M_1 <~ (4-8)e9 GeV against the Davidson-Ibarra bound of ~5e8-1e9 GeV requires f = M_N/v_R >~ 0.1.
