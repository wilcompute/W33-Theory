# Autonomous ancestry clocks, q-Pascal delays and nonconvex binary coarse graining

2027-01-01, following Life 0.200 (1d58da4a, source 15cbb6ef). The previous history_law_20270101/geometry packet proved that independent uniform deletion of nontrivial classical sequential growth (CSG) fails inherited natural-label covariance, and per-count relabeling can fail prefix consistency. Its causal_foundation predecessor proved that every finite poset can be encoded in pair-event chronology by an offline binary helper compiler; direct bounded-valency Hasse order cannot equal a Poisson-sprinkled Lorentzian causal order. Here we derive online, correlated alternatives and their limits. Distinct from the previous Fano compiler or graph-spectrum work. No target geometric graph is input. A stochastic selection law, a distinguished seed for some controls, and fresh-track allocation for the online encoding are still supplied.

## 1. Exact hereditary observable clock

Classical sequential growth ([Rideout and Sorkin](https://arxiv.org/abs/gr-qc/9904062)) supplies the geometry-free comparator. At stage n choose subset S of past events with relative weight t_|S|, t_k>=0, t0>0; the newborn's past is the downclosure of S. Let Z_m(t)=sum_k binom(m,k)t_k.

Mark a newborn observable iff all selected parents are observable; if S is empty, accept a root with probability alpha in (0,1]. An observable event has only observable ancestors by induction. At stage n with m visible events the accepted subsets have weights

    t'_0=alpha t0; t'_k=t_k (k>0).

The probability a visible birth occurs is Z_m(t')/Z_n(t). Conditional on acceptance its subset rule is exactly CSG t', independent of hidden order/count and previous rejected ticks. Count changes are independent of visible precursor-shape choices. Unlike iid deletion the visible order has exactly the prefix-consistent CSG form, conditional on the chosen number of successful births (or a fixed flag history). The process may terminate when its next-success hazard is summable; not a claim of guaranteed infinitely many successes. No geometric target occurs in this filter.

## 2. Ongoing descendant clock and spectator rigidity

An alternative starts with an observable seed and marks every birth iff S contains an observable parent. The visible set is the seed's causal future. Every hidden event has no visible ancestor; thus selecting visible subset A of size k>=1 adds precisely its visible downclosure, whatever hidden parents are also selected. At stage n=m+h the effective visible subset weights are

    w_k(h)=sum_(j=0)^h binom(h,j) t_(k+j), k>=1.

The binomial transform is related to established renormalization of CSG through posts/breaks ([Martin et al.](https://arxiv.org/abs/gr-qc/0009063), [review](https://arxiv.org/abs/1903.11544)); here the projection selects a seed's future, not a global post.

Rigidity: require the conditional observable subset rule independent of hidden count h for every m and h, with at least one possible nonempty observed choice. Already h=1 versus h=0 makes t_k+t_(k+1)=c t_k for all k>=1. Hence t1>0 and t_k=t1 q0^(k-1) for k>=1, q0>=0 (q0=0 gives the one-parent boundary). If t1=0 the recurrence forces every higher term zero, so no nonempty birth. Conversely the geometric sequence gives w_k(h)=(1+q0)^h t_k for all h. t0 is unrestricted. This characterizes spectator-independent subset sampling *for this filter*, not all possible coarse-graining laws.

For ordinary transitive percolation t_k=t^k including t0=1, each past vertex is independently chosen with p=t/(1+t), q=1-p. Visibility probability 1-q^m at visible population m. Conditional visible subset is independent Bernoulli-p selection conditioned on nonempty: exact originary transitive percolation. Its inherited visible birth sequence is covariant and prefix consistent (conditional on the seed root), and infinitely many visible births occur almost surely since next-event hazard >=p. For one-parent CSG t0>0,t1>0, visible choices are uniform existing visible parent and the next-event hazard is harmonic in the micro count, also guaranteeing continuing growth.

correlated_clock.py independently enumerates exact full labeled micro orders AND flag schedules at N=4,5,6, compares every complete visibility pattern's conditional induced law to a separately computed visible CSG. All hereditary AND, geometric OR and one-parent OR controls agree exactly; nongeometric two-parent OR negative control fails. Total 504 flag-conditioned comparisons across 18 configurations.

## 3. q-Pascal clock derived from correlated ancestry rather than iid losses

For transitive-percolation descendant filter the hidden failure count F_m before next visible birth at visible population m is geometric minus one:

    P(F_m=h)=(1-q^m) q^(m h), h>=0.

Waits are independent of each other AND independent of the actual successful visible precursor history, since hazard depends only on m and conditional successful choice is independent of hidden past. Starting with one visible seed, wait for M more visible births. H=sum_(m=1)^M F_m satisfies

    E z^H = product_(m=1)^M [(1-q^m)/(1-z q^m)] = (q;q)_M/(zq;q)_M.
    P(H=h) = (q;q)_M q^h [M+h-1 choose h]_q.

The second is the elementary finite q-binomial identity: expand the geometric product or use Gaussian recursion [n choose k]_q=[n-1 choose k-1]_q+q^k[n-1 choose k]_q, with edge values 1. Here (a;q)_M=product_(j=0)^(M-1)(1-a q^j). This is a new q-Pascal connection for the project's observable clock, deriving the Gaussian binomial coefficient from ancestry-conditioned microscopic delay histories.

    E H=sum_(m=1)^M q^m/(1-q^m),
    Var H=sum_(m=1)^M q^m/(1-q^m)^2.

For fixed 0<q<1 both converge. Hidden births after seed are almost surely finite, and infinite-delay distribution P(H=h)=(q;q)_inf q^h/(q;q)_h. The hidden delay is a finite random offset, not macroscopic time dilation; retention density tends one. Complementary filter accepting all events with no ancestor in a distinguished rejected seed's future has the same formula for finite surviving accepted population after one rejected seed exists. Neither supplies sparse visible density at fixed p. Exact rational coefficient multiplication checks all 930 stored q-binomial coefficients (six q values and five M values). 4096 delay simulations per configuration agree with exact means.

## 4. Multiple autonomous color clocks and their destruction by higher-parent mixing

For the random recursive forest t=(theta,1), assign spontaneous roots independently a color i with probabilities alpha_i>0, sum alpha=1. Each one-parent child inherits parent's color. If R_i current count of color i,

    P(next color i)=(R_i+theta alpha_i)/(n+theta).

This is exactly a multicolor Polya urn. Conditional on color, choose root with weight theta alpha_i or any existing parent of that color with weight 1. Its own observable growth is CSG t^(i)=(theta alpha_i,1). Full colored-history probability factorizes into count-only interleaving probability times product of within-color CSG history probabilities. Given the count interleaving, shapes are independent. Exact count law is Dirichlet-multinomial:

    P(R=r)=multinomial(n;r) product_i (theta alpha_i)_(r_i)/(theta)_n,

ordinary rising factorial notation. Relative clock counts R_i/n converge to Dirichlet(theta alpha_i) fractions, not an externally scheduled choice of which observer is fastest. They are disjoint causal components, not interacting physical local observers or proper-time rates. color_clock.py checks 8400 weighted microhistories against joint factorization, interleaving and count laws. Twelve simulated urn ensembles through N=4096, 2048 replicates, match exact fraction means and covariance.

### Fixed higher arity destroys exact separate worlds asymptotically

For any fixed t with highest supported arity K>=2 and t0,t1>0, hidden-complement count H outside a given seed's future increases with probability p_H=Z_H/Z_n (all chosen parents hidden). Let c>=t0/t1 and X_n=(H+c)/(n+c). Z_n/(n+c) is nondecreasing: expand (n+c)(Z_(n+1)-Z_n)-Z_n; k=0,1 terms ct1-t0>=0, all k>=2 nonnegative since binom(n,k)=(n-k+1)/k binom(n,k-1). Thus p_H<=X_n and X_n is a bounded supermartingale. Coupling below a linear Polya urn with ghost mass c bounds its limit strictly below one a.s. when initial visible count positive. Since Z_n is degree K, p_H=X_n^K+O(1/n) uniformly in H. Expected negative drift telescopes, so sum_n (X_n-p_H)/(n+c+1) is finite almost surely. If X_n converged to any limit strictly between zero and one the harmonic sum diverges. Hence X_n→0 a.s.

For large n, p_H<=C X_n^K. Once X_n<=epsilon, p_H<=gamma (H+c)/(n+c), gamma=C epsilon^(K-1). Choose epsilon with gamma<1-1/K. Stop the process at first subsequent exit above epsilon starting from any deterministic N. Then E(H_stopped+c)=O(n^gamma) by iterating expected increments. Markov plus Borel-Cantelli at dyadic times, extended by monotonicity, gives H_stopped=O(n^beta) a.s. for any beta>gamma. Union over N covers the event of eventual X_n<=epsilon, of probability one. Choose beta<1-1/K; sum p_H finite a.s., since p_H=O(n^(-K(1-beta))). Conditional Borel-Cantelli proves finitely many hidden births almost surely. Thus the causal future of any chosen seed contains all but finitely many events under this finite-arity law.

If higher-parent events carry the union of their parent color markers, pure-color birth probability is at most Z_R/Z_n (pure empty-root weight alpha_i t0). Conditional on two distinct colors appearing at finite time, each pure count has a positive complement and by same comparison becomes eventually finite. Later events are mixed almost surely. Any fixed finite positive higher-arity interaction thus destroys the exact independent-clocks architecture asymptotically; arbitrarily small higher arity can create long crossovers. No theorem for infinite-arity CSG or generic quantum histories claimed. finite_arity.py verifies monotonicity with 10400 rational comparisons and samples hidden and color processes through N=65536 (256 replicates). For t=(1,1,1) mean hidden complement 17.57 (median 5), density .000268; for t2=.0001 hidden fraction still .426 at finite cutoff, demonstrating long crossover. Two initially pure colors with t2=.005 have mean mixed fraction .9704 by cutoff; t2=.1 gives .9974, t2=1 gives .99934. At t2=0 it stays exactly zero.

## 5. Why exact clocks fail causal valency, and an online nonconvex escape

Hereditary downsets, descendant upsets, and one-parent forest color classes are order-convex: any intermediate between retained comparable endpoints is retained. Therefore induced Hasse arcs are exactly inherited microscopic Hasse arcs whose endpoints remain. These correlated covariant clocks cannot increase observed valency above two from a binary-event microscopic order. Correct projective clocks exist but the Lorentzian branching problem remains. Truly nonconvex projection is necessary to hide an intermediate between visible events.

The previous arbitrary-poset compiler required the entire target DAG. Here an autonomous online alternative for the supplied CSG birth rule generates underlying two-factor exchange history simultaneously with observed growth:
1. Keep one distinct persistent cursor factor per observable event. Draw a subset S of prior cursors with CSG weight t_|S|.
2. For each selected cursor perform a hidden pair-event touching cursor and fresh client factor. Keep the cursor available for subsequent requests and route client separately.
3. Merge all clients with k-1 hidden pair-events for k>=1 (reuse one, retire others), then one observable pair-event with a fresh cursor. For k=0 touch two fresh factors and keep one as cursor.

Cursor invariant: each existing cursor's visible past is exactly its issuing event plus ancestors; hidden requests add only hidden events and fresh clients, never feedback from a prior child. Merging client histories unions chosen parents' visible ancestry. Thus observed order exactly equals the CSG closure, with microscopic Hasse degrees <=2, without knowledge of any future poset. Reusing a cursor enables unbounded logical fanout via successive hidden split events separated from past child branches. This is causal dependency only: SWAP cannot copy arbitrary unknown data into both factors (ordinary no-cloning), and a causal event touching two records is not an identical quantum copy. Fresh factor allocation, cursor addressing, and subset choice are supplied mechanisms. This does not establish physical locality or unitary quantum growth.

For k>0, cost is k splits + (k-1) merges + 1 visible event =2k; k=0 costs 1. Finite K gives finite cost per observable birth <=2K (constant-density possible due to correlated, not iid selection). Geometric transitive percolation has E k=pn, P(k=0)=(1-p)^n, so after N observed births

    E[micro-events] = p N(N-1)+[1-(1-p)^N]/p.

N/E[micro-events]=O(1/N): vanishing observed density now derives from the supplied selection law and causal proxy allocation, not imposed iid thinning. This explicitly realizes a nonconvex online projection with covariant observed growth, while no physical 3+1 manifold or derivation of t has been found. Finite arity still fails the previous global fixed-diamond ordering-fraction gate.

online_exchange.py exhaustively realizes all 1024 subset-choice histories on five births, plus 60 random CSG histories with N=64,256,512 and five coupling profiles. Every visible ancestor mask agrees with parent-set closure, every microscopic Hasse degree and exact cost checked. Not the offline Hasse compiler: uses only preceding live cursor states and next stochastic subset draw.

## Replay and scope

All four scripts ran successfully, with Python, NumPy:
    python correlated_clock.py
    python color_clock.py
    python finite_arity.py
    python online_exchange.py

No external inputs. These are conditional stochastic models, not validated quantum field theory or physical spacetime. The key progress is moving beyond the independent-deletion no-go: exact ongoing ancestry-dependent clocks, q-Pascal delay, multiple-clock factorization and its instability under interactions, plus a constructive genuinely nonconvex online causal architecture. Missing remains physical precursor/cursor eligibility and reciprocal *data* transport (not just occurrence dependencies), as well as autonomous selection of a manifoldlike observable order from microscopic exchange. No complete TOE claimed.
