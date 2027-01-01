# Causal exchange, oscillatory proper-time determinant and in-in phase

This directly tests the open real-time step in parallel Pass 13178 (`analysis/PASS13178_WALK.md`, `toe_pass13178_walk.py`). That work counts Euclidean heat-kernel tree exchanges using log det(1-W), with the established short heat trace producing the volume and Einstein terms on seven Riemannian spaces. We retain its spectral logic rather than assume a Lorentzian heat semigroup. Primary/reference sources: [Vassilevich, Heat kernel expansion](https://arxiv.org/abs/hep-th/0306138), [Gusev and Zelnikov, finite-temperature curved-space effective action](https://arxiv.org/abs/hep-th/9709074), [real-time closed-contour nonequilibrium effective action](https://s3.cern.ch/inspire-prod-files-2/2bccb85c3816e25fb9675e1828241d20#page=31). The results below delimit possible Lorentzian continuations and construct a causal comparator, not a completed induced Einstein action.

## 1. Strict finite causal transfer gives unit determinant

Consider a finite causal history ordered by integer ticks, with local forward influence matrix W supported only at earlier-to-later blocks. On any finite acyclic directed history W is nilpotent. Therefore

    det(I-W)=1, Tr(W^n)=0 (n>=1).

This is an exact obstruction to literally reusing a closed-walk determinant as the action of a strictly retarded update. It is independent of local amplitudes or whether microscopic transfers are unitary within each time slice. For a second-order local real-time wave recurrence, fixed initial data give the same result. On a periodic spatial ring use L=nearest-neighbor positive Laplacian + .4 I and

    phi_(t+1)=(2I-dt² L) phi_t - phi_(t-1).

The finite open-time response matrix is I-W with identity diagonal blocks, first and second subdiagonal transfers. Its inverse has exactly zero influence outside the one-edge/tick causal bound, even though the propagator within the cone depends on L. All 27 tested ring/time/step choices have det=1. Sewing time periodically instead changes the block structure and produces nontrivial spectral determinants, matching the product over oscillator Fourier modes of |2 cos(2 pi k/Nt)-(2-dt² lambda)|. These determinants and their boundary conditions are not functions of forward causal propagation alone. This does NOT rule out causal in-in dynamics with loops in the doubled history or virtual fluctuations; it rules out identifying the single strictly forward determinant directly with the Euclidean tree invariant.

## 2. A real proper-time phase is not a heat trace or Wick rotation

In local ultrastatic Lorentzian coordinates, the minimally coupled scalar wave operator has eigenvalues P=lambda-omega² on time-frequency modes and spatial eigenvalues lambda>=0. The heat operator exp(-s P) grows without bound along the time-frequency axis; it is not a probability-conserving or decaying heat semigroup. The formal unitary exp(-i s P) has no trace-class local spectral sum; constant i-epsilon damping in the loop number alone does not suppress arbitrarily high modes. Its Fresnel kernel is also nonzero at spacelike separated events, so this auxiliary proper-time transfer is not a retarded physical-time update.

To make a precise *test* of direct real proper-time exchange, impose positive frame regulator epsilon>0 and define exchange weights

    W_(s,eps)=exp[-s(eps+i) L_space - s(eps-i) omega²].

Here s is an auxiliary parameter of dimension length², not the physical elapsed time, and the positive damping uses the selected relational normal. This prescription is deliberately explicit; it is not assumed equivalent to the usual Feynman i0 boundary problem. On R x Sigma³, use nonzero spatial eigenvalues, per unit time; the Gaussian omega integral and ordinary complex-time spatial heat expansion yield

    Tr W^n ≈ V/(16 pi² (n s)²) a(eps)[1+ (eps+i) n s R/6 + ...],
    a(eps)=1/[(eps+i) sqrt(1+eps²)].

The excluded spatial zero mode affects only subleading terms. Summing -Tr W^n/n gives

    logdet(I-W) ≈ -V/(16 pi²)[a(eps) zeta(3)/s²
                          + b(eps) R zeta(2)/(6s)],
    b(eps)=a(eps)(eps+i)=1/sqrt(1+eps²).

Take the short-step limit at fixed positive epsilon FIRST. Then epsilon->0 gives a->-i, b->1. The volume coefficient is imaginary and the curvature coefficient real in logdet; their ratio is imaginary, unlike the Euclidean heat invariant. No single overall complex prefactor makes both into real Lorentzian action coefficients. Interpreting a field Gaussian amplitude as det(I-W)^(-1/2) would give Gamma=(i/2)logdet, with real volume but imaginary curvature coefficient. One could subtract/cancel volume and choose a new phase convention, but that requires an additional rule; it is not a direct consequence of real-time counts. This is a conditional failure of one natural real-step continuation, not a theorem against covariant contour-integrated Schwinger proper time or a conventional Wick-rotated effective action. In particular taking epsilon to zero at fixed s on compact spectra is not licensed by the local small-s expansion.

Numerically integrated the time Gaussian and summed known spatial spectra on S³, S² x S¹ and an unequal product against equal-volume flat T³ at 45 (s,epsilon) settings. For s=.0025, max extracted curv coefficient error .002640 and volume coefficient error .000580 over all regulator choices. Example S³ epsilon=.3: measured curvature .95946286+.00207087i vs .95782629; volume .26314795-.87907317i vs .26362191-.87873971i. The relative phase distinction is analytically exact in the stated ordered limits, not inferred from a noisy fit.

## 3. Actual causal relativistic Hamiltonian gives different heat-count thermodynamics

A genuine static Lorentzian massless scalar, with unit lapse and minimally coupled positive spatial Laplacian L, has positive-frequency one-particle Hamiltonian sqrt(L); the underlying second-order field wave equation is local and causal in the continuum. Its finite-temperature partition function does count bosonic closed traces, but now of positive energies, not the 4D Euclidean heat exchange. Excluding the zero mode, use

    log Z_beta = -sum_j log(1-exp(-beta sqrt(lambda_j))).

The subordination identity for exp(-x sqrt(L)) in terms of spatial heat kernels gives in 3D

    Tr exp(-x sqrt(L)) ≈ V/(pi² x³)+ V R/(24 pi² x).
    logZ/V ≈ zeta(4)/(pi² beta³)+R zeta(2)/(24 pi² beta).

Thus the leading thermal free-energy curvature density is -R/(144 beta²), mathematically different from the Euclidean 4D walk coefficient, and uses a thermal rest frame rather than fully covariant ADM geometry. The expression contains no extrinsic-curvature Hamiltonian, no universal speed proof, and does not explain a cutoff or observed Newton constant. Exact spectral sums on two S³ radii and S² x S¹ give 16 controls. After subtracting the continuum Stefan-Boltzmann leading term, at beta=.005 the S³ curvature ratios approach .964105 and .979950; finite-volume/nonlocal contributions remain and convergence is slower than the regulated proper-time comparison. This is a thermal comparator for field propagation, not a real-time action derived from the signed tree weights.

## 4. Constructive causal phase via two histories instead of the retarded determinant

Use the local harmonic field on a six-site ring, L=nearest-neighbor Laplacian+.7 I, and ground density rho. Supply an earlier common source impulse U=exp(i f q_x(0)) and a later difference probe V=exp(i delta q_y(t)), implementing normalized two-history interference

    Z[f,delta] = <0|U^dagger V U|0>
               = exp(i delta f G_R(y,x;t)-delta² N_y),
    G_R(t)=sin(t sqrt L)/sqrt L, N_y=(L^-1/2)_(yy)/4.

The exact formula follows from the c-number canonical commutator and Gaussian variance. If the common source is applied later than the difference probe, it cancels identically between histories, so the earlier probe phase is zero. At equal histories Tr(U rho U†)=1 by unitarity. Nevertheless the derivative with respect to the branch difference at zero is the causal response to the earlier source. Thus a real phase observable can survive in a normalized closed-time influence functional even though every ordinary forward retarded determinant is unity. Verified 24 actual independent-mode Fock matrix controls (24 oscillator number levels per mode, 6 modes), including source/probe separation, timing, sign and equal-history normalization. Largest direct amplitude error 6.7e-16; advanced common source phase zero to machine precision. The continuous-time finite spatial lattice has Lieb-Robinson-type tails, not an exact finite-support cone; strict support was checked separately in the discrete recurrence.

This is a possible architecture for future dynamical geometry: couple real, local stress generators to *differences* of relational metric histories, retain both branches, and derive the causal semiclassical equation from first variations before gauge/normal elimination. The present source was a linear scalar coordinate, not a physical stress tensor nor the complete metric-dependent signed K5 Hamiltonian. The source observable, initial state, physical oscillator Hamiltonian, regulator, branch sewing and clock-to-metric relation remain supplied. Recovering a frame-independent local Einstein response, deriving constraints, and fixing the volume/curvature counterterms are unresolved.

Replay OPENBLAS_NUM_THREADS=1 python causalaction.py; writes JSON stdout. All finite retarded determinant/support checks, sewn determinant comparisons, spectral sums and in-in matrix tests passed.
