# Clocks, optical records, subdivision and self-localization

Run `python -B verify.py` in this folder with Python 3.11+, NumPy, SciPy 1.12+ and SymPy in the full repository. See Life v0.95 for proofs and assumptions. JSON outputs are reproducible fixtures. All data are simulated.

* refine.py evaluates the mixed coefficient exactly at a regular specialization and stress tests nested Lorentzian refinements. Each numerical row lists simplex count, free edges, internal triangles, expected rank, and the two smallest normalized singular values in descending order. The assertion checks their separation. The proof also uses the earlier quantum_fibre_20261231/fixed.py certificate.
* optics.py recovers spherical geometry from optical travel records and a vacuum matching condition. The two synthetic families are the constant-density and Tolman VII interiors. Radius 0.05 through 1 is sampled. The noise test perturbs angular readings only. The critical compactness marks a zero of the central lapse, not a stability criterion.
* stress.py evaluates the Einstein stress diagnostics after inversion. The independent energy is a synthetic areal-coordinate mass integral, not a proper-volume integral. The balance test omits six endpoint samples at each end due to numerical differentiation.
* clocks.py compares the full ordered spectra on fixed spatial edge lifts and tests a rescaling ambiguity in coupling. The clock scaling is a hypothesis being tested.
* selfwall.py evolves the two-component mean-field restriction. The initial electric field obeys a signed Gauss constraint. Ends reflect. Trials stop before the main fronts hit the ends. Rows report cycle count, weight in the central 21 links and RMS link displacement.
* stability.py restricts the real derivative to the normalized input tangent, projects back onto it and checks by central differences. Short boxes truncate the stationary tails. The determinant limit uses the largest box. No nonlinear stability or quantum unitarity follows.

The pressure isotropy input is standard in perfect-fluid constructions. See Boonserm and Visser on [fluid spheres](https://homepages.ecs.vuw.ac.nz/~visser/Articles/ijmpd-17-2008-135-163), [Kitagawa on walk boundaries](https://arxiv.org/abs/1112.1882) and [Bahr and Dittrich on gauge symmetry](https://arxiv.org/abs/0905.1670).
