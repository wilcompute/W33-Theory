# Pass 12783 round (Claude track)

Baseline b17058816 (Pass 12782 breakthroughs map). This pass works through that map's five next steps, and corrects one of its conjectures.

## 1. Confinement is colour filtering (`explore_pass12783_confinement_lr.py`, part A)
The colour holonomy that filters the coloured hopping partners has eigenvalues {1, omega, omega^2}, with trace zero on the fundamental and on Lambda^2. For SU(3) this is the **centre-symmetric holonomy**, the configuration at which the Polyakov loop vanishes, i.e. QCD's confinement point. More generally, in any confining (colour-averaging) background the Haar average kills every non-singlet colour character, so only colour singlets survive, and the neutral hopping core is all colour singlets.

| code | C_J | Haar (confining) average | gauge-neutral core | centre-symmetric holonomy |
|---|---|---|---|---|
| original | 14.083 | 2.081 | 2.083 | 2.083 |
| balanced 15 | 4.092 | 1.029 | 1.029 | 1.029 |
| local 8+6 | 0.663 | 0.663 | 0.663 | 0.663 |

**QCD confinement performs colour filtering of the emergent Higgs hopping by itself:** the balanced code goes from R = 0.98 to 3.89 at leading order with no engineered phases. The Haar values carry Monte Carlo noise of 1e-3 from 2e5 samples.

## 2. Left-right completion: correction and a sharper coincidence (part B)
We ran one loop: SM to v_R, matched 1/alpha_Y = 1/alpha_R + (2/3)/alpha_{B-L} with alpha_R = alpha_L, then minimal left-right running (bidoublet plus Delta_L and Delta_R triplets) with B-L in SO(10) units.

- **Pass 12782's conjecture v_R ~ 4e14 GeV is withdrawn.** At v_R = 4e14 the couplings alpha_3 and alpha_L meet at 7.6e16 GeV, but alpha_{B-L} misses by 17.7 in 1/alpha.
- **Exact one-loop three-way unification needs v_R ~ 6e9 GeV (M_U ~ 4.8e16 GeV),** consistent with the literature's non-SUSY left-right result M_R ~ 10^10.2, M_U ~ 10^16.4 (arXiv:1809.10577).
- **That scale coincides with the SM Higgs quartic zero mu_0 ~ 2.5e10 GeV,** the central object of the quartic-zero decision map. Left-right models matched to the SM at one loop have a large region where the Higgs vacuum is absolutely stable, because the new bosons push the quartic up (Kobakhidze and Spencer-Smith, arXiv:1305.7283).
- **Revised picture.** A minimal left-right completion broken at v_R ~ 10^10 GeV is singled out three ways: unification, the quartic zero, and vacuum stability. It is also what the code points to: the left-right twist, charged-scalar exchange, nu^c forced, and Q = X + (B-L)/2.
- **Cost:** the Pass 12780 RPV-seesaw coincidence (which wanted <nu^c> ~ 4e14) does not survive with v_N ~ 1e10 and N^2 dressing. A type-I seesaw at 1e10 GeV needs Yukawa ~ 4e-3, which is unremarkable.

## 3. First spin-1 (qutrit) U(1) quantum-link computation in 3+1D (`explore_pass12783_qlink.py`)
The lattice is the periodic 2x2x2 cubic one (24 links) with exact Gauss law and zero plane flux, H = (U/2) sum e^2 - J sum_p (U_p + h.c.).

| | spin-1/2 (quantum ice) | spin-1 (qutrit links) |
|---|---|---|
| sector dimension | 880 | 146,343 |
| plaquette connectivity | largest component 864, plus 16 frozen | largest 146,327, plus 16 frozen |
| electric term | e^2 = 1/4 constant: **no tunable Maxwell term** | genuine: <e^2> per link 0.08 -> 0.45 |
| <U_p + h.c.> per plaquette, J/U = 0.05 -> 5 | 0.376 at every J/U | **1.54 -> 3.36**, crossover near J/U ~ 0.1-0.2 |

- **A spin-1/2 link has no electric-field energy** (e^2 is constant), so it can be tuned only by an added Rokhsar-Kivelson potential.
- **A spin-1 link carries a genuine Maxwell E^2 term** and shows the full crossover from the electric (strong-coupling) regime to the magnetic regime where a 3+1D Coulomb phase would live.
- **What L = 2 cannot show:** a linear photon. It establishes that qutrit links have both terms a photon needs, with matter charges +-1 matching the code's 2X = +-1.

Next: L = 3 (spin-1 sector about 1e9, out of reach for exact diagonalisation) needs quantum Monte Carlo or a tensor network, or the other track's spectral machinery at spin 1.

## 4. The Z9 route (two qutrits per link)
Z9 gauge theory has a 4D Coulomb phase (N = 9 >= 5). The code's Z3 charges embed as Z9 charges 3c, so the codes' colour filtering and caging, which act through Z3 phases omega = e^{2 pi i/3} = (e^{2 pi i/9})^3, carry over unchanged. In the Coulomb phase the matter of charge 3 couples to the Z9 photon with strength 3e. Z9 is the qudit-native alternative to quantum links; which route has the better Coulomb window is open.

## 5. Minimal flavour violation, quantitatively
Code-allowed contact operators are generation-diagonal (Pass 12781), so the leading flavour violation is the SM's own: loop-level and Yukawa-suppressed. New-physics contact FCNCs from this sector are absent at tree level. With MFV, a loop-induced dimension-6 flavour-changing operator scales as y_t^2 V_ti V_tj / (16 pi^2 Lambda^2), allowing Lambda down to a few TeV, against ~1e5 TeV for generic contact operators in K mixing (standard MFV bounds). The code's selection rule is what moves a TOE-scale sector from the generic to the MFV column.

## Corrections
- **Pass 12782:** "v_R ~ 4e14 GeV" is withdrawn. Minimal left-right one-loop unification gives v_R ~ 6e9-1e10 GeV, coinciding with the quartic zero.

> Corrected in Pass 12784: one-loop LR beta coefficients are b_2L = b_2R = -7/3 (bidoublet + Delta_L) and b_{B-L} = 7 (GUT-normalised), not -3 and 11/2. The parity-symmetric v_R is ~1.3e10 GeV (no Delta_L: ~6e9); across variants v_R = 5.6e9-4.1e10 GeV, bracketing the quartic zero.

> Corrected in Pass 12788: QCD confinement acts at Lambda_QCD, but below v_R ~ 1e10 GeV the code sector is already Higgsed by Delta_R; in the relevant regime (above v_R) colour filtering must come from engineered link phases or the ancilla chain. The centre-symmetric-holonomy identity is unchanged as group theory.
