# Optical-free Regge gravity: nonlinear local elimination and lapse positivity

This packet extends the seven-edge Regge factorization in Life v0.228. It uses actual Freudenthal tetrahedra, not an arbitrary tensor-mode ansatz. Run `python -B nonlinear_optical.py` and `python -B lapse_quadrature.py` with NumPy, SciPy and SymPy.

## Nonlinear optical mode from a single geometric action

The body diagonal joins 000 to 111. The remaining six cube vertices form the cyclic ring 100,110,010,011,001,101. There are six tetrahedra sharing the body edge. Write squared body distance Q, other squared distances q, and l=sqrt(Q). The ring vertex i has axial coordinate z_i=(q_{0i}-q_{1i}+Q)/(2l) and radius r_i=sqrt(q_{0i}-z_i²). The exact body deficit is

    delta(Q,q)=2pi - sum_i acos((r_i²+r_{i+1}²+(z_i-z_{i+1})²-q_{i,i+1})/(2r_i r_{i+1})).

For positive nondegenerate tetrahedra in a neighborhood of the supplied flat cube, delta=0 is necessary and sufficient for actual local embedding in Euclidean 3-space: start with an arbitrary azimuth, put consecutive ring vertices at angular separation given by the arccos, and the last returns to the first exactly. This is also the stationary equation of the native spatial Regge action S=sum_e sqrt(q_e) delta_e with all other edges fixed, by Schläfli. Each body edge belongs to only one cube. For any supplied flat positive metric g the earlier exact Regge Hessian gives d²S/dQ² = -1/(2sqrt(det g)), nonzero. Thus the implicit-function theorem gives a local smooth, unique, nonlinear function Q(q) eliminating this curvature channel, whose first derivative is -1/2 on six ring axial edges, +1/2 on six face diagonals, and 0 on six other axial edges. This is exactly the previously derived optical coordinate row, not a fitted constraint. In the sign convention with Hamiltonian spatial energy -S the stationary branch is a local energy minimum.

Three positive metrics (Euclidean, native g=I-J/4 and an anisotropic sheared metric) verified: 54 independent derivative components differ from these values by at most 8.89e-10; 300 actual randomly perturbed vertex embeddings reconstruct Q within 2.67e-15 (linearizing alone incurs errors up to 1.09e-4). On 27-cube periodic meshes, all body-edge deficits are below 1.78e-15 after independent elimination, while 31 remaining edges acquire curvature; native maximum remaining deficit .007006. The reduced geometry is therefore not forced globally flat.

This is nonlinear *spatial* elimination, not a derivation of 4D Einstein dynamics. Coupling a general spatial lapse before elimination can change the stationarity equation. Eliminating this mode at fixed unit lapse then introducing a scalar constraint remains a choice, and a kinetic term and exact nonlinear constraint closure remain unproved. Numerical roots test the local branch, not a global embedding theorem for arbitrary edge lengths.

## Positive lapse tradeoff and exact strict-local no-go

At flat native metric squared axis, face-diagonal and body lengths are 3/4, 1, 3/4. Keep each axial lapse quadrature at true edge endpoints. On each face assign weight f at each true endpoint and 1-f at each other square vertex. The optical-free body quadrature is uniquely fixed by the previous exact optical row. Its eight anchored corner coefficients are 3f/2 at 000 and 111, and 1/4-f/2 at the other six vertices. They sum to 3/2 as required by constant lapse. All are strictly positive iff 0<f<1/2.

The same change alters the effective tensor metric in the previous Fierz–Pauli scalar row by (1-f) sin(k_i/2)sin(k_j/2) in its off-diagonals. At k=(pi,pi,pi), diagonal entries are 3/4; off-diagonals are 5/4-f. Its transverse eigenvalue f-1/2 has multiplicity two, longitudinal eigenvalue 13/4-2f. Thus the plain positive cube quadrature loses the SPD kinetic construction; f=1/2 gives zero transverse eigenvalue. This is a sharp family-specific tradeoff. Because the transverse eigenvalues start positive at k=0 and become negative at k=pi along the diagonal, they must vanish somewhere.

A stronger impossibility applies to preserving the *original* scalar row by a finite translation-invariant common smearing W and any finite gauge-null correction. In anchored coordinates the original optical-free body quadrature is positive 3/2 at the two extremes and negative -1/4 at all other corners. Project all three-dimensional kernel coefficients onto integer x_2-x_3 by summing the coefficients with each fixed value. A gradient correction of the form d·(v(x+d)-v(x)) telescopes away for both d=e1 and d=(1,1,1). The projected e1 lapse is exactly (3/2) W_projected. If all edge lapse weights are nonnegative, W_projected is nonnegative even if W itself had signs. The body projection is the convolution

    [(5/2) delta_0 - (1/2)(delta_{-1}+delta_{+1})] * W_projected.

For any finite nonzero projected kernel, its coefficient immediately beyond its largest occupied index equals minus half the final positive coefficient. This contradicts body positivity. Thus no compactly supported common scalar smearing (signed or unsigned) and arbitrary compact gauge dressing can simultaneously preserve that scalar and positive edge lapses. More generally the same argument applies to any finite difference in the actual Hessian kernel, not only an explicitly local gauge potential: at generic nonzero k=(0,t,-t), the exact flat Hessian kernel is the vertex-gauge space and its e1 and body components vanish. Laurent-polynomial continuity also covers t=0. It does not exclude a different scalar row involving new native geometry or extra variables.

There is an exact exponentially local repair if strict compact support is relaxed. Let w(x)=q^{|x|_1}, 1/2<q<1. Convolve all previous lapse kernels with the normalized positive w. Each negative body coefficient lies at a corner adjacent to one of the two positive corners, with distance one, so the convolved body coefficient is bounded below by

    [3/2-3/(4q)] [w(x)+w(x-(1,1,1))] > 0.

The Fourier multiplier is a product of strictly positive one-dimensional factors (1-q)²/(1-2q cos k+q²). Therefore all edge lapse weights are positive, the scalar constraint is equivalent at every Fourier mode and the previous finite-range physical kinetic Hamiltonian remains unchanged. On a finite torus use periodized w; this gives exact all-site support. Its infinite-lattice limit has exponential tails, not strict finite range. A local field solving a screened difference equation could represent this kernel, but the auxiliary field dynamics and causal interpretation would have to be supplied or derived; instantaneous inversion alone is not a causal mechanism.

Replayed exact rational inequalities at 5,184 lattice sites; 5 periodic sizes verify positivity and nonzero Fourier multipliers. The Fourier lower bound at q=2/3 is 6.4e-5 after normalization, so the repair has a conditioning cost; this is not a free microscopic derivation.

## Parallel reconciliation

Reviewed parallel commit fbfbc98f416b4e66bffa8848368f981f949fb32b, specifically the full static tensor derivation in README and tensor.py. The static odds model derives a conserved lattice two-clock stress Q via a bilinear polarization and inverts the actual seven-edge optical-free Regge Hessian on harmonic pairs. Its residual fourth-order trace correction, static ansatz, zero-total-momentum issue and lack of nonlinear variational stress remain. Here the spatial optical degree is extended to its genuine nonlinear stationarity condition, and lapse positivity isolated; no claim of exact nonlinear gravitational constraint algebra or unique action. 

External mathematical context: Bahr and Dittrich, [(Broken) Gauge symmetries and constraints in Regge calculus](https://arxiv.org/abs/0905.1670); Dittrich and Höhn, [From covariant to canonical formulations of discrete gravity](https://arxiv.org/abs/0912.1817). Their exact flat-background constraints and broken curved Regge gauge symmetries motivate checking the nonlinear problem rather than declaring closure from linear Fourier tests.
