# Exact physical hybrid memory at a selected cut of an odd-qutrit causal comb

Baseline 49bbb38 (including prior causal incidence and rank-filtered stabilizer-comb census). We now strengthen the earlier Bell-factor lower bound to an exact quantum/classical active-memory resource cost at **any chosen time cut**, arbitrary depth. It is independent of how a native time law might select the comb. Primary literature: Bisio, D'Ariano, Perinotti and Sedlák, Memory cost of quantum protocols (https://doi.org/10.1103/PhysRevA.85.032333), which distinguishes classical assistance and warns that simultaneous memory optimization is generally global; Chiribella–D'Ariano–Perinotti quantum comb realization (https://arxiv.org/abs/0904.4483); mixed stabilizer bipartite entanglement normal forms (https://doi.org/10.1088/1367-2630/7/1/170) and qudit stabilizer entanglement structure (https://doi.org/10.1103/PhysRevA.84.052306). We derive the precise cost in this causal odd-qutrit stabilizer class, not the general problem in those papers.

## 1. Model and theorem

A deterministic n-slot qutrit comb has normalized Choi J with each input and output dimension three and the recursive trace condition. Suppose J is a normalized stabilizer projector described by an isotropic Pauli subgroup L in the 4n-dimensional symplectic F3 label space (arbitrary stabilizer character is allowed).

At cut A|B, A is all earlier I/O factors and B all later I/O factors. Let L_A and L_B be the subgroups locally supported on only one side, respectively. Define

    e = (1/2) rank(omega_A restricted to L);
    c = dim L - dim L_A - dim L_B - 2e.

Then e,c are nonnegative integers. Count the active quantum carrier across this cut as a memory of dimension q, and at most C perfectly distinguishable classical values across the cut, each associated with a q-dimensional quantum block (the classical record can contain outcomes but has no superposition across its labels). Unlimited ancillary systems, measurements and transient workspace are allowed independently on either side; no additional uncounted cross-cut quantum *or classical* correlations or carriers may remain. In particular, the current qutrit itself must count toward q if it bridges the cut. Fresh future inputs are independent of prefix reference systems. The task is to implement the entire deterministic comb exactly, not a postselected process or a single marginal history.

The exact necessary and sufficient condition for implementation under these resources at this chosen cut is

    C floor(q/3^e) >= 3^c.

Equivalently q must be at least 3^e, with sufficiently many classical values to label the independent cross-cut classical trits that cannot fit into the excess coherent dimension. In particular the minimum active quantum dimension with unrestricted classical assistance is exactly 3^e, and at that minimum one needs exactly 3^c classical values. If no classical carrier is permitted (C=1), the minimum quantum dimension including stored classical labels is 3^(e+c). For quantum dimensions that are powers of three, one additional coherent qutrit replaces precisely one classical trit of record capacity.

This is a **single-cut** resource theorem: the realization optimizing one cut may use arbitrarily large memories elsewhere. We explicitly do not assert simultaneous attainability of all independently optimized cuts. Nor do we assert that the geometric compiler is autonomously generated, energy conserving, fault tolerant, or that gate time is free.

## 2. Exact Choi Bell/classical normal form

Use symplectic Gram extraction on the earlier restriction to find e pairs of generators g,h with omega_A(g_A,h_A)=1; global isotropy implies omega_B(g_B,h_B)=-1. Multiplying the remaining generators by these pairs eliminates their local symplectic products with that pair. The two local symplectic normal forms convert g,h into X_A X_B and Z_A Z_B^-1, giving a pure Bell qutrit factor. Repeating exhausts the nondegenerate part. The residual local projection groups commute on both sides.

In the residual group, take bases of the local-only L_A and L_B; choose a complement of dimension c. Its projections on A and B are separately independent modulo their local-only spans, by the definition of support (if a combination's A labels are local-only, subtract a vector in L_A; the result is in L_B). The residual projections are isotropic, so complete each to a symplectic basis sending these vectors into coordinate Z factors. Signs may be chosen in the B basis so the remaining cross generators become Z_(A,i) Z_(B,i)^-1. Local-only generators become Z on distinct local factors. Stabilizer character phases are removable by local Pauli relabeling.

Hence independent local Choi Clifford transformations give

    J_normal = Phi_(A_Q B_Q)^(tensor e)
               tensor (3^-c sum_alpha |alpha,alpha><alpha,alpha|_(A_C B_C))
               tensor tau_(A_L) tensor tau_(B_L),

where local factors are pure one-qutrit stabilizer factors or maximally mixed residual qutrits. Includes e=0, c=0, and arbitrary cut sizes. This explicitly classifies both quantum and classical correlations, rather than using only logarithmic negativity. The local Cliffords are a representation of the Choi state, not necessarily causal temporal operations directly acting on actual past input/output systems.

## 3. Necessity of the exact hybrid memory cost

Let d=3^e and K=3^c. The normal-form classical label alpha on A is uniform over K values, and future B has a perfectly distinguishable copy. The Bell factor of dimension d is pure and independent of alpha. As a mathematical test on the Choi state, condition on projecting A_C onto alpha, and on the actual classical memory record value a. For any such event of nonzero probability, the conditional future state has the required perfectly correlated B_C label and pure A_Q–B_Q Bell factor: a convex mixture cannot give probability one of a projective test unless every positive constituent passes it.

For each fixed classical record a, distinct alpha values with positive probability must be encoded in mutually orthogonal supports of the quantum memory. Otherwise no fixed future quantum channel (including its local independent ancillas and fresh normalized Choi inputs) can distinguish these input memory density operators perfectly. This follows from monotonicity of fidelity or equivalently the trace distance saturation criterion. Each nonzero support for alpha,a must have dimension at least d: the prefix conditional state on A_Q and the active memory has Schmidt number no larger than that support dimension, and a local future channel cannot increase Schmidt number. The demanded final Bell factor has Schmidt number d.

Each q-dimensional quantum memory block can therefore support at most floor(q/d) distinct alpha values for the same classical a. Every alpha occurs with positive probability in at least one classical block. Summing over at most C such blocks gives C floor(q/d)>=K. This argument allows arbitrary instruments, non-stabilizer internal operations, and arbitrary local resources; it only forbids additional uncounted cross-cut carriers.

For approximate protocols, the Bell-factor projector alone also yields a simple robust witness: if a process uses quantum memory dimension q<d at that cut, any resulting conditioned Choi state has Schmidt number at most q across the cut, so its overlap with the target dimension-d Bell projector on the extracted factors is at most q/d, even allowing arbitrary classical assistance. This is not a tight joint approximate cost for failing the classical-label test. It is a concrete intervention-tomography rejection threshold independent of an assumed native exchange gate.

## 4. Sufficiency without violating time-ordered causality

The Choi normal form alone is insufficient to conclude an actual memory implementation, because local Choi basis changes might mix temporally separated past or future factors. We instead explicitly factor the positive Choi matrices into a prefix instrument with memory output and conditional suffix combs and prove the temporal constraints survive.

Conjugate only the prefix by its local normal-form Clifford U_A, leaving the actual suffix I/O basis untouched. For alpha, this gives a block consisting of the virtual prefix A_Q maximally entangled with dimension d of the suffix after its local normal-form embedding, the orthogonal A_C label projector, and fixed local A factors. Project A_C onto alpha and trace A_C/local factors; multiply by K. The result S_alpha on A_Q (reinterpreted as a **memory input reference**) and the actual chronological suffix factors is a positive normalized Choi operator. Every original recursive suffix trace equation survives this linear projection and partial trace on the prefix. The boundary reduction of S_alpha to the virtual memory input is I_d/d, because the virtual Bell factor has maximally mixed A_Q marginal in every alpha component. Consequently S_alpha is a deterministic suffix comb with quantum memory dimension d entering its first suffix slot and with all original later input/output factors unchanged. This is true even though the normal-form Clifford on B would not by itself be a chronological circuit.

For the prefix instrument P_alpha, its Choi is constructed by replacing the maximally mixed virtual A_Q factor of the prefix marginal in label block alpha with a normalized Bell pair A_Q–M_out, assigning probability 1/K, and undoing the prefix normal-form U_A. These are positive instrument elements with a memory output. Their sum after tracing the final memory and label is exactly the original deterministic prefix comb. The standard probabilistic comb characterization therefore realizes them as a causal prefix instrument with the memory and outcome emitted at the cut (regard these as extra final outputs). It may require workspace at earlier internal steps, allowed by the selected-cut question.

Link the prefix memory M_out to the suffix input M for the chosen label alpha. The normalized Bell Choi link reconstructs the original block; summing alpha reconstructs J exactly. This uses a qutrit Bell-memory *channel*, not preshared uncounted quantum entanglement across the cut. Operationally store the d-dimensional coherent memory and alpha until the suffix. If C floor(q/d)>=K, partition the K alpha values among the at most C classical labels with no more than floor(q/d) values per label, and use mutually orthogonal d-dimensional blocks of the q-dimensional quantum memory. On the future side the block can be read without disturbing its d-dimensional quantum payload, then run S_alpha. This proves the sufficient condition with precisely the stated resources.

## 5. Census and what it tells us

For two-slot W33-derived causal stabilizer subspaces, let k=2-dim L_1. The extension quotient from the preceding pass uses a linear map A:U_output -> K_logical direct sum I_new, with output rank r<=2. Write A_K for its projection to the residual earlier symplectic quotient. The last-only subspace has dimension r-rank A_K: earlier components vanish modulo L_1 iff the class has zero K component, and any actual earlier L_1 component can then be removed by another stabilizer. Therefore c=rank A_K-2e. For a rank-two extension e=1 exactly when the two K images have nonzero symplectic form; rank-one/zero extensions cannot give a Bell factor. This refines every geometry in the earlier two-slot census by its exact selected-cut memory cost.

    (e,c)    exact memory at quantum minimum    geometries
    (0,0)    no cross-cut record                   3,721
    (0,1)    one classical trit                   48,576
    (0,2)    two classical trits                  46,080
    (1,0)    one coherent qutrit                 172,368

The 3,721 product cases are 61^2, a useful independent check from the first single-slot census. This is an unweighted geometry count, not an assumed natural probability distribution. It further distinguishes the earlier 98,377 classical-memory cases by their actual record requirements. In this two-slot class the quantum-memory cases have no *additional* perfect classical trit required; coexistence becomes possible at later cuts of deeper processes. The executable finds a three-slot example with (e,c)=(1,1), requiring one coherent qutrit plus one classical trit, or dimension-nine coherent memory if no separate record is permitted. Other three-slot examples require two simultaneous quantum qutrits across a selected cut (e=2). Hence interpreting each input/output pair as a single temporal qutrit does not generically make arbitrary-depth native memory one-qutrit-sized.

For completeness the previous observation extends to arbitrary depth: if every contiguous prefix Gram omega_A|L vanishes, then the Gram on each individual slot vanishes (difference of consecutive prefix forms). All local projected Pauli groups commute. The entire stabilizer Choi is diagonal in orthogonal products of local slot eigenspace projectors, with a joint classical distribution over their labels. The recursive trace equations and orthogonality ensure each conditional slot mixture is a valid TP channel, so the weighted label components form a CP instrument conditioned on past labels. Store those past outcomes classically. Thus for stabilizer combs, classical memory at every cut is possible iff all prefix Gram ranks vanish. This is an unrestricted classical-capacity statement, not simultaneous finite optimum across all cuts.

## 6. Executable controls

Replay OPENBLAS_NUM_THREADS=1 python temporal.py; emits frozen temporal.json. Exact enumerations of projected-rank extension pairs (through 729x729) certify the cost distribution. The numerical verifier constructs local symplectic basis completion, explicit Clifford normal forms on the prefix factors, and actual physical chronological suffix conditional Choi states; each suffix is checked for all recursive TP equations, not merely total trace. It tests 36 sampled two-slot cases and 10 selected cuts in five sampled three-slot cases (including six-qutrit 729x729 Choi matrices), checks full normal-form reconstruction, uniform label probabilities, and conditioning. Maximum Choi reconstruction residual 1.17e-16, conditional suffix recursive-causality residual 2.37e-16, probability error 7.78e-16. The exact cost theorem is algebraic; those finite controls are double precision and do not certify a hardware compiler.

No external record channel is hidden in this theorem: every cross-cut memory label is costed, and the Bell qutrit count is an actual coherent Hilbert-space dimension lower bound. The abstract optimal strategy uses supplied general quantum instruments and time ordering; a native record exchange, conserved energy, physical phase reference and error-protected implementation are separate constraints. This resolves an exact resource subproblem for causal stabilizer temporal self-entanglement, not the physical origin of time or a solved TOE.
