# Autonomous quantum history walk, weighted exchange time, and the Fibonacci cooldown algebra

2027-01-01. Follow-up to Life v0.202 / vacuum_selection_20270101/geometry, which derived the classical q-Pascal waiting law from descendant-selected transitive percolation. This pass builds an actual reversible unitary walk, separates visible time and probe-exchange time, derives a partition thermodynamics and a conditional Rogers–Ramanujan/Fibonacci clock, and obtains a local braid algebra on its admissible memory paths. It does not claim emergent physical geometry, physical temperature, universal time or anyonic quasiparticles.

Repository reconciliation: reviewed `polar_clock_20261222`, `papers/pascal_genus_information/{POLAR_CLOCK_ADDENDUM,ALL_RANK_POLAR_ADDENDUM}.md`, the recent correlated causal clock, composition/real-reference no-go, and the latest parallel Pass13201 (e5ecb0bdecf7943642b79273488c5f2bd735c669). That pass's `analysis/toe_pass13201_ring.py` explores a rotated finite blank memory in a transposition walk: odd returns vanish, and two-place rotation on an even ring reproduces half the effective memory length. Our history tree is a distinct resource model, with fresh path storage and no finite ring recurrence before the horizon. The new clock-law/partition identities are not deductions of the parallel matter results (where charm and neutrino terms are tied, and the exceptional two-rank case is excluded by V_tb=0).

## 1. One local unitary, no stage-dependent pulse or intermediate measurement

Let T be the rooted binary tree, with a stem edge entering the root. At each internal vertex, orient the three ports as parent, left child and right child. Use the same real orthogonal matrix in all such vertices:

    C = [[0,1,0], [sqrt(q),0,-sqrt(1-q)], [sqrt(1-q),0,sqrt(q)]],  0<q<1.

Use identity scattering on one-port terminal vertices. One global update first scatters each vertex by C, then flips each directed edge to its opposite endpoint port (a permutation). U=S C_all is an exactly unitary, finite-range, time-homogeneous coined walk, including on the infinite locally finite tree. Start in the root parent port. The first column of C ensures strictly forward propagation. By induction, at exchange t the amplitude at the incoming parent port of vertex w, a binary word of length t, is

    q^(#0(w)/2) (1-q)^(#1(w)/2).

Distinct words occupy orthogonal addresses. Thus the full transcript distribution from a single final measurement is exactly an independent Bernoulli bit sequence; the unitary wave has no need to collapse or reset at intermediate ticks. The finite tree variant is exact through its specified depth, after which terminal scattering eventually reflects. Every one-step map is invertible, including outside the selected forward input sector. There is no irreversible semigroup claim.

Parse the transcript as follows, using only its prefix: begin at visible population m=1, group the next m individual probes as one candidate parent mask, and increment m iff at least one of those m bits equals one. A failed candidate repeats the same m. This parser implements the previous descendant filter's visible-parent subset choice conditional on nonemptiness; no target causal DAG or future choices are loaded. The independent marks can feed the previous online causal ancestry compiler if its fresh cursor allocation is separately supplied. The time-homogeneous walk itself stores candidate masks; it does not create a physical growing causal graph. The grouping and acceptance rule are supplied operational readout, not derived from C. Its rooted tree already encodes a preferred initial direction and exponentially many potential records; the memory resource and synchronization of the global discrete exchange layers are not generated. This explicitly distinguishes a fixed reversible quantum update from a completely autonomous physical clock without any supplied reference.

With stage m current, failure is exactly the all-zero block with weight q^m; F_m, the number of unsuccessful candidates before the next successful block, is geometric minus one. Independence follows from disjoint blocks of independent transcript bits and the stopping-time property, since each future suffix has the same product law. The waiting vector distribution is

    Pr(F_1=f_1,...,F_M=f_M) = (q;q)_M q^(sum m f_m),

where (q;q)_M=prod_(m=1)^M (1-q^m). This is a distribution of commuting history records, not interference between different recorded words.

The walk verifier uses all 16,382 physical ports of a depth-12 tree for each of four q values. All 32,760 nonzero support amplitudes match, with zero forward leakage and normalization error <=8.89e-16. It also checks the inverse on an arbitrary complex state, and independently enumerates all first-hit transcript cases through depth 16 (680 exact rational comparisons across five q values).

Background: repeated quantum interactions are an established approach ([Attal–Pautrat](https://arxiv.org/abs/math-ph/0311002)); autonomous thermodynamic clocks require separately specified work/record resources ([Erker et al.](https://arxiv.org/abs/1609.06704)). This construction does not replace either with a claimed fundamental law.

## 2. Physical probe-counted delay is a partition, not merely q-Pascal

The old observable hidden counter H=sum F_m counts failed candidate births. Each failed candidate actually consumes m probe exchanges. The new clock delay W=sum m F_m counts failed probe exchanges, so the total first-passage exchange count through M accepted candidates is

    T_M = M(M+1)/2 + W.

If additional implementation operations have fixed cost a*m+b per candidate, the excess is a W + b H, so their joint law remains useful. In the fixed walk only probe steps are counted, and readout is separate. One must not identify hidden candidate count with physical exchange time when candidate arity grows.

The joint law is

    Pr(H=h,W=w) = (q;q)_M q^w p_(M,h)(w),

where p_(M,h)(w) is the number of partitions of integer w into exactly h parts, each <=M: precisely f_m copies of part m. The corresponding generating function is

    E[x^H z^W] = prod_(m=1)^M (1-q^m)/(1-x z^m q^m).

Summing over w at fixed h reproduces the finite q-Pascal law Pr(H=h)=(q;q)_M q^h [M+h-1 choose h]_q. Summing over h gives the ordinary restricted partition law. These finite generating-function identities are classical mathematics ([DLMF 26.9](https://dlmf.nist.gov/26.9)); the new point is that ordinary partition energy/occupation arithmetic here is the microscopic *exchange-count* correction, derived from the unitary history architecture.

For fixed q<1, sum_m Pr(F_m>0)=sum_m q^m is finite; Borel–Cantelli gives almost surely finitely many failed stages. W also has finite mean at fixed q. Thus the extra cost is a finite random delay, not macroscopic time dilation. The deterministic accepted probe cost already grows quadratically in M. At infinite M the exact surviving distribution is

    Pr(W=w) = (q;q)_infty p(w) q^w,

with Euler partition function Z(q)=prod_(m>=1) (1-q^m)^(-1). This is formally the Gibbs distribution of independent oscillators with mode costs m and inverse cost parameter epsilon=-log q. It does not establish physical oscillator degrees, energy units or temperature. The failure-mode occupation numbers have a Bose-form geometric distribution because repeated failures are unrestricted, not because underlying particles were shown bosonic.

Define the Shannon entropy S of the fully distinguishable waiting-vector record (not all individual probe bits). Then

    E W = sum_m m/(exp(epsilon*m)-1),
    Var W = sum_m m^2 exp(-epsilon*m)/(1-exp(-epsilon*m))^2,
    S = log Z + epsilon E W.

The same S is the bipartite entanglement entropy of the abstract coherent waiting receipt sum_f sqrt(Pr(f)) |f>|f>, if that receipt can be prepared. Copying the orthogonal labels into a second record is not cloning an arbitrary unknown quantum payload. No locality of this compressed-receipt preparation or thermodynamic erasure cost is claimed.

As epsilon->0, ordinary integral sums give exact leading constants:

    epsilon log Z -> pi^2/6,
    epsilon^2 E W -> pi^2/6,
    epsilon^3 Var W -> pi^2/3,
    epsilon S -> pi^2/3.

Proof: the scaled sums converge to integrals of -log(1-exp(-x)), x/(exp(x)-1), and x^2 exp(-x)/(1-exp(-x))^2, respectively. All are integrable on the positive half-line; the first has integrable logarithmic behavior at zero, the others finite limits, each decays exponentially. Expand the positive geometric/log series and integrate termwise: the first two integrals equal sum_n 1/n^2, the last equals twice that sum. This is an arithmetic clock limit giving the Basel constant, not a physical derivation of pi. At epsilon=.002, the computed scaled log Z, mean, variance and entropy are 1.6368814, 1.6439342, 3.2888681 and 3.2808156, respectively.

## 3. Finite history capacity changes the ensemble, not the fundamental interaction

Condition on no stage recording more than r failures. The conditional geometric occupations become independently truncated, and the normalization is

    Z_r(q)=prod_(m>=1) (1-q^((r+1)*m))/(1-q^m).

The conditioning success probability at finite M is prod_(m=1)^M (1-q^((r+1)*m)), and the exact overflow probability is bounded above by q^(r+1)(1-q^((r+1)*M))/(1-q^(r+1)). Merely forcing acceptance at overflow instead of rejecting it changes the distribution; this is an ideal append-and-verify capacity filter, not an automatic physical law.

For r=1 the states are partitions with distinct parts, so Z_1=prod(1+q^m), equal to the odd-part partition product (Euler). For r->infty the unrestricted product returns. At fixed r,

    epsilon log Z_r -> (pi^2/6) r/(r+1),
    epsilon log Pr(no overflow) -> -pi^2/[6(r+1)].

Thus a finite capacity can turn Bose-form to Fermi-form occupation arithmetic while using the same clock probabilities, but it pays an exponentially small acceptance probability in the high-cost-entropy regime. Neither occupation law derives spin/statistics; the underlying walk is still one coherent excitation.

`partition_cost.py` independently checks 455 exact Gaussian coefficient evaluations, 1,036 joint-versus-univariate weighted count comparisons, 63 complete capped-product evaluations, 81 Euler distinct/odd coefficients, and 27 finite overflow bounds. It evaluates all asymptotic limits with controlled decaying summands (45/epsilon terms).

## 4. Cooldown memory, q-Pascal, Rogers–Ramanujan and Fibonacci paths

A further supplied capacity/eligibility rule records at most one failure per stage, and forbids failures at two consecutive stages. Accepted occupations f_i are now 0/1 strings with no adjacent ones. This is a filter on the same exchange histories, not a change to the local walk probabilities.

Define Z_M(q)=sum_(legal words f) q^(sum m f_m). The final bit gives the recurrence

    Z_M(q)=Z_(M-1)(q)+q^M Z_(M-2)(q),  Z_0=1, Z_1=1+q.

For k failures with chosen nonconsecutive locations i_1<...<i_k, subtract offsets 0,1,...,k-1. Remaining positions are arbitrary distinct elements of 1,...,M-k+1. The standard distinct-subset q-sum immediately gives

    Z_M(q)=sum_(k=0)^floor((M+1)/2) q^(k^2) [M-k+1 choose k]_q.

At q=1 exactly F_(M+2) paths are legal, and their growth ratio tends phi. This q=1 statement counts legal words; an original Bernoulli-q clock has zero success rate at q=1, so the unfiltered clock is not operating there. At M->infty with q<1 the established first Rogers–Ramanujan identity applies ([DLMF 17.2(vi)](https://dlmf.nist.gov/17.2.vi)):

    Z_infty(q)=sum_(k>=0) q^(k^2)/(q;q)_k
              =prod_(m>=1, m mod 5 in {1,4}) (1-q^m)^(-1).

The product proof of the asymptotic is just the same integral sum on two residue classes out of five:

    epsilon log Z_infty -> pi^2/15,
    epsilon log Pr(cooldown accepted) -> pi^2/15 - pi^2/6 = -pi^2/10.

The same clock combinatorics therefore relates Gaussian Pascal coefficients, the golden-ratio path recurrence and a Basel/pi coefficient; Euler's number appears only by parameterization q=exp(-epsilon), not independently derived. These are well-known identities selected here by a precise restriction on exchange histories. The clock supplies an operational interpretation of the weights; the cooldown itself is an externally supplied modeling choice and selection cost.

`cooldown.py` enumerates all legal words through 18 stages, 648 exact rational Gaussian identities for six q values, and compares independent adjacent-exclusion and residue-class partition coefficients through cost 120 (121 exact identities). At epsilon=.002 the scaled log Z is .6576501 vs pi^2/15=.6579736; the scaled log acceptance is -.9792314 vs -pi^2/10=-.9869604.

## 5. A full local braid algebra on the cooldown record basis

The preceding restriction is *exactly* the Fibonacci fusion path adjacency, if occupied memory is identified with vacuum label and blank memory with the tau label:

    A=[[1,1],[1,0]],  v=(phi,1),  A v=phi v.

This is an incidence equality, not yet an identification of physical particles. There is nevertheless a natural operator construction on these orthonormal paths, not just cardinality matching. For paths x=(x_1,...,x_n), define E_i to change only x_i, and only if both neighbors are equal a. Its matrix elements for center b->b' are sqrt(v_b v_b')/v_a, for legal adjacent b,b'. Other matrix elements vanish. These standard path Temperley–Lieb operators satisfy

    E_i^2=phi E_i,  E_i E_(i+1) E_i=E_i, [E_i,E_j]=0 if |i-j|>1.

Proof: squaring sums v_b over the adjacent choices, giving phi v_a. For the adjacent relation, take consecutive positions (a,b,a,c). In the first E_i operation the intermediate center must become c for E_(i+1) to act; the next center must return to a for the final E_i to act. The three factors multiply to sqrt(v_b v_b')/v_a, proving the exact reduction. Distant changes do not overlap nontrivially.

For P_i=E_i/phi, P_i P_(i+1) P_i=phi^(-2)P_i. This yields a concrete way past the previous exceptional vacuum-projector obstruction (lambda=1/64): the overlap coefficient here is phi^(-2)=.381966...>1/4. For u=exp(3 pi i/5), the relation u+phi^(-2)(u-1)^2=0 holds and R_i=I+(u-1)P_i is unitary and satisfies R_i R_(i+1) R_i=R_(i+1) R_i R_(i+1), together with distant commutativity. This is the familiar Fibonacci path braid construction; the new object-level identification is to the admissible cooldown-history basis of the quantum clock. See, e.g., [Fibonacci anyon models (Trebst et al.)](https://web.math.ucsb.edu/~zhenghwa/data/research/pub/Fib.pdf).

There is a concrete physical obstruction: the weighted cost operator W=diag(sum m f_m) does not commute with P_i. On the local transition 000->010 at stage m, the absolute matrix element of [W,P_i] is m phi^(-3/2). It therefore does not follow that the exchange-clock walk generates these gates or that arbitrary recoupling preserves recorded time. An autonomous braid implementation must account for reciprocal clock-cost changes, or use degenerate encoded cost sectors. The TL generators are supplied algebraic controls, not derived from the coin. This also means the q-weighted timing law alone does not fix the recoupling data or physical non-Abelian statistics.

All path matrices on sizes n=3,...,11 (up to 233 paths and 9 projectors) are tested, with maximum residual below 1e-14 for all idempotency, adjacent, commutation, braid and unitary relations. The cost commutator reaches 4.8586827 on the n=11 path basis. No application of a braid to physical anyons has been performed.

## 6. Exact quantum orientation countertest: all scalar clocks can agree

To test whether the clock induces its own common orientation, instead of assuming every probe coin has a synchronized sign, give each of the m reference factors a Hermitian involution Y_i (Pauli Y comparator), and each probe a fresh target tag initialized in |0>. Use the same two-body gate

    U_i=exp(-i theta Y_i tensor Y_tag), q=cos^2 theta.

For an *arbitrary* initial reference wavefunction psi, including entangled and complex states, the full tagged state is

    sum_(S subset {1,...,m}) q^((m-|S|)/2)(1-q)^(|S|/2) (prod_(i in S) Y_i) psi tensor |S>.

Therefore every bitstring probability is independent of the reference state. In particular failure q^m survives arbitrary prior reference histories, entanglement and conditional Kraus action. This yields the same q-Pascal scalar clock even without common orientation or independently prepared references. No quantum payload is copied: the tags carry orthogonal candidate decisions, and reference factors undergo unitary operators conditional on those decisions.

The *coherent* tag experiment can distinguish relative orientation. Project tags i,j onto (|01> +/- |10>)/sqrt(2) with all other tags zero. The probabilities are exactly

    q^(m-1)(1-q) [1 +/- <Y_i Y_j>].

For two factors at q=.5, aligned and opposite Y-reference products both give failure .25, but the symmetric/antisymmetric outcomes are (.5,0) and (0,.5). Two Bell states with the corresponding opposite Y_iY_j correlations give the same distinction. The scalar candidate time distribution is identical even when the orientation-sensitive probabilities are maximally opposite. This is a stronger operational reason not to infer reference alignment from a shared clock law. Conversely, coherent probe measurements can be used to audit alignment without redefining the scalar law. The extra tag operations and reference coupling are experimental comparators, not a spontaneous orientation-selection proof.

`quantum_clock.py` applies actual four-dimensional local unitaries to arbitrary entangled reference states, not just branch weights. Across 900 branch comparisons, maximum scalar discrepancy is 3.34e-16, and coherent orientation discrepancy <=8.4e-17.

## 7. Limits and replay

A finite-dimensional closed unitary cannot store exact fully recoverable infinite transcripts: at every t with 0<q<1, all 2^t bit transcripts occur with nonzero weights, and perfect distinguishability requires at least dimension 2^t for that full transcript ensemble. The tree walk provides exactly this address resource (plus internal ports). Compression to waiting counts or observable coarse history may use less memory but loses distinguishability of different parent masks; such compression does not create new physical storage. Finite ring recurrences in the parallel pass probe a complementary finite-storage regime. The simple root-oriented coin does not explain why an initial low-entropy directed reference exists, propagate an unknown parent's quantum state to two branches, or define a Lorentzian metric.

All three scripts ran successfully in Python 3 with NumPy (only `quantum_clock.py` and `cooldown.py` require NumPy):

    python quantum_clock.py
    python partition_cost.py
    python cooldown.py

Each writes its same-name frozen JSON into the script directory. Rational and integer equalities are exact; residuals and integral-sum controls floating-point. No external data or full repository CI required; this independent packet has not claimed a validated physical TOE.
