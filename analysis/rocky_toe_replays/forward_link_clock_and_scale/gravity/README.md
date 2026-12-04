# Full curved-star graph test of the auxiliary clock scaling

This moves beyond the two line-supported ports of the preceding calculation. It assembles the entire refined curved four-simplex star with the original positive edge-length data and counts every fine simplex. The propagator, however, is a **supplied positive, mass-lumped scalar finite-element operator** for a vertex conformal perturbation, not the Regge metric Hessian or a gauge-reduced spin-2 evolution. No physical spacetime cone or propagating graviton is claimed.

For the first barycentric coordinate x on the star, use two disjoint smooth windows (.06,.30) and (.62,.88). For each fine-simplex triangle, weight its linearized deficit by unperturbed area times the window evaluated at the triangle centroid. The source is the derivative under the conformal squared-length rule ds_ij=s_ij(u_i+u_j)/2; the assembler differentiates the actual fine dihedral angle through the inverse simplex Gram matrix. Clamped outer boundary vertices are removed. Regge deficit gradients are geometric ports; the conformal-field canonical evolution remains a comparator. The two port gradients are normalized in the same mass-weighted coordinates for both clocks. Their raw norms vary considerably with m, so a decline of normalized signals is not an absolute curvature-residue statement.

## Two clocks and a limited continuum implication

With conformal field inertia M and positive stiffness K, set H=M^(-1/2) K M^(-1/2). Compare A_fixed=I+H and A_unit=I+H/m^2, with the same impulse/readout. The added I is a supplied positive onsite term. The impulse response is sin(t sqrt(A))/sqrt(A), computed by sparse Chebyshev recurrence with integrated Bessel coefficients. No parameters are fitted per port. The m=4 answer is cross-checked by a direct dense eigensolve. These full-mesh scalar clocks do not reproduce the exact static Schur equivalence of the earlier line lift; the comparison tests the refinement scaling outside that specially engineered static construction.

Every nonzero stiffness edge changes x by at most 1/m. Since each source value reaches at most O(1/m) outside its triangle window, the graph distance between supports grows at least as .32m-O(1). The spectrum of H is O(m^2): there are only finitely many affine simplex shapes, each local absolute stiffness row divided by its lumped volume scales as m^2, and the fully assembled ratio is bounded by the maximum of those local ratios. For a PSD operator with spectrum in [0,rho], Chebyshev powers of degree less than the graph distance d cannot connect the supports. The [Bessel generating function](https://dlmf.nist.gov/10.12) then bounds the normalized cross impulse response by

    2 t exp(t sqrt(rho) sinh(a)-2 d a)/(1-exp(-2a)),     a>0.

With rho bounded for A_unit, the response vanishes at every fixed time under refinement. For A_fixed, rho=O(m^2), which guarantees a positive interval of asymptotic prefront suppression; this graph estimate does not identify the physical geodesic-speed threshold. Finite graphs can leak for every positive time and the analytic estimate expressly permits this. The Euclidean geodesic lower bound printed from the support gap divided by max |grad x| on the coarse star is an independent comparison time at stipulated speed one. It is not a numerical bound on finite-m response.

## Result

The most refined mesh, m=16, has 524,288 four-simplices, 19,761 free vertices and 561,181 matrix entries. Its ports have disjoint support with geodesic separation bounded below by .04563448 and graph distance four. Well before the geometric separation bound, at t=.005/.010/.020/.040 the fixed-clock samples are roughly +2.54e-14/+1.57e-11/+1.20e-8/+7.33e-6 (the smallest are numerical only, not interval-certified). At t=.1 the fixed geometric clock gives -4.0205e-4 and the unit-link clock +3.151e-12; the latter clock displays delayed apparent response (e.g. +.001767 at t=1) at this finite mesh, not a nonzero fixed-time continuum result. The fixed-clock Laplace cross measurements at nu=1 change sign across coarse resolutions and are +2.994e-9 at m=16. The tested postfront real-time responses likewise decrease and change sign with refinement. This is evidence that the fixed clock can transmit on whole refined finite graphs, but does not certify a nonzero limiting pole, causally transporting curvature in physical gravity, or even convergence of these normalized gradient readouts. The known nonzero continuum response of the earlier engineered line lift cannot simply be transferred to this mesh.

## Replay

Use Node.js and Python with SciPy/NumPy:

```sh
node fullstar.js /path/to/regge_hierarchy_aux.js 4 6 8 12 16 > fullstar.jsonl
OPENBLAS_NUM_THREADS=1 python fullstar.py fullstar.jsonl
```

The large JSONL is generated and not committed. The geometry source is [pinned here](https://github.com/wilcompute/W33-Theory/blob/0b4a1f8a98dc3964187f42a76b6ea458f66d870c/analysis/rocky_toe_replays/conditional_photon_auxiliary_gravity/regge_hierarchy_aux.js).
