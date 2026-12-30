# Metric duality, comparison curvature, canonical constraints and recursive information

Research pass, December 30, 2026. Baseline 75944d6 (Life 0.77), including parallel winner-exchange work. New work is deliberately independent of the parallel projected-curvature certificates, which are preserved.

**Replay**: run each of the eight .py programs independently with Python 3, NumPy, SciPy, SymPy (OPENBLAS_NUM_THREADS=1 for predictable performance). The JSONs are frozen actual runs; some scripts print diagnostics before JSON. Last digits and eigenspace bases may vary.

- dual.py, gram_dual.py, dual.md: exact all-dimensional permutohedral dual weights on the binary A_d* lattice, integer harmonic Gram checks, Pascal shared cone without degree-wise fits, length-only circumcenter reconstruction, homogeneous Maxwell stress from the same weights.
- geometry.py/geometry.md: specified Lüders measurements realize shortest-path Spin rotor, exact local commutator/volume identity, Gram-only polar dual, and coherent order test.
- gravity.py/gravity.md: supplied charged 3+1 ADM bracket comparator and on-shell cone defects; complete positive quadratic electromagnetic constitutive classification; nonlinear Born–Infeld and charged mass caveats.
- orientation.py/orientation.md: parity-even two-body parent, exact thermal shell algebra, low-temperature trap and local bath repair with entropy/heat accounting.
- photon.py/photon.md: local Gaussian lift, compact coordinate wrapping retains Fisher coefficient; erasing gauge/harmonic reference can destroy it at sufficiently broad fixed variance.
- chiral.py/chiral.md: Pati–Salam family onsite completion, ordinary finite-group gauge hopping, one-dimensional weak stability, adjacent zero-mode relocation.
- extra.py/extra.md: sharp entanglement-assisted independent-arm Pascal law, heterogeneous loss, occupancy histograms and non-IID memory witness.

The reports distinguish exact identities, finite tests, supplied comparators and unresolved physical conditions. Life 0.78 adds claims L916–L937. No native 3+1 gravitational dynamics, native interacting compact photon pole, complete chiral slab, experimentally validated TOE, or derived dimensionless physical constants are claimed.
