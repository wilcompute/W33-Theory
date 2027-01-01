# Conserved gauge fuel, autonomous branching and fixed-energy Pascal memory

The previous `autochiral` comparator supplied a separate fuel bit of gap U/2 to fund completion of a gauge winding. Here the fuel is an existing gauge winding itself. A paired exchange swaps a marked electric link with an empty one, preserving electric energy identically. This yields a static Hamiltonian that transfers an entire winding, transports a protected sign using binary rather than ternary gauge rails, and can coherently select between alternative exchanges without a supplied schedule. The construction exposes the difference between a genuinely relational measurement, a symmetric quantum branch, and an absolute preferred orientation.

## 1. Gauge-to-gauge transfer without a separate energy gap

Use R aligned periodic rings, each with N vertices and a mobile unit charge plus a fixed opposite charge at vertex zero. Each link carries e∈Z/q, q≥2, and

    e_{i−1}−e_i = c(δ_{i,x}−δ_{i,0}) mod q,

where charge c=−1 on a source ring and +1 on a receiving ring. The electric Hamiltonian is

    H_E = U/2 Σ_ring,l min(e_l,q−e_l)^2.

A joint hop is permitted only when the two mobile charges occupy the same longitudinal position x, and the next link in the source ring has e=1 while the next receiving link has e=0. The static local exchange and adjoint are

    |x,x; 1,0> ↔ |x+1,x+1; 0,1>.

Both charges move forward, with source field decrement −1 and destination field increment +1, so each ring obeys its own Gauss law. The exchange acts on two neighboring parallel ring links and their mobile matter endpoints. It commutes exactly with H_E because a single unit mark is merely relocated. This holds on *every* allowed configuration, not just the selected initial state, for any positive U and any q≥2. It avoids the previous separately calibrated fuel gap; the electric field supplies and receives the same energy.

Start with all mobile charges at zero, source ring uniformly wound 1 and destination uniformly 0. Forward pairs progressively exchange the two fields. After j moves, j links are transferred and both charges occupy x=j mod N. The full reachable component is exactly a path of N+1 vertices; the field marks determine next eligibility and prevent a second lap. Give the j-th pair amplitude J sqrt((j+1)(N−j)), with J=J0/N and fixed J0. As in the Christandl perfect-transfer chain ([PRL 92, 187902](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.92.187902)), the projected hopping is 2J S_x for S=N/2.

At T=π/(2J) the charges return to zero and the ring windings exchange with unit probability, acquiring the known transfer phase (-i)^N and a common energy phase. At twice T the initial state returns exactly. There is no clock register, externally timed sequence, or independently tuned fuel gap; there are supplied edge weights, orientation of the rings and matched charge positions. The input already contains electric energy NU/2. This is energy transfer, not free creation.

On the complete four-dimensional endpoint register {|00>,|01>,|10>,|11>} with both charges at zero, |00> and |11> have no permitted transition, while |10> and |01> are opposite endpoints of the same chain. Thus for any coherent input, in the interaction picture of H_E,

    U(T)|00> = |00>,       U(T)|11> = |11>,
    U(T)|01> = (-i)^N|10>, U(T)|10> = (-i)^N|01>.

For N divisible by four this is exactly SWAP; on any sector of fixed total winding number the physical Schrödinger-picture electric phase is global. For odd N it is an iSWAP-like phase, and for N=2 mod4 a local Z⊗Z corrects the extra signs. The operation is a complete gauge-invariant endpoint unitary, not merely a population map. No universal quantum controllability follows from SWAP alone.

## 2. Two binary rails can faithfully read opposite protected signs

A single Z2 winding cannot distinguish +1 from −1, as established in the two previous oriented-pump replays. That remains true. But the ambiguity is about a specific encoding, not a categorical ban on binary gauge records.

Take a source ring C of charge −1 and two receiving rings A,B of charge +1. Initialize endpoint winds (C,A,B)=(1,0,0), with one positive unit of total winding number, and choose the C–A pair exchange for protected sign +, C–B for sign −. On the four-spin singlet code the projectors P±=(B²±B)/2 of its normalized oriented volume B control these two static terms. The protected sign itself remains unchanged. This is a supplied common orientation control, as in the previous replay; it has not been locally distributed in an extended lattice.

For N divisible by four, at T the complete transformation in the code is

    (α|+>+β|−>)|100> → α|+>|010>+β|−>|001>,

up to one global phase. The two output field patterns are exactly orthogonal for q=2, q=3 and any larger group used here. All matter positions return to zero. Tracing out the rails exactly removes coherence between distinct signs, while the total state remains pure and reversible. The record is *which route*, rather than the numerical sign of a single link flux. Both outputs carry exactly one winding and equal electric energies. In particular, this achieves reciprocal binary recording without introducing a tuned local two-level fuel gap. The initially ordered gauge resource is not restored while leaving its winding duplicated: its energy is relocated to a receiving rail.

## 3. Autonomous exchange branch selection without a sign controller

Now remove the sign controller and allow both C–A and C–B pair terms simultaneously in one static Hamiltonian. Starting from the common source of the two routes, either first hop is allowed. Once a first hop is taken, the source charge and the selected destination charge have equal nonzero longitudinal coordinates while the other destination remains zero. The alignment condition prevents switching branches at any interior position. At an endpoint only the reverse route is allowed. The reachable component is therefore two length-N paths sharing a common root (a star of m paths for m receivers).

Supply their first-edge amplitudes λ_k J sqrt(N), normalized by Σ|λ_k|²=1, and identical subsequent amplitudes J sqrt((j+1)(N−j)). For real λ, the radial subspace spanned by the initial state and |b_j>=Σ λ_k|k,j> is invariant, and its restricted Hamiltonian is exactly the perfect-transfer chain. Orthogonal combinations are dark to the initial state. Thus

    |source> → (-i)^N e^(−i E T) Σ_k λ_k |output k>

at T with no clock drive and no intermediate measurement. The return at twice T is exact. For m equivalent receivers choose λ_k=1/sqrt(m); this first-edge normalization is supplied to make radial transfer exact, not derived from the adjacency rule, but uniformity follows from the receiver permutation symmetry. An equal choice does not require randomly selecting a schedule. The joint gauge Hamiltonian itself generates the coherent branch.

This also shows precisely what it does *not* achieve. The two equivalent receiver links and the initial source state are invariant under exchanging A and B. A time-independent Hamiltonian that commutes with this exchange preserves that symmetry at every time. Any observable odd under swapping A and B has expectation zero in the evolving symmetric state. At completion each receiver has probability 1/2, and the relative coherent superposition is still present. There is no absolute symmetry breaking, net equilibrium CP orientation or irreversible arrow. Measuring one output produces a record conditional on that outcome, or tracing out ancillary information yields reduced entropy; neither changes globally reversible dynamics.

The two departures from symmetry were explicitly tested: λ=(.6,.8) produces (.36,.64) endpoint probabilities exactly, whereas λ=(1,0) or (0,1) deterministically chooses one route. Reversing the operation reclaims the source winding and erases the record. It is not possible to reclaim it while retaining the full output winding at zero additional energy. An external sign or biased first coupling chooses a direction; neither is generated from an exactly symmetric input here.

## 4. Pascal's triangle as energy-sector information capacity

For R rings of equal N, restrict each returned ring to winding 0 or 1, with exactly M wound rings. All these states have identical electric energy MNU/2 and form a subspace of dimension

    D(R,M)=C(R,M).

This is the exact maximum number of mutually orthogonal winding-only records in that fixed-energy sector. It is the physical reason fixed-energy memory can have nontrivial capacity despite its energy being constant. At N divisible by four, pair swaps on a connected bipartite rail graph (negative and positive charge types alternating along its edges) connect every one of these computational configurations. Each separately activated pair transfer is exactly the swap just derived. This does not claim that all pair Hamiltonians may be simultaneously driven to implement an arbitrary permutation, or that SWAP alone implements an arbitrary Hilbert-space unitary.

The capacity is log2 C(R,M) bits. At M fixed and R→∞, capacity grows only logarithmically in R (M log2 R − log2 M! + o(1)); scalable independent records require additional rails or energy resources. Near M/R=1/2 the capacity is extensive, R minus a logarithmic correction. A finite isolated record reservoir with M fixed cannot accumulate an unlimited independent binary history. In particular after recording k independent uniform sign bits into mutually orthogonal winding-only states it must satisfy 2^k≤C(R,M). Resetting the reservoir while preserving all those records requires another orthogonal memory subsystem or changing the allowed output sector. This simple orthogonality bound, not an energetic cost for each abstract bit, is the reversible resource obstruction.

We explicitly enumerated all 88 fixed-number sectors for R=2,...,12 by adjacent swaps, reaching exactly the corresponding Pascal coefficients. (The number 88 here is the sum of R+1 across these eleven sizes, not a physical constant.)

## 5. Executable verification and limitations

The code constructs the *entire* finite Gauss-compatible matter/electric basis, checking every legal joint exchange before extracting the relevant connected component. It verifies Gauss conservation via exact integer link configurations, exact equality of integer electric energy on every exchange, the star/path dimensions and edges, full unconditional sparse Hamiltonian evolution, exact return, and all four complex SWAP columns. The verifier tests 60 branch settings and 18 complete four-column SWAP matrices, 9,757 allowed joint exchanges, largest Hilbert dimension 64,000. Maximum branch amplitude residual 1.60e−15 and full SWAP residual 4.53e−12. It also tests the exact receiver permutation covariance and odd energy-expectation cancellation at 41 times. The first-edge weights are supplied; higher-band photon dynamics and physical 3+1-dimensional chirality are absent. The configuration-space radial construction is conditional on paired correlated matter hops, not derived from a universal elementary two-body force. There is no free creation of windings, no indefinite record accumulation at finite capacity, no irreversible dynamics, and no spontaneous selection of an absolute sign.

Replay: `OPENBLAS_NUM_THREADS=1 python arrow.py > arrow.json`. NumPy/SciPy.
