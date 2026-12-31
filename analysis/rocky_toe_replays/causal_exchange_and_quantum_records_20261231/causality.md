# A sharp causal-memory tradeoff for one shared photon process

## Context and scope
One underlying photon process is a possible ontology, but a single universally accessible coherent qutrit memory with two spacelike ports would be a concrete physical model. Prior Life work (sections 08zzd, 08zzf, 08zzl, 08zzzs), the native partial-SWAP collision experiment, Hankel memory-dimension discriminator and finite-mode Bell routing establish distinct causal tests. Here we derive a **sharp transfer versus commutator identity/bound** for arbitrary second-port unitaries, not merely a selected pair of partial swaps. This is a finite-dimensional model with independent local controls, not a theorem excluding all single-photon interpretations or a general AQFT factorization.

Background: [Beckman, Gottesman, Nielsen and Preskill, Causal and Localizable Quantum Operations](https://arxiv.org/abs/quant-ph/0102043); [Renner and Wolf, Commuting Quantum Operations Factorise](https://link.springer.com/article/10.1007/s00220-026-05655-9); [Kay, Kaszlikowski and Ramanathan, Optimal Asymmetric Quantum Cloning](https://arxiv.org/abs/1208.5574). We use elementary finite matrix algebras and a mixed-blank spectral bound, not a claim to originate no-signalling or no-cloning.

## 1. Exact commutator-versus-access identity

Let A,M be d-dimensional, B dimension b. A interacts with memory by
U = sqrt(1-t) I - i sqrt(t) S_AM, 0<=t<=1.
B uses arbitrary unitary V_BM. Use normalized Hilbert-Schmidt norm ||X||_n^2=Tr X†X/dim(X), invariant under adjoining identities. Define the conditional expectation W=Tr_M(V)/d. Since S conjugates V_BM to V_BA, both are unitary and the normalized inner product of these two embeddings equals Tr_B W†W/b. Therefore exactly

    epsilon^2 = ||[U_AM,V_BM]||_n^2
              = 2t (1 - ||W||_n^2).

For t>0 exact commutation forces V=W⊗I: W is the Hilbert-Schmidt orthogonal projection onto B-only operators, and ||V||_n=1. A memory port with any nontrivial partial SWAP excludes every other commuting unitary that genuinely acts on the same memory.

Moreover W is a contraction. Minimizing over B-only unitaries Q by polar decomposition gives

    min_Q ||V-Q⊗I||_n^2 = 2-2 Tr|W|/b <= 2(1-||W||_n^2) = epsilon^2/t.

Thus robust approximate commutativity implies approximate trivial access. This is a normalized HS statement (not a dimension-free diamond-norm bound); dividing by sqrt(t) matters for weak first-port access. All 120 independent Haar unitary tests across six dimensions satisfy the identity to 9e-16 and the polar formula to 2e-15.

## 2. Sharp quantum transfer bound, not only a commutator proxy

For b=d, prepare B maximally mixed and M half of a maximally entangled pair with an external reference. Let K be entanglement fidelity of the memory retained in M after V; let F be entanglement fidelity transferred to B, both relative to the identity. Kraus expansion directly gives

    K = ||Tr_M(V)/d||_n^2
    F = ||Tr_M(S_BM V)/d||_n^2.

These quantities are measured on separate identically prepared trials. For any input pure |psi> at M, the output joint state V(I_B/d ⊗ |psi><psi|)V† has d equal nonzero eigenvalues 1/d. The sum of pure-state overlaps of the two marginals with |psi> is the expectation of
P_psi⊗I+I⊗P_psi. This operator has eigenvalues 2 (once), 1 (2d−2 times), 0 ((d−1)^2 times). The Ky Fan bound on its expectation in a normalized rank-d projector is (2+d−1)/d = 1+1/d. Averaging over pure states and using F_avg=(d F_e+1)/(d+1) yields

    K + F <= 1 + 1/d^2.

The bound is achieved by every partial SWAP V, with K=1-u+u/d² and F=u+(1-u)/d². Combining step 1 with this spectral result gives the **sharp** feasible tradeoff

    F <= 1/d^2 + epsilon²/(2t).

Equality is attained throughout 0<=epsilon²<=2t(1−1/d²) by choosing u in [0,1]. It compares the quantum information actually read from M to how badly the two port operations fail to commute. This is stronger than the general universal cloning bound under the stated maximally mixed blank restriction. It is not claimed for arbitrary cold blanks, arbitrary shared entanglement, nonunitary channels, or externally controlled record resets.

For the complete A→M→B process, with initial M also maximally mixed and A's input arbitrary, the first write is depolarizing with parameter t. The read from M→B is unital because B begins maximally mixed. Consequently the complete transfer fidelity is
    F_AB = 1/d² + t(F−1/d²) <= 1/d² + epsilon²/2.
This is an experimentally operational end-to-end bound with no residual division by the first-port strength. It is also saturated by the partial-SWAP family. It is a fidelity bound, not an upper bound on every possible signalling observable. Direct composition of the two Kraus lists through d=5 verifies the identity.

Explicit Kraus checks and mixed-blank spectral tests through d=5 have residuals <1e-15. The partial-swap family attains the boundary to 3e-16.

## 3. Operational spacelike falsifier

Two actual partial SWAPs with strengths t,u have commutator operator norm sqrt(3tu): the two swap products are mutually inverse 3-cycles, so their difference has eigenvalues 0,±i sqrt(3) (nonzero standard permutation subspace for d>=2). With M initially I/d, B initially I/d, and A chosen as either of two orthogonal pure states, if A goes first, B's marginal is (1-tu)I/d+tu rho_A. If B goes first it remains I/d. The trace distance of B's two possible outputs is exactly tu, and optimal binary readout success is (1+tu)/2. One hundred full triple-register checks verified both orders and norms, through d=5.

Native order-three partial swaps have t=u=3/4. The common memory port comparator predicts epsilon²=1 at d=3, operator commutator norm 3sqrt(3)/4, forward trace distance 9/16, and optimal binary discrimination 25/32. Reordering erases that dependence. A genuine spacelike experiment with uncontrolled communication excluded requires *zero* operational signal: the naive globally available noncommuting memory model is incompatible with this, even though later timelike experiments are legitimate. Entanglement/indistinguishability of photons does not establish such a port. In the actual universe, local controls must respect causality.

## 4. Commuting multiport memory requires adequate independent quantum factors

For general commuting overlapping unitaries U_AM and V_BM, write their coefficients in matrix units on A and B. Equality of the two product orders implies every coefficient U_ij commutes with every V_kl. Since the two full unitaries commute with each other's adjoints, the corresponding unital *-algebras commute. The finite-dimensional decomposition of one gives H_M=direct sum_q C^{l_q}⊗C^{r_q}, on which its algebra acts on the first factor and the other in its commutant on the second. Classical block labels may be shared; quantum data factors may not. Two full independent qutrit algebras on the same active block require l_q,r_q>=3 and thus at least nine memory dimensions in that block. One qutrit permits either a single nonabelian port or distinct direct-sum/classical labels, not two independent full quantum ports. This is a finite matrix statement under exact microscopic commutation, stronger than merely assuming no observed signal for a particular initial state.

Integer direct-sum factor layouts through dimension12 were enumerated. No same-block nonabelian pair below 4, no two qutrits below 9. A nine-dimensional tensor factor model makes the commutator zero while supporting two separate memory interactions; a subsequent causal exchange between the factors can still give timelike process correlations. This is the constructive alternative to a globally accessible single-qutrit substrate.

## 5. Interpretation and proposed experiment
Select a calibrated first-port partial swap, tomographically measure the second-port transfer fidelity on a mixed blank, and measure the commutator by a controlled reversal of the two orders on a laboratory shared register. Check the exact frontier above before considering a spatially separated implementation. In a genuinely spacelike setup by randomized input choices and local outcomes one can exclude the naive unconditional memory model, not establish a universal photon merely from a null result. Past pulse dependence in a timelike channel is compatible with ordinary environmental quantum memory. For a TOE based on time as exchange count, causal scheduling or spatially local factorization is indispensable. This makes Ilya's question quantitatively falsifiable in the specific hypothesis, while explicitly not claiming that every photon is distinct or one photon.

Run `OPENBLAS_NUM_THREADS=1 python causality.py`. Frozen JSON records all numerical checks. Exact algebraic proofs above do not rely on random sampling.
