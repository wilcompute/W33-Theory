# Local causal clock network with reciprocal compact gauge transport

## What this advances

Packet u identified an exact compact gauge energy current J_(j→i)=i[H_j,H_i] as the obstruction to independent commuting local time translations and found that chronological conjugation creates arbitrarily long operators. Here we construct a different repair with strictly local clock-controlled interactions and state-dependent clock rates. Related circuit-history methods are established by [Breuckmann–Terhal (2014)](https://arxiv.org/abs/1311.6101), [Gosset–Terhal–Vershynina (2015)](https://doi.org/10.1103/PhysRevLett.114.140501), and [Janzing–Wocjan (2004)](https://arxiv.org/abs/quant-ph/0406235); the construction below specializes causal histories to compact electromagnetic evolution and adds positive operator-valued reciprocal conductance. A repo-scoped commit search for "asynchronous circuit local clocks" returned no hits, not proof of unique novelty.

## 1. Local connection replacing globally conjugated clocks

Use packet u's actual strip compact flux Hilbert space n∈Z^N: E=B n is an oriented plaquette boundary, hence satisfies Gauss identically; H=Σ H_i, with H_i=e/2 times its two outer electric-link squares plus half each shared-link square (full end-link square), and −K(S_i+S_i†)/2 for its compact magnetic energy. Each H_i is local on plaquette i and incident links; adjacent H_i,H_j need not commute, nonadjacent ones commute exactly. Flux cutoff M in the executable is open on n_i and retains Gauss, not a claim of an exact finite-dimensional unitary rotor.

Let U_i=exp(−iδ H_i). Each site has a clock c_i∈{0,...,T}. For each adjacent even i and odd j impose

    c_i−c_j ∈ {0,1}.

These are strictly nearest-neighbor legality tests, no externally timed update signal. Clock c→c+e_i is allowed exactly when the new configuration is legal. The rules correspond to events (i,r), r=1,...,T, with own-site order and nearest even-before-odd dependency in each round, then odd-before-even in the next. Thus the valid configurations are order ideals of the finite causal event poset. They form a connected graph with empty and full ideals. No legal elementary square ever swaps adjacent plaquette ticks; all legal squares involve commuting U_i,U_j. This is a local removal of the current-carrying rectangles from clock-configuration space, not a claim that the actual electromagnetic current vanishes.

For each ideal c define V_c as the product of its gate events in any permitted order (later gates on the left). Any two linear extensions are connected by swaps of neighboring incomparable events, which must have nonadjacent supports (or commute for this Hamiltonian). Hence V_c is well-defined exactly and V_(c+e_i)=U_i V_c. This supplies a flat gauge-unitary connection on every allowed history loop, including paths with forwards and backwards events, regardless of the nonzero adjacent gate commutator. The endpoint is the ordinary even-then-odd split-step compact evolution (U_odd U_even)^T. At finite cutoff and fixed total time Tδ this converges to exp(−iTδ H) as δ→0, not an exact equality at finite δ. There is no assumption that the physical field itself is flat.

## 2. Actual local Hamiltonian with reciprocal clock conductance

For any α≥0, use the bounded positive local operator

    h_i=H_i+K I≥0,
    A_i=I+α h_i/(1+h_i),  I≤A_i≤(1+α)I.

Units for the constant in the denominator are fixed to one energy unit; an arbitrary positive reference energy works. A_i commutes with U_i and depends on the actual electromagnetic energy, not a classical timing label. Define the fixed local propagation Hamiltonian by summing over legal oriented transitions c→d=c+e_i,

    H_hist = Σ_(c,d) (|c>⊗I−|d>⊗U_i) A_i (⟨c|⊗I−⟨d|⊗U_i†).

Although written on the legal graph, this is a sum of strictly local terms: for each i and clock level r, project its neighboring clocks onto values allowing both endpoints, and tensor with the two-level transition on clock i and local compact field operators. Each term preserves the legal subspace. Optional diagonal penalties outside that sector are not required for the reported restricted dynamics. The clock density and field transition enter one elementary interaction; there is no classical active schedule controller.

Let W=Σ_c |c><c|⊗V_c. Under W, H_hist becomes the graph Laplacian with positive operator edge weights V_c† A_i V_c. Since every A_i is between aI and bI, it obeys the exact form bound

    a (L_C⊗I) ≤ W† H_hist W ≤ b (L_C⊗I).

The same bound applies without any finite-dimensional assumption, since all edge coefficients are bounded. Connectedness and positivity imply the whole zero-energy ground subspace is

    |History(ψ)> = |C|^(-1/2) Σ_c |c>⊗V_c|ψ>,

with arbitrary physical initial field ψ. Its gap above this subspace lies between a λ_1(L_C) and b λ_1(L_C), by the Rayleigh quotient on the common orthogonal complement. Thus reciprocal field-sensitive clock dynamics does not disturb the exact conditioned unitary history states or introduce spurious zero-energy modes. Clock amplitudes in these stationary histories are uniform; this is a ground-space statement, not passive selection of one initial gauge state.

Actual real-time dynamics is now reciprocal. Start in a localized clock configuration c and input ψ; the leading forward amplitude at d=c+e_i after external Hamiltonian evolution time s is +is U_i A_i ψ, so

    Prob(d,s) = s² <ψ|A_i²|ψ>+O(s³).

For α=0 the entire history graph evolution is gauge-equivalent to a scalar clock graph, and clock statistics cannot sense ψ. For α>0 the displayed rate explicitly senses local electromagnetic energy; the same hop acts on the field. This is stronger than merely reading a programmed clock, but it incurs the following tradeoff.

## 3. Exact timing/backaction tradeoff

A linear edge map T on the field can have a state-independent intended conditional unitary U on every pure input only if T=a U with scalar a: U†T must map every vector to a collinear vector, and applying it to sums of independent vectors forces their eigenvalues equal. Thus an exact arbitrary-state unitary conditional tick cannot simultaneously have input-dependent probability. This statement does not forbid coherent stationary history encoding, nor branch-specific exact gates on an energy eigenstate.

For conductance eigenvectors with values a,b>0, rates a²,b² and contrast q=(b²−a²)/(b²+a²), feed their balanced coherent superposition. Its accepted leading-hop fidelity to the intended Uψ is exactly

    F=(a+b)²/[2(a²+b²)]=(1+sqrt(1−q²))/2.

This is a sharp reciprocal timing / conditional coherent transport tradeoff for the edge itself, not just a clock-information intuition. At α=0, q=0 and F=1. At α>0, the clock senses the gauge energy and a single real-time hop correspondingly filters that energy. The stationary history remains exact even though a dynamically observed hop is not an undisturbed universal unitary.

## 4. Executable checks

Twelve full gauge-exact finite-cutoff tests use N=2,3,4, T=1,2, M=1, δ=.15 and α=0,1,4. Largest all-history flatness residual 1.64e−15; every legal square is nonadjacent. All endpoint and weighted-kernel tests pass, and explicit diagonalizations confirm exactly the full gauge dimension of zero modes and the gap sandwich wherever run. The forbidden adjacent commutator for N3 has Frobenius norm .0363723, ruling out trivial commuting dynamics.

Example N=3,T=2: nine legal configurations, ten edges, two legal squares, 27-dimensional gauge sector; unweighted gap .2366936972. With α=1, weighted gap .3290180922 between .3264261009 and .4247284290; two extreme local conductance clock rates 1.92558674,3.13769590 (measured as Prob/s² at s=1e−4), q=.239392, accepted coherent fidelity .9854615034 matching .9854615037. At α=4, weighted gap .6052854370, rates 6.50566414,16.69063088, q=.4390773, fidelity .9492246408 matching .9492246452. Scalar null control recovers exactly original graph gap and rate independence.

## 5. Remaining physical question

A local clock connection can preserve compact electromagnetic transport without arbitrary long chronological conjugations, at the price of causal restrictions on legal tick schedules. These restrictions encode supplied conflict ordering, not an emergent spacetime geometry; no ADM algebra, universal clock rate, preferred vacuum, gravity, or 3+1 sharp photon pole is derived. The fixed Hamiltonian uses an external evolution parameter in the numerical test; intrinsic relational history conditioning is kinematic. A finite history is reversible and cannot be a monotonic autonomous clock indefinitely. Stronger backreaction is possible only at the explicit coherent-transport cost, or via another retained memory/resource; it may be worthwhile to let an orientation or causal-link register dynamically select the local order rather than placing even/odd labels by hand. The theorem distinguishes the algebraic price of reciprocal transport from a falsely claimed derivation of an independent universal time.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
