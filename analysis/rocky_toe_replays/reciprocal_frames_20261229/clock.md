# Mobile clock strain: exact quadratic poles, fidelity geometry, and a finite-contrast square-root response

This extends the previous [mobile clock Poisson solution](https://github.com/wilcompute/W33-Theory/blob/be243d6480803b4b8caf553b1c1947736b364f62/analysis/rocky_toe_replays/frame_selection_20261229/gravity.md), rather than merely adding a new scalar static stiffness. Reviewed the subsequent master commit cf6ca0e (Pass 13140 reservation; no substantive result yet), prior Pass 13139 A15 scalar acoustic results, and the preceding Life v0.54 clock packet. The primary mathematical precedent for the spectral-gap comparison is [Caputo, Liggett and Richthammer, Proof of Aldous' spectral gap conjecture](https://arxiv.org/abs/0906.1238); exclusion-process one-body diffusion and quantum graph Laplacians are established tools. Here the new model-specific connections are the exact joint fidelity metric and finite-contrast frequency-resolvent bounds obtained from the prior Poisson corrector, together with their implications for the proposed dynamical spacetime.

## 1. Exact geometry-density modes and a gap certificate

Use the same even cycle N, half-filled legal slopes s_i, anchor a in Z_T, and mobile rate label multiset R with positive values w(R_i). A legal slope exchange across bond i has rate w(R_i); adjacent rate swaps have fixed amplitude g>0. The zero-twist joint positive Hamiltonian H is the graph Laplacian. Its normalized unique ground is uniform. Work in the invariant subspace of anchor-independent functions, with inner product the uniform expectation over both label and slope configurations. This suffices for all the response operators used below. The full clock with translations of the anchor need not have the same gap.

Take any one-label real function q with centered values under the fixed multiset. Then

  D_k(R,s) = N^(-1/2) sum_j exp(ikj) q(R_j), k=2pi l/N.

The clock Hamiltonian kills D_k exactly, because it changes only slopes, while the rate Laplacian acts on each centered label value by the ordinary spatial difference. Hence

  H D_k = g lambda_k D_k, lambda_k=4 sin^2(k/2).

This applies at arbitrary finite contrast, not just equal rates, and provides m-1 independent density amplitudes at each nonzero momentum for m distinct populated label types. It is a sharp positive-energy pole of a quantum Hamiltonian: the normalized zero-temperature real-time density correlation is exp(-i g lambda_k t), not classical dissipative relaxation. Its imaginary-time propagator is diffusive and its dispersion is quadratic, not a massless relativistic spin-two dispersion. This is a stronger diagnostic than a static sign of rate-strain softness.

Let L_s be the unit slope-exchange Laplacian and L_R the unit rate-label exchange Laplacian, acting on their independent spaces. The positive edge forms give

  H_- = w_min L_s + g L_R <= H <= H_+ = w_max L_s + g L_R.

The exclusion and multicolor quotients of the interchange process inherit the lower bound lambda_1 on each nonzero gap (and their one-body modes attain it). Thus the anchor-independent spectral gap satisfies

  min(w_min,g) lambda_1 <= gap(H) <= min(mean(w),g) lambda_1.

The second upper bound uses a one-body slope Fourier trial state, whose clock edge coefficient averages to mean(w) in the rate-uniform state. Consequently **when g <= w_min the gap is exactly 4g sin^2(pi/N)**, with no perturbative or adiabatic assumption. More generally the gap is Theta(N^-2) for an extensive fixed inventory at bounded positive rates and mobility. It cannot be the gap of a wave medium whose only low-energy strain degrees have linear dispersion. This does not exclude separate linear branches or a different Hamiltonian.

## 2. Exact fidelity metric of the mobile-clock response

Use the uniform phase theta p per positive clock edge, p=1/(NT), and no rate-edge phase. This gauge comes from the prior toroidal clock winding holonomy. At theta=0 let

  B = p sum_i w_i(s_i-s_(i-1)),
  h = N / sum_i 1/(w_i+g),
  f_i = p(1-h/(w_i+g)).

The prior proof gives the exact centered Poisson corrector H chi = B with chi=sum_j b_j(R)(s_j-1/2), where the periodic primitive b_j-b_(j-1)=f_j has zero mean. The direct curvature is D=mean(w)/(2(N-1)T^2), and the exact static curvature is K(0)=D-2<B chi> = (h-g)/(2(N-1)T^2), where <...> is expectation in the uniform state.

Let

  v = Var_inventory(1-h/(w+g)).

In the fixed displayed phase gauge, the perturbed ground's derivative is i chi times the uniform vector (up to overall sign); its overlap with the ground vanishes. Consequently the pure-state Fubini-Study metric for this winding parameter equals <chi^2>. This metric is gauge dependent under theta-dependent local changes of basis; it is not a gauge-invariant physical gravitational metric. It is nevertheless exactly measurable in a specified preparation/phase-reference convention.

For any nonzero Fourier k, the variance of the unitary normalized Fourier transform of f on a random fixed-inventory permutation is p^2 v N/(N-1), and that of s-1/2 is N/[4(N-1)]. Cross-mode covariances vanish by translation invariance; the two inventories are independent in the zero-twist ground. Thus each contribution to chi from the product b_hat(k)* s_hat(k) is orthogonal and has squared norm

  C / lambda_k, C = v/[4(N-1)^2 T^2].

Using sum_{k != 0} 1/lambda_k=(N^2-1)/12 yields the exact result

  G_theta_theta = v (N+1)/[48 (N-1) T^2].

The static energy curvature and state-change metric therefore need not scale equally: at fixed T and nonconstant inventory proportions, K(0) is O(1/N) while this metric tends to a strictly positive constant. This is a direct information-geometric distinction between static energy and its ground-state record of geometry. It is not a negative kinetic direction, and degeneracy/zero rate require a separate treatment.

## 3. A nonanalytic temporal response at arbitrary rate contrast

The static curvature alone cannot distinguish a truly propagating response from a frozen clock. Define a precise positive real Laplace-frequency resolvent generalization

  K(z)=D-2 <B,(H+z)^(-1) B>, z>0,

so K(0) is the previous curvature by the centered Poisson equation. Here z is inverse imaginary time; indeed the correction term is the Laplace transform of the exact connected zero-temperature Euclidean winding-source correlation. This is not the retarded response evaluated at real frequency and must not be called a measured real-time damping law. The analytic continuation or causal susceptibility has its own two-sided frequency combination.

Because B=H chi,

  K(z)-K(0)=2z <chi,H(H+z)^(-1) chi>.

The function X/(X+z)=I-z(X+z)^(-1) is operator monotone on nonnegative Hermitian X: this follows directly by inverse order reversal. The comparison H_-<=H<=H_+ thus produces *rigorous* two-sided bounds for the true interacting rate-slope graph, not just perturbation about equal rates.

Under H_± the individual chi products above are exact eigenvectors of energy (w_min/max+g)lambda_k. Write a_-=w_min+g, a_+=w_max+g, and define

  F_N(z,a)=v/[2(N-1)^2 T^2] sum_(k neq 0) [z a/(a lambda_k+z)].

Then

  F_N(z,a_-) <= K(z)-K(0) <= F_N(z,a_+).

No small w contrast, fast-rate approximation or independent-response approximation is used in the inequality. The bounds are rigorous for each finite positive inventory; the independent exclusion comparators are used only to bound the real coupled response. The function increases with a. At fixed finite N, derivative K'(0)=2 G_theta_theta exactly; both bounds share that linear derivative.

In the N→∞ limit with rate inventory fractions, positive bounds and g fixed, multiply by N T^2 (the normalization keeping the static curvature finite). The comparator sums converge to

   lim_N N T^2 F_N(z,a)
        = (v_infty/2) a sqrt(z/(z+4a)).

The integral follows from (2pi)^(-1) integral_{-pi}^{pi} [a z/(z+2a(1-cos k))] dk = a sqrt(z/(z+4a)). It is also possible to do each finite sum exactly: with cosh eta=1+z/(2a),

   F_N(z,a) = v/[2(N-1)^2 T^2] [N a sqrt(z/(z+4a)) coth(N eta/2) - a].

Thus for any limiting subsequence of the normalized coupled response, its departure from the static value is trapped between positive constants times sqrt(z) as z→0^+, specifically asymptotic lower/upper coefficients v_infty sqrt(a_-)/4 and v_infty sqrt(a_+)/4. This does not assert existence of a unique thermodynamic function without additional convergence work. It **does** rigorously exclude a uniform analytic O(z) response in the thermodynamic regime whenever v_infty>0. The finite-N derivative of the normalized response diverges with N, and the explicit comparator crossover occurs at z~a/N^2. This exact noncommutation of low-frequency and large-volume limits makes the difference between a uniform static metric comparator and a dynamical clock medium precise.

The square-root branch-scale diagnostic is for this specific one-dimensional mobile quantum clock strain. It is not a derivation of the Lorentzian graviton, spatial dimension or nonlinear deformation algebra. A viable next interaction would need to explain how the evident quadratic density modes are modified, constrained, or decoupled while supplying a separate genuinely relativistic strain sector.

## 4. Stronger result: the even imaginary-frequency response

The Euclidean time-ordered two-sided correlator yields the conventional imaginary-frequency kernel

   K_M(Omega)=D-2 <B,H/(H^2+Omega^2) B>, Omega>0,

with Delta_M=K_M(Omega)-K(0)=2 <chi,Omega^2 H/(H^2+Omega^2) chi>. Direct operator monotonicity of this last kernel fails. However a comparison with the preceding one-sided Laplace response Delta_L(z)=K(z)-K(0) repairs the proof. For each scalar E>=0 and b>1,

   [b Omega E/(b(E+Omega/b)) - Omega E/(E+Omega)]/(b-1)
      = Omega^2 E/[(b E+Omega)(E+Omega)]
      <= Omega^2 E/(E^2+Omega^2)
      <= 2 Omega E/(E+Omega).

The first numerator is equivalently b*(Omega/b)*E/(E+Omega/b)-Omega E/(E+Omega). All inequalities extend to the spectrum of H, so

   [b Delta_L(Omega/b)-Delta_L(Omega)]/(b-1)
       <= Delta_M(Omega) <= 2 Delta_L(Omega).

Use the finite-N lower comparator for Delta_L(Omega/b) and upper comparator for Delta_L(Omega), then take the same limit with NT^2 normalization. With c_±=v_infty sqrt(a_±)/4, the lower coefficient on sqrt(Omega) is (c_- sqrt(b)-c_+)/(b-1), which is strictly positive as soon as b>a_+/a_-. The upper coefficient is at most 2c_+. Hence the **true two-sided imaginary-frequency kernel** has a nonanalytic square-root scale at arbitrary positive fixed contrast, not only the one-sided relaxation transform. This is a Euclidean spectral constraint with explicit nonzero lower and finite upper amplitudes, not a proof of a complex real-frequency line shape or a microscopic dissipation process. For the finite benchmark report, the same scalar bounds are evaluated using complex shifted solves rather than assuming a continuum response.

## 5. Executable evidence

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock.py. Seven binary/ternary-inventory joint graphs (dimensions 36, 300, 1800 and 1960) test the exact source solution, static curvature, state metric, Fourier density eigenvectors and gap bounds; 35 independent positive-z resolvent solves test the operator bound and the two alternative formulas for the response. An additional 35 complex shifted solves test the two-sided imaginary-frequency bounds. The continuum comparator evaluated separately on rings of length 64, 512, 4096 and 32768 verifies the integral and square-root crossover. These are numerical matrix residual checks of the preceding analytic derivations, not an interval-certified spectrum of the full large graph. In the six-site three-label model (w=.2,.2,.55,.55,1,1; g=.1,T=2), gap=.1 exactly and the z=.1 response difference is .0003636384, strictly between .0003310993 and .0003870788. At N=32768 for binary equal proportions .2/1 with g=.35, z=.0001, the normalized comparator bounds are .0003272204 and .0005113418 (closed-limit bounds .0003286883 and .0005149625). The largest one-body eigenmode residual across the small graphs is below 2e-15. Full extrapolation of the interacting graph itself was not simulated.

No physical time calibration or continuum gravitational constraint is supplied by this construction. In particular, positive graph Laplacians and the soft static rate-strain Hessian do not yet yield the signed canonical gravitational kinetic tensor or universal metric coupling. No hardware or repository-wide test suite was run.
