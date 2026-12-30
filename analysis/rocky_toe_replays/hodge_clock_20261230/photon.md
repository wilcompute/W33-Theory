# Local vacuum Fisher obstruction, recursive periodic escape and history-depth scaling

Baseline master 2443697, whose parallel winner_exchange packet concerns swap scheduling and stresses, not the compact vacuum. Continues the previous dec30ff photon Fisher criterion. The native compact finite-mass Hamiltonian remains unproved to have a fixed-coupling infrared pole. Here we identify an exact obstruction for local ground-density ansatzes, and construct a fully periodic compact trial architecture with the required Fisher exponent using a bounded total scale-distributed coupling. The supplied trial state is not asserted to be the native vacuum.

## 1. The exact Fisher Hessian identity

For the positive ground density pi(A,p) in the shear representation of the earlier report, put S=-log pi. Integration by parts on the physical quotient torus gives, for transverse direction f,

    I_f = E_pi[(∂_f S)^2] = E_pi[∂_f² S] = 4 Var(f·E).

The identity requires only smooth periodic density and finite derivative integrals. It contains no Gaussian approximation. For a finite-volume gauge-invariant Gibbs ansatz

    S(A,p)=Σ_{x,t} V_t(B_{x,t} A,p) + S_osc(p),

where each row of B is the integer flow of a contractible Wilson loop of bounded spatial size, the f-Hessian of each term is (Bf)^T V_t'' (Bf). Suppose the Hessian norms have uniform bounds and the finite range and density of interactions do not grow with system size. On a cubic periodic lattice take a normalized transverse plane wave with wavevector k and polarization perpendicular to k. Every contractible short loop sums to zero against a constant link cochain; subtracting that constant phase inside its finite support proves Bf=O(|k|/sqrt(volume)). Summing the bounded local Hessians therefore gives

    I_f ≤ C |k|²,

even if pi itself has long-range correlations. The result also applies to a bounded collection of interacting loops per local term. The comparison assumes the usual harmonic-zero, contractible-loop gauge ansatz, and does not exclude noncontractible Wilson loops or unbounded coefficient/range limits. Since the earlier exact compact Ward criterion requires I_f=Theta(|k|) for a visible acoustic branch, any strictly finite-range bounded-curvature classical Gibbs form for the *ground density* is fundamentally unable to describe that branch. Locality of the parent Hamiltonian does not imply locality of its ground wavefunctional.

Primary comparison: nonlocal Maxwell vacuum kernels are well established, e.g. https://arxiv.org/abs/2306.13147; compact single-plaquette and correlated coupled-cluster approximations are used in https://doi.org/10.1103/PhysRevD.53.2610. The Fisher no-go above is for the specified class of periodic gauge ground-density ansatzes, and explains precisely why fixed-range truncations cannot certify the native infrared criterion.

## 2. Exact loop-scale criterion

Take transverse y polarization, k along x, and loops with one link width in y and length r along x. Sum positive translated loop terms

    S = Σ_{x,r} J_r [1-cos(ell_{r,x}·A)].

The same equations hold when A is replaced by the previous sheared A+c p with independent Gaussian p, since the shift preserves quotient Haar measure. The normalized complex plane wave gives exact |ell_{r,x}·f|² = 2(1−cos(rk))/volume. The equivalent real cosine/sine pair has the same per-mode expectation by translation invariance. Hence

    I(k)=2 Σ_r J_r c_r (1−cos rk),   c_r=E_pi[cos(ell_r·A)].

All c_r≥0: expand e^{J cos θ} using the positive modified Bessel coefficients I_m(J); integration over the gauge torus keeps only integer current assignments with zero net loop flow, and their weights are nonnegative. This is valid for every finite periodic gauge quotient, including all loop dependencies. If oscillators occur by a common shear, translation first reduces those integrals to the same ones.

For weights a_r=J_r c_r, finite absolute first moment Σ r a_r<∞ implies I(k)=o(|k|) by dominated convergence on [1−cos(rk)]/|k|≤r. For a_r~A/r², the exact Fourier series

    2 Σ_{r≥1}(1−cos rk)/r² = π|k|−k²/2,  |k|≤2π,

implies I(k)~π A |k|, after the thermodynamic limit before the small-k limit. This uses the full infinite range series; a finite box cutoff changes the coefficient at its smallest mode but not the scale criterion. A more robust dyadic condition is a_r≥0 and Σ_{r∈[R,2R]} a_r≥c/R on a sequence of bands covering all sufficiently large scales; a band with 1≤|k|r≤2 supplies I(k)≥2c(1−cos1)|k|. Corresponding upper band mass O(1/R) gives I(k)=O(|k|) by splitting the sum at 1/|k|. Thus loop-scale activity, not simply the count of local loops, controls whether the Fisher criterion can hold.

## 3. Constructive bounded-budget recursive trial density

We can get a rigorous lower criterion for an actual compact periodic Gibbs trial density even without long-range alignment assumptions, using only sparse dyadic scales r_j=2^j and coefficients

    J_j=J0/sqrt(r_j),   0<J0≤1.

The energy budget per translation cell is bounded by 2 Σ_j J_j=2J0/(1−2^-1/2), independent of system size. This bounds energy density, not the microscopic degree of each edge or its accumulated interaction support. The interactions have increasing loop diameter.

To prove a lower bound without assuming a long-loop expectation, remove one term J cos θ and write its remaining loop marginal Fourier coefficients b_m≥0 by the positive expansion above. The partition factor for restoring the term is Σ_m b_m I_m(J). Its logarithmic derivative is a positive weighted average of I'_m(J)/I_m(J). For m≥1 the positive series for I_m(J) gives I'_m/I_m≥m/J≥1 when J≤1. The m=0 ratio is I1/I0≤1. Hence the derivative, i.e. c_j, is at least I1(J_j)/I0(J_j)≥J_j/(2e) by the Bessel series and I0(J)≤e^J≤e. For any small k with a retained dyadic scale 1≤|k|r_j≤2,

    I(k) ≥ (J0²/(2e))(1−cos1)|k|.

This is an explicit compact periodic trial density with a fixed, bounded per-cell coupling budget and a rigorous square-root(lambda) Fisher *lower* bound. However the a_j≤J_j bound yields only I(k)=O(sqrt(|k|)), not the actual compact Ward upper O(|k|). Therefore the trial need not be the ground density or a compatible low-energy state of the supplied native Hamiltonian; do not infer its photon pole.

There is an exactly solvable reference variant that achieves the complete desired exponent. Supply one independent auxiliary compact angle eta_{j,x} with Haar measure to each loop, replacing cos(ell·A) by cos(ell·A−eta). Integrating each auxiliary gives I0(J_j), and exactly c_j=I1(J_j)/I0(J_j). In the joint density (the equivalent of retaining a record), Fisher is again I(k) above, with J_j²/(2e)≤a_j≤J_j²/2 because I1/I0≤J/2 termwise from the series. Dyadic splitting therefore bounds I(k) between positive multiples of |k|. The entire joint density is periodic, positive, exactly normalized by its factorized auxiliary integrals, and its marginal gauge density is uniform. This last fact is important: the Fisher comes from the conditional record, not the marginal field. The supplied compact auxiliaries differ from the original neutral harmonic oscillators, and the Wilson interactions are nonlocal. This is a mathematically explicit scale-organized information architecture, not a derivation of physical photons or a local microscopic ground-state construction.

## 4. Local history depth can produce the required nonlocal kernel

The above locality obstruction concerns a density on one slice. A local network in an extra extension direction can naturally generate a nonlocal slice density after its internal degrees are integrated. In a Gaussian comparator, fix boundary amplitude u_0 and put on D further layers the local energy

    (1/2) Σ_{n=0}^{D-1}(u_{n+1}−u_n)² + (lambda/2) Σ_{n=0}^D u_n².

The far boundary is free. Integrating or minimizing the Gaussian over the interior gives boundary stiffness q_D=F_lambda^{D+1}(0), F_lambda(q)=lambda+q/(1+q). The q recurrence is simply series addition of a unit spring and parallel addition of lambda. The infinite-depth fixed point is q_plus=(lambda+sqrt(lambda(lambda+4)))/2~sqrt(lambda). The constant-profile trial gives q_D≤(D+1)lambda, and monotonic iteration gives q_D≤q_plus. Thus any fixed depth gives O(lambda), not the photon scaling.

Write q_minus=(lambda−sqrt(lambda(lambda+4)))/2 and r=1/(1+q_plus). Exact Mobius iteration gives

    (q_D−q_plus)/(q_D−q_minus)=(q_plus/q_minus) r^(2(D+1)).

As lambda→0 with D sqrt(lambda)→c, this implies

    q_D/sqrt(lambda) → tanh(c).

Consequently depth Omega(1/sqrt(lambda)) is necessary and sufficient for a positive relative stiffness in this local Gaussian model. Depth much larger than 1/sqrt(lambda) yields the complete square-root boundary kernel. This discrete result gives an explicit number of local history/extension layers needed for the nonlocal Fisher behavior. The continuum Dirichlet-to-Neumann square-root mechanism is established Caffarelli–Silvestre mathematics, https://arxiv.org/abs/math/0608640. This supplied Gaussian extension is not a proof that the actual compact path measure generates the required boundary kernel at fixed finite mass; it clarifies how the true local parent dynamics could avoid the slice-locality obstruction.

## 5. Computational checks

Run OPENBLAS_NUM_THREADS=1 python photon.py. The compact periodic ring is a strip comparator for the loop phase density with transverse angle theta_x (long thin loops reduce to theta_{x+r}−theta_x). Exact Bessel transfer calculation evaluated 15 nearest-neighbor periodic densities, L16 through256, J1,5,10. For J5, I(k)/k changes from .438205 at L64 to .109629 at L256, while I/k² converges to 4.46669; this verifies the local no-go without any clustering approximation. The exact inverse-square Fourier series was compared with 200,000 positive terms at six momenta, all residuals within 4/200000.

Exploratory actual long-range periodic Gibbs controls: six cases L16,32,64 at J1 and J8, 750 retained Gibbs samples each, comparing directional score covariance versus expected Hessian. At J1 the Hessian I/k falls from .97445 to .61770, while at J8 it changes from16.95105 to17.79726. The latter strong finite-size response is not a thermodynamic proof; autocorrelation, finite-size ordering and possible eventual decay remain. At L64,J8, score estimate1.843 ±.100 and Hessian1.747 ±.002 (batch estimates, not certified errors) illustrate why the Hessian estimator is useful. These ensembles are trial wavefunction densities, not actual Hamiltonian vacuum states.

Dyadic independent-auxiliary exact coefficient checks extended through L=1,048,576 analytically (summing O(log L) scales, not million-site simulation); J0=.8 gives I/k=.895593 and total J per cell2.727599. Seven finite boxes satisfy the rigorous lower bound. The Gaussian extension was independently tested at 15 depth/wavenumber combinations using direct spring recurrence and closed Mobius formula.

The actual fixed finite-mass compact vacuum Fisher lower-bound problem is still open. The exact locality obstruction, scale budget, positive trial lower bound and extension depth identify a new search direction: derive a genuine long-distance boundary effective action from the native local compact dynamics rather than optimizing bounded-range slice-local wavefunction ansatzes. No full CI, hardware or physical TOE derivation is claimed.
