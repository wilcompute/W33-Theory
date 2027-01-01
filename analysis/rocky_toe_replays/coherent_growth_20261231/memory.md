# A whole-graph channel for coherent growth

## Why the old update fails

Begin with the marked Csaszar torus from [the growth packet](../exchange_volume_20261231/growth.py) and the oriented Fourier codes in [the capacity theorem](../record_flux_20261231/theorem.md). A sector has l new spokes, x_0=0 after fixing the first spoke, and l-1 free trits. Label spokes by distinct a_i in F3^2 with a_0=0. A logical Fourier word c satisfies sum c_i a_i=0. A spoke shift e_i adds one at i, with e_0=0. Signs multiply the shift by s=+1 or -1.

The previous [one-star transport](../record_flux_20261231/flux.md) assumed a fixed older graph. Let its first six-spoke star be in a quantum superposition and add a seven-spoke star. For the positive square-root amplitude the new lost system sees K(x)/tr K(x) at old coordinates x. Its Fourier coefficients on old logical differences must vanish for the old code to be recoverable. old_memory.py finds a nonzero coefficient of Frobenius norm about 1.69925e-5 at (2,0,0,0,2). It is the separately normalized, conditional instrument we reject. A determinant fixes a probability without uniquely specifying a quantum instrument.

## Construction and proof

Keep the seed fixed. At every birth order the new vertex after all existing ones. Form a tall matrix B with a root row e_v for every vertex and an edge row

    e_u - omega^(s_v x_vi) e_v

for each new spoke from older u to newer v, omega=exp(2 pi i/3). Seed rows are ordinary incidence rows. This gives M=B* B=I+L, with L a connection Laplacian. Cauchy-Binet gives det M=sum_S |det B_S|^2 over square maximal row subsets. The [connection determinant literature](https://arxiv.org/abs/1001.4028) supplies background. Our choice of oriented row representative, retained row space and normalization matters. A phase-dependent unitary on a discarded environment can change the logical channel.

For each S use det B_S as a multiplication amplitude. Each phase appears only in its birth column. Multilinearity lets a term pick at most one phase per birth, even when the graph contains overlapping stars and many closed loops. Merge the unphased terms into index zero. Write W_i for the vector of coefficients over S at the multi-index i. Equivalently, W_i is the exterior product of the columns selected by i. Its squared norm w_i is det(C_i* C_i) where C_i keeps the constant part of column v if i_v=0, otherwise just its selected phased entry stripped of phase. Put Z=sum_i w_i. Z is the uniform phase average of the determinant. It is independent of the signs.

On any joint logical Fourier word c the map is

    |c> -> sum_i |c+s e_i> |W_i> / sqrt(Z).

The syndrome in each block is s_v a_(i_v). With a reference for s_v, or coherent control by it, the shift is recovered and subtracted without measuring the word. This is a permutation on the used labels. After decoding the result factors exactly as

    |c> tensor sum_i |i>|W_i>/sqrt(Z).

Linearity proves the same statement for arbitrary entangled logical superpositions and references. If a sign register is present the factorization also holds coherently across sign patterns. The error vectors can be correlated and nonorthogonal. Their Gram matrix need not factor across blocks. Losing the entire maximal-minor environment is harmless for the specified code. The decoder needs the block structure and the orientation controls or a successful inference of the signs. It does not need to know the old logical words.

This is a code isometry. Multiplication by the minor vector divided by sqrt(Z) need not be contractive on unrestricted inputs. A physical realization on the code can prepare the independent syndrome-environment ket and undo the decoder. The direct determinant weight for an individual Fourier word is det M divided by the phase-space size and Z. Logical superpositions have their own interference envelope. This construction does not cover arbitrary faults or identify all unitarily inequivalent histories giving the same mesh. The positions of the seed vertices and the growth order are supplied.

## Actual online extension

The retained exterior state admits a sparse update. Old root rows and old edge rows stay in place. For each neighbor u of the new vertex add its new edge row f_u and shear the old root basis r_u to r_u+f_u. Call the resulting one-particle map L. Apply its exterior power to the old maximal-minor amplitudes. Wedge with the new column b, whose components are the fresh root and the l signed spoke entries. Up to a fixed row permutation this is exactly the enlarged matrix. This calculation uses no old phase measurement. It does require coherent access to the old exterior register.

The squared norm of the shear on the exterior space is at most 2^l because only l singular values exceed one, each sqrt(2). Creation by b has squared norm l+1. The scaled success operator A therefore has a physical contraction implementation. On the old encoded image with a fresh encoded input, its success probability is

    p = Z_new / [2^l (l+1) Z_old].

Old row minors with the fresh root alone show Z_new>=Z_old. Born degree l<=7 therefore gives a size-independent lower bound 1/1024 per attempt. The test on two four-spoke insertions gives p=0.154005 and a direct coefficient error below 1e-13. This is a bound on success, not gate complexity. For a single coherent failure Kraus operator sqrt(I-A* A), the input code compression of its squared norm is (1-p)I. A recovery exists by polar decomposition. A cheap local recovery has not been derived. Multiplying bare success probabilities over many steps without recovery would be costly.

If the previous exterior register has already been lost, one may instead decode the old code, append the new data and re-encode globally. That alternative can require nonlocal resources. Both routes preserve previously stored data in principle. Neither assumes that the physical world manufactures fresh pure memory for free.

## Replays

* global_channel.py enumerates 2002 minors for a small graph, checks their amplitudes and the norm identity, then uses coefficient Gram determinants on the torus. Torus rows give block count, number of shift histories, probability of at least one conclusive orientation flag, and a conservative upper bound on failure.
* old_memory.py checks all 2187 logical labels times 42 shifts in the two-block product, for each common sign, by factorization.
* joint.py obtains 42 by 42 environmental inner products by mixed Cauchy-Binet, det(C_i* C_j). It takes four distinct logical histories entangled with a four-state reference and superposes all four two-block sign patterns. A relative-disagreement update relabels the target shift when flipping its sign. The code is decoded and all registers except the logical history and its reference are traced out. The overlap with the initial entangled state is one within rounding. This implementation tests a sample input. The argument above covers the whole logical subspace.
