# Pass 12790 round (Claude track)

Baseline b0d4dbe4e (Pass 12789). No new parallel commits during this pass.

## 1. Forward-walking (pure) estimator for the qutrit-link photon (`explore_pass12790_fw.py`)
Same continuous-time GFMC as Pass 12789. Each walker carries a ring buffer of its last 20 S_T(q) measurements, copied with it at every resampling, so the oldest slot averaged over walkers is the forward-walking estimate, free of the guide bias that pulls mixed estimates toward RK-flat.

**Running** (L = 6 and 8 at U/J = 0.5, T_fw = 0, 10, 20 generations); results follow as an addendum.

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
