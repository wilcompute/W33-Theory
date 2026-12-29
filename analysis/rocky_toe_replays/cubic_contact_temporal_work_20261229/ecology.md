# Finite bath: a rank-exact work law for accessible correlation

Intake master [cfa34ec5](https://github.com/wilcompute/W33-Theory/commit/cfa34ec5595cf21dfef4cf7807931f1d49540369), Pass 13124 reservation (including program thrift). Independent focus: replace the previous ecology's supplied per-birth cost by an exact microscopic extraction limit with a finite thermal bath; no evolutionary reward parameters enter the bound. Related established antecedents: [Horodecki and Oppenheim, Fundamental limitations for quantum and nanoscale thermodynamics](https://www.nature.com/articles/ncomms3059); [Richens, Alhambra and Masanes, Finite-bath corrections to the second law (2018)](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.97.062132). This is a finite combinatorial specialization and exact capacity control, not a claim to have discovered single-shot thermodynamics.

## Exact model and theorem

Memory has dimension D and degenerate zero Hamiltonian, initially the normalized projector P/r of rank r. A bath of n independent unit-gap two-level systems is Gibbs at known inverse temperature beta. A two-level battery has gap E, a positive integer, initially its ground state. The whole initial state is factorized between memory, bath and battery. Allowed interactions are arbitrary energy-preserving unitaries on this finite composite. Let p=1/(1+exp(beta)) and C(n,m) the binomial coefficient (zero outside range). Then the maximal probability of finding the battery excited is exactly

p_ch = sum_{m=0}^n Bin(n,p;m) min(1, (D/r) C(n,m−E)/C(n,m)).

Proof: each input shell m of the bath has rank r C(n,m) and uniform eigenvalues on that support. The battery-excited subspace of the full shell has dimension D C(n,m−E). The maximum overlap of a normalized rank-R projector with a rank-S projector under an arbitrary unitary is min(1,S/R), by the trace overlap bound. It is attained by aligning subspaces. First diagonalize the memory projector in an energy-zero basis. In each shell pair the first min(R,S) occupied ground-battery basis states with that many excited-battery basis states by disjoint transpositions. Their source/target sets are disjoint. The resulting full permutation is an involution commuting with the bare total Hamiltonian H0. A genuine time-independent Hamiltonian generating it on this supplied finite patch is H_int=g sum_{pairs} (I_pair−X_pair), applied for pi/(2g) with H0 removed in the interaction picture; each summand's action is only on its two selected basis vectors. This specifies a quantum energy-conserving unitary and exact inverse, but is in general high-body and depends on chosen shell matching; not an efficient spatially local microscopic law.

If the battery must be charged while retaining the memory in its original rank-r support, replace D/r by 1 in the formula. It bounds their joint success; attainable even with exact unchanged uniform memory restoration by applying the same bath matching for every original memory basis state and leaving memory unchanged. Thus catalytic unchanged memory cannot provide the extra rank capacity; exploitable correlation must be spent (unless other extra nonthermal resources enter).

For fixed beta>0 and E, the binomial ratio is product_{j=0}^{E−1}(m−j)/(n−m+j+1). Concentration m/n→p gives the infinite bath limit min(1,(D/r) exp(−beta E)). It also satisfies the finite upper bound min(1,(D/r) exp(−beta E)) by shifting the binomial sum, since the canonical shell weights differ by exp(−beta E). For every finite n, p_ch<1: the bath all-ground event of probability (1−p)^n leaves insufficient energy to charge. The asymptotic reliable energy threshold is E< beta^(−1) ln(D/r), with equality approaching 1 only in the limit too. This scale was derived from state-space rank, not specified per-copy rewards.

Battery energy gain E p_ch is not automatically useful work: its reduced state is diagonal (different battery levels occupy orthogonal bath energy shells, and the construction is a classical basis swap after memory basis change), hence its excess nonequilibrium free energy over the initial pure ground battery is E p_ch−beta^(−1) h_2(p_ch). In particular, without exploitable memory purity, p_ch≤e^(−beta E) implies nonpositive excess free energy, because h_2(u)≥−u ln u. This separates random thermal charging from genuinely storing useful work.

## Correlations and causal accessibility

Three same-local-marginal memory preparations:
- one qutrit marginal, maximally mixed: D=r=3.
- full classical shared qutrit pair, uniform over (a,a): D=9,r=3.
- full maximally entangled qutrit pair: D=9,r=1.

The Bell pair provides twice the global rank-deficit log resource of the classical correlated pair, although both qutrit marginals are identical and maximally mixed. If locality prevents one party from reaching the paired record, its accessible capacity is D/r=1 irrespective of which pair was prepared. Earlier causal-depth theorem gives an exact minimum decoding depth for isolated separated Bell pairs in matching-layer dynamics with maximally mixed intervening records. The present extraction gate presupposes full patch access, including the finite bath; it does not establish the depth of the shell matcher.

At beta=1, E=2:
bath size 64: charge p = 0.135334 (mixed), 0.400001 (classical duplicate), 0.845358 (Bell). Battery free-energy gains −0.125734, +0.126990, +1.260038.
bath size 512: p = 0.135335, 0.406006, 0.980523 respectively; free-energy gains −0.125734,+0.136640,+1.865049.
bath size 4096: Bell p=0.9999302, free energy=1.9991226. Two independent Bell pairs (D=81,r=1) at n=64 give p=0.99980179 and free energy 1.99771545. A retained pure/correlated memory reduces charge optimum to the mixed control at each n. Machine precision saturates some large-n values at 1; the finite ground-bath event analytically precludes exact unity.

This provides an actual microscopic source of energy for the prior copier comparator: transfer the charged battery to an explicitly energetic child excitation on a *separate* eligible blank target, the parent retained, using a reversible energy-matched birth/death transposition. With fixed independent patches and fresh eligible blank targets, optimized expected immediate birth probability equals p_ch, no fitness bonus imposed. But memory purity was consumed to charge the battery; it cannot also be taken as a free blank for that birth. Replenishment requires low-entropy resources or compensating work. This is a one-cycle operational model, not a long-run evolving simulation of the high-body shell interaction; no spontaneous life or emergent interaction law claimed. The full energy-conserving unitary has total TPM work zero. The battery marginal free-energy transfer is a subsystem resource, not the dissipated work from the two-contrast Crooks theorem without an independently prepared reverse Gibbs protocol.

## Replay

Node-compatible JavaScript evaluates finite shell sums up to n=4096 with logarithmic binomial weights and checks their normalization. It additionally constructs the actual complete shell permutation for n=2..6, three memory ranks and both spent/retained variants (30 geometries, 10,416 total enumerated microstates). Each basis state verifies exact energy and inversion; every computed Gibbs-weighted charge agrees with rank bound to <1e−12. No external libraries.

