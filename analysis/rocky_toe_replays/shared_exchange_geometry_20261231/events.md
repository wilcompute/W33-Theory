# Quantum collision scheduling: local exchange determines the next path, and a one-counter clock becomes ballistic

The preceding relativistic hard-point circle has real recurrent eligible collisions and an exact uniformly bounded calibration error of its classical event count. Here is a genuinely coherent local collision/streaming construction in which the collision itself changes the spatial route and hence the interval to the next eligible event. The outcome is not a harmless quantum correction: with the exact same fixed order-three exchange at every collision, an event-count-only time estimate acquires **ballistic uncertainty**, while a second very small relational route record repairs the ambiguity without unnecessarily measuring the path history.

## 1. Local occupation-dependent geometry of the next event

Take a rectangular discrete torus of odd side lengths Lx,Ly, Lx≠Ly. Each site has four binary occupation rails (x+,x−,y+,y−). Occupancy 0 or 1 per rail is physical. Each occupied direction carries a supplied equal energy ε and directional lattice momentum vectors +/−e_x,+/−e_y. The model also has an initialized neutral counter of Q levels at each site, with zero assigned energy.

Define the two local occupation patterns H=(1,1,0,0), V=(0,0,1,1), which have equal total occupation two and total directional momentum zero. On their two-dimensional span apply one fixed native order-three gate

    U = [(1+ω)I + (1−ω)X]/2,
    ω=exp(2πi/3), U³=I,

where X exchanges H,V. Apply the counter increment simultaneously on this span. On every other local occupation configuration act identically. This is a finite local unitary: the eligible two-pattern block is closed, the counter shift is reversible, and the complementary blocks are disjoint. It commutes exactly with total occupation, supplied additive energy and both directional momentum charges. The full local matrix has dimension 16Q; for Q=11 all its columns and all charge-changing matrix elements are explicitly verified. This is a specified local **pair-routing interaction**, not a derivation of momentum-dependent QED scattering from an ordinary fundamental SWAP. It has the exact same order-three exchange amplitudes on the two eligible patterns.

After collision at every site, stream x± particles one lattice step in ±x and y± in ±y. Each opposite-direction pair of rails is implemented by the two SWAP layers (onsite cross-rail, then crossed neighboring-rail swaps); both directional shifts are compensated and the full update is finite depth. The same fixed local collision/streaming update repeats at every tick, with no external choice of which contact is enabled, route or dwell length. This is the established quantum lattice-gas architecture in the sense of [Meyer](https://arxiv.org/abs/quant-ph/9604003). Relative periodic lengths and local update are supplied, and the model's energy and momentum are directional lattice charges, not a derived Lorentz stress tensor.

Initialize exactly two particles at one point in coherent equal superposition of H,V and all counters zero. When a horizontal pair leaves that point, its components circle in opposite directions and next coincide there after Lx ticks (odd length makes 2t=0 mod Lx first occur at t=Lx). A vertical pair similarly returns after Ly. Thus the local quantum collision selects a superposition of physical paths with different next eligible event times. There is no head register or prescripted sequence of collision times. Each later event occurs only when the actual pair coordinates coincide.

Throughout this two-particle invariant sector, collisions happen at the original site; all other counters remain blank. More general occupation sectors have a well-defined local reversible update but are not claimed to have the same exact solution.

## 2. Exact coherent arrival-time polynomial and event-time observable

Let an outgoing direction H or V assign a flight length Lx or Ly. Introduce a formal time variable z and D(z)=diag(z^Lx,z^Ly). With initial unit coin vector c=(1,1)/sqrt2, the vector polynomial

    A_n(z)=[D(z)U]^n c

has its coefficient of z^t exactly equal to the station amplitude for return after n completed collision-and-flight steps at microscopic tick t. This follows by causal convolution: at each actual eligible coincidence, the local gate mixes the two directions, and the resulting outgoing branch advances by its own deterministic geometric flight interval. Distinct histories that reach the same count, time and final direction interfere in this coefficient.

For |z|=1 both D and U are unitary, so Parseval gives

    Σ_t ||[z^t] A_n(z)||² = 1

at every n. These coefficients thus define a normalized event-arrival time distribution. This is not an assumed classical stochastic law over independently chosen flights.

Operationally one may detect the nth arrival using the actual collision-count register and station occupancy, before counter wrap. A detector that only removes amplitude once it reaches that event does not alter the earlier n-count amplitudes from other histories: after an eligible departure the counter strictly increments, so the later continuation of a detected event cannot return to the n sector. Orthogonal time records of the nth return therefore have precisely the squared-norm distribution above. A fixed-time snapshot of the closed automaton, in contrast, is not the same observable as the event-arrival distribution; the code checks actual arrival amplitudes across all possible times.

The verifier independently evolves the actual two particle coordinates and directions on six torus/record configurations (3×5, 5×9 and 7×11, each with and without the second record below). It selects local collision only by coincident positions, then streams and updates the counter, reverses every physical step, and compares the arrival amplitudes at every t for event counts through 9 with the polynomial recurrence. Maximum discrepancies and reversal residuals are numerical roundoff.

## 3. The count-only clock is no longer sharply calibrated

For n events, let k be the number of V flights. Then

    T_n = n Lx + (Ly−Lx)k
        = n(Lx+Ly)/2 + [(Ly−Lx)/2] X_n,
    X_n=2k−n.

The coefficient recurrence is exactly the standard two-state coherent coined walk, with opposite unit shifts of X and coin U. Symmetry of c and U gives E[X_n]=0. This permits a direct asymptotic theorem using the established [Konno weak limit](https://arxiv.org/abs/quant-ph/0206103) and [Grimmett, Janson and Scudo Fourier limit theorem](https://arxiv.org/abs/quant-ph/0309135). To make the coefficient explicit, remove the common phase of U. The Fourier eigenphases satisfy cos Ω=|a| cos θ, |a|=1/2, with derivative squared

    (dΩ/dθ)² = |a|² sin²θ/[1−|a|² cos²θ].

The two eigenbranches have opposite derivatives and equal squared derivatives. Their weights sum to one for any normalized coin, so the second moment of the scaled walk is the uniform Fourier integral of this expression, 1−sqrt(1−|a|²). With the symmetric coin the mean vanishes and hence

    lim_(n→∞) Var(T_n)/n² = [(Ly−Lx)/2]² (1−sqrt(3)/2).

The standard bounded support ensures convergence of the second moment under the weak limit. This is **ballistic timing uncertainty**, not diffusive root-count error. For unequal loop lengths one event-count record cannot identify a sharp elapsed microscopic time even asymptotically in this exact coherent engine. Its relative timing uncertainty does not vanish. In the classical deterministic hard-point circle, count error was uniformly bounded; this proves why that result cannot simply be transferred to coherent count clocks with branching geometry.

As a controlled repair by full path dephasing, use the same rates but erase coin phases at each event. Then the two flight signs form a stationary symmetric Markov chain with persistence |a|²=1/4 and sign correlation μ^j, μ=2|a|²−1=−1/2. The exact variance becomes

    Var(X_n)=n+2Σ_(j=1)^(n−1)(n−j)(−1/2)^j,

so Var(X_n)/n→1/3, and relative timing uncertainty vanishes. This contrasts exactly the same local exchange probabilities with coherent versus dephased composition; it does not assume that such dephasing arises naturally or is thermodynamically free.

Numerical verification evolves actual coherent arrival polynomials and the independent dephased Markov recurrence through 2,000 events. The large-n coefficient agrees with 1−sqrt(3)/2≈.1339745962; the numerical Fourier integral verifies the analytic coefficient independently. The classical variance approaches n/3.

## 4. A minimal sufficient relational record repairs timing without storing every path

A much cheaper repair than copying each direction into a separate environmental record is to store a second neutral cumulative counter k alongside n. At a collision rotate the two eligible occupation states by U, then coherently increment n for either outgoing orientation, and increment k only if the resulting outgoing pair is vertical. For complete counter spaces modulo Q this is a product of unitary controlled permutations and the original local collision, preserving all assigned occupation/energy/momentum charges. In the two-particle sector at a detected completed return, the record gives the time exactly:

    T = n Lx+(Ly−Lx)k.

For counts below wrap this is an exact elapsed-tick readout without external timing selection at each event; only the geometric flight lengths are calibrated. The time readout is at a return, not an arbitrary moment within a flight. The arrival amplitudes do not change at fixed n,t,d because all histories reaching that same target necessarily have the same k. Thus the second cumulative record does NOT destroy the interference between alternate event orderings with identical total flight length. This is a major contrast with full path dephasing: it extracts the missing temporal information without storing which individual flights occurred in which order. The verifier explicitly compares every reachable arrival amplitude with and without k, and reverses both counters together with physical routes.

If an observer reads n and k, one observes the realized geometry-dependent elapsed time rather than trying to infer it from event count alone. The full time distribution remains ballistic; the extra record resolves its branch value, not dynamically suppresses its variance. If k is discarded it can dephase density operators across different accumulated route values but does not distinguish orderings having the same value. No claim of universal noise-free trajectory measurement is made.

Resource bound: to distinguish all allowed length-n path histories' elapsed times requires at least n+1 distinct outcomes when Lx≠Ly, since k=0,…,n all yield distinct times and are possible under projective path readouts (nonzero elementary transition amplitudes). An n+1-level cumulative record attains this requirement; a full binary path tape uses 2^n states. This is an exact classical-history sufficiency/minimality statement, not a universal lower bound for a particular coherent state whose coefficients might cancel. Finite initialized counters alias after wrap and cannot create an unbounded permanent history for free. Modular counters only reconstruct an appropriate modular value of elapsed ticks, not the full integer without a promised range.

The route counter thus exposes a concrete information-theoretic refinement of the motivating hypothesis: elapsed time in a coherent system can be a conserved-record-weighted path functional rather than the bare number of exchanges. In this model the coefficients Lx,Ly are spatial geometry. Deriving them and their local metric scaling from fundamental information constraints remains open.

## 5. Reconciliation and verification

Repo search for “quantum collision delay loops scheduler”, “coined quantum walk timing event” and “quantum lattice gas occupancy collision streaming” identified earlier [autonomous conditional routing lattice gas](https://github.com/wilcompute/W33-Theory/blob/4fd094837fd5373ac01dbc7636c9a4ca5fe10bd4/analysis/rocky_toe_replays/phase_trapping_complementary_incidence_20261222/clock.md), with local resident cargo/hold phases. The immediate previous classical collision circle gave deterministic winding count and calibrated error. The present project-specific advance is the coherent geometry-dependent eligibility construction with exact return-time polynomial, application of the known quantum-walk ballistic theorem to an actual event-count timing observable, and a reversible sufficient route-count repair. The quantum walk asymptotic mathematics itself is explicitly credited to the original literature.

Replay OPENBLAS_NUM_THREADS=1 python events.py. Full 176-dimensional local collision/register unitarity and charge conservation; six actual torus trajectories with coordinate overlap eligibility and reversal; all n≤9 arrival amplitude identities; 2,000-event coherent and independent Markov variance comparators; Fourier integral. The underlying simultaneous local tick and torus discrete geometry remain supplied. This is not a derivation of microscopic continuous-time Hamiltonian dynamics, physical Lorentz invariance, a fundamental optical constant, or the completed TOE.
