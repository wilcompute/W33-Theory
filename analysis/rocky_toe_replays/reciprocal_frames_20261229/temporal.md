# A temporal quantum-code memory theorem: protection is not free serialization

Intake cf6ca0e5772b5 (Pass 13140 reservation), previous be243d6480803 (Life 0.54 and frame_selection_20261229/records.md). That packet established high-order temporal orientation invisible to proper subsets, and distinguished directed latent write-back from common causes only when the latent record itself could be edited. Here we ask a different question: can Wil's single qutrit input/output interpretation preserve arbitrary temporal quantum information, rather than preselected classical orientation? We derive an exact coherent-memory cost for the repository's recursively encoded H27 carrier. This is not about reinterpreting two simultaneous physical qutrits as one, nor about a completed TOE.

Primary context: [Schön et al., sequential generation of entangled multiqubit states](https://doi.org/10.1103/PhysRevLett.95.110503); [Bisio et al., memory cost of quantum protocols](https://arxiv.org/abs/1112.3853); [Giarmatzi and Costa, witnessing quantum memory](https://quantum-journal.org/papers/q-2021-04-26-440/); [Pollock et al., operational Markov condition](https://doi.org/10.1103/PhysRevLett.120.040405). Sequential matrix-product state generation and memory witnesses are established. The novel project-specific contribution is a closed all-order minimum memory curve, valid over every possible temporal ordering, for the native concatenated erasure code, and its robust measurable Choi-fidelity bound.

## 1. Setup and statement

Encode an arbitrary unknown input qutrit j using the native map

    |j> -> 3^{-1/2} sum_{a in F3}|a,a+j,a+2j>.

Recursively encode each output share ℓ times to give [[3^ℓ,1,2^ℓ]]_3. We want to emit the shares in a temporal stream, one output qutrit per use (any fixed order of the leaves). Once a share leaves the source it cannot return or interact with it again. The source has finite persistent quantum memory, fresh local workspace during a use, and may have arbitrarily large classical memory. There must be no preshared quantum resource crossing a time cut outside the counted persistent quantum memory. The reference used to test an unknown input is inaccessible to the source.

**Theorem.** The smallest possible peak coherent memory dimension between uses, including the initial logical input, is exactly

    M_min(ℓ)=3^{ℓ+1},

i.e. ℓ+1 persistent qutrits, attained by an appropriate depth-first sequential encoder. Equivalently, for target distance d=2^ℓ, at least 1+log_2 d qutrits of persistent memory are necessary. The lower bound holds over every ordering of the 3^ℓ output leaves. Thus one propagating physical qutrit may carry successive emitted time bins, but a single retained qutrit cannot implement the full protected temporal process even at level one.

Example: 3, 9, 27, 81, 243 emitted qutrits yield distances 2,4,8,16,32 and need 2,3,4,5,6 retained qutrits respectively, rather than keeping every physical share at source. These are exact abstract memory counts, not pulse counts or clock scheduler derivation.

## 2. Rank recursion and weighted-cut equivalence

Adjoin an input reference R and use the normalized Choi state. Each of the (n−1)/2 internal nodes (n=3^ℓ leaves) supplies a fresh uniform field variable a_v. Including the input j the uniform codeword superposition is

    |C> = 3^{-D/2} sum_{t in F3^D} |C t>, D=(n+1)/2,

where C is the (n+1) by D linear map yielding R=j and all leaf labels. C has full column rank. For subset S of leaves, define d(S) as dimension of the kernel of projection onto S, excluding R. Let b(S)=1 if this kernel forces the root input j=0, else 0. At a leaf the (d,b) of empty/selected are (1,0)/(0,1). If child subtrees have d_i,b_i and s=sum b_i, then

    d(S)=2−min(2,s)+sum_i[d_i−1+b_i],   b(S)=1{s≥2}.

Indeed, a child whose selected labels force its input to zero imposes a+i j=0. Any two of the three forms are independent, so at least two constraints force both a and j zero; otherwise the root j is still arbitrary. Residual child kernel freedoms contribute d_i−(1−b_i). In particular b(T)=1−b(S) for complement T.

For any split A=(R,S), B=T, the logarithmic Schmidt rank e_1 is

    e_1 = rank(C_A)+rank(C_B)−D = D−d(S)−d(T)+1−b(S).

For the split S|(R,T), denote the corresponding rank exponent e_0; e_0=D−d(S)−d(T)+b(S), so e_1−e_0=1−2b(S). Proof of the formula and flat nonzero spectrum: two codewords agree on one side iff their difference lies in that projection kernel. Decompose F3^D into cosets of the direct sum of the two kernels. The normalized equal superpositions on either side within each coset are orthogonal between cosets. Each coset has identical size. This gives precisely 3^e equal Schmidt coefficients of magnitude 3^{-e/2}.

Let A=sum_i e_{0,i}, B=sum_i e_{1,i}. Substituting the kernel recursion into the formula yields

    e_0=min(A,1+B),  e_1=min(1+A,B).

This is exactly the mincut recurrence on a tree with edges of unit capacity, one input-reference leaf and three child subtrees at each internal node. Assign each internal node to either of the two sides and count crossing edges. No general tensor-network mincut equality is assumed; it follows in this particular CSS network from explicit rank recursion. The local four-qutrit Choi tensor is AME(4,3).

## 3. Exact ordering-independent lower bound, and saturating order

After k=(n−1)/2 outputs, the future contains (n+1)/2 leaves. Consider any edge cut separating (R, emitted leaves) from future leaves. Root the tree at R, on the past side. For a cut edge pointing into a future-side component, assign +3^j for its descendant leaf count; for a cut edge pointing back into the past assign −3^j. Each descendant subtree has 3^j leaves. Telescoping the indicator of leaf membership along paths yields

    (3^ℓ+1)/2 = sum_over_cut_edges (±3^j).

The left side has unique balanced-ternary representation 3^ℓ−sum_{j=0}^{ℓ−1}3^j, with ℓ+1 nonzero digits. Any signed-power representation has at least this many terms: combine equal exponents and normalize each coefficient by a balanced ternary carry. Carrying a coefficient with magnitude ≥2 to a balanced digit and next-place coefficient never increases the sum of absolute coefficients. The optimal signed representation is therefore at least the balanced-digit weight. Thus e_1 for every balanced-cardinality cut is at least ℓ+1, regardless of output order.

For depth-first emission, each current internal node has p=0,1,2 fully emitted children, at most one partially emitted child, and all other children empty. A completed subtree contributes e_0=1,e_1=0; an untouched one contributes e_0=0,e_1=1. By the recurrence above both e_0 and e_1 at the parent are at most one plus max(e_0,e_1) of the partially emitted child (use e_1−e_0=±1). Induct from ℓ=0, where both are ≤1. All depth-first cuts have e_1≤ℓ+1. Some order cannot do better because the central cut has e_1≥ℓ+1.

The sequential isometries achieving the bound are obtained by successive Schmidt decompositions of |C>. Factor the Choi tensor starting from R; its marginal is I/3, so the first right Schmidt space is exactly the input Hilbert space. At each step the previous memory space embeds isometrically in the one-qutrit output times the next Schmidt space. Iterating produces the target Choi isometry and hence the encoder for *every* input, not just |j>. Local expansion of the original H27 tensor is a simple Clifford routing: prepare a uniform a, copy a to the first output, map memory (a,j) to (a+j,a+2j), whose inverse is (a,j)=(2b−c,c−b). Direct naive tree expansion may keep more pending registers than the optimal Schmidt-compressed construction. The memory theorem concerns persistent register capacity, not an optimized native gate compiler, workspace peak, or autonomous control implementation.

## 4. Approximate and operational form: quantum memory witness

The lower bound survives unlimited classical side information and imperfect encoding. At any cut, conditional on a classical history, the physical memory of dimension M mediates the entire quantum connection between R/past and future. Therefore the generated Choi state has Schmidt number at most M across that cut. A pure target with flat Schmidt rank r satisfies squared overlap of any normalized Schmidt-rank-M vector with the target ≤min(1,M/r) (Schmidt truncation or singular-value bound). Convex decomposition gives the same fidelity bound for a mixed source:

    F = <C|rho|C> ≤ min(1, M/3^{ℓ+1})

at the balanced-cardinality cut, for every temporal output order. A machine short by one persistent qutrit has F≤1/3, independent of ℓ. A classical-only machine (M=1) has F≤3^{−ℓ−1}. This is stronger than a merely symbolic assertion of temporal self-entanglement: even approximate implementation of a protected single-carrier temporal process has a measurable coherent memory requirement.

A physically local, trusted witness can read this F without full tomography or retaining every output at the detector. The uniform CSS code state has stabilizers X(C_i) for the D columns and Z(H_i) for a D-row basis H of ker C^T. Their commuting products form a stabilizer group of size 3^{n+1}. Its uniformly averaged operator is |C><C|. Choose a random stabilizer independently of the source, measure the single-share Pauli factors on each emitted share (including R), and form the real part of their product of eigenvalues. This is in [−1,1], expectation F exactly, and uses no collective entangled measurement. The fidelity distinction F=1 vs F≤1/3 is certified by threshold 2/3 with ≤67 independent ideal tests for two-sided Hoeffding error ≤5% (conservative bounded-outcome estimate). The Pauli settings and measurement devices are trusted and independent of source preparation; errors, loss of a chosen record, faulty optical controls or hidden quantum side channels can invalidate the certificate. This is not a device-independent dimension witness. The source still needs ℓ+1 quantum memory; a detector can read and discard each share for this particular witness. Previous hidden-parity observations had exponentially weak fixed-observable contrasts; here the randomly selected stabilizer identity projects onto a specified protected process and supplies a constant memory-fidelity gap, at the cost of knowing the code and measuring full histories.

## 5. Broader odd-arity generalization (analytical)

Let n=2t+1, field size q≥n, and use polynomial shares f(x_i) at n distinct field elements x_i, with the input j the leading coefficient of degree ≤t and t uniform lower coefficients. Any t+1 evaluations determine f, and any t or fewer are independent of j; the Choi tensor is AME(n+1,q). The native H27 case is n=q=3. Concatenate ℓ times. Its CSS uniform code has D=(n^ℓ+1)/2 variables. The root kernel recursion replaces 2 by t+1 and b=1{s≥t+1}; any ≤t homogeneous evaluation constraints leave the leading coefficient arbitrary and t+1 or more force f=0. Substitution yields precisely the same e_0/e_1 mincut recurrence with n children. The number of future leaves at the balanced cut is (n^ℓ+1)/2=n^ℓ−t sum_{j<ℓ}n^j, whose balanced-base-n digits are 1 and ℓ copies of −t. Normalizing coefficients to the symmetric digit set [−t,t] never increases their ℓ1 weight, so the mincut is at least tℓ+1. In depth-first traversal with p completed children, one partial, and n−p−1 empty, recurrence gives e_0=min(p+e_0(child), 1+n−p−1+e_1(child)) and e_1=min(1+p+e_0(child),n−p−1+e_1(child)); both are ≤t+max child's e. Consequently the exact optimum is tℓ+1 persistent q-dimensional registers. This generalizes the link between balanced numeral systems and the resource required for recursive temporal protection. Here the native ternary replay tests the concrete H27 family; the generalization follows from the explicit polynomial-rank argument.

## 6. Reproduction and limits

Run python temporal.py (NumPy). The frozen JSON report is actual stdout. Exact modular Gaussian elimination independently reproduces all cuts at levels 0–2, and 200 selected masks per level at 3 and 4, including 100 balanced masks. All DFS prefixes were tested through level 6 (729 outputs, 7 retained qutrits). Dense Schmidt matrices at levels 1 and 2 confirm ranks 9 and 27 with flat nonzero squared singular values and explicit rank-M partial sums; maximum residual 9.02e−17. The complete native uniform codewords at levels 1 and 2 verify all CSS generators and orthogonality, and all nine elementary routing input combinations invert exactly. The exact theorem covers arbitrary ℓ; the finite tests certify the implementation rather than establishing the all-order claim by extrapolation.

This is not evidence that a single photon contains arbitrarily many independent protected degrees without extra modes, that W33 itself selects time, or that gravitational dynamics follows from a Schmidt rank. It establishes a rigorous resource law for an unknown input encoded into time-ordered records. A genuinely autonomous implementation would still have to supply coherent memory, work resources, boundary leakage control, local gates, and a clock-independent eligibility rule.
