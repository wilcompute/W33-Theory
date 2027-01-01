# Bounded-photon acoustic band with dynamical massive electric CAR matter; ordinary compact monopole density bound

## Scope and relation to the prior pass

The previous modified Villain construction admitted neutral integer polarization records and gave a fixed-coupling acoustic band for the **lifted** magnetic field. The two new results below are stronger in distinct ways:

1. With an exact magnetic Bianchi record, a heavy, *propagating charged Wilson Dirac fermion* and a heavy charged complex scalar can both interact with the gauge field (alongside the integer polarization records). At sufficiently large but finite fixed beta, the actual **bounded branch-erased spatial plaquette** sin(F) has a nonzero acoustic spectral band for both transverse polarizations. This is not a free photon dispersion or a claim of an isolated sharp pole. The fermion is vectorlike and heavy, not the target chiral Weyl multiplet.
2. When the magnetic Bianchi restriction is removed altogether, the *same* local matter and ordinary compact Villain branches admit an exponentially small **mean density of dynamical integer monopole currents** at fixed weak coupling, uniformly in volume, without prescribing a monopole exclusion. This density estimate does not establish an acoustic spectral band in the unrestricted monopole model: low-momentum correlations of the coexact branch fields remain unresolved.

These are model-dependent physical theorems, not a derivation of the elementary exchange law, the electromagnetic coupling or real-world QED. The relevant predecessor is `vacuum_selection_20270101/gauge/gauge.md`; the supplied neutral polarization coupling and its exact branch implementation are retained. Previous gauge-active CAR control modules in `history_law_20270101` and `composition_foundations_20270101` concern discrete finite-sector evolution rather than this Euclidean field-theoretic covariance argument.

## 1. A local genuinely reciprocal charged-matter model

Use a finite rectangular open cubical D=4 spacetime box, with the full integral cellular coboundaries d0,d1,d2. The real exact plaquette space X=im d1 carries the Euclidean norm; Pi is the orthogonal projector. For the monopole-free model introduce compact link angles A, integer-exact plaquette branches n, and lifted F=d1 A+2pi n. Since the box is contractible, their sum/integral is the ordinary Euclidean integral on X (up to the canceled gauge volume). No cohomological harmonic forms survive. Compact charged matter couples to U=e^{iqA} with integer q; unlike external Wilson links, A is integrated reciprocally.

The action includes beta||F||^2/2 and the previous positive integer-polarization factor

    Theta_mu(QF)=sum_{p in Z} exp(-mu p^2/2 + iQ p F)

on each plaquette. It can also include any finite collection of complex scalars and vectorlike Wilson Dirac fermions with nonzero charges. For one complex scalar, the local Gaussian matter matrix is

    D_s=I-kappa_s H_s,
    (H_s)_{x,x+e_a}=exp(iq_s A_{x,a}).

Reverse hops are adjoints, the scalar field is integrated over all sites, and kappa_s<1/(2D). Hence D_s>0 and its determinant weight is det(D_s)^(-1). A charged Wilson fermion uses four Euclidean Clifford components,

    D_f=I-kappa_f H_f,
    (H_f)_{x,x+e_a}=(I-gamma_a)exp(iq_f A_{x,a}),
    (H_f)_{x+e_a,x}=(I+gamma_a)exp(-iq_f A_{x,a}).

This is an ordinary massive Wilson Grassmann lattice field, with weight det D_f, not distinguishable particles or a classical assigned current. The sufficient norm condition kappa_f<1/(4D) gives invertibility uniformly in every gauge angle and box size. Gamma5 Hermiticity makes det real, and continuity from kappa_f=0 makes it positive. Scalar conjugation and fermion charge conjugation/transposition give even determinant weights under A→-A. This vectorlike matter has the usual gauge covariance and no chiral gauge anomaly; it does not realize a genuinely chiral Weyl theory. The neutral polarization, scalar, and Wilson fermion can share the same integrated compact gauge angle.

The exact matter potential on F is

    U(F) = log det D_s(A) - log det D_f(A) - sum_p log Theta_mu(QF_p).

This depends nontrivially on F and backreacts on the field via all closed virtual hopping paths. Conditional scalar propagators sum all actual open hopping paths: (D_s^-1)_{xy}=sum_w kappa_s^|w| exp(iq_s∫_w A), with paths from x to y. A gauge-invariant dressed propagator inserts the inverse Wilson line of a chosen connecting path. The same expansion with the Wilson spin factors gives the massive CAR propagator. The local hopping action is part of the interacting model, not a supplied finite polarization surface; pair excitations and arbitrarily long histories are included. It is a heavy-matter regime, not zero renormalized mass or a finite-density Fermi sea.

## 2. A uniform bound on *all* virtual matter loops

For every closed lattice walk w of length ell in an open rectangular box, bubble-sort its steps by coordinate axis, preserving the order of moves within each axis. Every adjacent swap of distinct axes produces the integer boundary of one elementary square. The sorted walk has zero current: each signed one-dimensional block backtracks. The original path therefore has an integer plaquette filling f_w with

    boundary f_w = current w,
    ||f_w||_1 <= ell(ell-1)/2 < ell^2/2.

The filling stays in the box: each axis-coordinate retains its original sequence of partial values under interleaving, so the path never leaves the original coordinate bounding rectangle. Translation of the basepoint translates the chosen filling. Exact filling is not an assumed area projector in the matter Hamiltonian; it is a combinatorial property of its hopping expansion.

For fixed word w, Cauchy-Schwarz and basepoint summation show

    sum_x |<f_(w,x),h>|^2 <= ||f_w||_1^2 ||h||^2.

More explicitly, |<f,h>|^2 <= ||f||_1 sum_p |f_p| h_p^2 and translation-summing the last weighted sum contributes at most ||f||_1 ||h||^2. The bound remains true when some translated walks are inadmissible at the boundary. No factor of spacetime volume appears.

The matrix logarithm is absolutely convergent:

    log det D = -sum_(ell>=1) kappa^ell Tr H^ell/ell.

Only even closed lengths can contribute; ell=2 is exact backtracking with no F dependence. For a scalar the absolute word coefficient is at most 1, and for a Wilson word the absolute spin trace is bounded by 4*2^ell. These are real spin traces (Clifford monomials reduce to traceless terms or +/-I); pairing reversed walks gives real cosine dependence. Differentiating twice with respect to the real plaquette coordinates gives a quadratic form bounded in absolute value by the sum of the squared filling evaluations times q^2. Translation counting and the bound on the number of words by (2D)^ell give

    C_s = (q_s^2/4) S(2D kappa_s),
    C_f = q_f^2 S(4D kappa_f),
    S(r)=sum_(ell even>=4) ell^3 r^ell
        =8 r^2[(1+4r^2+r^4)/(1-r^2)^4 -1].

Thus |D^2 logdetD[h,h]| <= C_{s/f} ||h||^2, with fixed finite constants independent of the number of sites. Different charged flavors add their constants. Crucially, all sufficiently heavy charged virtual histories are included, of arbitrary diameter and duration; this is not a dilute truncation, hopping order cutoff or weak-source expansion.

For the neutral integer factor, set r_mu=exp(-mu/2) and choose mu so t0=1-2r_mu/(1-r_mu)>0. Since n^2>=n,

    Theta_mu >= t0,
    |Theta_mu'| <= 2r_mu/(1-r_mu)^2 = t1,
    |Theta_mu''| <= 2r_mu(1+r_mu)/(1-r_mu)^3 = t2.

For derivative in F, C_p=Q^2[t2/t0+(t1/t0)^2] bounds the absolute Hessian of -log Theta_mu. More generally Poisson summation gives a positive lower bound for all mu>0; the elementary choice suffices here. Write C=C_s+C_f+C_p (or include all flavors). Then, globally on X,

    (beta-C) I_X <= D^2 (beta||F||^2/2+U(F)) <= (beta+C) I_X.       (1)

In fact the same bound for D^2 U holds on the full plaquette space if each closed word is evaluated through its chosen integer filling. Off X this is a smoothly defined extension, not a claim that arbitrary nonclosed real fields have genuine Wilson holonomies. On ordinary Villain allowed fields F=dA+2pi n, it is again the correct physical holonomy action because q is integer.

At leading fourth hopping order the local action from scalar matter is -2 kappa_s^4 cos(q_s F) per square. The Wilson spin trace of an oriented elementary square is exactly -8; its induced term is -16 kappa_f^4 cos(q_f F). Both therefore generate positive small-flux magnetic stiffness from actual matter exchange. The all-order derivative bound (1), rather than the leading-order expansion, controls the acoustic theorem.

## 3. Covariance and actual bounded magnetic response

Let K=beta-C>0 and V(F)=beta||F||^2/2+U(F). The induced gauge measure is a normalized even strongly log-concave measure on X. Brascamp-Lieb gives Cov(F)<=K^-1 Pi. For the lower bound, in X use integration by parts:

    E[(u·F)(u·grad V)] = ||u||^2,
    E[(u·grad V)^2] = E D^2 V[u,u] <= (beta+C)||u||^2.

Cauchy-Schwarz yields the exact reciprocal covariance squeeze

    c1 Pi <= Cov(F) <= c2 Pi,
    c1=1/(beta+C), c2=1/(beta-C).                            (2)

There is no perturbative estimate of an interacting self-energy here; the inequality holds at every finite nonzero heavy-matter hopping satisfying the displayed constants, on every open box. The supplied microscopic beta is still independent of the matter parameters.

The microscopic physical compact magnetic observable is B_p=sin F_p, independent of replacing the lift by F_p+2pi n. Consider the error E_p=sin F_p-F_p and any complex test cochain h; treat real and imaginary parts separately. Since the measure is even, the expectations of F and sin F vanish. Brascamp-Lieb also bounds

    E F_p^2 <= 1/K,
    E F_p^4 = Var(F_p^2)+(E F_p^2)^2 <= 5/K^2,
    Var(sum_p h_p E_p) <= 1/K E||Pi diag(cos F-1)h||^2
                        <= delta ||h||^2,
    delta=5/(4K^3).

We used (1-cos x)^2<=x^4/4. The L2 triangle inequality provides the bounded-observable covariance sandwich for every test source:

    max(0,sqrt(c1)||Pi h||-sqrt(delta)||h||)^2
      <= Var(<h,B>)
      <= (sqrt(c2)||Pi h||+sqrt(delta)||h||)^2.              (3)

The error is independent of the volume and small relative to the low-frequency signal at sufficiently large finite beta. This is an exact statement for a *local bounded* compact observable; it does not require physically reading the unwrapped branch.

## 4. From the covariance squeeze to genuine acoustic spectral weight

Take an open spatial cube with L vertex sites on each axis (3D). The path graph coboundary has lowest nonzero singular value lambda_i^(1/2)=2 sin(pi/(2L)). For product scalar eigenmode f_1⊗f_2⊗f_3, form the three link modes by replacing the factor on a respective axis i with d_i f_i/sqrt(lambda_i). A linear combination with coefficients t_i satisfying sum_i t_i sqrt(lambda_i)=0 is co-closed. There are two orthogonal transverse link polarizations v; they satisfy d_s^† d_s v=s^2 v with

    s=2 sqrt(3) sin(pi/(2L)),       b=d_s v/s,       ||b||=1.

For a normalized temporal standing wave eta with o=2 sin(pi m/(2T)), the full four-dimensional exact-field projector obeys

    ||Pi(b⊗eta)||^2=s^2/(s^2+o^2),

the two polarizations orthogonal under this projected pairing. This follows by separation of variables in the cubical cochain Laplacian and d^†(b⊗eta)=s(v⊗eta,0), not by assuming the continuum photon dispersion. The two polarizations here use all three nonzero spatial standing-wave components; the open box avoids any winding holonomy restriction or finite torus filling ambiguity.

For the specified local Euclidean model there is a positive reflection-positive transfer construction. The pure lifted gauge temporal kernel is the product of the Gaussian w(F)=exp(-beta F^2/2) Theta_mu(QF) with positive Fourier transform, i.e. a positive sum of shifted Gaussians; the spatial plaquette weight is positive. Complex scalar temporal hopping has the standard positive Gaussian/multiplication transfer decomposition (equivalently expand exp(kappa(barphi' phi+barphi phi')) into rank-one monomials, and absorb the onsite mass terms; 2D kappa_s<1). Wilson fermion physical positivity is the established Osterwalder-Seiler/Luescher transfer construction, whose spatial matrix B=I-kappa_f sum_i(U_i T_i+adjoint) is strictly positive for kappa_f<1/6, satisfied by our stronger bound. Its finite Fock factors depend only on unitary link transport and this positive B matrix, not on compactness of the gauge-coordinate range. For the real lift, replace the compact gauge convolution by the positive real Fourier convolution above and take the physical gauge-invariant quotient. Explicitly, the longitudinal relative real gauge parameters are integrated in the temporal kernel; a fixed spatial Coulomb gauge removes the common gauge volume, with the residual constant phase projected to total neutral charge. Positivity is maintained by gauge averaging and positive congruences. On the finite open spatial complex the transverse gauge coordinate is confined by the spatial Gaussian (no harmonic mode), scalar mass is positive, and the fermion Fock factor finite, so the physical transfer can be taken compact. This is the usual Euclidean quantum transfer interpretation, not a native finite real-time update; a ground-state degeneracy or choice of neutral sector need not be ruled out for the following inequality. Use a translation-invariant zero-temperature limit of the reflection-positive open-time construction and its positive-energy spectral representation.

The resulting time two-point function of the bounded local spatial mode B_b=sum_p b_p sin F_p has nonnegative spectral measure nu_s(dE), with Euclidean Fourier kernel

    C_B(omega) = ∫ K_E(omega) nu_s(dE),
    K_E(omega)=sinh E/(cosh E-cos omega).

The finite-volume inequalities (2)-(3) extend to finite-supported temporal sources in infinite time and hence to Fourier density bounds. There can be no zero-energy atom because the resulting temporal covariance operator on l2 is bounded. For positive omega the kernel representation is continuous; monotone convergence as omega→0 supplies the static bound. With o=2 sin(omega/2) and p=s^2/(s^2+o^2),

    max(0,sqrt(c1 p)-sqrt(delta))^2 <= C_B(omega)
                                   <= (sqrt(c2 p)+sqrt(delta))^2.

Define L0=(sqrt(c1/2)-sqrt(delta))^2 when the first square root is larger; U0=(sqrt(c2)+sqrt(delta))^2. Choose alpha^2=L0/(4U0) and M>1 so

    2(sqrt(c2/(1+M^2))+sqrt(delta))^2 <= L0/4.

These conditions hold at sufficiently large fixed beta for any fixed finite matter parameters (delta~beta^-3, c1,c2~beta^-1). For sufficiently small s with Ms<=2, evaluate at o=s and o=Ms. Writing d_E=2 sinh(E/2), one has K_E(o=s)/K_E(0)=d_E^2/(d_E^2+s^2). Energies d_E<alpha s contribute at most alpha^2 U0=L0/4 to C_B(o=s). Energies d_E>Ms contribute at most 2 C_B(o=Ms)<=L0/4 to the static correlator, hence also at o=s. Since C_B(o=s)>=L0, the intermediate band contributes at least L0/2. On the band K_E(o=s)<=sqrt(2)/s and K_E(0)>=2/(Ms). Therefore

    L0 s/(2 sqrt(2))
       <= nu_s([2 asinh(alpha s/2),2 asinh(Ms/2)])
       <= U0 M s/2.                                        (4)

At beta=12, scalar kappa_s=.04,q_s=1, Wilson kappa_f=.01,q_f=1, mu=8,Q=1, C=.3315511783, alpha=.2701253, M=9. At L=1024 (s=.00531386324) the bounded physical magnetic spectral weight is at least 5.6431e-5 in [0.001435409,0.047820213]. Both transverse modes obey (4). A second independently tested parameter set with Wilson and polarization charge 2 also has a positive bound. The exact inequality has conservative constants. It establishes a low-energy band at fixed coupling with actual vectorlike charged matter and a branch-erased bounded observable, not a unitary Floquet Hamiltonian, sharp isolated pole, limiting speed equality with chiral matter, continuum coupling value, or a massless interacting chiral theory.

## 5. Ordinary compact monopoles are now allowed

Drop the supplied magnetic Bianchi condition: n runs over all integer plaquette branches, exactly as ordinary Villain. Optionally include a local monopole penalty (M_b/2)||j||^2 with j=d2 n, but the following bound holds already for M_b=0. On a contractible box the integer coboundary complex is exact in positive degree. Thus n modulo integer d1 gauge branches is uniquely indexed by j in J=d2 Z^(number of plaquettes). Let Pi_perp=1-Pi and v=2pi Pi_perp n; then j determines v uniquely, and d2 v=2pi j. Unfold the exact component by the same compact-angle/integer-branch argument. For fixed coexact v the unconstrained continuous exact part is x∈X, total F=x+v. The partition function becomes a sum over J with effective weight exp(-Veff(v)), where

    Z(v)=∫_(x∈X) exp[-beta||x||^2/2-U(x+v)] dx,
    Veff(v)=beta||v||^2/2 + M_b||d2v||^2/(8pi^2) - log Z(v).

All Wilson and scalar phases here are exactly the original compact phases, because the fillings are integer and the shift by 2pi n is invisible to every integer charge. The off-lattice extension of U in Section 2 permits derivatives of this effective potential even between allowed coexact lattice points. It is even.

Conditional on v, the x measure is uniformly K=beta-C strongly log-concave. Differentiating under the finite Gaussian integral in coexact direction h gives

    D^2[-log Z(v)][h,h]
       = E_v U_hh - Var_v U_h.
    |E_v U_hh| <= C||h||^2,
    Var_v U_h <= C^2||h||^2/(beta-C)

by Brascamp-Lieb and the mixed Hessian operator bound. Therefore

    D^2 Veff >= K_v I + (M_b/(4pi^2)) d2^†d2,
    K_v=beta-C-C^2/(beta-C)>0     if beta>2C.

No assumption about the monopoles being dilute was used. By evenness and integration along the straight interpolation,

    Veff(v)-Veff(0) >= K_v||v||^2/2 + M_b||j||^2/2
                     >= a ||j||^2/2,
    a=M_b+4pi^2 K_v/||d2||^2.

The tensor-product cubical Hodge Laplacian is the sum of the path graph Hodge Laplacians (each norm<=4); hence ||d2||^2<=4D. This supplies the geometry-independent number a=M_b+pi^2 K_v/D, or use an exact smaller norm when available.

Let N_3 be the number of 3-cells. Since j=0 is included, the normalized partition function denominator with Veff(0) subtracted is at least 1. For 0<b<a,

    E exp(b||j||^2/2)
       <= sum_(j∈Z^N3) exp[-(a-b)||j||^2/2]
       = Theta_(a-b)(0)^N3.

The actual current lattice is a subset; this overcount is safe and does not require independent monopoles. Jensen gives the volume-uniform exact mean-square-density bound

    E||j||^2/N_3 <= (2/b) log Theta_(a-b)(0)
                  <= (2/b) log[1+2r/(1-r)], r=exp(-(a-b)/2).  (5)

It also bounds the expected fraction of nonzero monopole-current cells since integer nonzero entries have square>=1. At beta=12 with the heavy matter/polarization above and M_b=0, the conservative D=4 precision lower is a=28.76749856. Taking b=2 gives mean density at most 3.0799349e-6, independently of box volume. This is an ordinary compact branch sum with nonzero dynamical monopoles, not the previous excision theorem; no claim of a sharp photon pole in this enlarged model is made.

Why the gap remains: the continuous conditional exact-field covariance is controlled, but total physical F=x+v includes the correlated coexact random field. The small density bound (5) is not an operator bound at each long-wavelength Fourier mode, so it cannot be substituted for the projector-shaped error bound (3). Even tiny local defect density can be correlated into nontrivial infrared screening. A cluster/correlation theorem for monopole loop susceptibilities is the missing step. Also a periodic compact one-plaquette potential cannot be globally strongly convex (its second derivative averages to zero over one period). Our convexity proof controls the correctly unfolded conditional sectors, not a fictitious convex compact angle.

## 6. Numerical and exact replay controls

- `heavy_matter.py`: two fixed-coupling spectral-bound parameter sets; 12 full scalar/Wilson determinant-Hessian matrices on actual open 2D/3D/4D cubical complexes. Includes exact gamma5 Hermiticity/determinant positivity/evenness, independent directional finite-difference checks (maximum residual 1.53e-6), analytic density bounds, and deterministic 24/48/96-node single-square quadrature. For beta=12 the latter gives Var(F)=.0830975731, Var(sin F)=.0765591084, Var(sin F-F)=.0002257173. Leading flux energies converge to 4 kappa_s^4 and 32 kappa_f^4 for pi-minus-zero, respectively. This is an actual interacting one-square covariance control, not a numerical 3D extrapolation; the general acoustic band is analytical.
- `open_modes.py`: exact integer fillings for all 5,296 closed four-dimensional signed words of lengths 2,4,6, plus 160 longer balanced words up to length 40; every boundary equals the original path current, and the theorem area bound holds. Actual full four-dimensional open-complex projectors for two magnetic polarizations and 11 time modes agree with the symbol to residual 1.56e-15.
- `monopole_cost.py`: 12 density bounds with and without extra monopole penalty. Full compact Villain unit 3-cube with its one integer monopole coordinate, five continuous exact-field coordinates, actual scalar and four-spin Wilson determinants and integer polarization. Tensor-product Gauss-Hermite quadrature through 8^5=32,768 nodes, with rigorous omitted monopole-sector tail bound and independent integration convergence (quadrature itself is numerical). At beta=4 and no extra penalty, the cost of one monopole is 13.2566268, exact-field-integrated numerical density 3.49742659e-6; theoretical unit-cube upper 3.44161785e-5. The cube is a finite control (not the long-distance 4D spectral problem).

Replay directly with Python, NumPy and SciPy, e.g. OPENBLAS_NUM_THREADS=1 python heavy_matter.py, then open_modes.py and monopole_cost.py. Each writes its matching frozen JSON. The proof does not rely on fitting these numerical controls.

## Literature and boundaries

The elementary ingredients have established independent precedents: Luescher, [Construction of a selfadjoint, strictly positive transfer matrix](https://doi.org/10.1007/BF01614090); Osterwalder and Seiler, [Gauge field theories on a lattice](https://doi.org/10.1016/0003-4916(78)90039-8); Brascamp-Lieb and reverse Cramer-Rao covariance bounds (e.g. [review and primary references](https://pmc.ncbi.nlm.nih.gov/articles/PMC4847755/)); Sulejmanpasic and Gattringer, [Abelian gauge theories on the lattice](https://arxiv.org/abs/1901.02637). Froehlich-Spencer's [massless/deconfining transition in four-dimensional compact U(1)](https://doi.org/10.1007/BF01213610) establishes a distinct ordinary compact pure-gauge weak-coupling route. This investigation does not claim to extend their complete massless-phase theorem to arbitrary matter, nor that pure compact masslessness was previously unknown. The project-specific contributions here are the explicit volume-uniform filled-worldline Hessian bound for massive charged matter, its bounded-operator nonzero acoustic spectral-band consequence in the exact branch sector, and the derived ordinary-monopole density bound including same reciprocal matter. Remaining critical work: control correlated monopole susceptibility and joint acoustic photons without imposed magnetic Bianchi, produce genuine interacting anomaly-free chiral CAR fields with mirror decoupling, take a controlled common-cone refinement, and derive the positive transfer/action and coefficients from the underlying exchange law rather than choosing them.
