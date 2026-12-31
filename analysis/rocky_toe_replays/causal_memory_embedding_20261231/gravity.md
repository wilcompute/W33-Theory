# Relational moving grids, exact nonlinear embedding brackets, and a 12-dimensional native metric lift

## Scope

The preceding cubic geometry-momentum coupling solves the native seven-current matter obstruction in the leading scalar normal-normal bracket. The next spatial-normal bracket is obstructed because a fixed-lattice translation derivative violates a Leibniz relation at finite wavelength; the curvature-gradient corrections begin at O(k^2), while the discrepancy begins at O(k). Here we compare two independently controlled alternatives: (i) an unaliased nonlocal spectral derivative, and (ii) relational embedding coordinates with an exact field-dependent constraint algebra and a local flat matter-clock connection. Then we explicitly test whether a higher-codimension embedding can restore independent metric directions. This is a supplied parametrized moving-grid construction, not GR recovered from microscopic records, and the higher-codimension test reveals a new precise obstruction.

## 1. Nonlocal spectral comparison: constant shift repaired, cutoff anomaly remains

Keep modes j=-K,...,K of a periodic one-dimensional scalar field; D=diag(ij). For a lapse N=e^(ikx) let T_k be truncated multiplication, (T_k)_ab=1 if a-b=k as ordinary integers, zero otherwise. This is the Galerkin (non-wrapping) product, not multiplication on a finite periodic grid with momentum aliasing. Directly [D,T_k]=ik T_k exactly, so the fixed derivative constant-shift/lapse error disappears even at the cutoff. The cost is the nonlocal real-space derivative/product and removal of momentum-wrapping contributions. This evades rather than contradicts the usual finite-range lattice Leibniz no-go.

However, the free scalar quadratic normal constraint H(N)=1/2(π^T T_N π+φ^T V_N φ) on real fields, V_N=-D T_N D in the complex Fourier representation, has mixed πφ normal-bracket matrix (up to overall convention sign)

 T_k V_l−T_l V_k.

Its continuum target is i(k-l) T_(k+l) D. If both intermediate Fourier shifts remain in the retained range, the equality is exact; in particular it holds on every input |j|≤K-|k|-|l|. At the boundary, the two paths may be discarded asymmetrically. For k=1,l=-1 and input j=K, exactly one path remains and discrepancy has magnitude K(K+1); input -K gives the opposite anomaly. The discrepancy has rank two. Thus normal-normal closure is not guaranteed by spectral de-aliasing. Tests K=4,8,16 with three lapse pairs give zero constant derivative and interior residual; opposite unit lapses give exactly 20,72,272 full-matrix residual. Same-sign k=1,l=2 gave no boundary discrepancy. This is a free scalar comparator, not a proof about arbitrary interacting matter.

## 2. Exact field-dependent embedding algebra

Let X_x^A be a 4-component embedding variable at every vertex x, with canonical conjugate P_A,x. The ambient metric is Minkowski η=diag(-1,1,1,1). Work on an open patch where three independent finite-difference tangents E_i=D_i X span a positive definite spatial metric g_ij=E_i·E_j and future unit normal n exists, n·n=-1, n·E_i=0. D_i are fixed linear centered differences. Periodic tests use affine spatial winding plus periodic displacement (equivalently spatial torus target boundary conditions).

Suppose there are Abelian constraints C_A=P_A+K_A, with {C_A,C_B}=0 and {X^A,C_B}=δ^A_B. The special case K=0 is enough for the algebra; a nontrivial matter comparator follows below. For arbitrary field-dependent embedding vector V(X) define F[V]=Σ V^A C_A. Canonical Poisson differentiation gives exactly

 {F[V],F[U]}=F[δ_U V−δ_V U].

Thus the normal generator H[N]=F[N n] and displacement generator D[ξ]=F[ξ^i E_i] are a full rank field-dependent rebasing of first-class C. Their exact brackets, even at finite amplitude and with fully variable lapses, are obtained by differentiating the embedding frame, then expanding in its n,E_i basis. This is not a linearized constraint argument; the structure functions depend on the current embedding. At each site

 δ_V E_i=D_i V,
 δ_V n=−E_i g^ij n·D_j V,

by differentiating n·E_i=0 and n·n=-1. For normal-normal the bracket vector is N δ_(Mn)n −M δ_(Nn)n, which is **exactly tangent**. Its shift is

 s^i=g^ij[−N n·D_j(Mn)+M n·D_j(Nn)].

At flat embedding n is constant, giving the finite-difference ADM sign convention s=g^-1(N D M−M D N). At finite curvature neighbor normal overlaps replace the continuum local metric expression. The other two bracket vectors are

 D[ξ],H[M]: B=ξ^i D_i(Mn)−M δ_(ξ^j E_j)n,
 D[ξ],D[ζ]: B=ξ^i D_i(ζ^j E_j)−ζ^i D_i(ξ^j E_j).

For either vector, normal coefficient is -n·B and shift coefficient g^ij E_j·B. Both decompose exactly in four ambient dimensions. At flat embedding these reduce exactly to H[ξ·D M] and D[ξ·D ζ−ζ·D ξ]. At finite curved lattice spacing they generally have additional complementary components due to absence of a Leibniz rule; these are actual field-dependent deformation terms, not anomalous residuals outside the constraints. Smooth continuum derivatives remove them. No claim is made that their finite-spacing coefficients coincide with the ordinary continuum Dirac algebra.

Six flat and curved 3D charts at L=6,12,24 (up to 13,824 vertices) use g0=I−J/4 at flat embedding and independent, periodic time and spatial deformations. Max exact-frame decomposition residual 3.34e−16 and independent directional finite-difference residual 3.85e−11. The normal-normal bracket's normal component remains <1.12e−16 and its shift formula agrees <7.78e−16. For curved L=6,12,24, D-H unwanted tangent terms are .03939,.01537,.004297, and D-D normal terms .006890,.003812,.001039; refinement suppresses them consistently with centered differences. Flat tests have exact special bracket forms to roundoff. The algebraic basis argument is the exact proof, the numerics demonstrate it with variable finite amplitude.

A constant ambient translation generator Σ P_i shifts all X without changing material scalar labels. For a relational Hamiltonian H_m[N(X)] whose energy depends on relative lengths and material variables, translation invariance of the relative lengths and the ordinary differential chain rule give {Σ ξ·P,H_m[N]}=−H_m[ξ·∇N] exactly (up to bracket sign), without acting on scalar values using a periodic fixed-grid difference. Material labels do not follow a spatial derivative. This changes the representation assumed in the old O(k) obstruction, rather than repairing that same representation by finite-range p_g π² terms.

## 3. A noncommuting matter-clock dressing with exact constraints

Let z=(q1,q2,p1,p2) be canonical matter phase space with symplectic J. For a smooth symplectic matrix family U(X), A_a=(∂_a U)U^-1 is symplectic Lie algebra valued. Write B_a=-J A_a (symmetric), K_a=z^T B_a z/2. Maurer-Cartan in right-trivialized convention is

 ∂_a A_b−∂_b A_a=[A_a,A_b].

The quadratic Poisson algebra maps to the matrix commutator under A=J B, so ∂_a K_b−∂_b K_a={K_a,K_b}. Consequently {P_a+K_a,P_b+K_b}=0 exactly and the preceding embedding rebasis has the same algebra. The framed initial matter coordinates U^-1 z commute with every constraint. A finite-depth product of local symplectic maps with clock-dependent parameters can generate a finite-range dressing: each derivative's support is in the circuit's bounded conjugation neighborhood. The matter update is supplied, not derived.

Explicit example with two clocks t1,t2 uses U=(I+t1 A1)(I+t2 A2), where A1 and A2 generate the local shear q1²/2 and nearest-pair shear (p1−p2)²/2. Both are nilpotent of degree two and fail to commute. Symbolic calculation gives

 K1=q1²/2,
 K2=(p1−p2+t1 q1)²/2,
 {K1,K2}=q1(p1−p2+t1 q1)=∂t1 K2.

Thus the two full constraints commute even though the matter generators do not. All four initial-frame matter coordinates are exact Dirac observables for both constraints. This is an explicit local, noncommuting two-clock comparator that resolves integrability by dressing rather than requiring microscopic matter updates to commute. It does not fix the autonomous update law or the physical coupling to the Einstein graviton.

## 4. A serious rank limit and exact 12-dimensional metric lift

If the native lengths are identified with chords in only 1+3 flat embedding dimensions, linearized squared lengths at a flat slice are δq_e=2(z^e−1)e^Tg0 δx, exactly the already-known rank-three displacement gauge matrix at nonzero momentum. The timelike embedding coordinate affects squared lengths only at quadratic order. Thus the moving embedding representation alone has no physical linear TT perturbations: preserving the previous physical gravitational modes requires independent metric variables or more embedding directions. Adding gauge embedding variables around a supplied physical Hamiltonian does not derive GR.

A constructive spatial 12-dimensional lift is remarkably simple. Use six circle directions

 a_j=e1,e2,e3,e1−e2,e1−e3,e2−e3,

and embed the 3-torus into R^12 by X_j=(1/2 cos(a_j·x),1/2 sin(a_j·x)). Then the induced continuum metric is exactly (1/4)Σ a_j a_j^T=I−J/4, the project's native metric. The six radial unit vectors are normal, and the corresponding extrinsic curvature forms are −(1/2)a_j a_j^T. They span Sym(3) independently: the six-by-six coordinate determinant of unscaled a_j a_j^T is -1. Unlike the 4D flat embedding, this geometry possesses enough radial directions for every homogeneous metric variation.

For native positive binary edges e, every a_j·e is 0 or ±1. With lattice spacing h and chosen circle radius R=h/[4 sin(h/2)], the exact squared chord length divided by h² is

 (4R²/h²)Σ sin²(h a_j·e/2)=(1/4)Σ (a_j·e)²=e^Tg0 e.

For infinitesimal radial displacement ρ_j(x) of the jth circle, the variation of squared chord length/h² is proportional to (1+z^e)Σ_j (a_j·e)²ρ_j. The constant radial map has rank six, so homogeneous and generic modes with 1+z^e≠0 on every edge have rank six. Angular variations instead give proportional coefficients (z^e−1)(a_j·e), in the rank-three displacement subspace. They cannot independently supply graviton degrees of freedom. Six radial components are not by themselves six physical modes: their constraint/gauge status must be decided by an actual action. The 12-amplitude coincidence here is an exact geometric lift with a specific 6-frequency basis, not a derivation of 12-dimensional physical spacetime.

## 5. Higher-codimension algebra obstruction

Include the timelike embedding coordinate as a thirteenth component. One may try to retain six radial metric modes by imposing only the four projected constraints H,D (instead of all ambient translations). But n,E_i no longer span the ambient space and variations of n may have extra-normal components. Choose n as normalized orthogonal projection of the ambient time axis t0 onto the complement of the three E_i:

 a_i=E_i·t0, b=g^-1 a, ntilde=t0−E_i b^i, n=ntilde/sqrt(−ntilde²).

At static time slice, the normal stays t0, and the normal-normal bracket vector is tangent. For curved time slice, differentiating ntilde introduces a contribution outside span(n,E_i), which need not cancel under finite differences. Compute δg,δa,δb and δn by exact chain rule, and test the six-circle geometry with smooth time profile .06 sin(x+y)+.04 cos(z+x). Static test has extra-normal residual <4e−16; curved L=6,12,24 have omitted extra-normal components .00355193,.00214243,.000617911 respectively, even as all three-dimensional spatial squared chord lengths agree with the native construction to <9e−15. The nonzero residual is a concrete counterexample to simply imposing four embedding constraints in this particular higher-codimension construction (ordinary canonical constraint algebra before any additional geometric relations). Including all ambient constraints would trivially ensure closure, but then all embedding coordinates, including the metric-changing radial channels, are gauge. A successful theory must identify physical embedding degrees and a different nonlinear constraint principle rather than simply declaring all ambient translations gauge.

## 6. Literature, parallel context, reproducibility

Relational embedding variables and first-class constraints are standard in parametrized field theory, e.g. Torre, https://arxiv.org/abs/hep-th/9204055; Varadarajan, https://arxiv.org/abs/gr-qc/0607068. The latter also explains quantum implementability limitations for generic continuum foliations in dimension >2; our finite classical/canonical symplectic construction makes no claim to solve those issues. Bonzom and Dittrich, https://arxiv.org/abs/1304.5983, construct discrete hypersurface constraint algebras in certain sectors. Torre also records a limitation to interpreting closed GR as a parametrized field theory, https://arxiv.org/abs/hep-th/9204014. Kato/Sakamoto/So’s lattice Leibniz no-go, https://arxiv.org/abs/0810.2360, contextualizes the spectral comparison. Here the specific new connections are the native metric embedding rank, exact finite-difference nonlinear embedding basis, local noncommuting clock dressing, and explicit higher-codimension leakage.

Parallel master cfe6f95 includes Pass13156’s weak moving-matter comparison from a shared-light functional, with nonlinear order rho² terms explicitly not calculated; our exact embedding algebra is complementary but does not establish the same physical moving matter or dynamical metric. That pass reports quiet births and heir-state transfer; the record-framed U^-1 z here is a designed integrable canonical history, not an emergent heir mechanism. Pass13157 was reserved at the reviewed master. All previous native reciprocal results remain applicable within their own fixed-lattice comparator.

Replay OPENBLAS_NUM_THREADS=1 python gravity.py (NumPy and SymPy). It verifies the exact symplectic and clock Poisson identities, six nonlinear embedding tests, exact native radial/angle rank, six higher-codimension leakage cases and nine spectral controls. All assertions pass. The exact algebra is an enlarged relational coordinate comparator; real gravity, physical stress coupling, and nonlinear Einstein equations from the exchange law remain unresolved.
