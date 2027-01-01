# Quantum Gram determinant obstruction and an optimal heralded tetrahedral volume code

This builds on the protected null volume operator of Life 0.166 (reciprocal_volume_witness/volumecode.py), the subsequent recursive orientation code, and the previous interval comparator. Spinor determinant and Lorentz correspondence have established precedent; compare [Lorentzian symmetries of quantum information](https://arxiv.org/abs/2604.07471) and the established singlet encoding [Bacon et al.](https://arxiv.org/abs/quant-ph/9909058). The new results concern noncommuting Gram determinant orderings, a general positive finite-copy measurement obstruction, and the exact heralded spinor geometry of the orientation code.

## 1. Ordinary Gram determinant quantization fails

For four null vectors k_i=(1,n_i), with n_i pure Bloch directions, the classical Minkowski Gram has g_ii=0, g_ij=n_i·n_j−1. Squared oriented volume satisfies |det(k_i)|²=−det G. Quantize the off-diagonal entries by the actual singlet comparators Ghat_ij=σ_i·σ_j−I=−4P_s^{ij}. They do not all commute. Define D as the negative fully symmetrized determinant, using each of the nine derangements and symmetrizing its four factors over 24 orderings. This is a natural Hermitian ordering, not the only possible one.

Using all 216 terms of the integer Pauli matrix products on the 16-dimensional four-spin space gives the exact spectral identity

    D = −240 P_(J=0) + (32/3) P_(J=1),

with the spin-2 block zero. The physical oriented volume operator V from the earlier determinant expectation satisfies V²=192 P_(J=0). Thus

    V² − D = 432 P_(J=0) − (32/3) P_(J=1).

The naive Hermitian quantum determinant is actually **negative** on the entire protected orientation qubit. A quantum curvature/volume law using the classical Gram identity needs genuine operator-order or measurement corrections, not a scalar insertion of the classical identity. This is not a no-go for alternative operator prescriptions or for quantum spacetime volume in general.

## 2. No nonnegative unbiased finite-copy measurement of squared classical volume

For one copy per vector a product-state expectation is affine in each single Bloch direction, with the other directions fixed. The squared classical determinant is quadratic in each direction and is not affine even on the unit sphere: fix +X,+Y,+Z and compare the sum of squared determinants at opposite fourth directions ±X versus ±(1,1,1)/sqrt3. The sums are exactly 4 and 8, whereas an affine function would give the same sum.

Two independent copies suffice for a **signed** unbiased measurement: V⊗V has expectation det(k)^2. But it is not positive, and no finite number of copies permits a nonnegative unbiased score for all pure records. Proof: restrict all four direction spinors independently to a single great circle, e.g. normalized real spinors (|0>+t|1>)/sqrt(1+t²). Their Bloch vectors lie in a common plane, so every such product has zero classical four-volume. A nonnegative score on any finite experimental POVM gives a positive operator on the copies; zero expectation then annihilates every such product. For m copies per spinor, m+1 distinct real t give an invertible Vandermonde matrix on Sym^m(C²), since every monomial coefficient is nonzero. The product of these independent families spans the entire physically occupied copy space. The positive operator must therefore vanish there, contradicting the positive expectation required for a tetrahedron. The same argument allows different finite copy counts at the four sites.

This theorem applies to a fixed finite-copy measurement with nonnegative outcome score, including collective POVMs, classical adaptive feedback and ancillas independent of the unknown state. It does not forbid biased or nonlinear estimators, signed estimators, or asymptotic reconstruction. The executable independently checks Vandermonde determinants for m=1..12 and both affine-obstruction cases. At a coplanar two-up/two-down product, V has signs ±8sqrt3 each with probability 1/6, so the two-copy signed measurement gives a negative outcome with probability 1/18 and an exactly canceling positive contribution.

## 3. Regular tetrahedral records produce a perfect protected volume sign

Let a=|s12>|s34>, b=|s13>|s24>, with overlap 1/2. These valence bonds span the two-dimensional total singlet. For a product of four pure spinors z_i its amplitudes on the bonds are

    <a|z> = [z1,z2][z3,z4]/2,
    <b|z> = [z1,z3][z2,z4]/2,

where the brackets here are ordinary two-by-two scalar determinants. The two oriented-volume states are the circular eigenstates in an orthonormal real basis of the singlet space. Their bond-amplitude ratio is exp(±iπ/3), so the singlet projection of a product gives a pure oriented eigenstate iff its projective cross-ratio B/A takes one of these two equianharmonic values, with nonzero singlet projection.

A regular tetrahedral set of normalized Bloch directions satisfies that condition. Its orientation is thus **converted into an exact encoded quantum sign by a single total-singlet projection**. The success probability is 2/9. Opposite orientation gives the opposite encoded sign. By the previous separable determinant bound |<V>|≤16/(3sqrt3), the success probability of any perfect product-to-sign preparation is at most

    P_success ≤ (16/(3sqrt3))/(8sqrt3) = 2/9,

and the regular tetrahedron attains this bound. Its product state has <V²>=128/3, which is not the squared classical volume 256/27.

All common SL2(C) filtered tetrahedral spinors preserve the cross-ratio and hence the heralded sign, though success probability changes upon normalization. Forty actual complex determinant-one transformations verify this exact condition, and no success exceeds 2/9. The result is a probabilistic preparation with a supplied singlet measurement, not deterministic geometry selection or a physical Lorentz boost channel. It supplies a concrete bridge from classical null-ray geometry to the protected volume register without pretending that quantum Gram entries are commuting lengths.

Replay: python quantumgram.py; numpy and sympy. All calculations are independent of downloaded data. No physical gravity coupling or measured quantum-geometric volume claimed.
