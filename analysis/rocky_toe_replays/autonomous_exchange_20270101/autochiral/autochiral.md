# The electric field can remember its own routing schedule: autonomous reciprocal sign transfer

The previous `relational_vacuum_compensation_20270101/orientedmatter` result used a supplied cyclic Rice–Mele parameter, showed Chern winding ±1, and read protected four-spin volume orientation into a compact flux register. Here we remove the external schedule altogether in a separate, exactly soluble comparator. This is not a proof that the Rice–Mele cycle itself is spontaneous or that the microscopic TOE produces chirality. The construction instead gives an explicit autonomous alternative, with the *electric field itself* recording which exchanges remain eligible. It exposes a scaling obstruction from gauge energy and a locally resonant energy-budget repair.

## Microscopic gauge-covariant rule

Take an oriented spatial ring of N≥3 vertices, one mobile positive unit charge x, and a fixed negative charge at vertex zero. On each directed link l allocate an electric register e_l ∈ Z/q. Gauge-invariant basis configurations satisfy

    e_{i−1} − e_i = δ_{i,x} − δ_{i,0} (mod q).

There are precisely Nq such configurations, because choosing x and e_{N−1} fixes all others. For protected volume sign s=±1, let l=x for s=+1 and l=x−1 for s=−1. If and only if e_l=0, permit the exchange

    |x; e_l=0> → |x+s; e_l=s>.

Include its adjoint with the same amplitude. Every primitive is gauge invariant: the change in the divergence exactly equals the translated charge. It is a local matter–link exchange, additionally controlled by a supplied sign register and a fixed spatial edge-dependent coefficient. The adjoint also conserves Gauss law. Unlike placing an independent external clock on the Hamiltonian, the electric record is the enabling condition. A previously traversed marked link cannot enable another forward hop. There is no prescribed sequence of time-dependent couplings.

For an actual four-spin volume observable B=V/(8√3), B² is the total-singlet code projector. The sign projectors P±=(B²±B)/2 have rank one and the full controlled hopping is P+⊗H+ + P−⊗H−, extended by any orientation-independent operator on the dark complement if desired. This is a code-preserving but high-support common orientation control; a local implementation across an extended ring has not been derived. We numerically construct B from all 24 signed four-Pauli products. A swap of two spins reverses B. Combined with spatial reflection x→−x, e_l→−e_{−l−1}, it exchanges the two branch Hamiltonians exactly. Therefore a symmetric preparation cannot select an absolute preferred orientation. We do not interpret this as a cosmological arrow.

Starting from x=0 and e=0, every state reachable in sign sector s is uniquely labelled by the number j=0,...,N of consecutively traversed edges. Then x=sj mod N and the first j signed edges have e=s, all others zero. At an intermediate state the forward edge and previous reverse edge are the only enabled exchanges. At j=0 there is no reverse edge; at j=N there is no forward edge. Hence the connected component is exactly an open path of N+1 vertices, even though the physical geometry is a ring. This is a record-dependent eligibility obstruction, not a hard-coded clock register. The path's two endpoints have the same matter state but different global electric winding.

## Static Hamiltonian, exact transfer and reciprocal backreaction

Take the static amplitude on the forward edge at distance j from the fixed source to be

    h_j = J sqrt((j+1)(N−j)),  j=0,...,N−1.

This is the perfect-state-transfer chain of Christandl et al. ([PRL 92 187902](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.92.187902), [arXiv quant-ph/0309131](https://arxiv.org/abs/quant-ph/0309131)), realized in an invariant gauge-history subspace rather than an independent spatial clock. A related recent quantized-controller approach to Thouless pumping is [An Autonomous Topological Pump](https://arxiv.org/abs/2605.07708); our comparator is not that model and does not use a topological band.

The actual electric energy is U/2 Σ_l min(e_l,q−e_l)². On this path exactly j links have unit electric field. With a fictitious spin S=N/2 and S_z=j−N/2, the projected Hamiltonian is therefore

    H = 2J S_x + (U/2) S_z + constant.

This is a spin rotation, equivalently the fully symmetric restriction of N independent spin-half rotations, so the full reachable-state probabilities are exactly binomial:
    
    P(j,t) = C(N,j) p(t)^j (1−p(t))^(N−j),
    p(t) = [4J²/(4J²+(U/2)²)] sin²(sqrt(4J²+(U/2)²)t/2).

The optimal endpoint probability at *any* time is

    Pmax = [1+(U/(4J))²]^(−N).

At U=0 this is exactly one, and at the first optimal time the charge has returned and every electric link is marked s. For q≥3 the two endpoint windings are orthogonal, giving a unit-fidelity coherent protected-sign recording operation (an arbitrary superposition becomes entangled with distinct windings). For q=2 the winding records coincide, hence sign-blind at perfect completion. The binary *intermediate* record can still distinguish the two paths, so it is not an exact alias at arbitrary partial completion.

For bounded physical hopping set J=J0/N (then max h_j ≤ J0(N+1)/(2N)). At any fixed U>0 the endpoint probability tends to zero super-exponentially, not to one. Requiring Pmax≥1−ε gives the exact bound

    |U| ≤ (4J0/N) sqrt((1−ε)^(−1/N)−1),

that scales as N^−3/2 at fixed ε. More generally, any energy-conserving chain with these nonnegative field energies, initially localized at zero with zero hopping expectation, and kinetic norm ≤2h_max must satisfy P_N ≤4h_max/(UN). Energy conservation alone obstructs fixed-cost complete winding at bounded hopping, independently of this perfect-state-transfer ansatz.

## Local fuel repair: exact exchange-energy conservation

Supply a binary excitation f_l on each link, initially f_l=1. Replace the primitive by

    |x; e_l=0,f_l=1> ↔ |x+s; e_l=s,f_l=0>.

This is a reciprocal local conversion of one energy-bearing record into another. Let the onsite fuel gap be g and add g Σf_l. The same N+1 path is reachable, with j converted fuels, and

    H = 2J S_x + (U/2−g) S_z + constant.

For g=U/2 every elementary exchange conserves the entire diagonal energy exactly, on *all* Gauss-compatible configurations, not merely the initially occupied path. The fuel supplies precisely the stored electric energy. At this equality, time π/(2J)=πN/(2J0) gives perfect autonomous endpoint transfer even at fixed U>0; twice that time exactly returns initial matter, field and fuel. Thus a bounded local rate and linear traversal time are compatible with a nonzero energy density if the energy budget is explicitly carried by the exchange system.

At detuning δ=U/2−g the endpoint probability is [1+(δ/(2J))²]^−N, so the same N^−3/2 precision requirement applies to residual mismatch. Assigning the two record types exactly degenerate is a possible design symmetry, but this replay supplies their energies and does not derive why nature enforces resonance. The fuel is a finite ordered initial energy reservoir, not free cyclic work. It is restored by the reverse trajectory and no equilibrium time arrow follows.

## Replays and boundaries

The verifier explicitly constructs all Gauss-compatible configurations, with optional local fuel bit at each link, and enumerates every allowed oriented exchange before selecting the initial connected component. For five ring sizes N=3,4,6,8,10, q=2,3,5, both signs and four coupling/fuel choices, we test gauge consistency, connected components, all tridiagonal weights and onsite diagonal energies, exact energy commutators, full time evolution, all binomial probabilities, round-trip reversibility, and the unconditional trace distance of the joint electric/fuel record. There are 60 parameter cases and 120 branch evolutions. Largest physical branch Hilbert dimension 51,200. All 76,932 forward primitive configurations checked; maximum positive binomial probability residual 2.49e−14. For N=10,q=3,U=.5,J0=1:

| fuel gap | endpoint probability | orientation coherence | joint electric/fuel trace distance |
|---|---:|---:|---:|
| no fuel | .00008191459 | .00710496 | .99389512 |
| .22 | .80051013 | 2.7e−17 | 1 within roundoff |
| .25 | 1 within roundoff | 2.7e−31 | 1 within roundoff |

A nearly perfect joint record does not certify a completed winding: partial electric strings and consumed fuels carry route information. This distinction matters for interpreting sign-decoherence experiments. At exact resonance q=2 endpoint has no readable sign, q=3,5 perfectly discriminate. At time twice the optimum all branches recover the initial state with unit probability. The non-fuel branch cannot claim a durable winding merely because its trace distance is high.

Replay `OPENBLAS_NUM_THREADS=1 python autochiral.py > autochiral.json`. NumPy and SciPy only. The orientation control and inhomogeneous transfer weights are supplied, as are the compact gauge group, charged matter, source, directional ring and fuel gap. No Berry Chern invariant, dynamical photon, relativistic chiral species, universal speed or equilibrium CP selection has been derived. The precise contribution is a finite reciprocal exchange mechanism whose own electric state determines the next eligible hop, plus a closed-form energy-budget criterion for completing a quantized oriented winding without an externally timed drive.
