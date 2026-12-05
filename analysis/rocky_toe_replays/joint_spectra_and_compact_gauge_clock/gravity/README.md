# Fixed-weight Regge curvature density under conformal scalar evolution

On the same curved four-simplex star and supplied positive mass-lumped scalar FEM as the prior normalized-port test, define the unrenormalized port as the first variation of the smeared Regge scalar-curvature density (using the conventional action without the optional factor of two):
`F_w = sum_h w(x_h) A_h delta_h`.
Here `x` is a fixed background barycentric scalar; we hold the windows, domain, background lengths, hinge coordinates, mass units and times fixed across refinements. The windows are C-infinity bumps in (.06,.30) and (.62,.88); each hinge samples the bump at its centroid. This is a fixed geometric smear, not an inference about a physical observer's clock or invariant length under metric perturbations. Both derivatives, `A_h d(delta_h)` and `delta_h dA_h`, enter, under `d(s_ij)=s_ij(u_i+u_j)/2`. Fine interior deficits are inherited solely on the fourteen coarse interior hinges, covered once in the new area term (8 type a, 6 type b; exactly m^2 subtriangles per hinge type count). Boundary triangles carry zero bump at x=0. Full linearization matches an independent signed-deficit, perturbed-length central difference to 6.8e-8 absolute at m=4; an independent dense eigensolve also matches that mesh's time propagation.

The unsheared static background is itself a calibration: each coarse triangle's x-coordinate has physical area density 2 A_h (1-x), since x is one of its barycentric coordinates. Thus the limiting calibrated signed readings are -2.93584725 and -.96966500 (smooth one-dimensional quadrature), compared with m20 -2.94920847 and -.96748573. At m20 the deficit derivative detects no constant plateau to within 6.4e-12, as required by local scale invariance of dihedral angles; the area derivative detects the nonzero background reading. A constant plateau covers all vertices of every contributing simplex and vanishes at the fixed boundary.

With H the mass-normalized stiffness, the two imposed dynamics are `A=I+H` and `A=I+H/m^2`; measure the impulse kernel `sin(t sqrt(A))/sqrt(A)`. In addition to coupling two curvature-density ports, place a bounded smooth conformal velocity source over the left window using mass-lumped volume (canonically `sqrt(M)*w`). There is no unit normalization of the resulting numbers. Numerical Chebyshev recurrence internally normalizes vectors only to apply a tail check, and restores the exact norms. Some tiny samples are cancellation-sensitive floating-point estimates, not interval-certified. Compact time averaging is with a second unit-integral bump over each stated interval.

| m | Smooth to curvature, t=.02 | Smooth to curvature, t=.10 | Smooth to curvature, [.07,.12] time average | Same average, unit link |
|---:|---:|---:|---:|---:|
|12| -6.67e-7 | -.1111 | -.1005 | -2.27e-9 |
|16| -1.37e-8 | -.1273 | -.1196 | -4.96e-14 |
|20| -1.66e-10 | -.1418 | -.1254 | -1.16e-18 |

m20 has 1,280,000 four-simplices and 49,021 free vertices. Its smooth-source/readout supports have geodesic separation at least .06389 by the barycentric Lipschitz bound (separately from the finite graph leak). The two-curvature coupling is **not** a stable limit in these tests: the same postfront time average is -658 at m12 and -1459 at m20, and the pointwise m16/m20 samples reverse sign in some bins. Even this fixed temporal smear does not establish a distributional limit for sourcing the unsmoothed transverse curvature derivative. By contrast, a smooth source shows separated prefront suppression and a substantial later response of the curvature readout, with refinement drift still visible. Neither is a graviton calculation: the propagation operator is conformal scalar FEM, not a tensor Regge evolution. The speed unit was imposed.

## Why the frozen-clock result survives restoring all units

The shape list is finite, each node has bounded-valence star, and each local term in the covector is O(m^-2): area scales as m^-2, angle derivatives w.r.t. nodal u are O(1), and the original inherited deficits are fixed. Each vertex mass is bounded below by a positive constant times m^-4, so the mass-weighted covectors have bounded components and O(m^2) Euclidean norm. The smooth volume source has O(1) norm. The port support graph distance grows at least .32m-O(1), because each edge changes x by at most 1/m and the stencils reach at most O(1/m) beyond their windows. For any fixed a>0, the normalized Chebyshev/Bessel tail from the prior check bounds the raw curvature pair by
`C m^4 * 2t exp(t sqrt(rho) sinh(a)-2 d a)/(1-exp(-2a))`.
For the unit-link clock rho is bounded uniformly in m, hence the physical-weight answer necessarily tends to zero at every fixed t. For the fixed clock `sqrt(rho)<=C' m`, the exponent still guarantees prefront decay for `t < .64/C'` by taking a small enough; the bound does not identify the geometric front or assert postfront convergence.

## Replay

Use the [pinned geometry implementation](https://github.com/wilcompute/W33-Theory/blob/0b4a1f8a98dc3964187f42a76b6ea458f66d870c/analysis/rocky_toe_replays/conditional_photon_auxiliary_gravity/regge_hierarchy_aux.js) as the argument:

```sh
node density_assembly.js regge_hierarchy_aux.js 4 6 8 12 16 20 > density.jsonl
node density_fd.js regge_hierarchy_aux.js density.jsonl
OPENBLAS_NUM_THREADS=1 python density_response.py density.jsonl
```
