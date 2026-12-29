# Many-slot causal stabilizer count and simultaneously minimal memory compiler

Prior one-slot work classified 3,875,689 processes and proved minimal memory at its unique temporal cut. We extend the construction to N chronological input/output qutrit pairs X_j,Y_j (N−1 interventions/slots) with normalized comb Choi operator rho. The usual causal trace conditions are Tr_(Y_j) rho_prefix(j)=rho_prefix(j−1)⊗I_(X_j)/3. See [Chiribella, D'Ariano, Perinotti, Theoretical framework for quantum networks](https://arxiv.org/abs/0904.4483). We restrict to Choi operators that are single stabilizer mixed states, not general convex mixtures.

## Exact all-N recursion

Let C_j(k) count admissible rank-k stabilizer subgroups on j pairs including their phases; initialize C_0(0)=1. For the append of a new pair X,Y, K=S∩{Y=0}, where S is the current isotropic subgroup. Causality implies X=0 in this intersection, so K is an admissible prefix subgroup of dimension k. In K^⊥/K the left residual symplectic W has dimension 4j−2k, and the quotient extension S/K projects injectively into Y, of rank t=0,1,2. It is a graph of a linear map from that subspace into W⊕X of dimension d=4j−2k+2. Required graph isotropy is pairing reversal. There are g_0=1, g_1=4·3^d, g_2=(3^d−1)3^(d−1) possibilities (zero plane, four lines with arbitrary image vector, or full Y with ordered target pair of alternating product −1). Each previous phase choice has 3^t extensions. Consequently

    C_(j+1)(k+t) += C_j(k) · g_t(4j−2k+2) · 3^t.

Exact counts by N:
- 1 (no slot): 325.
- 2 (one slot): 3,875,689.
- 3 (two slots): 3,915,224,909,677.
- 4 (three slots): 271,329,390,343,754,408,017.
- 5 (four slots): 1,768,128,659,702,375,525,071,434,251,029.

Counts include all independent stabilizer characters. Distinct Choi processes tested on full CP instruments, not necessarily separated by TP-only probes. Pure combs force each step's t=2 and prior rank maximal; no residual W remains, so each pair's plane is an independent anti-symplectic graph. Pure count 216^N; no pure causal stabilizer comb requires memory.

## Simultaneously optimal memory at every cut

Given rho, pick any cut j between complete pairs. On bipartition L_j|R_j of earlier/later Choi coordinates let k,l count local stabilizers, m=rank S−k−l be number of correlation generators, e be half the rank of their restricted left alternating form, and c=m−2e. Bipartite symplectic reduction gives e EPR pairs, c perfectly copied classical trits, and unrelated local factors. Minimum persistent dimension at this cut alone is 3^(e+c): distinguishable classical labels require orthogonal memory sectors and EPR Schmidt-number rank in each sector is ≥3^e. Future input references are independently prepared in the Choi experiment, so neither can carry free information into the memory lower bound.

A separate minimum per cut is not generally proof of simultaneous compilability. For this stabilizer subclass we can construct all transitions together, as follows.

For each cut j define a compression channel C_j:R_j→M_j by applying the right-side canonical Clifford, discarding unrelated canonical factors and dephasing the c classical modes. Define D_j:M_j→R_j by dephasing those modes, preparing the discarded fixed/mixed factors, and undoing that same Clifford. The exact stabilizer canonical form implies (id_L⊗D_j C_j)(rho)=rho. These maps are stabilizer channels; M_j has dimension 3^(e_j+c_j). This is a construction on Choi coordinates initially, not an assumption that a physical controller can touch input references.

Define the jth transition abstractly as

    Q_j = (id_(X_j Y_j) ⊗ C_j) D_(j−1) : M_(j−1) → X_j Y_j M_j.

The initial M_0 and final M_N are trivial: D_0 prepares the given full Choi state, C_N traces no additional factor. To prove Q_j is physically realizable as a channel with input M_(j−1)⊗wire-input and output wire-output⊗M_j, we require its X_j marginal be I/3 independent of its memory input. The global prefix causal equation imposes this independence on the actual pretransition joint L_(j−1),M_(j−1) state. For the EPR modes, that joint state contains all quantum matrix units with linearly independent left partners; for classical modes, all diagonal labels with distinct left partners. Taking those independent left coefficients of the causal equation yields Tr_(Y_j M_j) Q_j(E_ab⊗|h><h|)=δ_ab I/3 for every quantum matrix unit and classical label. Off-diagonal classical terms are killed by D_(j−1) anyway. Hence the equation holds on all memory operators, not just on the realized input state. Reinterpret the normalized Choi of the CPTP map Q_j as a Choi operator with inputs M_(j−1),X_j and outputs Y_j,M_j: positivity already holds, the input marginal is I/(3 dim M_(j−1)). Thus it defines the desired causal physical transition.

Induct: before stage j, the generated prefix+memory state is exactly (id⊗C_(j−1))(rho). Applying the actual transition to memory and half a fresh maximally entangled wire-input pair gives (id⊗id_pair⊗C_j D_(j−1) C_(j−1))(rho)=(id⊗C_j)(rho), using the exact right recovery property. At last j=N this is rho. All Q_j Choi operators are stabilizer states because Clifford, preparation, computational dephasing, discarding, and Choi preparation preserve that subclass. The preceding tableau purification-to-Clifford circuit compiler therefore yields actual stabilizer pre/post operations at every stage. This realizes every cut minimum simultaneously; no persistent register larger than its cut's lower bound is needed. The construction may require substantial local temporary ancillas. It counts all persistent classical/quantum registers across cuts, and does not assume free pre-shared resources. It is a supplied sequential program, not an autonomous microscopic clock law.

## Sharp worst-cut dimension

At cut j there are 2j earlier qutrit Choi factors and 2(N−j) later factors. Thus e+c≤2 min(j,N−j). Equality at **all cuts in one comb** is attainable: pair time i with N+1−i, for i=1..floor(N/2), and assign two classical Bell-label-copy stabilizers per matched pair. They are products of X_X X_Y Bell shift stabilizers on the two times, and Z_X Z_Y^-1 Bell phase stabilizers on both times. Independent later-output coordinates force every prefix causality condition exactly. Each crossed matched pair stores two classical labels; min(j,N−j) pairs cross the cut. Worst dimension=3^[2 min(j,N−j)], attained even with no temporal-cut EPR correlations. Operationally sample an independent two-trit label at the earlier matched time and apply its Bell-labelled Pauli channel; keep the label until its partner time and apply the inverse-label Pauli; discard it only after the use (if closed reversible, export/reset cannot be free). Other inputs are not duplicated.

A hybrid witness replaces odd-index matched pair copy records by one EPR bypass linking an early input reference to the late output, fixes the early output in |0>, and discards late input. This retains one coherent qutrit across that interval. The verifier constructs both full tableaux for N=2..8, computes each prefix causality condition by rank of trailing output versus all trailing coordinates, and extracts e,c from restricted symplectic forms at every cut. All 14 witness tableaux pass; predicted mixed classical/quantum memory profiles match exactly. It also tests residual alternating hyperplane counts by direct enumeration of 199287 pairs across d=2,4,6,8,10. General counting uses BigInt recursion and exact symplectic argument, not brute-force enumeration of all N-pair Choi states. The simultaneous compiler is proved analytically; replay tests the resource profiles and count recurrence, not all compiled circuits.

Run node dec29j_temporal.js. Checked the repo baseline 26348d22 exactly at master at start and read its paired-control temporal record report. No physical time law, interacting field derivation or foundational gravity assertion is made.

