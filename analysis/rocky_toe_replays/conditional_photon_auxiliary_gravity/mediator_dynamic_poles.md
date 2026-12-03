# Static auxiliary repair does not automatically make a dynamical completion

The [local auxiliary chains](regge_hierarchy_aux.md) are a positive Gaussian construction for the fixed Euclidean mesh. Separately ask what happens if the auxiliary coordinates are promoted to real-time positive-kinetic fields. With unit kinetic normalization for clarity, bare auxiliary precision K>0, coupling B, and physical precision P, eliminating them produces the frequency-dependent Schur kernel

    P(ω) − Bᵀ [K−(ω+i0)²]⁻¹ B.

For a pole in w=ω² at an auxiliary eigenspace λ, its singular coefficient (using denominator w−λ) is BᵀΠ_λB, positive semidefinite. Two healthy auxiliaries cannot cancel one another's nonzero residue at coincident λ. Local frequency-analytic direct terms cannot cancel it either. This is about the effective kernel when one probes these coupled ports. It does not claim an unshifted bare auxiliary pole is itself a normal-mode pole of every full coupled system, and does not apply if the auxiliary remains a nondynamical integration variable.

For the walk, the first eigenvector at j=0,…,N is proportional to sin[jπ/(2N+1)] and λ=4sin²[π/(4N+2)]. Its y_i=i x_i+(1−i)x_(i+1) readout is nonzero at the tested quarter-chain ports, and at i=0 is directly proportional to sin[π/(2N+1)]. For the bridge the first mode is sin(jπ/N) and λ=4sin²[π/(2N)], with increment readout √N (x_(i+1)−x_i) also nonzero at the quarter-chain port. The smallest bare precision eigenvalues soften as N⁻² in fine units; any actual spacetime continuum interpretation must specify kinetic normalization and spacing. If a particular geometry coupling annihilates a low mode, that channel's pole is invisible, so this is a port check, not a no-go for every kind of dynamical mediator.

Replay `python mediator_dynamic_poles.py` verifies both first modes and positive port overlap at N=4,16,64,768. The static Regge correction is reproducible locally in the enlarged Gaussian model; promoting that exact static calculation to a propagating gravitational mechanism is a separate problem, analogous to the independently tested [observable recoil channels](two_species_exchange.md).
