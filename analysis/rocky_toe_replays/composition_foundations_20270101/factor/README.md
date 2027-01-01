# What anonymous exchange does not specify: the quantum subsystem and its phase anchor

The previous causal-holonomy pass reconstructs incidence from marked tensor transpositions. It assumes the *sites already have a tensor-product interpretation*. We now grant even more data: every diagonal site occupation measurement, a known all-zero blank, and every full or partial swap on a connected graph. There remains an exactly classified ambiguity in the off-diagonal observable algebras. This is related to the established operational relativity of tensor product structures (Zanardi, Lidar & Lloyd, [PRL 92, 060402](https://doi.org/10.1103/PhysRevLett.92.060402)) and to quantum reference frames and superselection (Bartlett, Rudolph & Spekkens, [RMP 79, 555](https://doi.org/10.1103/RevModPhys.79.555)). Our contribution is the explicit marked-exchange classification, exact phase-anchor repair and quantitative bad conditioning. It does not claim that representation-equivalent descriptions with all observables transformed are distinct physical worlds.

## 1. Exact residual freedom

In H=(C^d)^⊗n, let E_{i,a} be the projectors onto occupation a of site i. Their joint eigenspaces are one-dimensional. A unitary commuting with each E is therefore diagonal:
   
    W|x> = w(x)|x>, |w(x)|=1.

Connected primitive swaps generate every permutation. Commuting with the swaps is equivalent to w being invariant under site permutations. Hence w depends only on histogram h=(n_0,...,n_{d-1}), sum n_a=n. Conversely every such phase commutes with all the data, including arbitrary coherent products of partial swaps, and fixes the blank up to an unobservable phase. It preserves every basis population and any exchange-history trace. Thus the connected group of residual unitaries modulo global phase is the torus of dimension

    M−1, M=binomial(n+d−1,d−1).

The product of identical single-site diagonal rotations corresponds to a linear function of the histogram, a (d−1)-torus modulo common phase (it has a finite kernel). After quotienting these ordinary local basis changes, the residual nonproduct dimension is M−d. This classifies the unitaries *fixing the given marked observations*; it is not a classification of arbitrary tensor factorizations without those data.

Take standard site algebras A_i and the transformed A'_i=W A_i W†. The occupation projectors, primitive swaps and blank state are literally the same operators/ray. The new algebras commute pairwise and generate the same full matrix algebra, and swaps transport them in exactly the same way. Their transverse generators may nevertheless be entirely different in a fixed laboratory factorization.

## 2. Explicit all-site ambiguity and entanglement change

Let ζ=exp(2π i/d), and choose the symmetric phase W=∏_{i<j} CZ_ij, i.e. w(x)=ζ^{Σ_{i<j}x_i x_j}. It works for every d≥2. With cyclic shift X_i and phase Z_i, 

    W X_i W† = X_i ∏_{j ≠ i} Z_j.

The old site operation and new site operation have supports one and n respectively in the same original tensor convention. The product |+>^n becomes the all-to-all graph state. For any proper nonempty bipartition its cross phase is ζ^{(Σ_A x)(Σ_B x)}; the residue of each sum is uniform, so its Schmidt spectrum is exactly d copies of 1/√d. Across **every** cut a state with zero entanglement can thus have log d entanglement relative to the alternate subsystem algebra (W† gives the same Schmidt spectrum). This is the familiar graph-state mechanism (Hein et al., [PRA 69, 062311](https://doi.org/10.1103/PhysRevA.69.062311)); here it is an indistinguishability counterexample to choosing sites using the exchange ledger alone.

For qubits W=(-1)^{N(N−1)/2}, N=sum occupations. It therefore also commutes with *every* number-conserving unitary and observable, not just permutations. Any such physical record cannot fix the phase anchor. This is an exact all-size counterexample. The two tensor conventions only become distinguishable when the reference and its coupling are independently held fixed. One must not claim physically detectable differences between passive changes of convention.

## 3. A single calibrated transverse generator repairs it

Give one marked site the actual cyclic shift X_i (from a physical reference, not an arbitrary representation choice). Commutation with X_i means w(h)=w(h−e_a+e_{a+1}) whenever a is present. The histogram graph is connected: each particle can be advanced cyclically to any value. Consequently W is scalar. Equivalently, conjugation by path swaps transports the calibrated anchor to every site; together with the known diagonal measurements they generate the full tensor matrix units. This is a constructive exact sufficiency result conditional on the anchor. No anchor is derived from the swaps or the blank.

If W is not product and its dressed X_i is not local, its support is all n sites. Indeed the dressed operator is invariant under permutations of all sites except i, so the set of other sites in its support is either empty or the whole set. If the dressed shift is local, its phase derivative only depends on x_i, identical on every site by symmetry. Integrating the differences yields a product of identical onsite phases. Thus each nonproduct ambiguity has globally supported transverse shifts.

## 4. Finite precision and growing volume

Let normalized Hilbert--Schmidt norm use the full uniform trace. For any symmetric phase function w on Z_d^n, write its Fourier coefficients. The sum of squared one-coordinate cyclic differences is

    Σ_i E|w(x+e_i)−w(x)|²
      = Σ_k |w_hat(k)|² Σ_i 4 sin²(πk_i/d)
      ≥ 4 sin²(π/d) (1−|E w|²).

All summands on the left agree by permutation symmetry. Therefore a single anchor obeys 

    ||[W,X_1]||_HS^2 ≥ (4 sin²(π/d)/n)(1−|Tr W/d^n|²).

Exact anchor uniqueness is not uniform robust uniqueness. An explicit nonproduct twist for qubits is w(x)=exp[i a(N−n/2)^2/n], a=π. It is again a function of conserved total number. For a flip on site i with k occupied other sites, the phase difference is a(2k+1−n)/n. Hence

    ||[W,X_i]||_HS² = 2(1−cos(a/n)^(n−1)) ~ a²/n,
    ||[W,X_i]||_op = max_k |exp[i a(2k+1−n)/n]−1| → 2.

The CLT gives |E w|→(1+a²/4)^(-1/4), so the global Hilbert--Schmidt distance to every scalar phase tends to sqrt(2−2(1+a²/4)^(-1/4)), strictly positive. More significantly, the dressed X_i has conditional two-by-two actions varying with k. The triangle inequality gives a lower bound of half their maximum pairwise separation on its operator-norm distance to **any** one-site operator. This bound tends to one. Thus average calibration can become arbitrarily close while worst-case locality is substantially wrong. At n=16384, the normalized HS anchor error is ~.02454, while its operator norm is ~2 and the distance lower bound to all local operators is near one. A reference test with a fixed exceptional charge sector can see what typical uniform probes miss. This makes subsystem selection operationally falsifiable, rather than another geometry count.

Verified by exact integer phase exponents, swaps on every basis word, coherent partial-swap histories, all bipartition SVDs, histogram-connectivity BFS and finite-size binomial/Poincaré controls, up to n=16384 for the last analytic test. Replay python factor.py (NumPy only). The shared phase gate is a mathematical comparator, not a claimed microscopic interaction, and a full physical TOE still requires a principle selecting the accessible algebra and reference. 

## 5. A composition axiom, and why single-site calibration is inadequate

If independently preparable subsystems obey W_{n+m}=W_n⊗W_m (up to a scalar) whenever they are composed, the histogram phases must be multiplicative. Applying it to one-site blocks forces a linear histogram phase, so this independence principle kills the nonproduct ambiguity. Equivalently one independently prepared coherent product state |+>^n suffices if it must be product in the candidate tensor convention: since it has every basis coefficient nonzero, W|+>^n is product iff the diagonal phase factors, and permutation symmetry forces identical factors modulo scalar. Such a trusted product preparation is extra physical input, not deducible from the original exchange experiments. This is closely related to the independent-source investigation in this pass.

A particularly sharp capacity issue emerges for the quadratic twist above. Split into k and n−k qubits. Removing the two phases local to the respective blocks leaves cross phase exp[2ia(N_A−k/2)(N_B−(n−k)/2)/n]. Reduced-state purity is exactly

    P(n,k) = E_{J~Binomial(2k,1/2)} [cos(a(J−k)/n)^(2(n−k))].

For fixed one-site k it tends to one; for k/n→η∈(0,1), the CLT gives P→[1+a²η(1−η)]^(−1/2). Thus even single-site purities arbitrarily close to unity cannot certify independent composition at extended scale. For a=π and n=16384, the single-site purity is >.999 while the balanced-cut purity approaches 1/sqrt(1+π²/4)≈.537. This is finite surviving collective entanglement, invisible to asymptotically perfect one-site calibration. Verified the exact binomial formula independently against 15 complete state partial traces for n=4,6,8, and evaluated it at all listed larger sizes. A microscopic information theory needs an independence/composition test at the level of entire observable regions, not only single records.

## Repository reconciliation

Pass 11180 already exhausts 45 stabilizer tensor decompositions for the two-qutrit Clifford group and defines tick-specific emergent subsystems. Pass 11188 and Pass 11207 optimize information export over stabilizer splits, with the latter deriving A(S)=n−c(S). The present question differs: keep the **entire marked primitive exchange alphabet**, all marked diagonal projectors and the blank fixed, rather than minimize one known tick's export. The unobservable centralizer is continuous and contains explicit nonproduct Clifford phases (for prime d) as well as non-Clifford phases. The earlier restricted mereology results remain valid; they do not choose a transverse reference in this stronger observational equivalence class. See analysis/PASS11180_MEREOLOGY.md, analysis/PASS11188_EXACT_ARROW_BY_CLASS.md, and analysis/PASS11207_ARROW_THEOREM.md.
