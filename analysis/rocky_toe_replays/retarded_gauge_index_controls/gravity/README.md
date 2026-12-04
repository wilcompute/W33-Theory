# Causality distinguishes two statically equivalent auxiliary clocks

This is a real-time test of the previous six-hinge Regge lift, not a physical Lorentzian Regge theory. The two metric perturbations are smooth, compactly supported fractional squared-edge profiles on the same unit-coordinate edge, in windows [1/16,1/4] and [3/4,15/16]. The corresponding curvature readouts are area-weighted first deficit variations in those two disjoint regions, using the actual fine stars and coarse hinge ancestry. Their raw slopes approach -3.32206507 in both windows and do not vanish under refinement. Response entries reported below use slopes normalized out. There is no frequency or observable-specific retuning.

Use the same positive two-metric-coordinate model as the previous four-profile comparison. If K is the auxiliary chain stiffness and B couples the metric coordinates, the full stiffness for clock c is

    A_c = [[I + C, c B^T], [c B, c^2 K]],       C = B^T K^(-1) B.

Its static Schur complement is I for every c. Canonical kinetic terms give the retarded displacement per impulse, G_c(t) = sin(t sqrt(A_c))/sqrt(A_c) for t>0. A finite continuous-time chain need not have a strict light cone. The question is whether its separated retarded response has a causal, *nontrivial* continuum limit.

## An analytic pre-front bound

The statically matched model has a direct far-port contact C_12, so it leaks at finite n for either clock; its first cross term is -C_12 t^3/6. Remove just that two-entry contact to make a graph-local reference A0. Its static Schur complement has eigenvalues 1 ± |C_12|, so it remains positive when |C_12|<1. Duhamel's formula gives an operator-norm bound on the change in retarded response:

    |G_c(t)[1,2] - G_0(t)[1,2]| <= |C_12| t^3/6.

This is because each retarded factor has operator norm at most its time argument. The exact static-lift identity gives C_12 as minus the sum of (sum U_L)(sum V_R) and (sum U_R)(sum V_L) over the six parents: all local contacts between disjoint windows vanish. The fine-star derivative in integer units and the rescaled squared-edge length are uniformly bounded; thus U_k=O(1), V_k=O(n^-3) and C_12=O(n^-1). The replay finds n C_12 approaching -0.122988.

On the graph of A0 a path between probes must cross about n/2 auxiliary links. Let d be their graph distance and Lambda an absolute-row-sum upper bound on the largest eigenvalue. In cos(t sqrt(A0)), Chebyshev degrees k<d have identically zero cross entry. Using the [Jacobi–Anger expansion and Bessel generating function](https://dlmf.nist.gov/10.12), and integrating once in time, gives for every a>0

    |G_0(t)[1,2]| <= 2 t exp(t sqrt(Lambda) sinh(a) - 2 d a)/(1-exp(-2a)).

This uses |J_m(s)| <= exp(s sinh(a)-m a), obtained by using the radius-exp(a) contour in the generating function. The replay verifies graph distance exactly and prints the exponential bound in log form to avoid underflow. This is an analytic decay statement, not an assertion that numerical roundoff on the small measured response is below the exponential bound.

Each B entry is O(n^-1/2) or smaller by the explicit local chain-port formulas, and C has bounded diagonal by the static identity and its local contact sums. Therefore for c=n, sqrt(Lambda)/n tends to 2; d/n tends to 1/2. At any t<1/2 one can choose a small fixed a making the exponent negative by order n, and the exact contact can leak at most O(t^3/n). For c=1, sqrt(Lambda)=o(n), so the retarded cross entry tends to zero at every fixed time, not just before the front. More generally c/n tending to zero freezes the cross response. If c/n tends to infinity, at fixed positive Laplace frequency the Schur correction is bounded by a constant times n^2/c^2 using the smallest K eigenvalue of order n^-2 and bounded C. The limit again has zero cross response. The test selects a *scaling class* c/n tending to a positive finite constant, not the absolute speed; c=n sets the comparison speed to one.

## Nonzero response after the front

There is a continuum Laplace check independent of diagonalizing the time-domain model. For sufficiently refined subedges inside either fixed window, the fine-star patch is an integer-coordinate translate of its neighbors along the edge. In the fixed coarse simplex barycentric tests only the positive weights on the two endpoints of the intermediate edge change under that translation; the transverse signs and parent assignments stay fixed. The replay explicitly checks the resulting factorization on every sampled subedge and checks equality of the two port coefficients. Write w(x)=16[(x-a)(b-x)]^2/(b-a)^4 inside each window, zero outside. In the minus chains the discrete sources are n^(-3/2) times a difference tending to r_h [2w+xw'], with squared sum of the six geometric coefficients r_h equal to 45.79178196 numerically. The plus chains use forward differences times sqrt(n), and their resolvent contribution is O(1/n).

The minus-chain tridiagonal resolvent divided by n converges to the Dirichlet-left/Neumann-right Green kernel for -d^2/dx^2 + nu^2,

    g_nu(x,y)=sinh(nu min(x,y)) cosh(nu (1-max(x,y))) / (nu cosh(nu)).

This follows directly by solving its second-order difference equation with characteristic roots exp(±2 asinh(nu/(2n))) and matching a unit source. Multiplying by the difference sources gives the Riemann-integral limit. At nu=0 the separated-source contraction is zero since g_0=min(x,y) and integrating x(2w+xw') over the left window gives zero. At nu>0 the separated contraction factors into a strictly negative left overlap, a strictly positive right overlap and a positive geometric squared coefficient. For instance the left overlap integrates w(x)[sinh(nu x)-nu x cosh(nu x)], negative on that support. Hence the projected inverse matrix has a nonzero cross Laplace response in the limit. The simulated value at nu=1 tends toward -0.00012092096 from -0.00077017 (n=16) and -0.00013991 (n=512). The Laplace transforms identify an actual continuous retarded limit: each displacement kernel has norm <=t and derivative norm <=1; thus every compactly uniform subsequential limit exists along refinements and the Laplace transforms uniquely identify it.

The continuum front is sharp in this comparator. Write t=1/2+epsilon, L=3/16, and let b=1/4 and a=3/4 be the two nearest window endpoints. Before a reflected path can arrive, the wave kernel between the windows is one half times the step at t=|x-y| (the direct solution of the 1+1 wave equation). At the endpoints J_L(b-s)=-(32b/L^2)s+O(s^2) and J_R(a+u)=(32a/L^2)u+O(u^2). Integrating the direct kernel against these sources over s+u<=epsilon yields a negative leading term of order epsilon^4. Convolving once with each of the two local metric displacement responses, each t+O(t^3) near zero, shifts that leading term to order epsilon^8. Paths with repeated interwindow transfers cannot contribute this early. Thus the limiting normalized retarded entry is

    G_12(1/2+epsilon) = -[R2 * 32^2 * a*b/(80640 L^4)] epsilon^8 + O(epsilon^9),

where R2 is the squared geometric coefficient above. The bracket is about 88.2131. This independently explains the slow onset of visible post-front weight.

The real-time check at t=1 illustrates this distinction. At n=512 the normalized statically matched cross response is -0.000571939 for c=n and +0.000031650 for c=1. With the direct contact removed these are -0.000607167 and less than 2e-18 in magnitude respectively. A dense unreduced solve independently reproduces the reduced modal propagation at n=16. These controls do not prove a full-mesh gravitational cone, a tensor pole, or a covariant reason to choose c/n=1.

## Replay

Requirements: Node.js, Python, NumPy and SciPy. Use the original [pinned geometry](https://github.com/wilcompute/W33-Theory/blob/0b4a1f8a98dc3964187f42a76b6ea458f66d870c/analysis/rocky_toe_replays/conditional_photon_auxiliary_gravity/regge_hierarchy_aux.js).

```sh
node localized_ports.js /path/to/regge_hierarchy_aux.js > localized_ports.json
OPENBLAS_NUM_THREADS=1 python causal_response.py localized_ports.json
```

The JSON is generated, not part of the packet. See [multi-observable static and Euclidean checks](https://github.com/wilcompute/W33-Theory/blob/405902a71410494c95e090b155c76fc5fffa0701/analysis/rocky_toe_replays/infrared_observable_crosschecks/curvature/README.md) for the original controls.
