# Can an exchange clock gravitate?

21 December 2026. Follow-up to [the classification](GUARD_DERIVATION.md) and [the event clock](INTRINSIC_SCHEDULE.md). All of the following tests are mathematical. There is no physical measurement here.

## The decisive experiment

Prepare the same geometry twice. Change only a localized matter source. Does the geometry respond?

Let F be the unique directed step, and allow an arbitrary matter register, even with its own interactions. The most general unitary enforcing the deterministic next clock word on every input has form

    U = sum_x |F x><x| tensor V_x .

Indeed each input fiber must land in its specified output fiber. Reversibility makes each block unitary in finite equal dimensions. For every diagonal clock observable g,

    U† (g tensor I) U = (g composed with F) tensor I.

Iteration proves independence of the matter state for the full classical trajectory, including correlations, elapsed exchange counts and every metric decoded solely from those records. This holds even with initial entanglement for fixed clock probabilities. Any array with this same one-way dependence has the same obstruction. Scaling such arrays cannot turn an identically zero source response into a nonzero one for the same observables and preparation protocol.

For example, outside a weak compact source the change of the Newtonian potential per added mass is -G/r in the usual asymptotically flat convention. The clock response is exactly zero. A vacuum fit to a prescribed trajectory cannot fix this contradiction. This excludes universal gravitational backreaction in this architecture. It does not exclude encodings in non-diagonal coherence, matter-dependent initial data, relational observables including the matter or a different joint law.

[gravity_response.py](gravity_response.py) compares a blind walk with a feedback trial. A three-state equal-color braid coin followed by shifts (F,F,inverse F) makes the total variation distance of clock distributions from two different coin inputs 1/3 after two layers and about 0.547 after 72. This escapes the proof by giving up unique forward evolution. It supplies no stress tensor or inverse square law. Each branch has one history move, with a separate coin operation. Reversing a history step still counts as an exchange.

## Static geometric information

Enumerate all 2160 words on 30 directed cycles. Over one circuit of 72 events every site count has the form

    n_j = 6 + A (-1)^j,     A in {-4,-3,0,3,4}.

This is an exhaustive identity for this sector. Any smooth reconstruction from the mean site counts has differential rank at most one, including mixtures. This cannot parameterize two independent continuous polarizations at a fixed wavevector. Pair opposite sites j and j+6, assign the six sums as squared edge lengths in all 720 orders and invert the metric below. By exact integer principal minors, 432 orders are positive definite for just one profile and 288 for three. None works for all five. The rank obstruction survives a constant offset or a fixed linear remapping. Other pairings and nonlinear maps can change positivity.

[causal_clocks.py](causal_clocks.py) also tests delayed two-point site frequencies. Combining delays zero through seven reaches affine dimension four. There are just five distinct full site histories up to time origin, so any collection of stationary classical site statistics on mixtures of these histories has affine dimension at most four. This count alone does not preclude gauge-fixed waves. Even allowing every forward Hurwitz move between legal words gives 18 neutral components of size 72 and four charged components of size 216. The neutral component labels cannot mix through those moves.

## Finite deformation tests

[finite_gravity.py](finite_gravity.py) assigns each site a sum of edge Laplacians for exchanges there. The common kernel on each connected history is the constant. Commutators of the twelve real symmetric matrices are real skew matrices, with span dimension 18 on 24 histories and 24 on six. On a cycle the commutator for a pair of successive distinct sites has a unique distance-two matrix entry for that pair, proving the rank by counting distinct unordered pairs. Thus the twelve normal generators do not close alone. In GR the missing generators should represent tangential moves. Failure of this first span test alone would not disprove GR.

The natural centered difference bracket on site vector fields, [u,v]=u Dv-v Du, fails Jacobi. For unit site vectors 0,1,2 the cyclic sum gives e0-e2 with D the unscaled neighbor difference. Changing to a different ordinary derivation of pointwise real functions on a finite set cannot work. For each site idempotent e, D(e)=D(e²)=2e D(e), so D(e)=0. This finite algebra argument permits noncommutative products, link variables and emergent continuum symmetries. Smooth-mode Leibniz errors decrease approximately fourfold per doubling in the example. That is no proof of constraint convergence.

This goes beyond evaluating the graph action in [the earlier spectral test](../../tests/test_spectral_gravity_ncg_ccci.py). For an unweighted graph Tr L = 2|E| independent of the arrangement of those edges. A fixed trace cannot by itself imply a metric variational equation. Compare [Bahr and Dittrich on discrete gauge symmetry](https://arxiv.org/abs/0905.1670) and [Kato, Sakamoto and So on finite lattice derivatives](https://arxiv.org/abs/1212.1533).

## What would suffice in a continuum extension?

Here the added postulates are explicit. Assume a smooth spatial manifold with independent nondegenerate edge fields, their canonical momenta, a local lapse N and shift vector, ordinary spatial diffeomorphisms, and path independence under deformations of spacelike slices. None of these properties follows from the twelve-word ring. Work without boundary contributions, in units with speed one.

Keep the trace of the earlier tetrahedral tensor construction. For the four sign triples of product +1 let w be half each vertex difference. Six fields l_e = w_e^i h_ij w_e^j encode a full spatial metric h. In packed order (11,22,33,12,13,23) the linear map L has determinant -128. The conjugate momenta are L^(-T) applied to the packed metric momenta with off-diagonal components doubled. This preserves the canonical one-form exactly on the positive definite domain. See [normal_deformation.py](normal_deformation.py) for the matrices.

### Nonlinear normal constraint

Use units 16 pi G=1 for this subsection. Put P=pi/sqrt(h), where h in a density denotes the determinant. Assume a local kinetic scalar T(P) with no momentum derivatives, time reversal, no background tensors, and a separated curvature potential -f(R). The Hamiltonian density is sqrt(h)[T(P)-f(R)]. Write

    V_ij = derivative of T with respect to P^ij
    A^ij = V^ij - h^ij tr V
    B = f'(R),   W_j = N partial_j M - M partial_j N.

The derivative part of the variation of -integral N sqrt(h) f(R) with respect to h_ij is sqrt(h)(h^ij Laplacian - nabla^i nabla^j)(NB). The algebraic terms cancel in the antisymmetrized bracket. Integrating by parts once gives

    {H[N],H[M]} = integral sqrt(h) W_j [-B nabla_i A^ij + A^ij partial_i B].

Demand the spatial momentum generator with vector h^ij W_j off shell, whose gravity coefficient is -2 nabla_i P^ij. Independent derivatives of R force f''=0 on a nondegenerate open domain. Write f=bR+constant with b nonzero. At a point choose normal coordinates and prescribe each first derivative of P independently. Matching gives dA=(2/b)dP. Covariance allows only an additive multiple of h^ij, removed by time reversal. Taking the trace in three dimensions and integrating yields

    T = (tr(P²) - (tr P)²/2)/b + constant.

The script checks the complete polynomial ansatz through quartic order at b=1 including cubic terms. The derivative argument covers differentiable separated T. An additive constant survives as a cosmological term and the coupling scale is free. This is a restricted canonical rigidity argument in the tradition of [Gomes and Shyam](https://arxiv.org/abs/1608.08236). It assumes the target deformation algebra.

Spatial covariance gives the other brackets D-D by the vector-field Lie bracket and D-H by Lie differentiation of the lapse. Restoring b=1/(16 pi G) and choosing the constant 2b Lambda, the resulting scalar constraint is

    H = (pi_ij pi^ij - pi²/2)/(b sqrt(h)) - b sqrt(h)(R-2 Lambda) + H_m.

Variation in pi gives pi^ij=b sqrt(h)(K^ij-h^ij K), K=(dot h-Lie_shift h)/(2N). Eliminating pi gives the action integral b N sqrt(h)(K_ij K^ij-K²+R-2 Lambda) plus matter. Gauss-Codazzi recombines it into the Einstein-Hilbert action up to boundary terms. Varying the metric gives G_mu,nu + Lambda g_mu,nu = 8 pi G T_mu,nu. Four first-class constraints on six canonical pairs leave two local configuration degrees of freedom. The contracted Bianchi identity requires covariantly conserved stress. These equations are a conditional continuum completion and do not specify the microscopic source or calculate G or Lambda.

### Matter and clocks

For a canonical scalar with w=p_phi/sqrt(h), y=|grad phi|²/2 and density sqrt(h) h_m(w,y,phi), its bracket coefficient is h_m,w h_m,y. Matching the same shift requires h_m,w h_m,y=w. For quadratic kinetic and gradient terms their coefficients must multiply to one, recovering a common cone. But sqrt((1+w²)(1+2y))-1 also passes and has homogeneous sound speed squared 1/(1+w²). Constraint closure alone does not force all excitations to have the same speed. A universal minimal matter coupling and identification of laboratory clocks need further physics.

In a metric theory the rate of proper time along a trajectory is sqrt(N²-h_ij(v^i+shift^i)(v^j+shift^j)). Counting exchanges needs a prescription producing this local rate. A single global count does not supply it. A two-sided cone of maximum speed 2 would give null coordinates t ± x/2. For 72 events and displacement 60 these are 102 and 42. A Doppler rescaling by 1/2 and 2 preserves their product but gives 67.5 ticks. Only a sublattice realizes that boost exactly, and the positive branch alone even has a different directed cone. No exact boost group of the full integer clock was obtained.

### Exact checks

[spacetime_checks.py](spacetime_checks.py) computes the connection and curvature from scratch, checking 64 components across four continuum metrics in units 8 pi G=1 and Lambda=0.

* Painleve-Gullstrand Schwarzschild has unit lapse and flat spatial slices. Static proper time at r=6m is sqrt(2/3) times the asymptotic interval. The shift and nonzero tidal curvature matter even though the spatial metric is flat.
* The exact Brinkmann wave has profile A cos(ku)(x²-y²), vanishing Ricci and opposite transverse tidal forces.
* Flat expanding scalar cosmology gives a=t^(1/3), phi=sqrt(2/3) log t and scalar curvature -2/(3t²).
* The charged spherical metric with factor 1-2m/r+H²/r² matches the Maxwell source F_tr=sqrt(2)H/r² and the source-free radial Maxwell equation.

These check the target equations independently. They are neither fits to data nor predictions from the exchange rule. The most informative failure is the zero source response above. A viable replacement must change which histories matter can access, or change what constitutes the observable geometry.

See [exchange and flux tests](HISTORY_FLUX.md) for the remaining tasks. Run the companion Python files from this directory with the earlier repository dependencies, NumPy, SciPy and SymPy. Compare numerical outputs up to roundoff.
