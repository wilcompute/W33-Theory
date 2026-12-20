# Request for a hostile review

Please try to break `flavour_note.pdf` (source `flavour_note.tex`) in this folder. Do not extend the model. Assume it is wrong and find out where.

## Do this without reading our code first

1. **Loop coefficients.** One loop, SO(10) with fermions 16, 10, 45 per family and only the two doublets H_L, H_R of a 16 light. In units where x_U, x_D are the couplings of the singlet partners, we claim for the light-doublet leg plus vertex:
   down from 45: −1/2, lepton from 45: −3/8, down from 10: +1/2, lepton from 10: +1.
   Derive them your own way. First reproduce the Standard Model values (+1/2 and −3/2).
2. **Symmetry claim.** "The light down and lepton matrices are symmetric in family for any number of 10s unless a 45 vacuum enters." Prove it or give a counterexample.
3. **Fit.** Equations 3 to 5 with the inputs of arXiv:2510.01312, Table 2. Is χ² about 2.5 with 10 numbers for 13 observables? Is the minimum unique?

## Then attack the statistics

4. The random test replaces only the CKM input. Is that the right null? Try random quark mass ratios as well, and other priors for the angles.
5. Many textures were tried before this one (Passes 13005 to 13007). Estimate an honest global chance.
6. Is m_mu/m_e really one test, and is our 3% to 33% range fair?

## Then attack the physics

7. Does any operator allowed by the symmetries spoil the form of M_D (a symmetric arrow term, aaᵀ, S²)? How large may each be?
8. Is the hierarchy between S and r (10⁻⁴) stable against loops?
9. **Strong CP (new section 5 of the draft).** We claim that family-universal couplings and Hermitian partner masses make the whole two-loop result of arXiv:2109.01630, eq. 12, vanish. Check the traces. Then check the crossed diagrams with one U and one Q partner: the momentum routing, the integral in `analysis/toe_pass13018_theta.py` and the claim that they vanish for M_Q = M_U. Are gauge-boson diagrams with the same flavour structure larger? This is the point where an error would kill the model.
10. Does the light lepton doublet of the third family violate universality or anything else that is measured?

## Known weak points, no need to report

The factor 3, the unit coefficient and k = 0.85 are not derived. No vacuum potential is given. The baryon asymmetry is not explained. The neutrino angles are fitted, not predicted.

## Format

For each point: claim, what you did, result, verdict (holds, fails, unclear). Lead with anything that fails.

## A second target

`analysis/PASS13018_ROUND.md`, section 3: dark matter, unification, neutrino scale, wash-in leptogenesis and proton decay in one strip of (M_t, alpha_s). Try to close the window. Weakest points: the primordial electron charge has no source, the nucleosynthesis bound is rough, and threshold corrections were set to zero. `analysis/PASS13019_ROUND.md` shows that realistic thresholds remove the narrow strip. Check whether anything testable is left.

## Universality

The strong CP result needs family-universal couplings to about 3 parts in 10 000 (`analysis/PASS13021_ROUND.md`, section 3). What protects this against higher-dimensional operators? If nothing does, the strong CP claim fails.
