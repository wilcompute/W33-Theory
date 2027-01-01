# Count-stopped reciprocal exchange: a square-root clock and exact local-closure obstruction

2027-01-01. Follow-up to `reciprocal_vacuum_geometry_20270101/gravity` (the positive serial history integral and its coexact susceptibility), `exchange_cayley_20270101/clock` (serial refinement), and the earlier exact linear staggered spin-two / moving-embedding calculations. This pass gives four connected advances. First, the serial Laplace resolvent itself, composed with a signed count-stopping rule, creates a square-root dispersion in a relational time readout. The **physical count cost** and loss of unitary coherence are rigorously exposed. Second, the coexact source operator has a natural incidence square-root completion with two retained coherent orientations, but independent local stopped clocks have an exact extensive closure defect. Third, explicit second-order finite-depth corrections reintroduce nonlocal response even for an edge-transitive cubic mesh. Fourth, the actual random finite-depth metric from the previous history law gives a graph-uniform chain of clock/source response inequalities; averaging a transfer, a generator, and a source are measurably different physical prescriptions.

## 1. A square-root energy from the same resolvent, without assigning a square root to the elementary exchange

The previous history density has the characteristic factor (1+k^2/(ell J^2))^(-ell), i.e. repeated application of a simple Laplace resolvent. Retain the ell=1 primitive as a spectral multiplier for any fixed positive semidefinite self-adjoint observable A:

    T(A)=(I+tau A)^(-1), tau>0.

For an actual scalar graph Laplacian A this is a positive Markov transition operator and can be written as an exponential-duration heat kernel; in the coexact vector case it is a positive self-adjoint transfer, not an asserted stochastic transition in the plaquette basis. The choice of A, placement of its coexact variable, tau, and the interpretation of this transfer as an elementary recorded operation are conditional. In particular the resolvent itself need not be finite range (only its spatial extension/differential equation is local).

Record an independent signed count, taking one step +1 with probability p=(1+delta)/2 and -1 with q=(1-delta)/2. At every attempt apply T. Read one relational clock advance at the first hit of +1; reset origin at each hit. N is the total number of primitive attempts, and delta>=0 ensures almost-sure passage. For first hitting of level 1, ballot enumeration gives

    Pr(N=2j+1)=Cat_j p^(j+1) q^j,
    Cat_j=binomial(2j,j)/(j+1).

This is the SAME Catalan family appearing in prior shortest virtual tunnelling histories, but here the distribution counts backtracking events (not energy denominators). First-step decomposition gives r(z)=p z+q z r(z)^2. The physical root is

    r_p(z) = E z^N = 2 p z/[1+sqrt(1-4pq z²)].

Hence the averaged scalar transfer per relational level is exactly r_p(T(A)). Its positive-log generator is the spectral function

    H_rel=f_delta(A),  rho=sqrt(1-delta²),
    f_delta(x)=arcosh[(1+tau x)/rho]-atanh(delta)
              = log[(1+tau x+sqrt(delta²+2tau x+tau² x²))/(1+delta)].

For delta=1 take the continuous limit f_1=log(1+tau x). The vacuum branch is normalized f_delta(0)=0. This follows from the supplied signed count law and the same one-exchange resolvent, not by inserting a relativistic square root.

At zero bias, f_0(x)=2 asinh(sqrt(tau x/2))=sqrt(2 tau x)+O(x^(3/2)). If A has finite-gradient acoustic symbol x=4 sum sin²(k_i/2), the relational transfer has |k| at small k although the primitive transfer had leading k². If both spatial and accepted clock-level scaling are a, choose delta=a m with m>=0 fixed and k=a k_phys. Then

    f_(am)(4 sum sin²(a k_phys,i/2))/a
       --> sqrt(m²+2 tau |k_phys|²)-m.

This has the relative-energy form of a massive relativistic dispersion with c²=2 tau. The subtraction of the rest value is part of normalization and does not derive gravitational rest mass. The bias is supplied, not dynamically selected, so no physical particle mass prediction follows. Nor is the |k| Euclidean transfer by itself a unitary relativistic field.

### 1.1 A general finite-count obstruction, and a non-concentrating physical clock

For delta>0, the same exact first-passage distribution has

    E N=1/delta,  Var N=(1-delta²)/delta³.

For delta=0 the distribution is asymptotic to a constant times j^(-3/2), so E N diverges. This is not an incidental defect of the chosen path family. For ANY probability law of a nonnegative stopping count N with finite mean, and a primitive scalar transfer T(x)=1-tau x+o(x), dominated convergence gives

    [1-E T(x)^N]/x --> tau E N,
    -log E T(x)^N = tau E N x + o(x).

Indeed [1-T^N]/(1-T) is bounded by N for 0<=T<=1. Thus a strictly positive finite-mean count-stopped mixture of a diffusive analytic primitive cannot generate a nonanalytic |k| from x~k². A finite cutoff on the count necessarily restores the quadratic low-momentum law. At fixed delta>0 the same happens (f'(0)=tau/delta). The square-root branch in this construction is tied to a singular infinite-work limit.

There is a sharper scaling obstruction. To obtain the massive continuum form above, set delta=a m. A macroscopic relational interval t has floor(t/a) independent first-hit intervals. Let N_total be total attempted exchanges, NOT signed net progress. Its physical-work-proportional variable a² N_total has Laplace transform in the limit

    E exp(-s a² N_total) --> exp[-t(sqrt(m²+2s)-m)].

This follows directly from the same root formula with z=e^(-s a²). For m>0 the limiting distribution has mean t/m and variance t/m³, so its count fluctuations do not disappear as a goes to zero at fixed t and m. At m=0 it is a stable half-index first-hitting distribution with infinite mean. If time is meant literally as total exchange count, this is a substantial obstruction: the accepted level and microscopic count cannot be identified by a fixed deterministic calibration at the relativistic scaling. Retaining a positively drifting clock with bounded mean cost restores analytic low-momentum behavior instead. This is not a theorem against all quantum clocks, only independent positive count stopping of an analytic elementary transfer.

### 1.2 Locality and genuine unitary attempts

The nonanalytic generator has an explicit Lévy representation. Its derivative is

    f'_delta(x)=1/sqrt((x+1/tau)^2-(rho/tau)^2).

Using the Laplace transform of the modified Bessel I0 gives

    f_delta(A)=integral_0^infty [I-exp(-s A)] nu_delta(s) ds,
    nu_delta(s)= exp(-s/tau) I0(rho s/tau)/s.

For any finite connected scalar graph Laplacian A, every off-diagonal heat-kernel entry is strictly positive on s>0. Hence every off-diagonal entry of f_delta(A) is strictly negative, even if the original A only coupled nearest neighbors. The effective generator is graph-wide; at critical bias the tail is polynomial. In the infinite 1D ring limit the Fourier coefficient at distance r obeys r² H_r -> -sqrt(2 tau)/pi, obtained by integrating the Fourier cusp at k=0 by parts. At tau=.7 our numerical r=1024 result is -0.3766342787, close to this value. Positive stopped transfer, not causal light-cone unitary evolution, is being computed.

Replace the elementary Euclidean transfer by a genuine unitary U. If only the accepted clock level is retained and the actual count record is forgotten, the output is the random-unitary channel

    E_delta(rho_in) = E [U^N rho_in U^(-N)].

For eigenphase difference Delta the multiplier of a coherence is r_p(exp(-i Delta)). The root is the continuation of the probability-generating function from the unit disk (equivalently its well-defined boundary sum). At 0<=delta<1 all positive odd counts occur, so its modulus can equal one only when Delta lies in pi Z: the phases for all possible counts must be identical. Otherwise |r|<1. At critical delta=0, as Delta -> 0,

    1-|r_p(exp(-i Delta))| = sqrt(|Delta|)+O(|Delta|).

At massive scaling delta=a m, primitive eigenphase differences Delta=a² kappa and floor(t/a) accepted levels,

    coherence multiplier --> exp[-t(sqrt(m²+2 i kappa)-m)].

This is a complex attenuated response, NOT exp[-i t sqrt(m²+2 kappa)]. For example t=2, m=0, kappa=.2 gives coherence magnitude .40884172, not one. There is no purely real-time unitarization from discarding the random count. The coherent isometry sum_N sqrt(P_N)|N> U^N is reversible if the full count record stays accessible (with controlled undo); the reduced channel is not. Thus both timing and record accounting are essential.

The code `stopping_clock.py` verifies the exact ballot recurrence for 85 rational first-hit probabilities, 25 generating-function roots against explicit sums, 16 dispersion scaling sequences, 12 clock-work limits, 16 independent Lévy integrals, six connected graph operators, five finite-cutoff controls, 15 unitary-coherence controls, five cusp checks and 12 complex scaling limits. The general identities follow analytically above.

## 2. Coexact geometry and a minimal coherent clock completion

For a supplied 3D cellulation with incidence B, plaquette curl D_2, cube boundary D_3, the previous serial source pullback a=W^(-1)D_2^T beta gives the limiting positive dual magnetic kernel A=D_2 W^(-1)D_2^T (energy beta^T A beta/4, Hessian A/2). Factor it by the actual incidence

    d=D_2 W^(-1/2),
    H_signed = sqrt(2 tau) [ 0 d† ; d 0 ].

This is a local Hermitian signed two-register Hamiltonian on edge and plaquette records and its square is block diagonal with d†d and dd†. For unit weights on a periodic cubic lattice, Fourier d_i=exp(i k_i)-1, nonzero singular values of the plaquette symbol are both sqrt(sum |d_i|²). The signed two-register Hamiltonian has two positive and two negative branches of that magnitude, two zero vectors at nonzero k (gradients), and only the zero momentum node. The code verifies all 4,699 Fourier configurations through L=16. The coherent signed generator is genuinely local and has the same **leading** low-gradient square-root magnitude as the critical stopped transfer. It keeps both complementary record types; projecting onto a single positive-frequency branch generally makes the spatial description nonlocal. The canonical pairing of the two records is supplied, but the two operators in the square come from the same incidence. This is not an interacting compact photon, a spin-two derivation or a gauge-gravity identification.

At finite clock step there is a precise analytic continuation distinction. The positive Euclidean decay relation from the symmetric first-hit law is

    (R + R^(-1))/2 = I + tau A.

The analogous supplied local Lorentzian difference equation (second-order time with the opposite sign) has

    cos(omega)=1-tau lambda,
    omega=2 asin(sqrt(tau lambda/2)), 0<=tau lambda<=2.

The Euclidean positive-log generator is 2 asinh(sqrt(tau lambda/2)), not the finite-step Lorentzian frequency. For small x=tau lambda, the mismatch is (sqrt(2)/6)x^(3/2)+O(x^(7/2)). A choice of real-time sign and branch is essential. The doubler-free staggered linear spin-two construction in the earlier repo already supplied this Lorentzian-type symbol; the new relation shows what the actual stopped positive serial law does and does not produce.

### 2.1 Exact failure of independently stopped local lapse/normal clocks

A global stopped count applies f(A) where A is the **sum** of local coexact source contributions. A natural stronger conjecture would apply one independent little clock to each local summand, preserving active-curvature modes and allowing arbitrary changes of the local clock readings without path dependence. The actual coexact incidence yields a sharp counterexample.

Write for simplicity W=I, let v_e be column e of D_2, and K_e=v_e v_e^T, so A=sum K_e. Under local rank-one transfer f(K_e), at each edge the stopped advance is

    R_e=I+alpha_e P_e,
    P_e=K_e/||v_e||², alpha_e=r_p((1+tau ||v_e||²)^(-1))-1.

If instead unitarizing each assigned positive generator, alpha_e=exp(-i f_delta(||v_e||²))-1. Exclude vanishing advances. A path-independent assignment with no extra frame transport must satisfy [R_e,R_f]psi=0 for every pair (commutation of advances around clock plaquettes). For v_e,v_f independent with nonzero inner product, [K_e,K_f]=(v_e·v_f)(v_e v_f^T-v_f v_e^T) has rank two and kernel span(v_e,v_f)^perp. If every local column has such a partner, common-flat states lie exactly in ker D_2^T. That is, the proposed closure annihilates every active coexact mode. The effect is not a pure-gradient gauge motion.

For a d-dimensional periodic hypercubic mesh of length L>=3, all column norms squared are u=2(d-1), and each column has exactly 3u off-diagonal nonzero inner products with other columns, all ±1. Therefore the FULL accumulated local involutivity defect has a compact exact formula. Put c=u(3u+1). Direct expansion gives

    sum_(e<f) [K_e,K_f]^T [K_e,K_f] = c A - A².

To prove it, for overlap a=v_e·v_f=±1, the individual positive square is
    ||v_e||² K_f + ||v_f||² K_e - a(v_e v_f^T+v_f v_e^T).
Summing the first part yields 3u² A, and summing the second gives -(A²-u A). This uses only the actual cubical incidence. Since 0<=A<=4d I, the defect dominates (c-4d) A, volume independently. For d=3,

    sum [K_e,K_f]^T[K_e,K_f]=52 A-A² >=40 A.

For common alpha the accumulated squared stopped-clock advance defect is exactly |alpha|^4/16² times that Gram in d=3. Hence any state with nonzero coexact curvature has an explicit extensive path-ordering penalty. Nor can a change in overall scalar clock normalization remove the defect without suppressing the local update.

The code verifies this integer Gram identity by actual enumeration and direct small-support commutator squares in 7 periodic meshes (d=2,3,4), including L=8 (512 vertices,1536 links,1536 faces) in d=3. In 3D the active rank is 2V-2, and the common-flat dimension V+2 consists of gradient and harmonic modes. In general rank=(d-1)(V-1). B and D_3 identities hold exactly. An overlapping pair of unit column vectors has |<u,v>|²=1/16 in 3D. Under unitarized advances, the two-clock commutator loop has a pair of phases ±theta on its active two-dimensional span, where

    theta=2 asin[2 sin²(f_delta(4)/2) sqrt((1/16)(15/16))].

Eight numerical controls verify both the real transfer commutator norm and these nontrivial unitary holonomies. For critical delta and small tau, theta scales linearly in tau; for fixed positive delta it scales quadratically. Local clock order is part of the geometry.

This is a no-go against *commuting independent local stops with no frame transport*. It is not a direct no-go against an Einstein constraint algebra, where the commutator of two normal deformations is a separate spatial transport constraint. The relevant missing step is therefore to derive actual transport/shift operators whose holonomies close the lapse algebra on nonzero curvature, rather than merely identifying a positive global transfer. The finite pair penalty shows why path-independent local processing is too strong. In particular this does not supply the nonlinear metric or ADM coefficient.

## 3. Finite-depth coexact response becomes nonlocal at second order even on a symmetric core

Recall the prior whitened cycle frame U with U^T U=I, P=UU^T, p_i=P_ii, and exact Fourier density proportional to product_e(1+y_e²/ell)^(-ell), y=U x. The normalized edge susceptibility in whitened variables is Cov(y). At infinite ell the Gaussian covariance is C=P/2. On any fixed core the log-density correction relative to the Gaussian begins

    V4/ell + V6/ell², V4=sum y_i^4/2, V6=-sum y_i^6/3.

Compute the exact first and second asymptotic coefficients of the normalized covariance, not just the partition determinant. For Gaussian expectations use integration by parts

    Cov(yy^T,F)=C E[Hess F] C.

At first order, E Hess V4=3 diag(p). At second order the connected normalized response is

    C (E Hess V6 + E[grad V4 grad V4^T] + Cov(V4,Hess V4)) C.

Wick contraction gives E Hess V6=-(15/2)diag(p²),
E grad V4 grad V4^T=(9/2)diag(p) P diag(p)+3 P^(circ3), and
Cov(V4,Hess V4)=(9/2)diag((P^(circ2))p). Thus

    Cov_l(y)=P/2 + (3/4ell) P diag(p) P + B2/ell² + O(ell^-3),
    B2=(1/4)P[-(15/2)diag(p²)+(9/2)diag((P^(circ2))p)
                +(9/2)diag(p)Pdiag(p)+3 P^(circ3)]P.

Entrywise powers appear, not matrix powers. The remainder is at fixed finite core (the previous all-size leading bounds are retained). The same split Gaussian-domain dominated estimate from serial_dual applies with the polynomial observable yy^T. The computed second-order expansion is tested by 30 independent Gaussian-weighted exact-serial Fourier quadratures on cycle7, weighted triangle, tetrahedron, weighted tetrahedron and actual optical theta. At ell=512 weighted tetrahedron first-order truncation error is 1.90939e-6, second-order error 1.86382e-9.

If the core is edge transitive then p is constant and P²=P implies

    B2=(3/8)p² P + (3/4)P P^(circ3) P.

For unweighted coexact source D_2 P=D_2. Its susceptibility therefore has

    chi_beta = A/2 +(3p/4ell) A
       +[(3/8)p² A +(3/4)D_2 P^(circ3) D_2^T]/ell² + O(ell^-3).

The first-order normalization is universal over modes on an edge-transitive graph. The second order is not. On the actual 3x3x3 cubic torus, p=55/81, and the two xy faces anchored at (0,0,0) and (1,1,0) do not share an edge. Thus A_ij=0, but exact rational inversion of the reduced vertex Laplacian yields

    [D_2 P^(circ3) D_2^T]_ij = -455/118098,
    [ell^-2 susceptibility coefficient]_ij = -455/157464.

There are 1,539 nonzero upper-triangular second-order entries where the nearest-cell A entry vanishes. Thus even on a symmetric finite core, the finite-depth source is not exactly a local Maxwell stencil times a renormalized scalar. Analytic asymptotic expansion guarantees a nonzero nonlocal response for sufficiently large finite ell on this fixed graph.

Independent Fourier checks through L=32 show the coefficient divided by the leading A eigenvalue is mode-dependent and can split the two polarizations. At L=32 and k=2pi(1,2,3)/32 the ratios are .3911435247 and .3911869776. For k=pi along x they are both .3917920516. These are second-order historical covariance coefficients, not physical observed birefringence. A physical dynamical curvature theory could compensate them by other exchanges, but a single overall clock renormalization is insufficient at this order under the given source assignment. The code `susceptibility_depth.py` records the exact rational witness, all 30 quadratures, and the Fourier control tables.

## 4. Actual fluctuating metric and reciprocal clock: a uniform chain of order inequalities

The preceding serial history gives NOT a deterministic cycle metric but a tilted gamma ensemble. Retain the previous notation C as a fundamental cycle basis here, M(X)=C^T diag(X_e/z_e) C, M0=C^T W^-1 C and X_e iid Gamma(ell, rate ell). The tilt density is proportional to det(M(X))^(-1/2). For a coexact source let F=D_2 W^-1 C (or any fixed real linear source map). Define A_X=F M(X)^(-1) F^T, A0=F M0^(-1) F^T (twice the susceptibility kernels). Restrict to their common active range, on which these matrices are positive definite. By the previous volume-uniform bounds for ell>3/2,

    A0 <= E_w A_X <= b A0, b=ell/(ell-3/2),
    E_w M(X) <= M0.

There is also an inverse-kernel bound even if F is not square. Let V=M0^(-1/2)F^T A0^(-1/2) be an isometric frame on the active range, M'=M0^(-1/2)M(X)M0^(-1/2). Then

    A_X^-1 = A0^(-1/2)(V^T M'^(-1) V)^(-1) A0^(-1/2)
       <= A0^(-1/2) V^T M' V A0^(-1/2).

The inequality is the positive compression inverse inequality (Schur complement). Hence E_w A_X^-1 <= A0^-1. Combining operator Jensen for x^-1/2 (convex decreasing) and x^1/2 (concave increasing) gives

    A0^1/2 <= E_w A_X^1/2 <= (E_w A_X)^1/2 <= sqrt(b) A0^1/2.

This is a volume-uniform relation between the limiting source geometry and its alternate square-root clock normalizations.

The full finite stopped generator admits a stronger exact statement. Write r_delta(x)=exp(-f_delta(x)). Its scalar expression is a Stieltjes transform: for delta<1,
    r_delta(x)=(1/(1-delta)) integral_{-rho}^{rho}
          sqrt(rho²-s²) ds/[pi(1+tau x-s)],
and at delta=1 it reduces to (1+tau x)^-1. This follows from the semicircle integral, or the explicit elementary square root. In particular r_delta(1/x) is operator concave and increasing (positive mixture of x/(tau+(1-s)x)). The source clock generator has the log representation

    f_delta(x)=(1/pi) integral_0^pi log(1+tau x/(1-rho cos(theta))) dtheta,

obtained by integrating the derivative. It is operator monotone and concave. With the inverse and direct source bounds above, use Jensen on r_delta(A_X), `-log`, and f_delta(A_X) to obtain the exact all-size chain

    f_delta(A0)
      <= -log E_w[r_delta(A_X)]
      <= E_w[f_delta(A_X)]
      <= f_delta(E_w[A_X])
      <= f_delta(b A0).

In particular for lower bound, E_w[r_delta(A_X)]=E_w[r_delta((A_X^-1)^-1)] <= r_delta((E_w A_X^-1)^-1) <= r_delta(A0). Since -log is operator monotone decreasing this yields the first inequality. The middle comparison follows from concavity of log: log E exp(-H) >= E log exp(-H) = -EH. Concavity of f also yields f_delta(bA0)<=b f_delta(A0).

These are distinct, concrete choices of physical prescription if the metric is allowed to fluctuate: average the transfer first and take a positive logarithm; average the conditional generators (rapid classical metric switching under suitable finite moment assumptions); or first average the source and infer a clock from that source kernel. The very same static history distribution does not by itself specify which dynamics was used. The chain shows that all three prescriptions agree relatively within O(1/ell) uniformly in volume, but **need not be equal at finite depth**.

An analytic strict scalar control: simple unweighted m-cycle, tilted S=sum X_e ~ Gamma(alpha=m ell-1/2, rate ell). Relative kernel a_X=m/S. Then

    E sqrt(a_X)/sqrt(E a_X)
      = sqrt(alpha-1) Gamma(alpha-1/2)/Gamma(alpha)
      = 1-1/(8alpha)+O(alpha^-2) <1.

For m=3,ell=2 this ratio is .9726592741. The difference is not a choice of units but a difference in order of nonlinear response. In a noncommuting rank-two theta metric (three weighted paths) generalized Gauss-Laguerre quadratures give strict inequalities too. For path lengths (1,2,3), z=(1,2,3), ell=2, tau=.6, delta=0 the trace excess of average generator over log averaged transfer is .04624372655, and trace excess of source-calibrated generator over average generator is .06703232501. Two independently chosen quadrature orders agree to 4.85e-5 (this is a quadrature check, analytic inequalities need no numerical extrapolation). The code `metric_clock.py` has 16 independent scalar Stieltjes/log integral comparisons, 12 analytic cycle ratios, and 32 rank-one/rank-two tilted theta controls across biases, depths and path lengths.

This is a direct relative normalization theorem between the actual finite-depth serial **source geometry** and a derived conditional count-stopping **clock transfer**, with explicit noncommuting averaging ambiguity. It does not elevate this positive source/clock construction to the ADM action. The nonlinear gravitational normal and tangent constraints, orientation-sensitive curvature, metric-changing exchange eligibility and numerical physical calibration remain open; independent commuting local stops in section 2.1 would remove the desired modes.

## Replay, prior work and scope

Run in this directory in the order shown, Python3 with NumPy/SciPy/SymPy:

    python stopping_clock.py
    python coexact_clock.py
    python susceptibility_depth.py
    python metric_clock.py

Each writes same-name JSON. All four actual server replays passed. The helper imports are only the accompanying files. The prior parallel Pass13203 reservation is not a scientific result; the latest master at the beginning is 0245cfbc0. Repo searches for first passage, transfer matrix, reflection positivity, coexact and serial rotor located numerous earlier graphs and first-return renewal tests, `exchange_arrow_20261231` serial cost, `reflection_constraint_records_20270101/transferphoton.md` analyticity of finite-width transfer dictionaries, the earlier Hodge-Dirac / finite TT leapfrog controls, and the immediately preceding serial history law. They are not repeated as novel; the specific count-stopped resolvent, local clock Gram identity, second-order susceptibility and random metric/clock inequalities above extend those cases.

Established mathematical precedents: L. Caffarelli and L. Silvestre, [An extension problem related to the fractional Laplacian](https://arxiv.org/abs/math/0608640) (local extension of square-root Laplacian); D. Hauer and D. Lee, [Functional calculus via extension: a first hitting time approach](https://arxiv.org/abs/2101.11305) (first-hitting realization of Bernstein-function operators); A. Mimica, [On subordinate random walks](https://arxiv.org/abs/1510.05215) (stable-process scaling of subordinated walks). The stopped square-root mechanism, log and Stieltjes functional calculus and Wick identities are standard tools, not unprecedented. The claimed project-specific advances are the actual serial/cubic source comparison, count-clock cost/closure obstructions, exact nonlocal second-order witness, and size-uniform ordering of alternate source/clock prescriptions. No fundamental constants, gravitational coupling, autonomous microscopic scheduler, compact interacting continuum photon, or experimentally validated TOE is claimed.
