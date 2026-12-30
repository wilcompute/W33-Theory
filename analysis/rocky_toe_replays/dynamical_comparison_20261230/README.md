# Dynamical comparison geometry and coarse-graining (2026-12-30)
Baseline 5985483, including parallel Pass13153/54 (orbital radiation, partnership endings, shared optical curvature and density ripples); Pass13155 reserved at dac2427. This pass extends dual_dynamics_20261230. Results are exact mathematical controls or labeled numerical comparators, not an established TOE.
- gravity.md: exact native Freudenthal Regge spatial Hessian, all-momentum scalar constraint, and cell-onsite kinetic obstruction.
- coarse.md: homogenization counterexamples to shared metric/cone; special conformal repair (coarse.py and conformal.py).
- photon.md: gauge-reference-free sine-plaquette pole at fixed Gaussian coupling, no compact monopole dynamics.
- orientation.md: fourth-order relative handedness coupling in a supplied Spin(4) parent.
- chiral.md: induced quartet gap in a selected 20-mode CAR comparator.
- communication.md: sharp finite-mode support theorem, correlated loss and q-Pascal/Fibonacci.
- extra.md: background entropy and finite-birth quantum-state ambiguities.
Replay each .py with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; compare JSON (some scripts print diagnostics before the final JSON). Python dependencies numpy, scipy, sympy. No hardware tests or repository-wide CI run. No experimental particle masses, gravitational coupling or complete interacting compact phase derived.
- multiboson.md: fixed-number bosonic Fock sectors give a second generalized Pascal polynomial, with sharpness in the stated no-saturation regime. All nine verifiers independently replayed and JSON results match exactly.
