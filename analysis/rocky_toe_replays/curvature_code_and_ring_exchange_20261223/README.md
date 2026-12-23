# Local curvature, ring exchange, and arithmetic quantum codes — Dec 23

Additive research continuation of dbc7fb66b4b5a343e2d66581715ee76a9358fa9c.
Reviewed incoming Pass13111 fc00ca71b4a5404e641cd8363a157e549a1457a4:
adjoint zero-fibre hypercohomology yields exactly three q/qc/l/lc
sections under that surface model; E8 bulk index does not provide net
families; explicit parity passes but theta-function mass step is at
most 0.173 versus 6.27 target. Its singular-coupling warning motivated
the independent compact HYM domain/normalization calculation here.

- FINITE_FIELD_HELICITY.md: exact GF3 curvature/gauge complexes on
  native binary torus covers, Frobenius primary rings, null-character
  arithmetic, and distance-at-least-three CSS certificates.
- grav.md: canonical local metric and prepotential factorization,
  source bounds, nonlinear Ward/collision obstruction.
- clock.md: massive charged oscillator vacuum generates all Wilson
  loops with same sign; exact native graph cycle basis and transverse
  Maxwell comparator, quantified weak-loop stiffness.
- prop.md: dark-free reciprocal CRT charge transport with isolated
  mobile band, four actual 57-cell gate controls and coherent transfer.
- matter.md: compact HYM comparison/domain selection, finite Gram limit,
  physical cubic pole and independent radial spectral control.
- compact.md: local neutral auxiliary presentations, compact torsion
  removal, native tree lifts and static relative monopole confinement.

Replay from this directory:
```sh
python finite_ternary_helicity.py 1 3
python primary_helicity.py
python null_character_census.py
python null_jet_filter.py
python certify_small_errors.py
node grav.js
node clock.js
node prop.js
node matter.js
python compact.py
```
Python requires SymPy, NumPy and SciPy; compact.py reads the sibling
polar_fugacity_arithmetic_20261222/augmented_hodge.py by default
(FIBRE_SOURCE override). All ten entry points executed; frozen JSON
includes numerical roundoff variation between runtimes. Rank results
use exact GF3 or integer arithmetic. The HYM compact theorem is a
mathematical argument with assumptions specified in matter.md, and
local spectral numerical verification is independent, not a full
compact PDE numerical solution. No full repository CI or hardware run.

This packet contains supplied canonical actions/controls and auxiliary
fields, not a derived unique TOE, physical masses, quantum gravity,
or experimentally established interacting Coulomb phase.
