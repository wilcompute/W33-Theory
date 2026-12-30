# Covariant mixed-record reflection wave: exact hidden sectors and spherical curvature comparator

Baseline 24436973256a0a617e8fe80d046fe66b5d1f29a4, especially winner_exchange_20261230/README.md, and preceding wave.md and geometry.md from Rocky's chord/mixed-record work. The parallel packet distinguishes calibrated scalar clocks, supplied coherent amplitude preparations and restricted stress responses. The new object couples that scalar walk to the ten-dimensional mixed Spin(5) Clifford-record geometry. It produces an exact non-Abelian connection and a discrete Bochner-type comparison on the coordinate subspace. It does not derive autonomous connection selection, general relativity, physical gravity, photon polarizations, or ultraviolet completion.

## 1. Transport of a genuinely mixed record

For clean unit pointers n_i in S³ use the previous representation J in Λ²R⁵, where the clean line is j_i = -n_i ∧ e5. The corresponding four-level density is ρ(J)=(I+H(J))/4. For an edge i,j with n_i·n_j=c>-1, let

    K_ij = n_i n_j^T - n_j n_i^T,
    R_ij = I + K_ij + K_ij²/(1+c).

This is the shortest-plane rotation in SO(4) taking n_j to n_i, identity on the orthogonal complement of their span, and R_ji=R_ij^T. It is exact parallel transport on the unit sphere along the shorter geodesic: the tangent to the geodesic rotates together with its radial normal, and the two tangent directions orthogonal to that plane stay fixed. At an antipodal pair transport is not uniquely defined; polar proper edges here are never antipodal.

Extend R to SO(5) by fixing e5. Then the induced record map is ℛ_ij:J↦R_ij J R_ij^T. It preserves the two skew radii, positivity of ρ(J), and the Euclidean coefficient norm. The spin lift implements ℛ as a unitary conjugation of the four-level density. This step is a supplied transport choice, not the dissipative partial-swap map itself. The earlier reduced collision dynamics prepared the ten-coordinate record space; it does not force shortest-plane transport.

A local vertex frame change F_i to another orthonormal frame conjugates edge components by the corresponding endpoint maps, and the entire covariant operator by the block diagonal frame transformation. This is frame covariance, not a quantum dynamical Yang–Mills gauge field.

## 2. Covariant reflection wave and a precise dark subspace

On any connected polar graph let M be the symmetric edge weight, c_ij=n_i·n_j, V_i=Σ_j M_ij(1−c_ij)/3. The previous failure-calibrated matrix is P0=I−η(2/3)D_V^{-1}L, L=diag(M1)−M, with 0<η<min h_i. It has positive holds, stationary weight π_i=V_i/Σ V. Define vertex-to-arc isometry D with blocks √P0_ij I10. Flip a directed edge arc i→j by ℛ_ji into j→i. The flip S is a unitary Hermitian involution; the coherent walk is U=S(2DD†−I). Its discriminant T=D†SD has blocks

    T_ij = sqrt(P0_ij P0_ji) ℛ_ij.

All scalar spectral mapping and Chebyshev identities from the previous packet continue to hold:

    D† U^k D = T_k(T).

Now the mixed record at each vertex decomposes into

    Λ²R⁵ = span(n_i∧e5)
            ⊕ (e5∧T_iS³)
            ⊕ (n_i∧T_iS³)
            ⊕ Λ²(T_iS³).

Every summand is preserved by transport. The first is one-dimensional scalar. The next two are isomorphic to the tangent vector representation. The last is also a tangent-vector representation by the oriented three-dimensional Hodge identification. The orientation is induced by the outward n_i and fixed ambient orientation; SO(4) transport preserves it. Consequently the mixed discriminant is exactly a direct sum of the scalar discriminant and **three identical tangent connection discriminants**, not ten copies of the scalar one. Its Laplacian (rescaled by 3/(2η)) has exactly the spectra of L0=D_V^{-1/2} L D_V^{-1/2} plus three copies of the normalized connection Laplacian L_T. This is a block decomposition theorem, independent of regularity of the mesh.

A scalar injection confined to span(j_i) is insensitive to the other nine fiber components on every tick, including vertex-resolved intermediate measurements of position (which do not mix components). Thus the tangent wave cannot be inferred from the clean scalar comparison readout. This is distinct from the extensive arc-space coin/dark sectors outside span(D,SD), not a proof of radiative gauge constraints.

For a normalized vertex field f, the positive Dirichlet form of I−T is (1/2)Σ π_i P0_ij ||f_i/√π_i−ℛ_ij f_j/√π_j||². Zero eigenvectors are exactly parallel sections. Their dimension equals the invariant dimension of all loop transports on the fiber at one basepoint, since the graph is connected. A scalar stationary mode always survives. On the regular 16-cell, and both 24/60-site mixed polar tests, exactly one injected zero mode survives. The first nine additional coefficients are not massless transverse photons.

## 3. A flat connection counterexample: calibration alone cannot fix curvature

Choose arbitrary orientation-preserving frames F_i with F_i e1=n_i. Another valid edge rotation is R'_ij=F_i F_j^T. It also maps n_j to n_i and is reversible, but every closed loop is the identity. Its mixed discriminant is conjugate to ten identical scalar discriminants. Thus it has ten zero modes, rather than one on the curved 16-cell. Both walks have exactly the same scalar-pointer sector, so all scalar history probabilities, not just the pairwise comparison matrix, coincide for injections/readouts restricted there. A supplied minimal-twist/shortest-plane choice is indispensable. Reconstructing all clean pointer coordinates and counting failures still do not by themselves determine the physically implemented connection.

## 4. Exact discrete Bochner comparison on the polar coordinate subspace

Let P_i=I−n_i n_i^T and v_i(a)=P_i a, the tangent gradient of the coordinate scalar f_i(a)=n_i·a. Write w_ij=P_i n_j. The covariant difference for shortest-plane transport is

    v_i(a)−R_ij v_j(a)
      = (a·n_i) w_ij + (w_ij·a) w_ij/(1+c_ij).

The exact polar balance L X = 3 D_V X implies Σ M_ij w_ij=0. Therefore the unnormalized connection Laplacian obeys

    (L_cov v(a))_i=B_i a,
    B_i=Σ_j M_ij w_ij w_ij^T/(1+c_ij).

It is positive semidefinite, annihilates n_i, and its tangent trace is fixed exactly:

    tr B_i=Σ_j M_ij (1−c_ij)=3 V_i.

Consequently the normalized local tangent response B_i/V_i has trace three, and the combined energy-to-norm ratio for the four coordinate-gradient fields is exactly one:

    Σ_a <v(a),L_cov v(a)> / Σ_a <v(a),D_V v(a)> = 1,

where a runs over an ambient orthonormal basis. If each star is isotropic in this weighted second moment, B_i=V_i P_i, these four fields are exact connection eigenmodes of eigenvalue one.

A useful restricted Bochner-difference operator is C_i=3P_i−B_i/V_i. The scalar coordinate eigenvalue is three, so on just the coordinate-scalar subspace, the difference between taking the tangent coordinate gradient of D_V^{-1}L and applying D_V^{-1}L_cov to that gradient is C_i P_i a. C_i has exact trace six (mean two per tangent direction). This mirrors the established continuum Weitzenböck identity Δ_H=∇*∇+Ric on one-forms: on the round unit S³, coordinate scalars have eigenvalue 3, their gradients have rough eigenvalue 1, Ric=2g, and Killing vector fields have rough eigenvalue 2. This restricted, finite, geometry-dependent comparison does not establish a discrete Hodge theory on arbitrary fields, nor a physical Ricci/Einstein equation. In particular, no stress tensor, source law, or Lorentzian spacetime metric is derived.

## 5. Exact regular 16-cell geometry and active loop discrimination

On the eight vertices ±e_a in four dimensions the polar adjacency excludes antipodes and all edge weights are equal. Each tangent star has two neighbors along each orthogonal coordinate direction, so B_i/V_i=P_i exactly. The 24-dimensional tangent Laplacian is half an integer matrix in coordinate-axis tangent frames. Its exact characteristic polynomial for twice the normalized operator is

    (z−2)^4 (z−4)^6 (z−8)^14.

Therefore tangent spectrum = {1^4, 2^6, 4^14}. The mixed sector has three copies, including 12 lowest nonzero modes at eigenvalue one. Scalar first eigenvalue remains three.

The loops A=(e1,e2,e3,e1) and B=(e1,e2,e4,e1) give 90-degree rotations in the e2,e3 and e2,e4 tangent planes, respectively. They generate the order-24 orientation-preserving signed coordinate permutation group of the tangent 3-space. Their common invariant subspace in four coordinates is span(e1); on Λ²R⁵ their common invariant subspace is the one-dimensional clean line. They do not commute.

Prepare a hidden-only coordinate b12=−1/4 and all others zero with equal weights of the two outputs of t=1/2 positive partial swaps starting at (e1,e2) and at (−e1,−e2). The vector coordinates cancel while the commutator is unchanged. Passing through the two closed loops in opposite orders transports the bivector respectively to b14=−1/4 or b13=−1/4. Every passive vector comparison remains 1/2. A second positive t=1/2 collision with the e1 clean probe followed by e4 comparison reads p=17/32 versus 1/2, an exact 1/32 contrast. This uses the previous active mixed-record tomography formula; it does not need an additional direct bivector measurement. The loop controls and a coherent phase reference are supplied. Thus there is an experimentally distinct record-transport prediction even when the clean scalar wave is identical.

## 6. Numerical refinement

The verifier reconstructs the polar mesh independently from its support-hyperplane vertices, using the previous 60-step spherical relaxation convention and seed 1. It executes actual sparse coherent mixed walks of 560, 2,840 and 8,100 dimensions on regular, 24- and 60-site meshes, plus a flat-control walk of dimension 560. The spectrum decomposition residual is ≤3.21e−13 (Euclidean eigenvalue difference); Chebyshev replay residual ≤3.07e−14. The exact polar trace and covariant-coordinate identity checks run through 200 sites (residual ≤7.55e−15).

On the 24/60/100/200 meshes the first four tangent eigenvalue ranges are [.87134,1.08579], [.95738,1.02278], [.97439,1.01881], [.98502,1.01147]. The next six eigenvalues on the 200-site mesh lie in [1.98154,2.01537]. This resembles the continuum rough-Laplacian gradient quartet and Killing sextet; no general random-mesh spectral convergence theorem is claimed. In fact, local normalized tangent-star anisotropy does not vanish in these tested sizes (RMS about 0.32–0.36), even while low global eigenvalues converge toward the round-sphere values. That distinction cautions against claiming pointwise curvature convergence from a spectral trend.

## Literature and replay

Connection-Laplacian interpretation: A. Singer and H.-T. Wu, *Vector Diffusion Maps and the Connection Laplacian*, https://arxiv.org/abs/1102.0075. Non-Abelian discrete quantum walks: P. Arnault et al., *Quantum walks and non-Abelian discrete gauge theory*, https://arxiv.org/abs/1605.01605. Spectral mapping: https://arxiv.org/abs/1506.06457. These are existing field results; the new application here is the exact Spin(5)-record split, scalar-calibration obstruction, polar trace identity, exact regular spectrum and active hidden-record loop comparison. geometry.py requires NumPy, SciPy and SymPy; it prints geometry.json. Executed directly via Python; no physical hardware or repository-wide tests run.

