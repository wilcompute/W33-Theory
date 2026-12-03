# Pass 12787 round (Claude track)

Baseline 44fda4fdd (Pass 12786). No new parallel commits during this pass.

## 1. The code sector's phases by energy, and a correction (`explore_pass12787_phases.py`)
Charges of the left-right scalars under the code's U(1)_X (X = T3_L + T3_R), its Z3 charge c = 2X mod 3, and Q = X + (B-L)/2:

| component | X | c | role |
|---|---|---|---|
| Phi neutral (T3_L = -T3_R) | 0 | 0 | electroweak breaking leaves U(1)_X **unbroken** |
| Phi charged | +-1 | 2, 1 | charged, no VEV |
| **Delta_R^0** | **-1** | **1** | condenses at v_R: **charge-1 condensate, the Higgs phase** |
| Delta_L^0 | -1 | 1 | tiny (type-II) VEV, also X-breaking |
| Delta_R, Delta_L others | +-1, 0 | | charged |

The energy-ordered picture:
1. **Above v_R:** the code's links can be in their Coulomb or deconfined phases. The vertex-code analysis (caging, colour filtering, two-site phases) decides which; it is physics of this regime.
2. **At v_R ~ 1e10 GeV:** Delta_R, a Z3-charge-1 field, condenses. In the D(Z3) dictionary that is charge condensation, so the code's gauge field enters the **Higgs** phase, whatever the caging does.
3. **At the electroweak scale:** the bidoublet's neutral components have X = 0 and leave U(1)_X untouched.

**Correction to Pass 12786:** "at low energies the code sector must sit in its deconfined (topological) Z3 phase" is wrong. The low-energy code sector is gapped but trivial (Higgs), with no light Z3 anyons. The no-double-counting conclusion stands: below v_R the X-photon is Higgsed and the SM photon is the unbroken X + (B-L)/2.

## 2. Beyond the RK point: the quantum Monte Carlo design
H = (U/2) sum e^2 - J sum_p (U_p + U_p^dag) has only non-positive off-diagonal elements in the electric-flux basis (it is stoquastic). A stochastic-series-expansion QMC with diagonal (e^2) and plaquette-flip operators is therefore sign-free at every J/U, for spin-1/2 and spin-1 links. Measured observables: imaginary-time transverse correlations of e(q) at the smallest q, whose spectral analysis gives omega(q), and the winding-energy ratios the other track uses. This is the route to the linear photon; it is recorded as a design, not run here.

## 3. Proton decay: the realistic window
Generic thresholds (Pass 12786) leave about 40% of choices above Super-K. Concrete minimal non-SUSY SO(10) models sharpen this:
- **Bertolini-Di Luzio-Malinsky (45 + 126 Higgs):** the tree-level vacuum instability is a tree-level artefact, removed by quantum effects. The model needs either a light colour octet within LHC reach or a proton lifetime accessible to megaton-scale detectors (arXiv:1205.5637, 1302.3401).
- **Babu-Khan (54 + 126 + 10, Pati-Salam intermediate scale):** an upper bound of a few x 1e35 yr (arXiv:1507.06712).

The minimal SO(10) completions of the code's left-right picture put tau(p -> e+ pi0) in roughly 1e34-1e35 yr, the Hyper-K window. That is the sharpest experimental test the programme now has.

## 4. The low-energy picture

| below v_R | mass scale | origin |
|---|---|---|
| W_R^+-, Z' (X / B-L combination) | ~g v_R ~ 1e10 GeV | Delta_R condensation (Higgses U(1)_X) |
| heavy Majorana nu_R | f v_R <~ 1e10 GeV | seesaw, leptogenesis |
| code-sector emergent excitations | gapped (Higgs phase) | Delta_R is a Z3-charge-1 condensate: no light anyons |
| SM photon | massless | unbroken Q = X + (B-L)/2 |
| SM | electroweak scale | bidoublet (X = 0) |

The programme predicts **no light remnant of the code sector**: no light Z3 anyons, no extra massless photon, and no flavour-changing contact operators. The observable traces are proton decay at Hyper-K, the vacuum-stability pattern at the quartic zero, and leptogenesis at about 1e10 GeV.

## 5. LRSM quartic boundedness scan (`explore_pass12787_phases.py`, part 5)
150 random coupling sets (beta_i = 0), 25 random-start minimisations each:
- **21% are bounded below.**
- **The simple necessary conditions** (lambda_1 > 0, rho_1 > 0, rho_1 + rho_2 > 0, 2 rho_1 + rho_3 > 0) hold in 49%, but only 44% of those are bounded. They are far from sufficient, because the mixed terms (alpha_3, rho_3, lambda_3) carve out most of the unstable region.
- **No bounded set violates them** (0 cases), consistent with their being necessary.

Stabilising the quartic zero with left-right scalars therefore works only in a constrained slice of couplings; the analytic copositivity conditions (arXiv:1907.07153) should map it exactly.

## Corrections
- **Pass 12786:** the low-energy code sector is in the Higgs phase (Delta_R is a Z3-charge-1 condensate), not the deconfined Z3 phase.
