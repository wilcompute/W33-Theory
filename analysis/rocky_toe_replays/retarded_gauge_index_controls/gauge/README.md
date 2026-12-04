# A cubic gauge obstruction over characteristic three, and a local counter-control

The earlier two-channel scalar stiffness has no spurious roots on certain rectangular refinement families. This does **not** automatically extend to a single gauge vector. The difference is an exact polarization obstruction, independent of stencil range.

## No-go: one ordinary vector with full coordinate-permutation symmetry

Over characteristic three, choose a nonhomogeneous diagonal torus point (z,z,z). Under pure coordinate permutations it is fixed, so the 3-by-3 stiffness K commutes with all permutation matrices for an ordinary polar vector (a pseudovector's extra scalar sign gives the same commutation). The diagonal entries of K must be equal and the ordered off-diagonal entries must be equal. Thus K=a I+b 11^T.

The nearest-link gauge gradient at this momentum is (z-1)1. Since (11^T)1=3·1=0, the exact Ward identity K1=0 forces a=0. Therefore K has rank at most one, while the quotient by the one gauge direction needs rank two. This works for a nonzero diagonal centered gradient too, and for m identically transforming gauge copies: K=I⊗A+11^T⊗B, Ward forces A=0, rank≤m versus required 2m. No Hermiticity or finite stencil assumption is needed. Invertible auxiliary elimination cannot help if the remaining gauge vector still has this transformation rule and Ward identity. Equal side lengths N>1 prime to three always supply a diagonal; any rectangular box with a common root of order >1 does too. This is not a spin-2, arbitrary tensor, or broken-symmetry no-go.

## Constructive escape with orientation dependence and doubled internal coefficients

Let q_i=(z_i-z_i^-1)/2, and let J(q) act by the cross product q×. Then J²=qq^T-LI with L=q^Tq, and det(tI+J)=t(t²+L). Take multiplication by alpha=2+sqrt(2) in its integral basis, with matrix A=[[0,-2],[1,4]] and positive trace metric G=[[2,4],[4,12]]. For the elementary symmetric functions e_j of q_i², set h=e_3²+2e_2³ and use

`K_± = J(q)² ⊗ I ± (1/1024) h J(q) ⊗ A.`

The symbol is a finite Laurent stencil of reach at most seven in any one coordinate. Its Ward identity is exact: K_± annihilates q⊗v for both internal coefficients. In real momentum q is imaginary, so J is Hermitian. On the transverse real-momentum branches J² has eigenvalue S=sum |q_i|². The parity term has relative norm bounded by .10854, using |h|≤(55/729) S^6, S≤3 and alpha<7/2. Thus (I⊗G)K is an admissible positive stiffness wherever q≠0, with a common leading speed one near zero. A single sign is covariant under proper cubic rotations but is exchanged with the other sign under reflection. The direct sum restores full cubic symmetry by making reflections exchange the two orientation labels. This is not the trivial internal transformation excluded above.

For odd sides with odd splitting-field degree over F3, each q_i vanishes only at z_i=1 (the centered derivative cannot see z_i=-1, so **even sides are excluded**). Since the degree is odd, the Fourier field is disjoint from F9. If L=0 at a nonzero q, then h≠0 by the previous symmetric sum-of-squares identity: e_2=−(q_1²−q_2²)^2 when L=0, and -1 is nonsquare. In F9, alpha=2+i, i²=-1, and alpha²=i lies outside the Fourier field. Each conjugate branch over the compositum is J(J+tI), with t=±h alpha/1024. If h≠0 then t≠0 and t²+L≠0, so the second factor is invertible and the rank is two. If h=0 then L≠0 and J² has rank two. This gives exact gauge-quotient stiffness rank throughout the selected odd-volume families, including nonzero isotropic momenta. The exact replay finds 96 such points among the 2,196 nonhomogeneous momenta on side 13 and checks every 2-by-2-minor rank test in the compositum.

This is an engineered multi-vector algebraic control, **not** a single real photon: it has multiple transverse copies and real Brillouin-zone zeros where every centered q_i vanishes. Nor does it derive a compact configuration space, a spin-2 Ward identity, or a physical regulator on arbitrary volumes. The gain is identifying the distinction between an arithmetic rank fix and a symmetry obstruction on the physical quotient.

Replay: `python gauge_rank.py` (SymPy). Compare the lattice gauge Hamiltonian benchmark of [Kogut and Susskind](https://doi.org/10.1103/PhysRevD.11.395) and [the preceding scalar construction](../../infrared_observable_crosschecks/arithmetic/README.md).
