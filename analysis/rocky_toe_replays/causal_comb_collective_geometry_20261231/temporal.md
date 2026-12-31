# An autonomous order-three causal process with provably minimal coherent qutrit memory

The preceding native-exchange theorem showed that one fixed order-three partial SWAP and local Clifford controls provide dense two-qutrit unitary readouts, including simultaneous control in both unknown but retained nonzero ternary-clock signs. This pass moves from an isolated Choi map to a causal multi-slot process: what is the minimum coherent memory through an actual break, can one fixed repeated local rule supply it, and what additional conditions rule out positive but backward-signaling process tensors?

The answer is an exact three-tick experiment. It uses the native exchange angle fixed by order three, no separate magic gate and no absolute orientation selection. Its event-ready Bell witness proves the internal memory must have at least three coherent levels, even if a competitor can send unlimited classical information across the temporal cut. A normalized causal comb and all-length memory-rank theorem accompany the experiment. We also derive an exact quantitative distance of a positive noncausal comparator from the causal set.

## 1. Fixed exchange, fixed controller, coherent memory

Let U=P_sym+ωP_anti=aI+bS, ω=exp(2πi/3), a=(1+ω)/2, b=(1−ω)/2. Thus |a|²=1/4, t=|b|²=3/4, U³=I. The conjugate branch reverses U. A qutrit memory M starts in |0>. An independent qutrit R is maximally entangled with first incoming carrier A:

    |Bell_3>_(RA) = (|00>+|11>+|22>)/sqrt(3).

A second independently available input B is |0>. The sequence is U on A,M, then U twice on B,M. The last two operations equal U†, so they retrieve memory without changing the primitive or its sign.

A fixed cyclic three-position head can implement this with one repeated unitary update, with no external choice among the U and U† angles. In head position h=0 it routes the exchange to A,M; in h=1 or 2 to B,M. After each exchange the head increments modulo three. The same local routing rule runs on each tick, with a retained three-branch clock selecting I,U,U† in its Fourier basis. We initialize the clock in a coherent equal superposition of the two nonzero signs; the exact sign is never measured or chosen. The full six-qutrit control model (R,A,B,M,head,clock) has 729 basis states. Its one-tick matrix was independently constructed column by column and checked unitary to 6.21e−17.

At the first outgoing carrier A, record whether it is |0>. The old carrier is never touched again before the final head return. B may arrive independently after this first output; preloading it as an untouched |0> in the simulation has exactly the same effect. Stop the finite experiment after the first three ticks. The cyclic controller can continue or recur afterwards; it is not an autonomous absorbing halting mechanism. The initialized head, retained clock and access to independent ports remain resources, not an origin-of-time claim.

## 2. Native quantum-memory dimension witness, no final memory access

Select the first output A=0. After this local event the unnormalized R,M pair is

    (|00> + b |11> + b |22>)/sqrt(3),

because U leaves the |00> input fixed and transfers amplitude b from each unequal |j,0> to |0,j>. The acceptance probability is

    p_A = (1+2t)/3 = 5/6.

When the independently reset B=0 undergoes U† with M instead, the amplitude from an unequal M state j to B=j,M=0 is b*. The component with final M=0 is therefore

    (|00> + t |11> + t |22>)/sqrt(3)_(R,B).

All other final-memory components have B=0 and R≠0, orthogonal to the Bell projector. Trace out M without observing it. The joint probability of first acceptance and final ordinary Bell projection is

    p_AB = (1+2t)²/9 = 25/36.

The conditional Bell fidelity is F=p_AB/p_A=5/6. These probabilities are identical in the opposite exchange-sign branch because the transfer product is bb*=t; both outcomes also hold in the coherent clock superposition after tracing that clock. No non-Clifford phase readout or separate phase correction is required: first U followed by two copies of U uses order-three interference to remove the sign dependence itself.

Now take any competing forward causal realization whose ONLY persistent quantum information across the cut is a D-dimensional memory, allowing unlimited classical history, adaptive selection and local fresh ancillas. The independent R is untouched. Conditioning on the earlier classical result cannot create a Schmidt rank across R versus retained engine greater than D: conditional pure components have Schmidt rank ≤D, and mixing, local future channels and local postselection cannot raise Schmidt number. A maximally entangled d-dimensional Bell projector has overlap at most D/d with any state of Schmidt number ≤D. Therefore, regardless of classical communication or herald success,

    p_AB ≤ (D/3) p_A.

For D=2 the joint bound here is 5/9, whereas the actual joint probability is 25/36: violation 5/36. For classical memory alone D=1, the bound is even smaller (5/18). This proves that the raw two-slot native collision process needs a full coherent qutrit rather than a two-level quantum memory supplemented with arbitrary classical storage. The actual qutrit M supplies an upper bound, so the minimum *data-memory* dimension for this specified single-sign process is exactly 3. Both retained signs give identical witness statistics; the complete unknown-sign process may additionally require the explicitly retained clock sign as classical or coherent controller information. This counting distinction is essential. Any competitor preserving extra reference-accessible wires or correlated environment across the cut must count those as persistent quantum memory too.

The witness can be implemented as a single event score B−(2/3)A, where A and B denote the early-accept indicator and its conjunction with the final Bell event. It avoids fair-sampling assumptions: both event probabilities are recorded per original trial. It is robust to arbitrary perturbations of those probabilities satisfying |δp_AB|+(2/3)|δp_A|<5/36. No experiment on physical hardware has been performed.

The same derivation for any carrier dimension d gives p_A=(1+(d−1)t)/d, p_AB=p_A² and F=p_A, certifying D≥ceil(1+(d−1)t) at ideal exact probabilities. For t=3/4 this certifies full d=3 (and d=4), but not generally all levels of higher dimensional carriers. The all-length algebraic rank theorem below still holds in every d.

## 3. Complete causal Choi tensor and exact rank at all lengths

Consider n distinct incoming qudit halves of normalized Bell pairs, each with independent retained reference R_j. Let the engine interact with each input by a chosen U or U†; output O_j is released permanently, M initialized pure and retained. The normalized Choi of the n-slot causal channel is J_n, with ordering (O1,R1,...,On,Rn), obtained by tracing M from the resulting pure state. It satisfies exactly

    Tr_(O_n) J_n = J_(n−1) ⊗ I_(R_n)/d,    J_0=1.

This is the standard deterministic comb recursion in normalized conventions, not merely a global trace-preservation condition.

The marginal memory channel on an input memory operator with a maximally mixed incoming carrier is (1−t) times its original value plus t times completely depolarizing. Thus after n slots

    ρ_M,n = (1−t)^n |0><0| + [1−(1−t)^n] I/d.

Since the untraced Choi construction is pure, the nonzero eigenvalues of J_n equal those of ρ_M,n. For t=3/4, d=3 they are exactly

    (1+2·4^(-n))/3, (1−4^(-n))/3, (1−4^(-n))/3.

The Choi rank is 3 at every nonempty length n, independently of sign orientation at each step.

More strongly, consider a temporal operator-Schmidt decomposition of J_n across any cut between slots k and k+1, 1≤k<n. Immediately after k slots, the past-reference/output block and M form a pure state of full Schmidt rank d by the memory spectrum. Its density operator therefore has operator-Schmidt rank d² (past Schmidt matrix units tensor corresponding memory matrix units). The future network acts by a linear channel on the memory factor, from M to all future references and outputs. This linear channel is injective on the full memory operator space: trace off everything except its first future output, equivalently give that slot a maximally mixed input. The resulting memory-to-output marginal is

    E(X) = t X + (1−t) tr(X) I/d.

It is invertible on the entire operator space whenever t>0. Since a linear map with an injective marginal is itself injective, none of the d² independent memory Schmidt operators becomes dependent. Hence the exact operator-Schmidt rank across EVERY proper temporal cut is d². A purely quantum memory of D levels would factor through a vector space of operators of dimension D², so D≥d; the native realization attains D=d. Unlike the operational Bell witness, this operator-rank argument alone does not exclude arbitrarily large classical memory. Section 2 provides that stronger exclusion for the qutrit.

The actual Choi prefixes up to three slots have dimensions 9,81,729. Numerical rank is exactly three, and all proper cuts give operator-Schmidt rank nine. Minimum nonzero singular values at the two-slot cut and the two three-slot cuts are .1397542, .1440554 and .1746928. Maximum comb recursion residual is 1.12e−16. The unrestricted-length statement is supplied by the analytic injectivity argument, not inferred from the finite simulation.

## 4. Global CP and one-slot marginals still do not establish causality

A positive normalized Choi matrix obeying global TP can be backward-signaling between ordered slots. Let A=B=diag(1,−1,0), and define a two-slot positive operator in O1,R1,O2,R2 order:

    J_ε = [I_(3^4) + ε A_(O1) ⊗ I_(R1) ⊗ I_(O2) ⊗ B_(R2)]/81,
    0≤ε≤1.

It is PSD and globally trace preserving. Both individual slot marginals are exactly I9/9, indistinguishable from a fully depolarizing product channel. Yet tracing O2 leaves a traceless correlation between first output O1 and future input reference R2, violating the comb recursion for every ε>0. Choosing the future input |0> or |1> produces earlier output (I±εA)/3. This is a globally valid CPTP channel if both inputs are available together, but not a forward-order engine with an earlier released output.

There is an exact distance-to-causality theorem for this family. Define O=A⊗I⊗I⊗B. It has norm one and zero expectation on every normalized forward causal comb (because its final input-reference factor B is traceless and the comb recursion factors that reference). On J_ε its expectation is 4ε/9. Duality therefore implies ||J_ε−K||_1≥4ε/9 for every causal K. The feasible causal comparator J_0 achieves equality: ||J_ε−J_0||_1=ε tr|O|/81=4ε/9. Hence the exact trace-norm distance to the causal set is 4ε/9 (trace distance, with the conventional factor one-half, 2ε/9).

The analogous diamond norm distance of the globally CPTP channel to the forward causal channels is exactly 2ε/3. The two chosen future inputs give earlier outputs with trace-norm separation 4ε/3; any causal channel has a shared earlier output for these two inputs, so by the triangle inequality at least one trace-norm error is ≥2ε/3. The fully depolarizing comparator reaches that lower bound. To see the upper bound, the channel difference is the rank-one superoperator

    Δ(X)= ε tr[(I⊗B)X] (A⊗I)/9,

whose completely bounded trace norm equals ε ||I⊗B||_∞ ||A⊗I||_1/9 = 2ε/3 (reference amplification bounded by the same effect norm; an extremal eigenstate attains it). All four tested epsilon values reproduce the exact Choi distance, causality residual and distinguishability. This yields an operationally measurable backward-response bound even if all local tests and global positivity pass.

## 5. General higher-order admissibility from primitive readouts plus temporal independence

The standard quantum-comb theorem [Chiribella, D'Ariano and Perinotti, 2009](https://arxiv.org/abs/0904.4483) identifies deterministic finite causal networks with positive Choi operators satisfying the recursive partial-trace conditions. Here is how the preceding fixed-exchange result connects operationally to both requirements:

* Independent reference tensor composition makes the candidate linear multi-slot law accessible as a Hermitian normalized Choi tensor.
* The earlier order-three/local-Clifford density theorem enables dense rank-one effects on each adjacent pair. A connected finite register then admits arbitrary multiqudit unitary approximations by pair compositions (standard universality from entangling pair gates). Consequently demanding nonnegative probability for ALL such finite words forces the multi-slot Choi tensor PSD by the same open-negative-eigenvector argument used in the one-slot pass. An unknown conserved nonzero clock sign can be handled by compiling each pair operation to the same target in both branches. An independently available bank of reference/records is required for this global check.
* Independently choosing ALL later inputs, and requiring that no earlier output record probabilities change, forces the causal trace recursion. Indeed retrospective access to the first k records permits tomography; product states on independent later reference factors span their full Hermitian spaces. Independence of the earlier marginals is equivalent by linearity to their factorization with each normalized maximally mixed later reference. The noncausal comparator shows why positivity and one-slot tomography do not suffice.
* Both conditions imply constructive memory-channel realization by the known comb theorem. There is also a transparent fully coherent realization: choose a minimal purification of each J_k with environment dimension r_k=rank J_k. The recursion makes that purification, viewed as purifying J_(k−1)⊗I/d after adding O_k to its environment, equivalent to the preceding purification tensor an incoming Bell pair. The purification uniqueness/isometry theorem then constructs an isometry from previous memory and new input to emitted output and new memory. Embed each finite isometry into a unitary with fresh ancillas and compile using pairwise native controls. This is an approximate gate implementation of the specified comb; exact isometries may require a limiting word. If every discarded degree is retained until the end, r_k is the minimum fully coherent purification-memory dimension at that cut, by Schmidt rank. If early bath disposal is allowed, the minimum persistent quantum memory can be less; [Bisio et al., 2012](https://arxiv.org/abs/1112.3853) shows the general problem is global and not reducible to separate rank optimizations. Our particular collision process avoids that ambiguity via the explicit dimension witness.

The head in Section 1 constructs one actual exact causal engine using a fixed reversible tick rather than merely asserting compilation. The general compiler still assumes the resource bank, independently addressable ports, causal temporal order and program/scheduling geometry; it does not derive absolute time or physical independence from the exchange algebra alone. CP plus temporal independence gives mathematical causal process admissibility, not a claim that every arbitrary multislot arrangement is physically permitted under an emergent relativistic metric.

## 6. Reconciliation and replay

Repository searches for “process tensor memory rank”, “comb causal normalization” and “partial swap temporal memory” identified the prior [two-slot qubit process tensor](https://github.com/wilcompute/W33-Theory/blob/b4e1ae763fda2987901dc514bea98f99c3297103/analysis/2026_11_03_two_slot_quantum_memory_choi.py), [qutrit full-SWAP causal break](https://github.com/wilcompute/W33-Theory/blob/b4e1ae763fda2987901dc514bea98f99c3297103/analysis/TOE_20261213_TEMPORAL_FRACTAL.md), [odd-parity comb restored by a coherent qubit](https://github.com/wilcompute/W33-Theory/blob/b4e1ae763fda2987901dc514bea98f99c3297103/analysis/rocky_toe_replays/causal_memory_embedding_20261231/oddcomb.md), and existing [Life worst-case nine-level temporal memory result](https://github.com/wilcompute/W33-Theory/blob/b4e1ae763fda2987901dc514bea98f99c3297103/papers/life/sections/08j_memory.tex). We do not claim the known comb recursion or Bell Schmidt-number witness as novel mathematics. The distinct results here are the exact minimally sufficient qutrit data memory using the actual fixed order-three native primitive (without ideal full SWAP), sign-independent three-tick construction, all-length rank theorem of the raw collision Choi operator, and explicit exact causal-distance comparator. These complement the previous density-positive readout theorem and are not duplicate ideal SWAP demonstrations or the odd-parity qubit construction.

Replay: OPENBLAS_NUM_THREADS=1 python temporal.py. Builds the full 729-dimensional fixed unitary update, explicit outcome probabilities and both signs, three complete Choi prefixes and their ranks/causal recursions, as well as four exact-structure acausal controls, using actual NumPy arrays. All asserted controls passed. No hardware evidence, physical photon anomaly, complete TOE, or derivation of autonomous clock initialization is claimed.
