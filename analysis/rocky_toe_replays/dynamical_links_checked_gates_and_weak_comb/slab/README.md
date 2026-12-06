# Dynamical holonomies and the cut current in a finite Wilson cylinder

This is a 2D Wilson model on four open normal layers and one compact transverse cell per layer (two Wilson orbitals on each layer), not a 4-spatial-dimensional Weyl anomaly calculation. The Hilbert space contains four canonical fermions on eight orbitals and quantized gauge links. Each transverse holonomy has three angle states. One static charge per layer ensures the global Gauss constraint under open normal boundary conditions. In normal-link gauge, the physical electric trit on link j is the cumulative charge through layer j, E_j = ∑_{i≤j}(N_i−1) mod 3. Thus the gauge-fixed physical sector has binomial(8,4)*3^4 = 5,670 states; a normal hopping matrix element includes the corresponding exact electric shift in the unreduced sector. The two-orbital hopping signs are canonical Fock signs, including when there is more than one fermion in a layer.

For normal momentum k and an applied transverse twist p, the free symbol of the background-free model is sin(p) X + sin(k) Y + [m+2−cos(p)−cos(k)] Z. In the actual simulation the transverse phase in layer j is p + 2π q_j/3 with quantum q_j. The magnetic penalty costs 2 for each nonzero q_{j+1}−q_j, and also costs 2 for a nonzero reference boundary holonomy q_0. These are chosen controls. The gauge Hamiltonian has e times the centered electric trit square on normal links and −(e/3)(T+T†) on each transverse link (dropping a scalar). The latter terms change plaquette flux, while normal electric energy acts on charge-sector labels and therefore feeds back into matter. No fixed-background gauge trajectory is used in the e=.2 run.

The twist ramps from −.7 to +.7 in time 12. A numerically filtered initial state has a reported eigenvector residual; a uniform initial spectral gap is not proven. Fourth-order Runge–Kutta integrates the coupled matter/gauge amplitudes. The reported integrated current uses hopping matrix elements across the middle link and not numerical derivatives of the right-side charge. Exactly, the gauge electric and magnetic terms commute with that charge, so its derivative equals this cut current. The replay compares the two observables, a half time-step, zero electric coupling, and a free-topologically-trivial mass under the same nonzero electric coupling. No continuum, anomalous transport quantization, slab-thickness scaling, independent magnetic-flux insertion, or mirror removal is claimed.

Run `node replay.js` (no dependencies). Individual rows can be reproduced as `node replay.js m e T dt`.


## Node replay and separately controlled electric coefficients

At dt=.02, the background-only m=-1 run transfers -0.555132440, and the same geometry and bias schedule with both electric coefficients .2 transfers -0.081530448 (85.3% smaller magnitude). At dt=.01 the latter becomes -0.0815304272968, with current integral -0.0815304270582, norm deficit 2.92e-10, and maximum summed plaquette defect count .00870741. The m=+.5 trivial-mass control at both electric coefficients .2 transfers -.01315617 with maximum defect .0169453: a larger defect observable alone does not produce larger transport.

The fifth optional replay argument sets the transverse shift coefficient eT separately. At dt=.01:
- Normal electric only: `node replay.js -1 .2 12 .01 0` gives -.5468263601 with zero curvature.
- Transverse shift only: `node replay.js -1 0 12 .01 .2` gives -.0910370080, curvature peak .00863132.

Thus turning on the transverse term reproduces most of the suppression in this small model. Since each ablation also prepares its own stationary initial vector, this is not an isolation of the real-time correction at a common initial state. The finite applied bias, pinning and choice of spacetime geometry remain part of the experiment. Main default and ablation outcomes are JSON Lines files.
