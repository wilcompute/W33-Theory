# Optimal sequential reversible quiet-label recovery with fixed quantum memory

Compared [Life v0.13](https://github.com/wilcompute/W33-Theory/commit/613b375220c1640db52a2aa78c8407ec9de63900), whose finite bath rank and coherent-order recovery are different constructions, and [Pass 13124 reservation](https://github.com/wilcompute/W33-Theory/commit/cfa34ec5595cf21dfef4cf7807931f1d49540369). This is an independent continuation of the previous diagonal quiet reference. No assumption that clocks already equal physical time.

Four branch inputs x_a=v_a^⊗4 are as in the previous packet. Their Gram G is the cyclic matrix with first row (1,1/4,0,1/4). Use E=(ZZ−XX)/2 on the middle pair, and P_+=E²=(I+YY)/2, P_−=I−P_+. Then E P_−=0, E Hermitian, norm one. Couple a fresh two-state flag through the time-independent local Hamiltonian H=E⊗X_flag. Its exact duration π/2 pulse is

    U = P_−⊗I − i E⊗X_flag .

U is unitary because P_−E=0 and P_−+E²=I. It involves only the middle pair and flag; no measurement needed. A blank flag becomes coherently correlated with failure P_−x_a and success −iEx_a. Each has norm squared 1/2. The four success rays e_a=√2 Ex_a are orthonormal, as shown previously. A fixed controlled unitary maps these to an explicit label register. The normalized failure rays f_a=√2 P_−x_a have Gram F=2G−I, cyclic first row (1,1/2,0,1/2). The alternating relation f_0−f_1+f_2−f_3=0 is exact; each failure ray is in the span of the other three, so no nonzero unambiguous label effect for even one branch survives this single failure by itself.

## Sequential exact recovery, fixed dimension

Provide a fresh quiet block x_a of the SAME branch. The input f_a⊗x_a has Gram F⊙G, where ⊙ is entrywise product, with cyclic first row (1,1/8,0,1/8). The following isometry on the four-dimensional input span is exact:

    f_a ⊗ x_a -> √(3/4) |a,ok> + (1/2) |f_a,fail> .

Success labels are orthogonal. Success and failure register spaces are orthogonal; all omitted work registers can be fixed blank on this input span. The output Gram is (3/4)I+(1/4)F, exactly F⊙G. Thus there exists a *single* branch-independent isometry, not four incompatible state transformations. Explicitly let reciprocal input rows be defined by the inverse of the four-by-four input Gram. Multiply the matrix of target columns by those reciprocal rows; this produces the isometry on the input span, whose adjoint-normal operator is the orthogonal projector onto that span. Choose any orthonormal complements to extend it to a unitary acting on a fixed failure memory, one fresh four-spin block, and fresh flag/record storage. It is a bounded-size local gate in a layout where the memory meets one fresh block at a time, and can be decomposed into bounded-size controlled quantum gates. This recovery gate is constructed from the four J-defined rays, not derived from the bare exchange pulse alone.

Most importantly, failure now leaves the *same* normalized memory rays f_a. Only three dimensions of quantum failure memory are needed (the rank of F); a separate success register holds four orthogonal labels. Repeat the same local recovery unitary when the prior flags indicate failure; a fresh block supplies the overlap budget at every attempt. All flag controls can be coherent, and no measurement is necessary before the final record readout. Preserve the emitted success/failure flags or an equivalent reversible event counter, rather than erase them. The tape and initialization costs are real resources.

For a definite branch the first encounter succeeds with probability 1/2, each subsequent encounter conditioned on failure with probability 3/4. After M blocks, total failure probability is exactly

    (1/2)(1/4)^(M−1) = 2·4^(−M).

The whole bare M-block Gram is G entrywise raised to power M, cyclic first row (1,4^(−M),0,4^(−M)). Its minimum eigenvalue is 1−2·4^(−M). As before any exact uniform-success unambiguous discrimination map must achieve p≤λ_min by positivity of the residual Gram. The above strictly sequential protocol saturates that bound for every M with fixed quantum memory size. Independent rereads of the native single-bond filter would fail with probability 2^(−M); retaining the failed state rather than throwing it away makes the exact improvement possible. On a branch mixture the same law holds; finite tape still needed for reversible timing records.

## Coherent versus conditional tick counts

For a normalized coherent incoming state proportional to Σ c_a x_a^⊗M, the Gram norm is c†G_M c, not Σ|c_a|². The success register is orthogonal across labels, so unconditional probability of a successful record by M is

    p_M Σ|c_a|² /(c†G_M c),   p_M=1−2·4^(−M).

In particular alternating equal-magnitude coefficients are the minimum-eigenvalue mode and give success certainty (their all-failure amplitude cancels); uniform equal coefficients are the maximum-eigenvalue mode and give success probability p_M/(1+2·4^(−M)). Already at M=1 these are 1 and 1/3, rather than the branch-mixture probability 1/2. Coherent cross-label phases matter; a universal classical stochastic law for tick counts does not follow from branchwise probabilities alone. Unitarity is preserved by retaining the flags and all residual states. This mechanism produces actual quantum record correlations through reversible gates, but the prepared repeated branch input, encounter order, fresh ancilla supply and recovery coupling have been specified. It is not a derivation of the autonomous schedule from the original exchange nor a proof of relativistic proper time.

## Exact replay and literature

Run node dec29f_quiet.js: integer matrices verify E², E P_−=0, P_−²=P_− after clearing factors of two; exact integer Gram identity verifies the recovery map; BigInt verifies the probability/eigenvalue formula through M=20. The formulas prove arbitrary M. Established unambiguous discrimination context: [Chefles and Barnett, optimum symmetric-state discrimination](https://arxiv.org/abs/quant-ph/9807023) and [Chefles, linear-independence criterion](https://arxiv.org/abs/quant-ph/9807022). The specific native bond pulse and fixed-memory saturating recovery are derived here.

