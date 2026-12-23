# Entropic orientation selection from local priority witnesses: exact order-polynomial census

This independently extends [NATIVE_EXCHANGE_ELIGIBILITY.md](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/native_exchange_eligibility_20261223/NATIVE_EXCHANGE_ELIGIBILITY.md), verified against master 19a975c. That report showed that the bare symmetric hopping vacuum favors jammed configurations; 70 orientation masks support live states, but no local energy selection was derived. Here introduce a classical rank witness on each edge, analyze finite-alphabet and continuous versions, and compute the exact induced orientation distribution. Root's independent finite modular-rank construction can keep witness ground sectors closed under live exchanges. The numbers below are specifically ordinary linear ranks on an interval, no modular wrap or local span restriction. They do not automatically apply to the modular model.

## 1. Local priority energy implements the live-state certificate

Let each edge e have shared priority h_e, either independent uniform real scores in [0,1] or integer scores in {0,...,Q−1}. At every vertex i, its orientation and pointer cut the native cyclic port list into a linear order of its six incident edges, e_i0,...,e_i5. Use a sum of five nearest-port comparisons at each vertex:

    E=J Σ_i Σ_{j=0}^4 1[h_(e_ij) >= h_(e_i,j+1)].

This is a 35-comparator local energy on the incidence complex: each term uses only the orientation/pointer and two edge labels at one vertex. Ties allowed across disjoint edges, not within a local order. E=0 iff the strict precedence digraph on 21 edge-events is acyclic and admits the chosen alphabet. In the continuous case every acyclic precedence digraph admits scores. Proof: zero energy implies priorities strictly increase on every directed precedence arrow, excluding directed cycles. A topological sorting of a DAG gives a valid score assignment. For Q levels the precise condition is longest chain ≤Q, by assigning each edge the length of the longest chain ending there minus one.

For native mutual-pointer dynamics, a zero-energy witness guarantees a currently eligible edge (take globally minimal score). The first 21 events admit a linear extension as an entire round. Conversely prior live-state proof implies a legal first-occurrence linear extension: no edge repeats until previous incident edges have fired; taking first occurrences from an arbitrarily long live schedule yields the 21-edge ordering. Thus DAG iff live. This is a local certificate using extra degrees of freedom, not derivation of the priority interaction from bare hopping; no genotype/genus or global liveness penalty is inserted.

A time-homogeneous local heat-bath / Metropolis dynamics on these variables (update one edge label or one pointer/orientation at a time, with positive proposal density/probability) has the Gibbs density ∝exp(−βE) by detailed balance. At finite alphabet and finite β it is irreducible; on compact continuous priorities one can show Harris ergodicity from bounded energy and independent uniform proposal (a full sweep has a nonzero lower bound to sample all registers from product prior). Convergence time is not claimed practical. The zero-temperature measure selects only live states. The transverse quantum comparator H=E−(g/2)Σ_register(X+X†) uses Q-level edge labels and 12-level orientation-pointer states; the diagonal E is present. At positive g the finite graph is connected and Perron-Frobenius gives unique ground state. The norm of hopping perturbation is ≤28g. Since diagonal excited states have minimum E=J, Schur projection gives probability outside zero-energy subspace ≤r²/(1+r²) for r=28g/(J−28g), when 28g<J. This is ground concentration, not convergence by closed unitary evolution (finite recurrence forbids arbitrary initial-state relaxation), and does not assert the quantum ground marginal equals Gibbs entropy counts. At g/J=.001 this bound is about 8.3e−4. All couplings here supplied.

## 2. Exact continuous entropy reverses the naive face preference

With independent continuous iid scores, each strict edge ranking has volume 1/21!. A valid ranking uniquely determines pointer and orientation at every vertex: first incident edge is pointer and the remaining order must traverse native cycle in one of its two directions. For a fixed live pointer state, its volume is number N(p) of linear extensions of the precedence DAG divided by 21!.

Compute exact compatible permutations for fixed orientation via subset dynamic programming. Starting from processed set S, each vertex's processed incident edges must constitute a consecutive interval of its directed cyclic link. If none processed, any incident can start; if all processed, none can fire; otherwise unique next required directed successor. Add an edge when both endpoints permit it. The valid-subset recurrence counts suffix permutations exactly (BigInt). The five affine/reversal orbit representatives of masks 0,1,3,11,7 give:

| orientation | compatible rankings per mask | visited subsets | live pointer count |
|---|---:|---:|---:|
| native |0|1835|0|
| one flip |0|4921|0|
| two flips |0|9683|0|
| face triple |218484|15166|420|
| missing triple |339360|14462|196|

This independently reproduces the prior pointer census. Enumerate all successful rankings by pruning using DP counts. Cross-check each chamber by independent topological-extension recurrence, producing exact distribution. Uniform pointer states would favor actual faces, but continuous priority entropy gives **69.96882577% missing orientations** (42*339360=14253120 chambers weighted by ranking count) and 30.03117423% actual faces (28*218484=6117552). Ground fraction among independent scores, uniformly random orientations and pointers is

    p0=(6117552+14253120)/(21! 12^7)=1.1127374942332651e−20.

Any E>0 costs at least J, so P_beta(E=0)≥1/[1+exp(−βJ)(1−p0)/p0]. The 99% sufficient bound is βJ≥50.5400, not a measured transition. Low temperature selects live orientation despite the bare hopping preference, under the local comparison penalty supplied.

Computational holonomy entropy also changes: in the actual-face class, 384 pointers yield SWAP holonomy cycle type 1² 2 3 (order6), and 36 yield 1 2³ (order2). Their ranking weights are 213948 and 4536 respectively, so entropy-conditioned probability order6 is 97.9239% vs 91.4286% for uniform live pointers. Missing class: 196 pointers, all one transposition, 339360 rankings.

## 3. Capacity-dependent orientation selection (finite-rank alphabet)

For a chamber DAG, compute longest path in topological order, counting edges-as-events. Exact histograms (height: number of pointers):
- actual-face: 16:156, 17:162, 18:90, 19:12;
- missing: 15:108, 16:64, 17:16, 18:8.

Thus Q=15 is the minimum finite linear-priority alphabet allowing live configurations; it selects ONLY the missing-triple class (108 pointers per orientation). Actual-face order6 first becomes feasible at Q=16. All order2 actual-face holonomies require at least 18 levels (30 pointers height18, six height19).

We also count strict order-preserving rank assignments, including ties across incomparable events, exactly using the order-polynomial / P-partition argument. Choose any natural labeling of the chamber DAG using a topological sorting. Sort any score assignment by increasing score, breaking ties by decreasing natural labels; the resulting ranking is a linear extension. Conversely given a linear extension π, its scores are weakly increasing and strictly increase at its A(π) adjacent ascents of natural labels. Any comparable pair cannot tie because natural labels increase along precedence. Number of assignments is C(Q−A(π)+20,21), with binomial zero when upper argument <21. Sum over rankings. This is the standard order-polynomial counting technique (see Stanley, Enumerative Combinatorics vol. I, Ch. 3; author version https://math.mit.edu/~rstan/ec/ec1.pdf). The particular chamber enumeration here is new in this packet. Every chamber additionally verified Q=height gives positive count and height−1 zero.

| Q | rank assignments per face mask | per missing mask | missing probability over all live masks |
|---:|---:|---:|---:|
|15|0|5400|1|
|16|10080|180224|.9640534064|
|17|292842|2850900|.9359094562|
|18|4203720|29506104|.9132589655|
|19|40398636|228652916|.8946245352|
|20|294959280|1428709520|.8790170510|
|21|1754055954|7540961316|.8657490159|
|24|156702411360|531222108384|.8356617040|
|30|126662505202800|336941202007800|.7996082050|
|48|30103896475323472032|61995287409678946176|.7554453915|
|100|942591010574910679605084000|1650139543509595057186282400|.7242112117|

For all Q tested, shrinking the finite ordered-memory alphabet favors the lower-genus (g5) active geometry rather than the higher-genus (g6) actual faces; no native g1 state becomes live. The continuous probability is the Q→∞ limit because each ranking contributes Q^21/21! at leading order. This is a concrete capacity-to-topology selection effect under the supplied rank witnesses, not genus weighting.

## 4. Field-updated eligibility and stationary entropy

A reversible continuously scored or unbounded integer priority update exists once a compatible state is prepared. Eligible edge e is mutual minimum among its incident edge sets. Let m,M denote min/max over the OTHER incident edges at both endpoints. Set h'_e=m+M−h_e, advance both pointers. Because h_e<m, h'_e>M, so it moves from first to last at both endpoints and preserves all local order constraints. The same reflection is involutive and can undo the step when e is maximal at both endpoints. Nonnegative initial ranks remain nonnegative during forward histories; finite fixed interval not invariant. Disjoint eligible moves commute since neither updates the other's incident rank. This produces new priorities internally through exchanges, with no preassigned global execution order, and preserves liveness. Quantum lifting via a partial isometry between these states is possible, but Hermitian H also induces backwards steps and does not derive irreversible time. Root's finite modular alternative is separate and eliminates ordinary unbounded-rank growth.

Independently, exact rank-weighted pointer stationary distribution can be obtained by rotating each valid global ranking: pop first edge, execute, append it at end. This bijection acts on rankings within each orientation, preserving uniform ranking measure. Project to live pointer states. The induced stationary-flow weights satisfy N(p) on state p, and transition count N(p;e)=#linear extensions starting in e. A stochastic pointer Markov kernel P(p,p')=N(p;e)/N(p) therefore has stationary weights ∝N(p) because each valid ranking has exactly one last edge, whose removal gives its unique predecessor ranking. This projected Markov resampling kernel need not be locally computable without a ranking sampler; it is an exact finite stationary-flow result, not a claim that uniform competing local exchange clocks have that stationary distribution. Replay verifies incoming/outgoing integer counts for every one of the 616 representative live pointers.

## Reproduction and limitations

Standalone Node clock.js, executed with V8: subset exact recurrence, enumeration of 557844 successful rankings, individual chamber recurrence, longest paths, order polynomial for 11 Q values, prior holonomy-type census and weighted stationary flow. No full historical audit, CI or hardware. Positive ground selection comes from extra local priority degrees of freedom and supplied comparison interactions. Entropy favors missing orientation in all enumerated linear alphabets, but modular finite-rank effects and coupled physical gauge/clock interactions require independent evaluation. Neither a fundamental exchange law selecting the priority energy, nor gravitational action, nor proper time derived.
