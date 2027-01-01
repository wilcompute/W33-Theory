# Causal Pascal geometry: sharply counted stabilizer histories and their exact memory cost

## Scope and sources

The project has interpreted W(3,3) as the input-output Pauli geometry of one qutrit, not necessarily two simultaneous qutrits. This pass makes that interpretation operational and extends it to many times: which symplectic subspaces really define positive, trace-preserving, causally ordered Choi processes, what physical memory must cross each temporal cut, and what counting law does causality impose on arbitrary depths?

Repository searches at master targeted Choi/W33, stabilizer process, causal stabilizer comb, symplectic comb and causal Pascal across Python, TeX and Markdown. Related prior material includes BT1553_BT1556_mixed_projection_self_qutrit.md, BT1556_w33_self_entangled_qutrit_reinterpretation.tex, the q-Pascal history and temporal memory reports, and reciprocal_vacuum_geometry_20270101/novel's irrational-word classical cut experiment. This work is restricted to **normalized stabilizer-projector Choi processes**, a nonconvex discrete family, rather than arbitrary processes or the earlier non-Clifford word. The new project results are the exact flag census, causal rank recurrence and theta law, and minimal cut dimensions; an exhaustive historical novelty search is not claimed.

Primary mathematical background: [Chiribella-D'Ariano-Perinotti, quantum networks and combs](https://arxiv.org/abs/0904.4483); [Hostens-Dehaene-De Moor, qudit stabilizers and Clifford symplectic arithmetic](https://arxiv.org/abs/quant-ph/0408190); [Audenaert-Plenio, qubit mixed stabilizer bipartite normal forms](https://arxiv.org/abs/quant-ph/0505036); [Bisio et al., memory cost of quantum protocols](https://arxiv.org/abs/1112.3853). The odd-prime normal form used below follows by the same elementary symplectic Gram-Schmidt construction, stated explicitly here.

## 1. One qutrit in time: 40 symplectic rays are not 40 causal channels

Let q be an odd prime, V_j=F_q^2_Aj direct sum F_q^2_Bj, with input Choi reference A_j and output B_j. Use the symplectic form xz'-zx' on each qudit and the direct sum form. The transpose convention for channel input is accounted for by the input reference; ideal maximally entangled pairs have generators X_A X_B and Z_A Z_B^{-1}. Each rank-k isotropic subspace S in V_1+...+V_n defines q^k normalized stabilizer-projector density matrices, one for each character chi of S:

    rho(S,chi) = q^{-2n} sum_{s in S} chi(s) W(s).

Here W is the Weyl displacement convention with multiplication phase one on isotropic pairs. These matrices are positive, trace one, uniform on a projector of rank q^(2n-k). Multiplying support counts by q^k counts signed projectors. We do not count the convex hull or all completely stabilizer-preserving channels.

Tracing out a qudit eliminates exactly the Paulis with nonzero coordinates on it. Orthogonality of Weyls implies that the normalized Choi trace hierarchy

    Tr_{B_n}(rho_n)=rho_{n-1} tensor I_{A_n}/q

is equivalent to the exact subspace condition

    S_n intersect (V_{<=n-1}+A_n)=S_{n-1} inside V_{<=n-1},

recursively through all slots. Here S_{n-1}=S_n intersect V_{<=n-1}. No cancellation between distinct Weyls can rescue a noncausal support; character signs do not affect eligibility.

For n=1 there are (q+1)(q²+1) symplectic rays and equally many maximal isotropic two-spaces. Rank-one rays are causal except the q+1 input-only rays. Rank-two support is causal exactly when it is the graph of an antisymplectic isomorphism from output to input: the unitary Clifford Choi states after including phases. Direct RREF enumeration at q=3 gives:

| class | all supports | causal supports |
|---|---:|---:|
| zero support | 1 | 1 |
| W33 rays | 40 | 36 |
| W33 lines | 40 | 24 |

Thus 61 one-step supports and 325 signed causal projectors. Four causal output-only rays correspond to preparation with input ignored; 32 have one correlated input-output direction. The 24 pure supports are antisymplectic graphs (216 signed unitary channels). The 16 product maximal isotropic supports are not trace preserving. A temporal W33 model must therefore exclude or separately interpret noncausal support classes.

## 2. Exact all-depth causal Pascal recurrence

After n-1 steps suppose S_prev has rank k. Its symplectic reduction Q_prev=S_prev^perp/S_prev has dimension 4(n-1)-2k. Every new admissible support S is S_prev plus the graph of a map f from W<=B_n, dim W=r, into Q_prev+A_n. Indeed the kernel of the output projection must be exactly S_prev. Orthogonality to S_prev permits quotienting; different lifts mod S_prev do not change S. Isotropy requires <f(w),f(w')>=-<w,w'>. With target dimension D=4(n-1)-2k+2 the exact extension weights are

    r=0: 1;
    r=1: (q+1) q^D;
    r=2: (q^D-1) q^(D-1).

Proof: r=1 has q+1 projective output directions, each with any target vector. For full output plane fix its ordered basis. First target image nonzero, second in the affine hyperplane of pairing -1. No character dependence; new phases independently q^r.

The rank recurrence advances k->k+r with these weights, starting A(0,0)=1. Equivalently defect d=2(n-1)-k increments by 2-r. Put b_d=(q+1)q^(2d+2), a_d=(q^(2d+2)-1)q^(2d+1); defect recursion

    T_{n+1,d}=a_d T_{n,d}+b_{d-1}T_{n,d-1}+T_{n,d-2}.

Pure (rank 2n) causal stabilizer projectors must have rank increment two at every step with d=0. They therefore factor into independent single-step Clifford unitary Choi states: support count [q(q²-1)]^n, signed count [q³(q²-1)]^n. **In this family genuine memory necessarily appears in a mixed Choi projector.** Pure entangled states across times are not automatically sequential unitary channels with equal input-output dimensions.

## 3. A parity-dependent theta law from the causal tower, not a fitted exponent

For a rank path r_i in {0,1,2} let h,l,z count ones, twos, zeros, k=h+2l, n=z+h+l. At defect d the r=1 weight is q^(2d+3)(1+q^-1); r=2 has q^(4d+3)(1-q^(-2d-2)). The sorted path zeros, ones, twos maximizes the exponent sum:

    E_sorted=4nk-2k²+(3/2)k-h²+h/2.

Derive by summing 2r_i d_{i-1}, with d_{i-1}=2(i-1)-sum_{j<i}r_j, and adding 3 per nonzero step. Swapping adjacent descending a>b costs exponent exactly 4(a-b), hence arbitrary word has exponent E_sorted-4I, I=sum_{i<j} max(r_i-r_j,0). Remaining factors are (1+q^-1)^h and products of (1-q^(-2d-2)) over r=2.

Set t=q^-4 and Z(z,h,l)=sum_words t^I. Appending one final letter gives a weighted-word q-Pascal recurrence:

    Z(z,h,l)=t^(h+2l) Z(z-1,h,l)+t^l Z(z,h-1,l)+Z(z,h,l-1),

with Z(0,0,0)=1 and negative indices zero. At h=0 this is the ordinary inversion q-binomial at parameter t²=q^-8. In general it is the three-letter deformation with pair-dependent inversion cost.

For fixed h, Z(z,h,l) increases under padding a zero at the start or a two at the end. Weighted inversions dominate ordinary inversions, so the Gaussian multinomial bounds it by (prod_{i>=1}(1-t^i))^-2 (numerator product no greater than one of three denominator products). Hence fixed-h limit Z_h exists as z,l grow. Terms with I<min(z,l) stabilize exactly under padding: if the new word does not start with zero/end with two respectively, there are at least z/l inversions. Remaining tails yield

    0<=Z_h-Z(z,h,l)<=q^(-2 min(z,l)) (prod_{i>=1}(1-q^(-2i)))^-2.

Use q^(-4I)<=q^(-2min(z,l))q^(-2I) and the same ordinary multinomial bound. Infinite product >=1-sum_i r^i=(1-2r)/(1-r), r=q^-2. The finite recurrences and truncation bounds use exact rational arithmetic.

For parity eps in {0,1} define

    B_eps = sum_{h>=0, h=eps mod 2}
             q^(-h²+ceil(h/2))(1+q^-1)^h Z_h.

The series converges uniformly by the quadratic h penalty. For even/odd depth parity s=n mod 2, k=n+j, eps=(s+j) mod 2, the exact limiting support-rank law is

    Pr_s(rank=n+j) -> (1/N_s) B_eps q^(-2j²+3j/2-eps/2+s/2).

For fixed h,j, z,l both grow; each finite-inversion word can be padded by the required zeros/twos. Remaining factors (1-q^(-2d-2)) tend to 1 because the r=2 defects in that padded word are order n. Uniform inversion bound permits dominated convergence over costs and h; uniform Gaussian bound permits normalization in j. Explicitly, at k=n use the sorted path h=n mod 2, whose remaining product is >=1/2 for q>=3. Any rank numerator has upper bound q^(4nk-2k²+1.5k) times a finite h sum times the multinomial bound. The ratio thus has uniform tail bound constant times sum_{|j|>=R}q^(-2j²+1.5j). Rank-n stays order one, stronger than rank/n->1.

For signed projector counts multiply by q^k; the exponent has 5j/2 in place of 3j/2. Replacing j by 1-j in the opposite-parity support law yields exactly this signed law after normalization. These are parity-dependent shifted Gaussian theta sums, not a fitted physical temperature.

At q=3 rational bounds m=16,H=6 give

    B_0 = 1.067673469782837...,
    B_1 = 1.367783233094699...,

with exact interval widths below 1e-15 (decimal display rounded). Even depth limiting probabilities rank n,n+1 are .69110113122567,.29512036105181; odd .55138380643158,.43040289393145. Independently the exact causal recurrence at depths 30,31 reproduces these. q=5,7, offsets -8..8, are in rank_theta.json. The h-tail uses a geometric bound on consecutive terms; omitted j tail has explicit Gaussian-geometric ratio.

Another consequence: ignoring O(n) factors the maximal sorted exponent at rank k is 4nk-2k²-(2 if k odd else 0), and at most 3^n paths. Thus total causal support log_q count=2n²+O(n). Unrestricted rank-k isotropic support count in 4n dimensions is

    product_{i=0}^{k-1} (q^(4n-i)-q^i)/(q^k-q^i),

with log_q=4nk-(3k²-k)/2+O(n); total log_q=(8/3)n²+O(n). Causal fraction q^(-(2/3)n²+O(n)) is exponentially restrictive, not generic isotropy. These are combinatorial census frequencies, not measured physical probabilities.

## 4. Exact minimal memory at a chosen temporal cut

Split S across past L and future R. Local supports S_L=S intersect L, S_R=S intersect R. The induced cross graph between quotient symplectic spaces S_L^perp/S_L and S_R^perp/S_R has left projection K_L of dimension t=dim S-dim S_L-dim S_R. Its restricted pairing has even rank 2e; set c=t-2e. Symplectic Gram-Schmidt chooses e paired directions and c independent radical directions and extends each to a full local symplectic basis. The right projection is an anti-pairing isomorphism on these directions. The resulting local Clifford coordinates on the two Choi blocks transform the state into e maximally entangled q-dimensional pairs and c perfectly correlated uniform classical q-dimensional registers, with independent local factors (frozen stabilizer modes and mixed remainder). Local Weyl shifts remove signs. Hence

    I(L:R)/log q=2e+c,  ||rho^(T_L)||_1=q^e.

These differ from the required memory across the cut. For a causal process with no free externally retained records (classical or entangled), the exact minimum total retained Hilbert dimension is

    D_min=q^(e+c),

with e coherent qudits and c classical q-valued records. With free classical memory minimum quantum Hilbert dimension alone is q^e. This is a single chosen cut theorem, not simultaneous optimization of all cuts.

Lower bound: the local Clifford characterization gives c independent matched labels and e EPR pairs. A retained memory M followed by a future CPTP decoder (including fixed future tester input purifications) must discriminate q^c labels perfectly. Conditional memory supports for distinct labels are orthogonal. Within each support a maximally entangled pair of dimension q^e must be obtainable by local decoding; Schmidt number cannot grow under local channels, so every support has dimension at least q^e. Sum over orthogonal supports. With free classical memory the EPR argument bounds each branch quantum dimension.

Upper bound: a stabilizer purification of prefix rho_L has environment E of dimension q^(2j-dim S_L) for j past slots. It is maximally entangled between the prefix code space and E; since prefix is causal the purification is a valid comb with final environment output by the standard comb dilation. Every extension rho_LR equals a unique CPTP map from E to R applied to the purification. Decoding the prefix code isometry maps the original trace hierarchy into the corresponding future comb hierarchy with E as additional input. The Weyl expansion shows this future map annihilates every environment Weyl basis vector outside the image of K_L, up to transpose and irrelevant phase. It factors through the trace-preserving conditional expectation onto the Weyl subalgebra generated by K_L. Its normal form keeps e quantum modes, dephases c modes into classical records, discards remainder. This factors through dimension q^(e+c). Causal trace conditions persist under this compression (and CPTP re-embedding, replacing discarded modes by maximally mixed states). The future comb is sequentially implementable. This gives an exact cut compression theorem, not a fixed physical exchange-count construction.

## 5. Complete two-slot census and independent direct W(7,3) verification

For fixed earlier rank k the past quotient dimension d=4-2k. Rank-one extension map has image (a,x) where a in F_q^d, x in F_q²; a=0 gives memoryless, otherwise c=1. Rank-two image vectors (a,x),(b,y) satisfy <x,y>=-1-<a,b>. Ordered (x,y) count with fixed pairing is q²+q(q²-1) if zero and q(q²-1) otherwise. Past ordered-pair counts:

- rank zero: 1;
- rank one: ((q^d-1)/(q-1))(q²-1);
- rank two isotropic: (q^d-1)(q^(d-1)-q) when d>=2;
- rank two, each fixed nonzero pairing: (q^d-1)q^(d-1).

Summing by previous rank gives the memory types; independent finite vector-pair enumeration for q=3,5,7 tests every formula. At q=3:

| e | c | D_min | supports | signed projectors |
|---:|---:|---:|---:|---:|
|0|0|1|3,721|105,625|
|0|1|3|48,576|917,568|
|0|2|9|46,080|414,720|
|1|0|3|172,368|2,437,776|
|total|||270,745|3,875,689|

Memoryless are precisely 61² product supports. A qutrit at each slot does not entail a qutrit of environmental memory: some require nine retained classical states. No-memory, classical-only, and coherent memory are different operational resources.

Reverse causal constraint in past quotient uses U=image(A1 intersect S_prev^perp); U injects because prior S_prev has no input-only terms. A backward-order violation occurs iff K intersects U nontrivially: a stabilizer surviving trace over B1 can retain a nonzero A1 coordinate plus future. Thus reverse causality iff K intersect U=0. For earlier rank0 U is full input symplectic plane; rank1 output-only U is entire two-dimensional quotient; rank1 correlated U is a line; rank2 trivial quotient. Complete vector enumeration confirms:

| e | c | both orders supports | signed projectors |
|---:|---:|---:|---:|
|0|0|3,721|105,625|
|0|1|34,848|629,856|
|0|2|27,648|248,832|
|1|0|77,976|701,784|
|total||144,193|1,686,097|

They admit both causal orders as channels (no A1->B2 or A2->B1 signaling in the appropriate marginals), not microscopic time-reversal invariance. **No signaling both ways does not imply no memory.**

Direct RREF enumeration of every rank-0..4 isotropic F3^8 subspace, 1,312,001 total, independently checks the trace hierarchy conditions and cross rank from projection ranks and symplectic Gram rank. Counts agree exactly with extension enumeration:

| rank | all isotropic | forward causal | both orders |
|---:|---:|---:|---:|
|0|1|1|1|
|1|3,280|2,952|2,664|
|2|298,480|188,592|120,792|
|3|918,400|78,624|20,160|
|4|91,840|576|576|

Four actual 81-dimensional Choi representative matrices check positivity, rank, both forward trace identities and input marginal, mutual information and PT norm. A product of EPR pairs swapping inputs across output times is globally positive/TP but has causal marginal trace-distance defect 8/9. An EPR pair prepared across B1/B2 (inputs ignored) has both causal orders and PT norm 3. This is a physical operator-level control rather than a count coincidence.

## 6. Robust retained-dimension witness

Choose canonical local Clifford frames. C=q^c is number of matched classical labels and d=q^e is EPR dimension. Witness F is joint probability of equal labels and target maximally entangled projection of corresponding reference and future quantum part. Ideal F=1; fully depolarized Choi state gives q^(-2e-c). It is expectation of the cross stabilizer projector, measurable by sampling Pauli product settings on separate Choi blocks and retaining tester readouts only for joint statistics. The tester must not feed outcomes into the process, nor allow a free process-side shared seed.

For any realization across retained dimension D, let p_i be measured earlier label marginal, D_i future decoder branch map for label i. Decoder effects M_i=D_i^*(I_d), sum M_i=I_D. Condition the earlier state on i. Its witness contribution is expectation of positive (id tensor D_i^*)(Phi_d), with Phi_d the normalized rank-one EPR projector. Norm is at most trace, trace M_i /d. Hence

    F <= p_max D/d.

Uniform labels p_max=1/C give F<=D/q^(e+c). For e=1,c=0 even unlimited classical memory alone gives F<=1/q (separable branches). With c>0 use measured upper confidence bound for p_max; free shared seed or entanglement outside cut invalidates the dimension model.

Actual 81-dimensional witness matrices reproduce:

| target memory | excluded D | bound | white-noise upper threshold |
|---|---:|---:|---:|
|1 classical trit|2|2/3|eta<1/2|
|2 classical trits|8|8/9|eta<1/8|
|1 coherent qutrit|2|2/3|eta<3/8|

Eta is probability of full Choi white-noise replacement, preserving causal marginals. Thresholds strict; no assertion every channel at/below threshold admits smaller realization. At half threshold noise, bounded independent stabilizer-product sample estimator with Hoeffding two-sided 95% margin gives 266,2391,266 trials, excluding uncertainty in marginal calibration or device systematics. This is a falsifier of a specified finite retained-memory architecture, not unrestricted hidden-variable exclusion or proof that all photons are one photon.

## Replay and boundaries

Run from this directory with Python and NumPy:

    python causal_pascal.py
    python direct_rref.py
    python memory_tester.py
    python rank_theta.py

Each writes its own same-name JSON. The first uses exact F_q arithmetic and counts, independent 81D matrix controls and q=3,5,7 recurrence through depth12 (q3 depth100); the second exhaustive q3 RREF enumeration; the third physical projector matrices and rational noise thresholds; the fourth exact Fraction word recurrences and rational truncation bounds. The numerical controls compare floating eigenvalues and decimal displays, not the analytical inequalities.

The result isolates a genuinely causal subset of projective symplectic geometry and makes the memory cut operational. It does not derive microscopic scheduling, spacetime emergence or physical TOE. Temporal order is supplied, and both-order supports demonstrate that correlations alone cannot determine the arrow of time. Weighted Pascal and theta laws are enumerative, no physical probability measure inferred beyond uniform combinatorial census.
