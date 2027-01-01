# A covariant observable clock is not obtained by merely hiding exchange events

2027-01-01. This pass extends the independent `causal_holonomy` and `causal_foundation` work now in Life 0.199. The latter proved that any finite observable causal set can be compiled as an induced subset of binary exchange history by inserting unobserved helper events. This packet attacks a different question: does autonomous event *growth* and record selection produce physically consistent observed order? It does not assume any target graph, metric, spacetime dimension or externally compiled routing. Reviewed master f095dd28 (Pass 13200 reservation), 01fc13ae (Life 0.199), 35dca1ef (new matter/proton calculations) and prior 02f92615 (moving blank). The matter and Cartan constructions ask distinct questions.

## 1. Discrete general covariance with a geometry-free birth rule

Classical Sequential Growth (CSG) of Rideout and Sorkin [Phys. Rev. D 61, 024002 (2000), arXiv:gr-qc/9904062](https://arxiv.org/abs/gr-qc/9904062) is an established geometry-free stochastic comparator, not our new law. Choose nonnegative coefficients t_k, t_0=1. At stage n, sample a subset S of old vertices with weight t_|S|, independently of the previous order except that the newly born event's past includes all ancestors of selected vertices. The normalization is

    Z_n = sum_{k=0}^n binom(n,k) t_k.

For a specified downset with v elements and m maximal elements, the transition probability is lambda(v,m)/Z_n, where

    lambda(v,m)=sum_{k=m}^v binom(v-m,k-m) t_k.

This follows by summing over precisely the subsets containing every maximal member of the downset. Hence the probability of one naturally labeled finite causal set is the product of lambda(v_x,m_x) over all vertices x, divided by the common product of Z_n. Both numerator and denominator are invariant under changing the natural birth labeling of the same causal order. This is the sense of *discrete general covariance* used here; it does not establish physical continuum Lorentz invariance. Bell causality relates ratios for competing transitions by their precursor sets.

If any t_r>0 for r>=1, the literal binary exchange bound on **future** Hasse degrees cannot hold in this model. Start with r incomparable past events (nonzero chance because t_0>0). Arbitrarily many subsequent births can choose that same r-element antichain precursor, giving each of the original r vertices arbitrarily many incomparable children. Each finite sequence has positive probability. Enforcing a fixed cap by rejecting births once two children already exist does not satisfy the ordinary precursor-only Bell-causality ratio: adding/removing children unrelated to the proposed new event changes whether that same ancestor precursor is available, while a birth with empty precursor remains allowed. This is the first indication that physical observable order must have a hidden genealogy or additional dynamical state beyond a memoryless binary-event causal set. No claim that CSG is uniquely required of an actual TOE.

## 2. General obstruction: independent uniform deletion does not preserve inherited discrete covariance

Suppose a covariant microscopic growth process produces N events. Choose uniformly a subset of m retained events (equivalently independent retention conditioned on that count) and restrict the order, giving the retained events their inherited chronological labels 0..m-1. One might expect that hiding microscopic helpers preserves CSG covariance. In fact:

**Every nontrivial CSG with t_0>0 fails inherited natural-label covariance under at least one such deletion test.**

### Minimal polynomial certificate

With t_0=1, put a=t_1, b=t_2, c=t_3>=0 and N=4, m=3. Consider the same unlabeled order (a two-element chain and a singleton) with three natural labelings:

- A: only relation 0<2.
- B: only relation 1<2.
- C: only relation 0<1.

Enumerating the four possible deletion locations and all microscopic precursor choices gives exactly

    P(A)-P(B) = a(a+b)/(4 Z),
    P(B)-P(C) = (b-a^2)/(4 Z),
    Z=(1+a)(1+2a+b)(1+3a+3b+c).

The polynomial enumerator in `csg_covariance.py` checks both identities over symbolic variables. For nonnegative coefficients differences vanish simultaneously only if a=b=0, regardless of c. This alone rules out every nontrivial binary-precursor CSG.

For the simplest t=(1,1) forest law, A probability is 1/6 and B is 5/32, despite exact covariance of the microscopic process.

### All first-nonzero arities

Suppose the first nonzero t_r=a is r>=2 (all t_1..t_(r-1)=0), t_(r+1)=b. Take N=r+2, delete one event. Before the last two births there are r mutually incomparable events. Only those last two births can be nontrivial. The first has possible choice weights 1,a; the second has normalized denominator 1+(r+1)a+b. Let the observable order consist of a single maximal point above r-1 mutually incomparable ancestors and one isolated spectator. Compare two natural orders of these same retained vertices.

A: maximal point is last with the isolated point at any specified earlier position. This can occur from an empty penultimate birth then final birth selecting r of its r+1 predecessors, deleting one selected predecessor. For a specified isolated position, the original isolated label can be that position or one higher, totaling r+1 deletion/choice pairs, each of weight a.

C: maximal is second-last with isolated final birth. This requires penultimate birth choosing all r predecessors, final birth empty, then deletion of one of the r selected predecessors, total r choices each weight a.

Both nontrivial births together cannot yield the required order: deleting one high vertex leaves at least r predecessors of the other (too many), while deleting a low vertex leaves both nontrivial high vertices. Thus

    P(A)-P(C)=a/[(r+2)(1+a)(1+(r+1)a+b)] > 0.

The code checks r=2..15. For r=1 the preceding four-to-three polynomial already proves failure. This establishes the theorem for every nontrivial CSG with positive t_0, regardless of higher coefficients, not only finite arity. Pure antichain CSG is the trivial exception. Special sequential growth epochs with t_0=0 are not covered.

**Nuance:** Unlabeled induced orders are well-defined and invariant under permutations of the retained labels as abstract structures. The failed property is equality of probabilities of their *inherited chronological natural labelings*. Since birth labels are gauge in CSG, physically one may choose new labels after retention. That does not mean the abstract thinned causal order violates coordinate invariance. The next result addresses precisely this possible repair.

## 3. Neither natural relabeling nor retention in a continuing stream repairs projective consistency

### Fixed microscopic horizon

Uniformize the probabilities of all distinct naturally labeled versions of each retained unlabeled order (erase inherited chronology and choose a fresh natural labeling uniformly). These marginals have discrete covariance by construction. But if all m are to arise from one observed sequential growth process, their labeled prefix marginals must be consistent under deleting the last birth. Uniform event subset restriction is not such a prefix.

Example t=(1,1), N=4. Uniformly retained two-event order has chain probability 29/72. In the relabeled three-retained ensemble, the chain probability for its first two labeled events is 131/288, discrepancy 5/96. Therefore the per-count relabeling does not define a family of consistent observed sequential-growth cylinder probabilities.

Thirty exact microscopic/retention cases from five sets of coefficients and horizons 4,5,6 were checked. All 145,265 microscopic incomparable-swap covariance comparisons pass; the thinned ensembles have 3,022 nonzero corresponding differences. After natural label averaging these become equal, but prefix discrepancies remain in the stored examples. This count includes repetitions of micro-horizon checks across multiple retention sizes.

### Actual ongoing retained clock (no fixed-horizon artifact)

A stronger proof uses t=(1,1), the random recursive forest: at each birth choose uniformly either no parent or one previous event. Adjoining a permanent synthetic root makes it the usual uniform recursive tree. Index microscopic births i=0,1,... (synthetic root excluded). Independently retain each event with fixed probability p. Read the first three retained arrivals at indices i<j<k; the initial waiting i and gaps are independent geometric variables (initial starts at 0). Conditional on these actual indices, derive exact probabilities for A,B,C defined above.

The subtree of descendants of i, including i, evolves as a Pólya urn: start one red and i+1 other vertices, total i+2. Just before j is born let S red vertices among J=j+1. The normalized first and rising second moments are

    E S = J/(i+2),
    E S(S+1)=2J(J+1)/[(i+2)(i+3)].

They follow by conditioning on each Bernoulli red increment or standard Pólya urn moments. At time j, probability j is outside that subtree is 1-S/J. Conditional on that outcome the later k has probability S/(J+1) of joining the subtree (normalized red count martingale). If i,j are incomparable they cannot both be ancestors of k in a tree. Thus

    P(A)= E[(1-S/J)S/(J+1)] = (i+1)/[(i+2)(i+3)],
    P(B)= E[(1-S/J)]/(j+2) = (i+1)/[(i+2)(j+2)].

Consequently P(A)>=P(B), strictly whenever j-i>1. Every retention p<1 has positive probability of that gap, giving a **strict inherited covariance violation in the actual ongoing retained stream**. It is not due to finite sampling horizon. All 20 triples of a six-event exact growth census check these formulas. At p=.1 the resulting A and B probabilities are .10052724 and .05550708; at p=.5 .15888308 and .13325262.

Even re-uniformizing natural labels separately at each retained count fails to define one sequential process for the stream. The third labeling C probability (only i<j) equals A: E red growth gives P(i<j,i<k)=2/[(i+2)(i+3)]; subtracting from P(i<j)=1/(i+2) proves C=A. The only other nontrivial three-point types in a tree are V (one common ancestor of two incomparable events) and full chain; both always have comparable first two events after natural labeling. Hence uniformly relabeling the chain+singleton class changes the probability of a chain in the first-two prefix by

    Delta_prefix = (B-A)/3 < 0

in expectation for p<1. At p=.5 it is -.008543486. Yet the actual two-retained rule does not have this change. Thus no consistent observed sequential process has these independently re-gauged finite-dimensional birth laws. This is not a ban on any non-Markovian coarse-grained dynamics, conditional distributions on additional hidden records, or defining a different observed causal-growth measure. It exactly identifies a missing interface: a new observation/clock law must be supplied, not merely hiding helpers from a covariant microscopic birth law.

## 4. Independent retention of literal binary exchanges has a universal branching threshold

For a binary event order, every retained Hasse cover of a retained root must be reached by a path whose internal vertices are hidden. Explore the two outgoing branches, stopping on first retained successors; the actual retained covers form a subset of this explored frontier (alternative paths through retained intermediates can remove candidates). If independent retention probability is p, this exploration is stochastically dominated by a full binary tree which expands a node with probability 1-p and terminates it if retained. For an arbitrary microscopic DAG, expose the retention coin only on first encountering a vertex, discarding duplicate encounters; supplement missing outgoing branches with independent ideal-tree vertices. The resulting ideal tree dominates distinct terminal nodes. This requires the hidden/retained labels to be independent of DAG and of each other.

The single-branch probability generating function on an infinite complete binary tree is

    F(z)=p z +(1-p) F(z)^2
        =[1-sqrt(1-4p(1-p)z)]/[2(1-p)],

the minimal nonnegative solution. The root is retained and has two child branches, giving G(z)=F(z)^2. For integer L>=2:

    P(number of terminal retained covers=L)=Catalan_(L-1) p^L (1-p)^(L-2).

This is a proper distribution for p>=1/2, sub-probability below 1/2 (survival of infinitely many hidden nodes and terminal leaves). Its exact finite mass when p<1/2 is (p/(1-p))^2. At p>.5 mean L=2p/(2p-1). At p=.5, almost surely finite but tail is O(L^-1/2), divergent mean. For p>=.5 the critical tree stochastically dominates the frontier: coupling the same uniforms, earlier termination replaces a subtree with one leaf, never increasing leaves; the critical tree becomes extinct almost surely.

For finite depth h expected leaf count is 2p sum_{j=0}^{h-1}(2(1-p))^j. At p=.5 it scales only linearly in depth; tree itself is only a saturating extremal architecture, not a spatial manifold. The 30 finite PGF tests, six exact Catalan controls and 18 coalescing diamond-DAG Monte Carlo controls in `retention.py` pass; coalescence can dramatically reduce even supercritical tree frontiers.

A stronger necessity independent of threshold: if p>=p0>0, probability at least p0^2 that every immediate outgoing neighbor of a retained root is retained, giving at most two retained covers. The previous packet established that covariant Poisson sampling in d>=2 has diverging root valency in probability (e.g. 3 sqrt(pi lambda) asymptotic in d=4). Thus to approximate that benchmark via independent retention of binary exchange events, **retention density must tend to zero**: p_lambda ->0. A positive fixed retention fraction cannot suffice, even below the branching threshold. Observable spacetime volume would then be a vanishing fraction of primitive exchange count, again requiring a new relational time calibration. Correlated, history-dependent selection can evade this particular necessity, and regular non-Poisson continuum limits are not excluded.

## 5. Even covariant geometry-free finite-arity birth is not a positive fixed-dimension global cone

Let t_k=0 for k>K, K fixed. The actual selected subsets have at most K uniformly chosen parents; their cardinality distribution depends on birth count, not geometry. Each new event chooses independently of past subset choices. For old event i<n (index one-based), the probability of a specific ancestral path from n to i is bounded by product over the source indices j of K/(j-1). Summing over subsets of intermediate indices gives

    P(i is ancestor of n) <= min(1, K/(n-1) product_(l=i)^(n-2) (1+K/l)).
    
For K>=2, the uncapped term is at most C_K n^(K-1)/i^K. Split the sum at m=ceil(n^(1-1/K)); early terms contribute at most m and later terms O(n^(K-1) m^(1-K))=O(n^(1-1/K)). For K=1 the product telescopes to give 1/i, and expected ancestry O(log n). Consequently expected comparable-pair count is O(n^(2-1/K)) (O(n log n) at K=1), and global ordering fraction tends to zero in probability by Markov's inequality. The finite-arity bound is independent of detailed nonnegative coefficients.

For a Poisson-sampled Alexandrov diamond, the ordering fraction approaches Gamma(d+1)Gamma(d/2)/(2 Gamma(3d/2)), a positive constant at any fixed dimension d. So this particular geometry-free growth cannot be identified with a single growing-density fixed-dimensional *global diamond*. It may model a growing cosmological region with different aspect ratio, and the vanishing global ordering fraction alone does not rule out local Lorentzian manifoldlike behavior. Indeed a tree's internal intervals are chains while its global fraction goes to zero: global and local notions of dimension must not be conflated. We include actual interval-only statistics (excluding endpoints) as exploratory controls, not proof of local dimension.

`growth_dimension.py` samples general covariance-preserving uniform precursor laws t_0=...=t_K=1 for K=1,2,3,4,8, n=256..16384 and eight replicates; stores global ordering fraction, order-fraction dimension comparators, height, late ancestry and sizable actual intervals. For K=2 the global ordering fraction falls from .156334 at n=256 to .0214865 at n=16384; the actual interval-only comparator moves from d=1.908 to d=2.897, not a fixed three-dimensional spatial law. For K=3 the global fraction falls from .299261 to .0756148 and the actual interval comparator from 1.882 to 2.853. These finite drifts do not establish their local interval asymptote. The independent path bound is evaluated through n=32768. The readout uses the Myrheim-Meyer flat-diamond formula, not automatically a physical dimension for arbitrary growing orders. Prior context: [Janson, The number of descendants in a random directed acyclic graph](https://doi.org/10.1002/rsa.21195) gives rigorous asymptotic distributions for fixed-parent random recursive DAGs; our simple bound is only an elementary comparator extending to variable bounded parent count.

## Conclusion

We have eliminated a tempting unification shortcut without assuming a geometry at all. An unobserved binary exchange compiler certainly *can* represent any observed finite causal order, but stochastic coarse graining does not automatically inherit its microscopic discrete covariance, cylinder consistency, or continuum branching scale. Finite arity plus no geometry also fails the global flat-diamond check. The next substantive question is whether a genuinely correlated record-selection/relational clock law can restore observable covariant growth while remaining implementable by autonomous reversible exchanges; the geometry and the selection law cannot simply be declared equivalent. No claim that a tested stochastic measure is a unitary quantum growth dynamics, a gravitational theory, a selection of 3+1 dimension or the actual cosmological arrow.

Replay:
```
python csg_covariance.py
python retention.py
python growth_dimension.py
```
All three modules ran successfully. They use only Python, NumPy/SciPy/SymPy, no external data.
