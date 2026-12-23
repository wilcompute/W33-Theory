# Pass 13098: three up-type partners from flux, and what they cost

> **Correction (Pass 13105):** the singlet-only fits used here stopped integrating near 4e13 GeV because of a solver failure. Corrected numbers are in `PASS13105_ROUND.md`; the stored JSON files have been regenerated.

> **Corrected in Pass 13099:** the step 6.16 came from fixing x_u = 0.6; with x_u free the first step is 6.26 +- 0.03 and the second is not measured. The seven quark normalisations take two values, not seven.

Scripts `analysis/toe_pass13098_{flux,e8,run,orbits}.py`, `research/flavour_check/{u_only,power_running}.py`; test `tests/test_toe_pass13098.py`; paper v0.6.

## 1. Up-type partner
- **Not new:** Font-Ibanez arXiv:0811.2157, Eqs. 4.2-4.5. SO(10) on a del Pezzo surface, B-L flux along a root: three pairs (3,1,1)_{4/3}, no (3,2,2). They call them exotic and D-like; Y = T3R + (B-L)/2 gives charge 2/3. Our addition: use them as the seesaw partners.
- N_X = -1 - a^2/2, N_U = 4 N_X + 3, so three is the minimum.
- All three families couple only with flux degree 3 on rational matter curves (checked: rank 3 in 5 random examples); three extra lepton-type pairs follow.
- Full-running refit with U alone: chi2 2.0 (x_u = 0.6), 4.7 (0.75), 9.5 (0.9); gamma 64.2. Steps 6.16 and 6.17 at x_u = 0.6: equal, but not 2 pi. At x_u = 0.75 they are 6.17 and 5.97.
- Open: U masses (effective operator gives 1e8 GeV, 5e11-1e17 needed); neutrino partners T, S0 are gone; geometry differs from Tian-Yau.

## 2. The n test with running
Effective power shift 0.027 at one loop, twice that allowed. n = 2: chi2 134-255. n = 1: 0.03-4.1. Exclusion stands.

## 3. Gauge loops in the mechanism for S
ln(M/S) 7.09 -> 6.99, 6.70, 5.91 for gaugino mass 0.5, 1, 2 (kappa = 1). No equal steps.

## 4. Quark normalisations: not finished
At the symmetric point no permutation symmetry relates the Q (only the identity preserves their charge sector and the ring): all 7 numbers stay independent. The nine lambda reduce from 7 to 4 orbits. The periods are not computed, so a mass fit there still cannot fail.

## 5. Couplings
U only, 3e16 GeV: 38.6, 43.6, 41.2 (3/5 rule). Vector masses 1.4e16 and about 1e14 GeV. With three extra lepton pairs at 1e12 GeV: below 1e14 GeV, excluded by proton decay.

## 6. Parallel commits (1ec8bbdf9, 2a4c5357c, 632c6d259)
- **q-Pascal and E8:** counts 135, 1575, 2025, 270 confirmed with independent code. New link: N_X is odd exactly on the 135 singular points; the 120 nonsingular points are the minimal fluxes up to sign; the 2025 frames are the sets of eight orthogonal minimal fluxes. It selects no flux.
- Relational exchange: one local rule on 14175 flags. Clock: at most four consecutive perfectly distinguishable ticks. Both are model results; the authors claim no physical time.
- yukawa.md: the published fit needs U and Q with one matrix, which SO(10) does not enforce. The U-only fit avoids this.
