# Hodge clocks, local chirality, constraints, and compact information scales

Research pass, December 30, 2026. Baseline 906bc2a (Life 0.75); parallel winner-exchange commits 2443697, 4ef716a and 5deaac66 reviewed. The latter prove three hidden height coordinates suffice for 250 regular projected quadratic responses, while two cannot cover them, and test three finite projected deficits. All changes preserved. This pass studies different operators and constraints; it does not identify such hidden coordinates with physical spacetime.

## Reproduction
Run each program with Python 3, NumPy, SciPy, SymPy. Use OPENBLAS_NUM_THREADS=1 for predictable performance. Each writes JSON to stdout; frozen JSONs are the actual runs. Programs run independently; numerical bases/timings may vary. The mathematical reports specify the respective supplied inputs, exact proofs, computational checks and limitations.

* hodge.py / hodge_dimension.py / hodge.md: arbitrary dimension Pascal-acoustic theorem from harmonic determinant Gram and Stokes, common-cone normalizations, exact local Hodge shear propagation, anisotropic counterexample. This extends prior native binary Maxwell and scalar record-wave work, rather than rebranding the known Hodge/Maxwell construction.
* orientation.py / orientation.md: exact parity-sector pair-control Lie rank, finite controlled preparation and sign clock, obstruction to preparation from uncooled mixed pointers.
* geometry.py / geometry.md: covariant Spin5 record wave and polar coordinate-gradient identity; hidden curved connection vs flat scalar-identical alternative.
* gravity.py / gravity.md: supplied 1+1 dilaton plus moving matter first-class continuum brackets, shared cone from weak closure, nonlinear evolution and high-frequency discretization limits.
* photon.py / photon.md: finite-range compact log-density Fisher obstruction; dyadic loop trial, finite-history Gaussian extension; neither derives actual fixed-coupling compact parent ground state.
* chiral.py / chiral.md: local full Fock invariant interaction, integer inertia gap, projected gauge hopping and finite crossing scaling.
* extra.py / extra.md: operational sharp parallel channel bound for a single excitation in isolated arms and exact serial multimode control. Distinguish temporal reuse and joint access.

No experimentally verified TOE, relativistic particle spectrum, full 3+1 gravity, exact native compact infrared pole, or interacting chiral slab is claimed. The reported programs and scope-limited proofs have been checked. Life 0.77 integrates the findings with corresponding claim IDs L896–L915.
