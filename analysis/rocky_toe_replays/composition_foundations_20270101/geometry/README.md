# Exchange chronology is not yet spacetime: causal valency, hidden events and quantum eligibility

2027-01-01. Independent investigation following Life 0.195 and parallel commits ff584329 (coherent count cones), d8c844ed (six-clock alternatives) and 02f92615 (moving blank and parity-wall transport). The earlier causal_holonomy_20270101 packet proved graph reconstruction from marked primitive exchange traces, which distinguished complete graph closure from actual primitive eligibility. Here we ask a different question: can the *causal order of the primitive events*, or the state of a relational memory, supply the physical geometry? No coordinate, chosen effective dimension or graph topology is used in the exchange-side theorems. The Minkowski sprinkling is an independent benchmark, not an input to those dynamics.

## 1. The causal order of binary events is intrinsically low-valency

Assume a chronological sequence of elementary reversible events on two persistent tensor factors each. Disjoint events can be reordered; repeated events on the same factor count as dependent even if their particular operators happen to commute. This last distinction matters: causal dependence here is sharing a physical record/carrier, not merely noncommutation of one chosen gate. Let i precede j when i occurs earlier and they share a factor, and close transitively. This is the standard trace/heap partial order, preserving equivalence under adjacent disjoint reorderings ([Mazurkiewicz trace theory](https://doi.org/10.1016/0304-3975(88)90051-5)). The chronology is a chosen history, not inferred from a static algebra.

Every event's future Hasse covers belong to its **next** event on either factor: any later shared-factor event has an intermediate predecessor, and any transitive successor reached by several dependencies has an intermediate event. Hence both in-degree and out-degree of the order's transitive reduction are at most two. This holds even if any pair can interact; it does not imply spatial locality. In `causal_foundation.py` the two-participant predecessor algorithm exactly agrees with all-pairs chronological closure for 720 generated histories. All 11,722 adjacent disjoint reorderings preserve tested event-identity order relations; max Hasse degree in both directions is two.

### Single blank and finite parallel clock budget

The parallel moving-blank process assigns a distinguished blank that swaps with one of four tiles. Every swap uses the blank, so consecutive events share the blank's current slot (its new position after the previous event). Its exchange event order is a total chain, of width one. More generally if every event uses one of B persistent blank carriers, following their trajectories partitions events into B chains. Its widest antichain has size at most B. The test uses randomly chosen swaps among B moving blanks and nonblanks on 4, 6 and 10 slots. Width from exact bipartite matching always obeys this bound, including all single-blank controls which have width one. This does not refute the reported *wave-address* cone or finite memory spectrum: distinct notions of space are being compared. A single serial carrier cannot itself equal a full event order with large spacelike antichains. A global process with multiple simultaneously available subevents is not prohibited.

## 2. Comparison with covariant Minkowski causal sets: explicit missing branching scale

A distinct, established causal-set route to Lorentz invariant discreteness uses Poisson sprinkling. Bombelli, Henson and Sorkin proved there is no intrinsic finite-valency graph assignment to a Minkowski sprinkling consistent with exact Lorentz invariance ([arXiv:gr-qc/0605006](https://arxiv.org/abs/gr-qc/0605006)); the Poisson void formula for links appears in [Bombelli's thesis, §2.5](https://www.physics.olemiss.edu/~luca/Papers/Bombelli_1987_PhD.pdf). These are prior results. Our new application is the comparison to binary exchange histories, a finite-scale link expectation and resource lower bound for an exchange-only representation.

Take a d-dimensional flat Alexandrov diamond with proper time T between its two tips, sprinkle its **interior** with Poisson mean lambda, and add the past tip as a distinguished event. Let L be the number of future Hasse covers of that tip (not mere causal descendants). In null radial coordinates u=t-r, v=t+r, scale T=1. The diamond has 0<=u<=v<=1. Its volume element is const (v-u)^(d-2) du dv and the interval between the tip and x has volume fraction (uv)^(d/2). A sprinkled point x is a tip link iff that interval is empty. Normalizing by diamond volume and applying the Poisson expectation formula gives

    E L = d(d-1) lambda int_0^1 dv int_0^v du (v-u)^(d-2) exp[-lambda (uv)^(d/2)]
        = (d-1) int_0^1 ds (1-s)^(d-2) [1-exp(-lambda s^(d/2))] / s^(d/2)

where s=u/v and the inner v integral is elementary.

For d=2 this is exactly log(lambda)+EulerGamma+E1(lambda). For d>2, substituting y=lambda*s^(d/2) and dominated convergence gives

    E L ~ [2(d-1)/(d-2)] Gamma(2/d) lambda^(1-2/d).

In 3+1 dimensions the coefficient is 3 sqrt(pi). At mean N=10^4 the exact average is 502.3469 (asymptote 531.7362); at N=10^6 it is 5274.1807 (asymptote 5317.3616). Numerical alternate-variable quadratures agree over d=2,3,4,5 and 6 density scales. 654 independent Poisson realizations in three dimensions d=2,3,4 were evaluated by sorting events in time and checking only already discovered minimal events; all estimate errors lie within the stored six-standard-error controls. For the 3+1 test at lambda=20000, eight realizations have mean 693.375 and minimum 582 links, theoretical mean 720.528. They also have mean verified antichain lower bound 178.875.

This incompatibility is not just an expectation dominated by rare events. In d>2, put u=lambda^(-2/d)*a while v remains unscaled. After the corresponding intensity rescaling the link integral is dominated by v^(d-2) exp[-(av)^(d/2)], integrable since its a integral is const/v. For the factorial second moment, the probability that two candidate points are both root links is zero when comparable, otherwise exp[-rho Vol(I_x union I_y)]. The bound Vol(union)>= (Vol(I_x)+Vol(I_y))/2 supplies an integrable product dominating function. For fixed positive v_x,v_y, finite a_x,a_y and distinct angular directions, the candidates approach different null rays and become spacelike. For any z in both tip intervals, the Minkowski inner products x.z<=x^2 and y.z<=y^2 follow from x-z and y-z causal and z^2<=min(x^2,y^2). Consequently t_z-n_x.r_z and t_z-n_y.r_z are O(lambda^(-2/d)), so (2-|n_x+n_y|)t_z is O(lambda^(-2/d)). The intersection volume is O(lambda^-2) and the overlap void exponent vanishes. Distinct angular directions hold almost everywhere for d>2. Dominated convergence now gives E[L(L-1)]/(E L)^2 -> 1; relative variance vanishes. In d=2 the two null coordinates independently uniformly fill a square; conditioned on point count n, tip links are successive record minima after sorting one coordinate, independent Bernoulli record indicators of probabilities 1/j, with mean H_n and variance<=H_n. Thus L/E L ->1 in probability in all d>=2.

The width obstruction is independent. In a compact spatial cube around the middle of the diamond, take time band thickness delta=lambda^(-1/d). Use many spatial boxes of side delta separated by gaps 2delta, all in that band. Points from different boxes are spacelike separated. Each box has fixed expected occupancy and independent Poisson filling, while their number grows as lambda^((d-1)/d). With probability tending to one, picking one point per occupied box gives an antichain of at least c_d lambda^((d-1)/d), c_d>0. Thus B fixed blanks do not suffice for this benchmark.

**Result:** The two-factor Hasse order cannot be directly identified with faithfully Poisson sampled Lorentzian spacetime order. This is a conditional obstruction for *uncoarse-grained event identification*, not a theorem against emergent approximate Lorentz cones on regular circuits, non-Poisson limits, or causal order obtained by hiding events.

## 3. Constructive escape: any finite causet embeds in binary exchange chronology

The above obstruction actually suggests a remedy. Given an arbitrary finite poset P, obtain its Hasse DAG. For every vertex with incoming degree k>2 route its inputs through a binary merge chain of k-2 helper vertices, and for outgoing degree k>2 route them through a binary split chain of k-2 helpers. Retain the original vertex between its two trees. All resulting vertices have in/out-degree <=2, and the induced order on the original vertices is exactly P: every original Hasse edge lifts to a directed path and no other original comparability is introduced.

In a topological order, at each expanded DAG vertex assign each incoming edge its existing persistent track label; add fresh private tracks until there are two, then assign them injectively to outgoing edges. A track is a nonbranching path by construction. Each vertex can now be realized as an elementary exchange between two distinct factor labels. Consecutive occurrences on a label are precisely the corresponding DAG arcs. Their dependency closure is exactly the expanded DAG. **Every finite poset is therefore an induced subset of a two-factor exchange causal order.**

Constructive upper helper budget:

    H_upper = sum_v [(indegree_Hasse(v)-2)_+ + (outdegree_Hasse(v)-2)_+].

A lower bound applies even to more efficient encodings: if an original root has L original future Hasse covers, every cover must be reached by a path containing only unretained intermediates. Choose one path per cover. The union of paths contains I internal vertices (root and unretained nodes) and L leaves. Each reachable non-root has at least one incoming arc and internal vertices have out-degree <=2. Counting arcs gives I+L-1<=2I, hence at least L-2 hidden events. By time reversal the same bound holds for incoming covers. Contracting a bounded-size block instead of deleting helper events also has at most twice its size many outgoing arcs, since every original outgoing arc crosses from a constituent binary event. Thus bounded fixed local blocking does not repair growing valency.

`causal_repair.py` verifies all 1098 forward DAGs on 2..5 labeled elements, 128 random DAG cases and 27 random flat-diamond cases with 50,100,300 sprinkled points plus tips. It checks equality of all original order relations, equality of entire expanded order to actual pair-event closure, and the exact helper formula. In the largest d=4 case, 302 observed events required 4,799 auxiliaries in this explicit construction (5,101 total, 2,496 factor tracks), 63 maximal Hasse degree and width 139. Other d=4 cases have maximal Hasse degree 76 and 83. These are constructive costs, not proven minima; the root/max-degree lower bound is much looser. The compiler uses the **given** target poset and fresh tracks, not an autonomous law deriving spacetime. A genuine TOE must explain why selected records, rather than every exchange, constitute observable spacetime; observed-volume count and microscopic clock cost then differ.

## 4. Why anonymous all-pair exchange does not yield extended space

A completely anonymous memoryless selection rule on N otherwise indistinguishable factors has to choose unordered pairs uniformly under permutation symmetry. For a single initial causal-support record, the probability one exchange enlarges the reachable factor set from size k to k+1 is

    p_k = k(N-k)/binomial(N,2).

Waiting times for successive enlargements are independent geometric random variables by the iid selection law and symmetry. Hence

    E[T_cover] = (N-1) H_(N-1),

for all N factors, and per sweep of N/2 exchanges the cover time is ~2 log N, not a three-dimensional power-law causal crossing time. The exact variance is sum(1-p_k)/p_k^2 = O(N^2), so relative fluctuations in the sweep count vanish as 1/log N. Here support is formal chronological reachability (not a claim about physical pulse amplitudes or chaotic scrambling). Six graph-free sizes 32..32768 were tested against 128 draws of the exact hitting time distribution. At N=32768 the mean full cover is 21.948 sweeps; sample mean agrees. See [Brown and Fawzi, Scrambling speed of random quantum circuits](https://arxiv.org/abs/1210.6644) for a related but physically different quantum scrambling result.

The previous all-pair current optimization produced an acoustic-gap obstruction. This independent proof shows the causal problem already exists before assigning exchange energy or oscillator Hamiltonians.

## 5. Why finite endpoint clocks cannot select local space; the relational repair is not free

Assume each factor carries one of K finite record states x_i. Eligibility is an anonymous symmetric function only of the two endpoint values f(x_i,x_j), without a separate relation record or label. The graph is a blow-up of a K-type graph: all members of a class have identical connections to every other class. If the graph is connected and at least two types occur, each occupied type connects to another, so its multiplicity is <= maximum degree Delta, and N<=K Delta. If just one type occurs the connected graph is complete, N<=Delta+1. Distinct occupied types are at distance <=K-1, and any distinct same-type vertices are at distance <=2; all graphs have diameter <=max(K-1,2). The 2,048 connected three-type cases (all binary symmetric rules, all multiplicities 1..4) passed. Thus fixed K cannot program unbounded finite-degree extended graphs; local reduced states/clock values alone are not enough in this model. Continuous distinguishable variables, time-history memory, persistent site labels and multilateral relational dependence are not covered by this finite-class theorem.

A genuine relational encoding bypasses that combinatorial bound without increasing local Hilbert space with N. Give each degree-Delta site Delta qubit ports, and join ports via unknown Bell-pair matching. Every site has the **same** maximally mixed local state, but the two-site mutual information is exactly 2m_ij bits for m_ij Bell links between i,j. Quantum correlations carry the graph, with no separate coordinate. This is a state encoding of a supplied unknown graph, not its selection, and mutual information is not an autonomous linear gate law. At one port pair the edge state is a pure Bell state versus I_4/4 for nonedges. They have trace distance 3/4, equal-prior optimum error 1/8, and k-copy error 4^-k/2. No finite-copy exact discriminator exists. This is a more precise reason than just "measurement disturbs" for why the relational oracle remains a modeling choice.

### Exact graph-conditioned unitary programming is impossible with these nonorthogonal programs

There is an even stronger version independent of local readout access. For a perfect matching M on N even qudit ports, define the normalized positive Bell product |P_M>. Overlay M and M'; their multigraph is a union of c even cycles (doubled common edges count as cycles). Contraction of the amplitude constraints gives

    <P_M|P_M'> = d^(c-N/2).

Every pair has nonzero overlap. A single four-port reconnection gives overlap 1/d regardless of the remaining graph size. The ordinary state contains an analog geometry but not an orthogonally addressable program.

Now require a single fixed unitary processor, independently of the input graph, to enact a selected graph's unitary U_M on every arbitrary input matter state with pure output (allow the auxiliary/geometry state to change). Linearity forces the returned program/environment to be independent of the matter input. Thus preservation of inner products implies

    <P_M|P_M'> <psi|phi> = <P'_M|P'_{M'}> <psi| U_M^* U_{M'} |phi>

for all matter inputs. If the two target gates differ other than global phase, the program states must be orthogonal. This is the established [Nielsen–Chuang no-programming theorem](https://arxiv.org/abs/quant-ph/9703032); its application to geometric Bell matching and the following quantitative bound are our explicit TOE comparator.

Take U_M to exchange each matched pair's matter data synchronously. Any distinct matching sends a one-hot test input to two different orthogonal outputs by choosing a slot with different partner. The trace distance of actual output states is bounded by input program distinguishability sqrt(1-s^2) where s is program overlap, by contractivity under channels. If both actual matter outputs are within epsilon trace distance of their exact targets, the triangle inequality gives

    epsilon >= (1 - sqrt(1-s^2))/2.

For a single local reconnection this is >= .0669873 at d=2 and >= .0285955 at d=3, independent of total graph size. Replicas reduce s but consume program resources. Moreover exact orthogonal programming of all labeled matchings requires Hilbert-space dimension >=(N-1)!!, i.e. ~N log2(N)/2 classical record bits, or ~log2(N)/2 per port; at N=1024 the lower bound is 4382 qubits in total. This does not apply if relabel-equivalent programs are physically indistinguishable on the tested data, if only a restricted matter code is required to evolve, if interactions leave matter entangled with geometry rather than a pure unitary channel, or if programmable dynamics is approximate or heralded.

`relational_program.py` directly constructs both qubit and qutrit product amplitude arrays and verifies all 5,676 match-pair overlaps up to eight ports, orthogonal witness inputs for different swaps, rewire counts, and the capacity table. Maximum overlap residual 1.11e-16. The Gram of 105 eight-qubit-port matching states has numerical rank 35; the number of matchings is not the number of independent quantum programs.

## Scope and next research direction

The new evidence singles out two missing interfaces: (a) **record formation/coarse graining** (derive which binary events survive as observable causal geometry, with hidden resource scaling); (b) **geometry-to-dynamics** (convert relational quantum records into autonomously valid, but necessarily nonideal or matter-entangling, control). This is not another proposed discrete manifold with independently supplied metric and clock. The structural no-gos have an explicit repair and resource costs. They do not yet derive universal gravity, actual 3+1 dimension, or a new physical prediction beyond these model conditions. Candidate next steps include a coherent history-selective coarse-graining on actual native exchange networks; a clock law that dynamically nucleates additional independent blank carriers, constrained by measured antichain capacity; and intrinsically quantum geometry-controlled transport in which matter–geometry entanglement is essential rather than suppressed to emulate a classical programmable gate.

Replay with NumPy and SciPy:
```
python causal_foundation.py
python causal_repair.py
python relational_program.py
```
All three ran successfully. The second imports helper functions from the first; all code otherwise self-contained and no external data or repository dependencies.
