# A loss-correcting qubit inside the height minimum

Use the all-copy threshold in [heightgap](../reflection_constraint_records_20270101/heightgap.md) and the pair/triple Hamiltonian of Pass 13179. Assume its balanced two-row minimum at N=2m. Freeze L in a common level and use two R levels, with boson creation symbols x_i,y_i for family i. Put

    D_i = x_(i+1) y_(i+2) - y_(i+1) x_(i+2)     (indices modulo three).
    |n> proportional to product_i D_i^n_i |vac>,   sum n_i = m.

Normalize each ket separately. Every product is nonzero and an R singlet, so R has partition (m,m), given the two available levels. With L symmetric, boson symmetry forces the same partition for F. Hence all these kets are ground states in the stated regime. They are orthogonal by family counts f_i=m-n_i. The full branch with these frozen choices is spanned this way by the symmetric Cauchy decomposition, since the dimension of the F representation (m,m,0) is (m+1)(m+2)/2.

## Encoding and a converse

Take positive integers s,p. Form the signed coefficient table w_n of

    [(z0^s-z1^s)(z1^s-z2^s)(z2^s-z0^s)]^p.

One logical ket uses positive entries, the other negative entries, each with amplitudes proportional to sqrt(abs(w_n)). An overall sign just swaps logical names. N=6sp. At p=1 these are the two cyclic orbits of (0,s,2s). A family transposition swaps them up to common phase. The normalized cubic product of the three cyclic count differences divided by 2s^3 acts as a logical sign.

Erase both modes of one known family, even with fluctuating particle number. Tracing out the two retained families kills every off-diagonal |n><n'| since the two retained counts already specify n. Within each lost count sector, the environment sees the identity divided by f_i+1 by singlet invariance and irreducibility of the symmetric spin. The count distributions agree since the signed polynomial vanishes when the other two variables coincide. Thus the complementary channel is constant, including for superpositions. This proves erasure correction. It does not cover a measurement of the family labels on all particles or a simultaneous second loss.

Conversely, write the logical isometry into this fixed branch with two-entry rows v_n. For each i and each count, summing v_n^* v_n over that count gives a scalar matrix by correctability. Form a homogeneous matrix polynomial with coefficients the traceless parts of those outer products. Each entry vanishes when any two variables agree by homogeneity, hence is divisible by all three pair differences. At least one coefficient is nonzero since a nonzero rank-one matrix cannot be scalar in dimension two. Therefore m>=3. At m=3 the polynomial is a constant traceless matrix times the Vandermonde. Diagonalizing it forces exactly the two equal-weight orbits up to phases and logical basis. Six is minimal **in this branch**.

## Separate particle loss theorem

Every t-carrier observable compressed to the code is scalar if t < min(s,3p).

* A t-body term shifts each family count by at most t. Distinct support points are separated by at least s in some coordinate.
* For diagonal expectations average over particle permutations and global R rotations, which leave the kets invariant. On the two R levels the invariant index contractions are linear combinations of permutations by Schur-Weyl duality. In bosonic normal order these give products of at most t collective family generators E_ij=sum_a b^dagger_ai b_aj, subtracting lower-degree contractions by commuting annihilators through creators. The frozen L and unused R levels can be compressed first.
* On the minor polynomials E_ij acts by m delta_ij - D_j partial_(D_i), by the cofactor transformation law. A length-t word that returns to the same monomial has diagonal coefficient polynomial in n of degree at most t. Normalization cancels on return.
* All signed moments through degree 3p-1 vanish by applying Euler derivatives at (1,1,1). Thus the diagonal logical expectations agree. At degree 3p some derivative survives, giving a distinguishing count observable when s>3p.

For any t choose s=t+1 and p=ceil((t+1)/3). The numerical check uses actual normalized Fock coefficients and traces out modes or splits t particles using multivariate hypergeometric amplitudes. Entries in results are maximum absolute matrix elements across the logical diagonal difference and cross term, first for worst family then t=1,2,3. Floating residuals alone are not the proof.

The Hamiltonian does not select the encoded subspace. At p=1 an additional selector within this branch can penalize deviations of sum f_i^2 and product f_i from their orbit values by squared differences, then project onto cyclic invariants. The three elementary symmetric functions fix the multiset and each orbit supplies one invariant. These are extra interactions. Correctability also implies every single-family perturbation has scalar compression to first order. Leakage outside the code and the shrinking normalized Hamiltonian gap remain concerns.

Related method: [Ouyang, permutation-invariant qudit codes from polynomials](https://arxiv.org/abs/1604.07925). The specific extra check here is complete family-mode loss inside a two-row exchange minimum.
