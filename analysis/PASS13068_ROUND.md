# Pass 13068: the K4-crystal Jacobi failure is an O(a^2) lattice artefact that vanishes in the continuum limit

Data: `data/toe_pass13068.json` (computed with the parallel track's committed `crystal_constraints.py` functions at five grid sizes).

The parallel track's test of the nonlinear vector-field bracket (CRYSTAL_GRAVITY.md, crystal_constraints.py) gave a Jacobi violation of -0.011 at grid 13. The bracket is built from the lattice momentum symbol d(k), whose sine-like dispersion is not additive.

| grid n | 13 | 25 | 49 | 97 | 193 |
|---|---|---|---|---|---|
| relative violation | 0.19 | 0.047 | 0.012 | 0.0031 | 0.00079 |

Successive ratios 4.01, 3.84, 3.91, 3.96: **O(a^2) scaling. The violation vanishes as the lattice spacing goes to zero**, exactly like the product-rule defect in the same script.

**Reframing:** 'nonlinear closure fails' is a discretisation effect, not an obstruction. At finite spacing the lattice algebra closes up to O((ka)^2) corrections. A lapse field is not needed to repair closure. It remains needed for the static self-energy (Passes 13057-58).

Still open: an exact (finite-spacing) closed bracket, or a proof that the continuum limit of the exchange dynamics is general relativity.
