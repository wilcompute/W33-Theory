# Reversible physical context front with finite record fuel

Intake [Life v0.15](https://github.com/wilcompute/W33-Theory/commit/a3063354d87aa9561247126f3733db883788ed74), including its static four-state context field and gauge-dressed coherent transverse transport. Here a context marker starts blank and is written by a finite-time, autonomous Hamiltonian front. This is not the static Potts selector.

## Local transport and context writing

Take a line of L writable sites, one fixed seed site 0 with context label l∈{1,2,3,4}, and a fixed blank sentinel at L+1. Each writable marker has alphabet {0,1,2,3,4}, with 0 blank. The data at each site is the mixed 27-state carrier in a fixed rank-nine reference code (line span(1,0) in gauge-character coordinates). Choose four fixed character-permutation unitaries W_l sending reference to context l and keeping common origin and spectator unchanged. An explicit invertible map on F3² uses the line generator g_l as first column and (0,1) as second unless the first column is vertical, in which case choose (1,0).

At site j apply a fixed Hamiltonian term

    J_j Σ_l ( |l,l,0><l,0,0|_(j−1,j,j+1) ⊗ W_l^(j) + adjoint ).

Thus a label can be copied to the right only into blank territory immediately before another blank, and reverse erasure is allowed at the same frontier, undoing W_l on the target data. The immutable seed is never overwritten. Terms are bounded-range (three markers and one data carrier), Hermitian and time independent. For any supplied logical input Ψ, including entangled reference-code words, the configurations with first n writable markers equal to l and remaining markers blank, data (⊗_{j=1}^n W_l^(j))Ψ, span an invariant path of dimension L+1. Every legal path state has exactly its neighboring front transitions and no others. A local gauge conjugation by each marker-controlled W maps the invariant action to a scalar path tensored with the unchanged logical input. This holds also for a coherent superposition of seed labels; each label has the same path spectrum. The gate has no measurement of the data.

The following gives exact completion at known time with bounded couplings. Set J_j=(J/L) sqrt[j(L+1−j)] for J>0. The path Hamiltonian is exactly (2J/L) S_x for spin L/2, equivalently the permutation-symmetric subspace of L qubits with Hamiltonian (J/L) Σ_i X_i. This follows from the neighboring binomial-amplitude matrix element sqrt[(n+1)(L−n)]. Evolving from n=0 yields at time t a binomial distribution with success parameter sin²(Jt/L), counting written markers. At t*=πL/(2J), the path is exactly n=L up to phase (−i)^L. All data are now in the selected code; their encoded state is preserved by the controlled transport. The phase is independent of l and Ψ. At time 2t* the entire writing reverses exactly (global phase). The maximum local hopping coefficient is ≤J(L+1)/(2L), so this is not an unbounded-speed limit. Inhomogeneous position couplings are engineered; the model does not derive them or the seed from bare mixed exchange. This perfect-transfer spin construction is established mathematics [Christandl et al.](https://arxiv.org/abs/quant-ph/0309131).

The seed can be initialized from a character basis state by a controlled local blank↔line marker transposition when the data character is nonzero. Common origin does not supply a line; it leaves the marker blank. Initializing from a coherent superposition of character grades instead entangles the seed with data; the previous no-context-readout theorem applies. The dynamic protocol does not circumvent that disturbance. Seed label superpositions stay coherent in the total system and produce orthogonal macroscopic marker records; discarding those records dephases distinct labels, not the reference-frame-corrected internal logical word.

## Record fuel and energy balance

The marker alphabet may be encoded in a marker plus a binary local battery: blank marker has charged battery, a written marker has spent battery. The above local gate now flips both together. Assign energy μ to a written marker, and μ to a charged battery (μ>0). Each writable site then has exactly constant energy μ on all five legal combined states; the hopping transitions commute with this reservoir energy. At t*, the written marker energy is μL, the local battery has released μL, and the blank-marker resource is used. At 2t* all levels return. This is explicit reversible resource conversion, not a thermodynamic entropy production theorem or free irreversible erasure. A finite blank supply cannot yield unlimited distinguishable written records without reuse, storage, or reset.

This exact resonance matters. If energy compensation is incomplete by fixed δ per mark, the invariant path adds δ n, or δ S_z plus a constant. The full effective spin Hamiltonian has field components 2J/L and δ, so spin-half factorization gives maximum endpoint writing probability at any time

    P_max(L,δ) = [(2J/L)^2 / ((2J/L)^2+δ²)]^L .

For constant nonzero δ as L grows at fixed bounded local J, this decays faster than exponentially. Even achieving a fixed success target P_max≥p requires |δ|≤(2J/L) sqrt(p^(−1/L)−1), of order L^(−3/2). Thus a tilted unpowered front cannot inherit perfect transfer merely by claiming a resource cost for records. A different many-body transport law may be more robust; this formula is exact only for the engineered spin path.

## Replay and scope

Run node dec29h_quiet.js. It exhausts the reachable marker fronts for L=1..9 and all four seeds, verifies each reachable vertex has exactly the correct path adjacency and no leakage, checks all 36 gauge-character mappings, and verifies symmetric-spin binomial matrix elements after clearing radicals through L=20. It prints example detuning maxima. All except displayed detuning numbers are exact combinatorial identities. The propagation and detuning formulas are analytic for arbitrary L. The model produces real context-correlating events under a prescribed time-independent local Hamiltonian with supplied seed, fresh markers, and fuel. It neither derives an arrow of time nor makes those markers permanent without changing the laws or coupling to a reservoir; recurrence is exact.

