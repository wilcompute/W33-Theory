# Do mistakes in a grown space gravitate? Exact two-defect test on A15

**Scope.** Pass 13139 and the newly reserved Pass 13140 consider A15-like grown space, species as defects, and a common speed of sound. The previous Rocky packet derived the Bloch acoustic coefficient D=3/4 for the unweighted eight-site basis and demonstrated sixth-order isotropy with extra shells. Here we use the **original unweighted 108-directed-bond network**, not the repaired dispersion. The question is whether the energy of two structural local mistakes generates Newton's law without separately supplying a source. Prior repo searches A15 Casimir, phonon Casimir and A15 defect found related scalar/acoustic and representation-Casimir work, not this specific rank-one zero-point pair computation.

Primary mathematical/physical precedents: Pavlov, van den Brink, Efremov, *Phonon-mediated Casimir interaction between finite-mass impurities*, Phys. Rev. B 98, 161410 (2018), https://doi.org/10.1103/PhysRevB.98.161410; their T-matrix extension https://arxiv.org/abs/1812.09004; and Fujii, Hongo, Enss, *Universal van der Waals Force Between Heavy Polarons in Superfluids*, https://arxiv.org/abs/2206.01048. The two-phonon inverse-seventh-power mechanism is known; the contribution here is the native-lattice calculation, orientation polynomial, and comparison of three different source/defect laws.

## Exact determinant identity

For canonical scalar oscillators H=(p^T p+x^T L x)/2, two perturbations a bb^T and b' dd^T, each stable on the nonzero-mode space, let G_ij(ξ)=v_i^T(L+ξ²I)^(-1)v_j. The connected vacuum energy is
`E12-E1-E2+E0 = (1/(2π)) ∫_0^∞ log[1-a b' G12²/((1+a G11)(1+b' G22))] dξ.`
This follows from the matrix determinant lemma and ∫ log((ξ²+λ)/(ξ²+μ))dξ=π(√λ-√μ). In particular two positive (or two negative stable) spring changes attract in this precise energy sense; opposite signs repel. No arbitrary pairwise force was inserted. A positive bond perturbation preserves the displacement shift, so a bond vector has zero sum. Pinning uses a site vector instead and breaks the shift.

## Infrared defect multipoles

Each A15 basis site has acoustic overlap 1/√8 at k=0; the same cell coordinate convention as the preceding packet has no linear internal-basis relaxation, L1 u=0. The acoustic speed is c=√D. For two equally oriented short bonds of displacement d=(1/2,0,0), R cell separation r, unit n=R/r, write t=(d·n)²/|d|² and x=ξr/c. The long-wavelength site Green function is
`G_site(ξ,R) ~ e^(-x)/(32π D r).`
Differencing both ends of the two bonds gives the leading (signed) derivative
`G_bond(ξ,R) ~ -|d|² e^(-x)[(x²+3x+3)t-(x+1)]/(32π D r³).`
The derivative-squared coefficient integrated over x is exactly
`I(t)=∫_0^∞e^(-2x)[(x²+3x+3)t-(x+1)]² dx=(63t²−35t+5)/4.`
It is strictly positive for real t (negative discriminant), and axis versus perpendicular coefficient ratio is 33/5. For identical finite spring changes a, with local susceptibility g_b=G11(0),
`E_pair ~ -c/(2π) [a |d|²/(32π D(1+a g_b))]² I(t)/r^7.`
For pins, the analogous leading energy is
`E_pair ~ -c/(4π) [a/(32π D(1+a g_site))]² / r³.`
These are continuum infrared asymptotics for the specified harmonic lattice. The script independently samples the full Bloch spectrum; finite shifted grids avoid the global zero mode, and numerical ratios must not be confused with a rigorous convergence certificate. Optical bands contribute short-range and higher-order corrections. Both interactions differ in power from inverse-distance Newtonian energy. The bond result also retains an explicitly directional leading coefficient even when the scalar acoustic cone is isotropic.

## Permanent prestrain and monopole sources are different

A classical static local rest-length change supplies a term `-f^T x` with f proportional to a bond difference. Minimizing the positive Gaussian field produces `-f^T L^+ f/2`, and pair cross energy `-f1^T L^+ f2`. For bond prestrain, this is already a *one*-propagator interaction, but the two derivatives make its leading decay r^-3. It is not equal to the two-propagator vacuum energy r^-7. More generally, a finite local linear source that respects uniform displacement shifts obeys Σ f=0, so its monopole coefficient vanishes. To generate r^-1 in this acoustic comparator requires a monopole source (with global neutrality handled at infinity or by a compensator) or new dynamics; it does not follow from a local spring or connectivity change. A site pin breaks the shift and still produces r^-3 vacuum energy rather than r^-1. The independently supplied massless scalar source in Pass 13139 generates r^-1 precisely because it is a different interaction.

## Verification and limits

The test uses finite antiperiodic Bloch quadrature on the exact 8-by-8 A15 symbols at three mesh sizes. An independent 216-coordinate torus diagonalizes each altered positive stiffness matrix, subtracts its actual vacuum energies and compares to the one-dimensional determinant integral for two attractive and one repulsive sign choice (four total cases). This is a static harmonic comparator, not a claim about physical spin-2 gravity, realistic defects or a complete emergent vacuum law. A connected nonlinear dynamical geometry might create monopole stress through a new constraint; the result isolates exactly what that mechanism must add.

Replay: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python defect.py` (NumPy, SciPy, SymPy).

The angular polynomial is minimized at t=5/18, where it is 5/144: the coefficient is 1188/5 ≈ 237.6 times smaller than along the bond. So an almost spherical propagation cone by itself does **not** produce orientation-independent defect forces. If each defect instead has an isotropic static dipole polarizability (e.g. independent, equal x/y/z channels), averaging over the nine independent direction pairs contracts the squared Hessian; the scalar angular coefficient becomes [I(1)+2I(0)]/9=43/36. Rotation symmetry can eliminate this orientation dependence, but it cannot change the two-derivative, two-propagator inverse-seventh-power law.
