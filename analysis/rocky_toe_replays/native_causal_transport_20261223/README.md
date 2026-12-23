# Native causal transport, coherent 57-cell sector gates, HYM smoothing, and reciprocal charge constraints

Additive TOE research pass, 2026-12-23. Baseline 8ae792a0
([parallel reconciliation](PARALLEL_13110.md)).

- [Native propagation](NATIVE_CAUSAL_TRANSPORT.md): exact dependency cycle
  envelopes, max-plus throughput, affine SWAP drift/trapping on actual
  triangular covers, rational finite clock twist stiffness.
- [Clock holonomy](clock.md): all elementary gates closed by orientation
  loops, joint common-invariant ground space, finite gap/cover bounds.
- [57-cell](prop.md): exact order-12 pentagon gates, A20, reciprocal
  finite Gauss transport across all 360 completion labels.
- [HYM defect](matter.md): local exact U(3)-equivariant smoothing and
  radial matter minimization counterexample to forced fractional Berry.
- [Compact refinement](compact.md): genuine compact quotient electric
  lattice, local finite 2-form implementation, residual discrete group,
  unit-sheet-charge obstruction.
- [Radiation](grav.md): optimized R27 integral compiler, full circuit
  scalar census and analytically bounded tail; conserving Galerkin hierarchy.

Root runnable entry points: causal_exchange_cones.py,
causal_orientation_stats.py, clock_twist_diffusion.py,
native_swap_transport.py, swap_ensemble_moments.py, cover_swap_replay.py, rotated_carrier_walk.py.
Copied prior ground count and selector module for replay.
Independent front entry points: compact.js, prop.js, matter.js, clock.js,
grav.py. The full R27 compiler census is the longest replay (~2 min).
NumPy/SciPy/SymPy, OPENBLAS_NUM_THREADS=1. JSON outputs provided.
No full CI, hardware or completed physical TOE claimed.

All twelve entry points executed (including independent full R27 replay).
