# Exchange, clock response and a static tensor completion

This is a research packet, not an experimental gravity claim. Run python -B verify.py with Python, NumPy, SciPy and SymPy. It replays twelve scripts in a temporary tree using sibling sources. The signed six-axis pencil and prior walk use [exchange_rank](../exchange_rank_20270101). The exact tensor calculation imports the [Life 0.228 seven-edge assembly](../curved_superconnection_robust_histories_20270102/gravity). Results are in the adjacent JSON files.

## Main finding

A single scalar population can reproduce a spherical static exterior if its complementary rates are read as odds. For several masses this leaves a specific tensor source. A centered difference version of that source satisfies an exact conservation identity and can be inverted on the parallel spatial Regge Hessian. This is a conditional static construction. A separate six-address exchange model supplies a candidate soft field but does not yet implement the required readout and geometric action. The distinction is essential.

### Why a mass can source an attraction

Varying the original coin asymmetry fails. At t=1/2 the logarithmic responses of the minimum onsite chords to t are approximately (0.857, -0.066, -0.514, 2.505, 4.489). Even the signs differ. Coupling a force directly to that deformation violates universality.

Instead suppose all internal rest evolution is counted by the same local clock factor N. A localized energy m then contributes m N to the static functional. Its force is minus m grad N and its variation sources the clock with the same m. In the common-cone continuum regime E²=N²m²+v²|p|² with N=v=1 in the far vacuum, the inertial coefficient there is also m. This gives universal leading test acceleration for slow probes. The [parallel native mass completion](../tetrahedral_mass_and_spatial_selection_20270101/mass) supplies a possible common cone. It is an additional Hamiltonian, not guaranteed by the anisotropic raw walk. The [parallel cone test](../curved_superconnection_robust_histories_20270102/outside/CONE_MATCH.md) also leaves a matter versus gauge speed mismatch.

Use a clock variable u with N=(1-u)/(1+u). On a fixed graph take energy K/2 sum_edges (u_i-u_j)² + sum_i m_i N_i with K positive. Then K L u=2m/(1+u)² for the positive graph Laplacian, with pinned exterior or infinite-volume decay. To leading order elimination gives -2 m^T L^{-1} m/K and pair potential -4 m1 m2 G(r)/K. On a cubic graph G approaches 1/(4 pi r), so G_eff=1/(pi K) in unit lattice conventions. Neither K nor physical units have been predicted. fall.py integrates the infinite heat kernel. At 64 sites the normalized potential and centered force ratios are 1.000061 and 1.000428. This tests the kernel, not measured gravity. A periodic unpinned zero mode cannot sustain a net source.

The [earlier Dicke calculation](../autonomous_clock_mass_rank_20270101/clockforce) already derived a conditional static energy-product attraction. The issue here is its nonlinear continuation. The flat-clock toy has self-screening. For fixed bare m the pair strength relative to the linearized answer is (1+u_self)^-4. odds.py reports 0.980, 0.835 and 0.514 at m/K=.01,.1,.5. Thus extending a test-body argument to strong self-gravity without a tensor sector would be unsafe.

### A way around the cubic readiness failure

The [earlier finite angle gates](../exchange_selected_clock_memory_20270102/clock) give the wrong cubic lapse coefficient for a harmonic angle. Change both the harmonic variable and the operation being measured. Let p=(1-u)/2 and q=(1+u)/2 denote complementary populations. Symmetric stochastic swaps have exactly diffusive mean occupation, since the instantaneous change at i from j is q_j-q_i. A stationary source-free marginal is harmonic. This is an open or boundary-driven realization, not a derivation of coherent relativistic dynamics.

For iid stationary trials the expected number of p outcomes before the next q is p/q. More generally the ratio of long-run counts suffices. Compare p events with joint q coincidences of three independent reference samples for translation. Normalizing at u=0 gives

    N=p/q,    v=p/(4q³),    N/v=(1+u)².

Independent references, the threefold arity and interpreting these rates as a lapse and coordinate speed are assumptions. An ordinary single finite probability polynomial cannot implement a pole. Count ratios can. On a stationary isotropic cone ds²=−N²dt²+(N/v)² dx², u=A/r gives the exact isotropic Schwarzschild exterior for r>A with A=GM/2. At Phi=−2u the cubic lapse coefficient is +1/4. The shell calculation with n(n+1) parallel links realizes the radial profile by construction, not exact spherical symmetry on a cubic grid.

Within the ansatz gamma=f(u)^4 delta and harmonic u, scalar-flatness forces f''=0. After setting f=1+u, the static lapse equation requires (f² N')'=0. The weak Hessian equation fixes N'(0)=-2 and N(0)=1, hence these odds. This is a uniqueness check against static GR, not independent selection of the gate by a microscopic vacuum.

### The missing tensor and its actual lattice response

For harmonic u in flat three-space, write g=grad u and H=Hess u. Direct substitution gives

    N Ric(gamma) - Hess_gamma N = 2 Q / (1+u)^2
    Q = u H - 3 g g^T + I |g|².

The trace and divergence of Q vanish wherever u is harmonic. It vanishes for one monopole. At the midpoint of two equal terms h/r with centers at ±d on the first axis it is diag(8,-4,-4) h²/d⁴. Thus even a perfect spherical result fails the tensor equation in a two-source vacuum. A global static solution for freely moving masses is not being assumed.

Let gamma=(1+u)^4 h with a variable three-metric h. The static zero-shift Einstein curvature density with the lapse above equals, up to a boundary term,

    (1/2) sqrt(gamma) N R(gamma)
      = sqrt(h) [ (1-u²) R(h)/2 - 4 |grad u|²_h ].

This is an invertible static field redefinition where N>0 and u=(1-N)/(1+N). The scalar-only model imposes h=I too soon. The two factors have operational expressions. 1-u²=4pq, and the excess probability of unequal independent neighboring draws over the average of the two local unequal probabilities is (u_i-u_j)²/4. This suggests how to measure the action weights. The relative coefficient, curvature action, variational law and sampling independence remain supplied. At h=I the scalar contribution to the metric variation is -Q in vacuum. The leading shape equation is therefore FP delta_h = Q in the normalization of the parallel half-curvature Hessian.

tensor.py uses half-step phase variables P_i and B_i for two scalar modes. Write z(P)=P−1/P componentwise, a=z(P), b=z(B), k=z(PB), w=z(P/B), with bilinear dots. A local polarization of the cross term is

    Q_lattice = 2 w w^T + (k.k) I - k k^T
    Q_lattice k = 2 w (a.a - b.b).

The identity follows coordinate by coordinate. The source is exactly transverse on harmonic inputs. It tends to the continuum cross coefficient. Its on-shell trace is 2 sum_i a_i² b_i², a fourth-order discretization correction, generally nonzero. For k.k nonzero choose

    delta_h = 4 (Q_lattice - I tr Q_lattice)/(k.k).

The parallel spatial Hessian reduces to the trace reversal operator on the transverse plane times (k.k)/4, which proves the inverse modulo gauge. The replay constructs the actual seven-edge matrix including optical slot with the sibling Laurent code at flat identity metric. It verifies all seven components at eighteen exact complex harmonic pairs, using rotations of six templates and no conjugation of the analytic momenta. Complex waves are local tests, not normalizable periodic zero modes. Zero total momentum, matter supports, nonlinear constraint closure and a discrete variational derivation of this specific stress remain unresolved. The parallel result also cautions about lapse and optical constraints.

## Independent microscopic tests

### What produces the transfer?

cell.py uses six qutrits with H=3I+sum of all transpositions. This is the total SU(3) quadratic Casimir in the fundamental normalization. Its five-dimensional kernel has balanced (2,2,2) populations. Fix the sector symmetric in the last two slots, leaving two singlets. The projection of a swap of the first two slots has eigenvalues ±1. The two eigenvectors form the encoded basis. The last-slot constraint is supplied.

Swap one corresponding address across two cells. On the singlets the unchanged amplitude is 1/3. In the centered output 3/4 of the squared norm has one color increased and another decreased, with opposite changes on the partner. For one full swap this is 2/3 unconditional probability, by the two independent maximally mixed single-site marginals. The rest includes neutral excitations. For the sum of four matched swaps the same fraction holds after centering. Each excited cell has energy 3. These are virtual or measured transfers. They do not prove spontaneous condensation or coherent use of the counts as the two coins.

For intercell coefficient lambda the second-order effective interaction is -lambda² times the centered Gram matrix divided by 6. The four matched swaps give 67 I/18 + 3(XX+ZZ)/4 before that factor. The planar rotation symmetry of this pair term suggests a soft clock. pin.py tests the connected crossing of adjacent bonds at fourth order on aligned product states. For the two orders of the first two distinct hops the middle cell sees the anticommutator of generators. Outer cells stay at total energy 6 through the middle resolvent. With tr(Ta Tb)=delta_ab/2 the outer contractions are delta_ab Cij/8, Cii=4/3, Cij=(Pij-1/3)/2. Two outer denominators of 6 and the swap normalization give the factor 1/144. The sampled connected contribution has a cos(3 theta) term of amplitude about .002159805. This shows a pinning channel, not a full many-body gap calculation.

protect.py changes the law. For R a cycle of the first three addresses put Yc=(R-R^T)/(i sqrt(3)), with charges 0,±1. Simultaneous cycling already conserves total charge modulo three. Averaging a bond with its conjugate by (I-2Yc²) on both ends additionally preserves parity. A charge change divisible by six with magnitude at most four is zero. This protects a continuous symmetry exactly, though spontaneous order is not guaranteed. Give the first three matches weight one and the fourth weight r. The computed Gram coefficients in I,XX,YY,ZZ order are

    ((64r²+6r+117)/72, 3(1+r)/8, -9/8, 3(1+r)/8).

The dependence is quadratic by construction. The symmetric protected case r=1 has stronger antiferromagnetic Y coupling. The planar preference at product-state level requires r>2. r=3 corresponds to counting endpoints of three spokes at the hub, a design choice. The all-order charge symmetry alone does not solve this selection problem.

quantum.py tests that r=3 effective coupling on a square and a cube with a finite aligning field. Readout n=1+Z for rest and n_i n_j for motion gives a relative logarithmic slope 2/(1+<Z_i Z_j>) instead of two. Subtracting the reverse coincidence coherently, 1+(n_i n_j−(2−n_i)(2−n_j))/2=1+Z_i+Z_j, restores slope two. This signed amplitude can be negative. It is not a positive probability or the all-orders odds model.

### Space, exchange sign and vacuum

space.py constructs all 240 internal states before using spatial waves. The six independent unordered address counts have full integer cycle lattice by Hermite reduction. Keeping only the endpoint usage counts modulo a common offset assigns opposite increments to complementary edges. The three generators then have full integer cycle lattice, no residual index. The reciprocal log discards information. Its rank is not proof that the full six-count process must be spatially three dimensional. junction.py separately transports two hard-core particles around the minimal Y exchange. Both internal ordering signs coexist with either particle statistics. The internal transposition by itself does not force a CAR sign. Compare the [parallel junction](../tetrahedral_mass_and_spatial_selection_20270101/gauge).

shared.py replaces the older independent link rings with five half-filled species sharing a single Gauss-constrained four-link ring. One species per irrep, not all 60 copies. Compare five candidate pairs, three hopping laws, two branch summaries, and two cutoffs. Average all 180 choices of one quartet per sector and three planes for the overlap law separately. The full branch-average positive-minus-uniform energy is -0.0997630 for spin 1/2 (67 states), +0.4463725 for spin 1 (1003 states). switch.py restricts spin 1 to fluxes 0,1. Then the difference is -0.1452454. Flatten electric energy and set unit ladder matrix elements, recovering the half-spin difference exactly to precision. Restoring the third level alone reverses the sign to +0.5248743. This isolates a finite Hilbert-space effect. The higher cutoff is not just a numerical rescaling.

On the 21-point reflected line the lowest sampled half-spin energy is at t=.30, below t=.50. closing.py proves that the signed six-axis pencil at (pi/2,pi/2,0) and eigenvalue one is 64 [5 t²(t²+2)²−4]². A triplet closes at t=.412196321166969, strictly between them. This is a double root of a Pfaffian, not a topological classification. The ring uses onsite branch energies, not the full dispersive vacuum. A uniform gap cannot be assumed along this interpolation.

## Intake and limits

Reviewed changes since fa00457ed through 8d5ae0004, especially Life 0.216–0.228 clock force, arity, nonlinear obstruction, correlated vacuum, cone mismatch and Regge packets. The parallel flavor corrections to Pass 13207 are independent of the calculation. The research above uses no observed masses. No derived Newton constant, universal physical cone, dynamical Einstein evolution or emergent fermion statistics is claimed.

Context: [SU(N) exchange](https://arxiv.org/abs/1408.5341), [symmetric exclusion with reservoirs](https://arxiv.org/abs/1803.11460), [analogue gravity](https://arxiv.org/abs/0807.4910), [gravity tests](https://arxiv.org/abs/gr-qc/0510072). The static change of variables and spherical metric are standard geometric structure. The research tests are the exchange realization, failures and lattice source matching.
