# Toroidal exchange codes and local clocks (2026-12-31)

Eight executable investigations, building on Life 0.128 and incorporating
parallel Passes 13163 and 13164 (master 645fbf9888623a1affe13a1f291adaf71436180b).

| Verifier | Main result |
|---|---|
| winding | Actual Heawood winding modules give projective RS(8,5,4) over F7, cross-ratio Smith classification and local charge-breaking paths. |
| majorana | Optical three-arm perfect matchings, parity contextuality boundary, controlled parity and vector-spinor coupling. |
| photon | Gauge-charge loss obstruction; exact charged-record restoration and reciprocal compact ladder scattering. |
| photon_binding | Elementary species-blind CAR hops and attraction generate protected composite motion even through split paths. |
| gravity | Matrix Leibniz still fails on-shell; a retained continuous winding fixes derivative and scalar constraint algebra. |
| charge | Periodic detuning resonance and annealed-tag concavity; positive local port penalty produces uniform leakage bound. |
| clock | Disconnected-register nonfactorization from a global square-root clock, alternative static readout, exact Pascal clock-error-correcting capacity. |
| glue | One full compact-group price in 1+1D: transfer tension and separate intra-/interblock entanglement diagnostics. |

Replay all by `python verify.py` with Python, NumPy, SciPy, SymPy
and mpmath. All JSON files freeze the verifier output. Individual reports
state assumptions and distinguish theorems from numerical controls.
No physical constants derived, no confirmed TOE, no hardware experiment.
The full 3D dynamical photon, local relational clocks, native nonlinear
Einstein constraint closure, and physical chiral matter remain open.

## Parallel reconciliation

Read both new Life sections in entirety and inspected all changed-file
lists and the relevant grain, clock, numerical gauge glue, and strength
sources/diffs. Independently called the two published Python test modules'
16 advertised test functions from exact patched sources and frozen data.
Fourteen passed (including actual Newtonian weak-field solver, curved
conformal fixture and clock evolution); the two importing numba could
not start in this environment (numba is unavailable). Those are not
reported as passes. Frozen Monte Carlo assertions do not constitute a
rerun of the full Monte Carlo chains. We retained the parallel findings:
one-price S(U3 x U2) ordering in a small 4D lattice, no derivation of
1/137, cluster one-unit failure, and supplied conformal volume-clock
Newton comparator. The clock and glue controls extend, rather than
overwrite, those results.

Incoming parallel commit 91bbce758475a034a25edb69a5ff9c0ab591c526
(lapse_consistency_20261231) was also reviewed before publishing.
It strengthens the prior pointwise tertiary counterexample: an all-ring
family admits no nonzero lapse even after allowing all supplied shifts;
the fixed-source conformal volume response has logarithmic slope >=5/6.
Its four-bin redshift comparator prefers a free exponent 0.713 and
does not uniquely select simple H tracking. Our matrix counterexample
and retained continuous winding remedy concern a different algebra,
and our square-root nonfactorization tests a different reduced-clock
question. This incoming packet is preserved untouched; its tests were
not independently replayed in this pass.
