# Autonomous exchange eligibility: what may be read without corrupting the logical system?

## Context and references

The project seeks a microscopic exchange whose own state determines which exchange is eligible, rather than silently inserting an external scheduler. There is an important distinction between reading a correctable **syndrome** and reading the protected **logical information** itself. This packet makes that distinction quantitative, and constructs two fixed-Hamiltonian controls exhibiting it.

Repository searches for eligibility/clock scheduling, state-dependent exchange disturbance and holonomy/selection located `native_exchange_eligibility_20261223/clock.md`, `local_exchange_clock_mobility_20261229/eligibility.md`, `causal_exchange_and_quantum_records_20261231/clock.md`, `bare_exchange_minimal_memory_20261229/clock.md`, `native_exchange_eligibility_20270101/clocks/README.md`, and `composition_foundations_20270101/history/README.md` under `analysis/rocky_toe_replays/`. These establish, respectively, static history clocks, reversible order latches and holonomy records, coherent prefix tapes, ternary phase-bus controls, protected autonomous timing, and gauge-current versus clock-information tradeoffs. In particular the earlier order latch explicitly supplied the readiness rule and the gauge-clock report already distinguished coherent phase cancellation from record distinguishability. The new result here is a sharp *arbitrary classical eligibility-record versus corrected logical entanglement-fidelity* bound, with a fixed symmetric equality interaction saturating it, and an explicit physical syndrome swap showing the safe alternative. It is not a claim of inventing the general information-disturbance principle, Grover search, or quantum error correction.

Primary sources: [Fuchs and Peres, information gain versus state disturbance](https://arxiv.org/abs/quant-ph/9512023); [Banaszek, fidelity balance in quantum operations](https://arxiv.org/abs/quant-ph/0003123); [Eldar and Forney, square-root measurement](https://arxiv.org/abs/quant-ph/0005132); [Grover, database search](https://arxiv.org/abs/quant-ph/9605043); [Zalka, search optimality](https://arxiv.org/abs/quant-ph/9711070); [Knill and Laflamme, quantum error correction](https://arxiv.org/abs/quant-ph/9604034). Our promise ensemble is a specified orthonormal logical label basis, unlike the general quantum-state estimation ensembles in the cited disturbance work.

## 1. An exact fidelity price for any exported eligibility record

Suppose a d-dimensional protected logical state is acted on by an instrument whose observable event record is y. This may include which event fired, delays, waiting times, an adaptive transcript, or a classical record written by a fully autonomous device. For prepared logical basis state i let p(y|i) be the observed conditional record distribution. Allow arbitrary ancillas, internal unitaries, and outcome-specific quantum recovery; undo the designated ideal gate for each branch if comparing to a scheduled logical operation. Write the resulting corrected logical instrument's Kraus operators K_(y,a). The probabilities p(y|i)=sum_a ||K_(y,a)|i>||² are unchanged by any such trace-preserving branch correction. Its overall corrected logical entanglement fidelity, including arbitrary reference entanglement, is

    F_e = d^-2 sum_(y,a) |Tr K_(y,a)|².

**Sharp eligibility-disturbance theorem:**

    F_e <= d^-2 sum_y [sum_i sqrt(p(y|i))]²
        = 1/d + (2/d²) sum_(i<j) BC(p_i,p_j),

where BC denotes classical Bhattacharyya affinity, sum_y sqrt(p(y|i)p(y|j)). The same formula uses an integral over a common dominating measure for continuous timing records.

Proof: for each y form the vector over a whose entries are <i|K_(y,a)|i>. Its norm is at most sqrt(p(y|i)) since the probability includes every output component. The trace is the sum of these vectors over i; triangle inequality then gives the bound. It is attained for **every specified classical confusion matrix** by diagonal square-root Kraus operators K_y=sum_i sqrt(p(y|i)) |i><i|. In particular a large or adaptive quantum controller cannot improve this corrected-fidelity frontier if its record has those same conditional statistics. The result applies to a logical instrument which returns a d-dimensional corrected output; any branch leakage is included as failure or traced through a specified decoding map, not postselected away.

Perfect universal corrected fidelity requires p(y|i) identical on all basis states. More strongly if F_e=1 the corrected Choi is rank one, and every Kraus operator is scalar identity, so the record is independent of **every** logical input. This conclusion is precisely about a physically distinguishable record; a coherent branch flag can be erased by a joint inverse before the information is exported. It cannot simultaneously remain perfectly readable and be ignored when checking logical preservation.

If the record is used to guess which label is ready, with mean success s under uniform basis labels, the sharp simpler bound is

    F_e <= [sqrt(s)+sqrt((d-1)(1-s))]² / d.

Proof: coarsen the transcript to the chosen guess j; Cauchy-Schwarz can only increase pairwise affinities upon coarsening. The affinity expression is concave in the confusion matrix. Average over simultaneous permutations of prepared label and guessed label; the success s is conserved and the symmetric matrix has diagonal s and offdiagonal w=(1-s)/(d-1). Substitution gives the stated expression, attained by its square-root instrument. For a ternary scheduler claiming 90% correct logical eligibility, F_e cannot exceed (sqrt(.9)+sqrt(.2))²/3 ≈0.6495, even allowing classical feedback and arbitrary ancillas. A scheduler cannot simultaneously report perfectly which of three coherent logical alternatives is ready and preserve the arbitrary logical qutrit: the exact ceiling is 1/3.

## 2. Keeping successive event records makes the cost cumulative

Let the entire record consist of n event outcomes. For each pair i,j, suppose at every stage and every common prior history the conditional output distributions under the two promised initial logical basis inputs have Bhattacharyya affinity at most beta<1. Then the affinity of the full record distributions is at most beta^n: sum over the last record, apply the uniform conditional bound, and iterate. Therefore

    F_e <= [1+(d-1) beta^n]/d.

No stationarity or independent noise is required for this inequality, only the conditional information assumption. For independent identical exposures to the symmetric nondemolition instrument from part 1,

    beta=2 sqrt(s w)+(d-2)w,

and the bound is attained exactly. This is a concrete obstruction to interpreting a long exported exchange-count history as a cost-free continually refreshed record of protected logical state. It does not prevent repeated recording of syndrome or classical geometry statistically independent of the live logical information.

## 3. A single static equality Hamiltonian chooses a ternary readiness label

Let payload and pointer each have d levels. Initialize the pointer in the uniform coherent state. Supply the permutation-symmetric equality interaction

    H_eq = J sum_i |i><i| tensor |i><i|,

with all terms acting continuously, no preselected label or pulsed ordering. Conjugation by any simultaneous label permutation leaves H_eq unchanged. Evolve for dimensionless phase theta=Jt (phase sign convention does not affect results). The conditional pointer state for definite payload label i is

    |phi_i> = d^-1/2 [exp(i theta)|i> + sum_(j!=i)|j>].

The Gram matrix is exactly (1-g)I+g 11^T with

    g=(d-2+2 cos theta)/d.

For the interval with g>=0, polar/square-root readout of the pointer yields diagonal probability s and offdiagonal w, where

    lambda_+=1+(d-1)g, lambda_-=1-g,
    s=[sqrt(lambda_+)+(d-1)sqrt(lambda_-)]²/d².

The square-root measurement is optimal here. One direct dual proof uses V with these conditional columns and polar decomposition V=Q sqrt(G); the diagonal of sqrt(G) is the common value c. The measurement Q basis succeeds with c². The minimum-error SDP dual Y=(c/d) Q sqrt(G) Q† has trace c², and dominates each |phi_i><phi_i|/d because conjugation by its square-root inverse reduces that condition to the rank-one norm identity (sqrt G)_ii=c. Singular cases follow on the support or by continuity. Its actual Kraus operators on payload are diagonal rows of sqrt(G). For g>=0 those entries are nonnegative, so this is precisely the saturating square-root instrument of part 1. Consequently the same physical autonomous interaction gives

    F_e = [1+(d-1)g]/d = [sqrt(s)+sqrt((d-1)(1-s))]²/d.

For d=3 the phase theta=2 pi/3 yields g=0: all three pointer alternatives become orthogonal after one equal-strength order-three interaction. The labels are selected by the state, not by externally choosing one of three gates. No information-dependent external pulse is needed. But the exact readable label is paid for by logical F_e=1/3. The ordered phase is the same order-three scale already used in the exchange architecture, not a new fitted angle.

The equality interaction's magnetic/projector form and initial pointer reference are supplied modelling choices; continuous time, readout time and measurement basis have not emerged from an unconditioned microscopic exchange rule. The statement is **fixed-Hamiltonian state selection**, not irreversible autonomous clocking or proof of fundamental ternary uniqueness.

## 4. Why a single readiness query has a special two/three/four-label limit

Even allowing an arbitrary initial pointer entangled with another ancilla, a single equality phase cannot perfectly distinguish more than four possible labels. Purify the pointer and put p_i equal to its population in query basis i. Conditional pointer+ancilla overlaps for i!=j are

    <phi_i|phi_j> = 1 +(exp(-i theta)-1)p_i +(exp(i theta)-1)p_j.

The mean real offdiagonal overlap is exactly (d-2+2cos theta)/d for EVERY input pointer distribution, because mean p_i+p_j=2/d. For d>4 this is at least 1-4/d>0, proving at least one pair nonorthogonal and perfect readiness extraction impossible. The uniform pointer attains pairwise orthogonality at theta=pi/2,2pi/3,pi for d=2,3,4 respectively.

There is also an exact optimal imperfect success result for this one-query model. Any proposed probe can be symmetrized by preparing a coherent uniform superposition of all permutations with a persistent auxiliary permutation flag. Measuring that flag and relabelling reproduces the original average success; the symmetrized pure conditional state's Gram is exactly the uniform probe Gram above, so the plain uniform probe is at least as good (sets with identical Gram are isometrically equivalent). For d>=5 the optimal g is minimized at theta=pi and is nonnegative; s is decreasing in g, as is evident by differentiating its square-root expression. Hence optimizing even the initial entangled pointer and final arbitrary POVM gives

    s_max(d) = (3d-4)^2 / d^3, d>=5.

This is the familiar one-iteration Grover success expression in this equality-oracle realization, not a claimed new search algorithm. At d=5,7,9 it is .968,.8425655977,.7256515775, respectively. The all-dimension obstruction from average overlap is particularly direct. It does not apply to multiple queries, other Hamiltonians/oracles, or a pointer already informed of the logical label. It shows why treating all possible readiness labels as identically and independently addressable by a single native contact is a restrictive assumption.

## 5. Repair: let eligibility depend on the syndrome, not protected logical information

Use the explicit three-qutrit encoding from the H27 recursive architecture,

    |i_L> = 3^-1/2 sum_j |j,j+i,j+2i>,

with arithmetic modulo three. The code has stabilizers X1 X2 X3 and Z1 Z2 Z3. A supplied known-location shift-error family X1^s, s=0,1,2, produces three mutually orthogonal syndrome sectors of S=Z1Z2Z3, independent of i. Let P_s be the spectral projector of S for omega^s, omega=exp(2pi i/3); set T=X1. Introduce one blank three-level pointer initially |0>. Define the **single fixed Hermitian Hamiltonian**

    H_corr = J sum_(s,t) T^(t-s) P_s tensor |s><t|.

Since T^a changes the syndrome by a, this matrix swaps the actual syndrome coordinates with the pointer. On the full 81-dimensional space H_corr/J is a Hermitian involution (its reverse terms are automatically the adjoints). Therefore at time pi/(2J), evolution is -i H_corr/J and

    T^s|psi_L> tensor |0> -> -i |psi_L> tensor |s>,

for every logical state including arbitrary reference entanglement. Linearity gives the same factorized logical output for a coherent superposition of those known-location errors, while their quantum syndrome record is transferred to the pointer. There is no intervening syndrome measurement, conditional feedback lookup, or schedule of chosen correction gates: the actual occupied syndrome sector determines which term moves amplitude, and the resulting logical information is restored exactly. Unlike the logical-label equality interaction, the pointer outcome probabilities carry no information about the unknown logical state; the upper bound of part 1 is now one, and is attained.

This is a concrete **safe state-dependent eligibility mechanism**: the state determines the action through the syndrome but not the logical information to be protected. It supplies a conditional realization of "forces as error correction" at the model level: a static interaction detects a permissible error sector and restores it while moving its distinguishability into a pointer. It is not a force law, a derivation of gravity, or arbitrary unknown-location correction. The error family, stabilizer and coupling are supplied; the spectral projectors have support on three physical qutrits and are not a proof of two-body geometric compilation. The pointer resource becomes occupied and the time-independent finite model is reversible/recurs; no entropy sink or indefinite irreversible schedule is claimed.

## 6. Executed verification and falsifier

Run `OPENBLAS_NUM_THREADS=1 python eligibility.py` (standalone NumPy). The verifier executes 480 random complex quantum instruments, including multi-Kraus outcomes and arbitrary outcome-specific recovery unitaries, checks the sharp confusion-matrix bound and actual diagonal saturating instruments. It constructs the full equality-pulse matrices in 36 dimension/phase settings, verifies Gram and fidelity, checks 600 arbitrary ancilla-entangled query probes, enumerates repeated classical record distributions through five events (60 controls), and constructs the complete 81-dimensional syndrome Hamiltonian and reference-preserving isometry for all three shifts plus coherent error superposition. All checks passed; largest syndrome involution residual 2.55e-15, logical intertwiners below 7.44e-16. The small number of pulse comparisons at exactly singular Gram values uses root tolerance 5e-8; the principal probabilities and dynamical fidelities are checked at tighter precision.

Concrete research gate: for any proposed autonomous exchange scheduler, specify its actual record instrument and obtain p(y|i) on a native protected basis. Separately benchmark its corrected entanglement fidelity on a retained logical reference, including all outcomes, leakage and timing flags. The analytic confusion-matrix bound is applicable regardless of microscopic device details. Perfectly discriminating logical readiness and perfect arbitrary logical preservation cannot coexist under an exported record. Demonstrating uniformly logically independent readiness with reciprocal error-responsive dynamics, as in the supplied syndrome swap, is a precisely achievable requirement; deriving the native geometry's actual syndrome interactions and their physical energy/current response remains open.
