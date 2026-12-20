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
9. Is strong CP still solved when the third family is mostly its partner? arXiv:1905.12722 warns that the two-loop suppression is then not guaranteed.
10. Does the light lepton doublet of the third family violate universality or anything else that is measured?

## Known weak points, no need to report

The factor 3, the unit coefficient and k = 0.85 are not derived. No vacuum potential is given. The baryon asymmetry is not explained. The neutrino angles are fitted, not predicted.

## Format

For each point: claim, what you did, result, verdict (holds, fails, unclear). Lead with anything that fails.
