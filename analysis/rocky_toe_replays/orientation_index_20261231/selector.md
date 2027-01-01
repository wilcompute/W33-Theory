# Exact interaction threshold for the six-carrier memory

Use the [previous proof](../action_response_20261231/singlet.md). Fix L and two R levels. At six carriers the family representation is det^3 times the dual symmetric cube. Its ten orthonormal weight states are indexed by minor counts n with sum three. Under the unitary identification with three effective bosons the collective family generators act as 3 delta_ij - E_ji, E_ij=b_i^dagger b_j. Thus degrees in these collective generators transfer back to the physical carriers. The following threshold concerns this fixed encoding, without mediated interactions or extra ancillas.

Let P=(I+C+C^2)/3 where C cycles all three family labels, and let Q select the six permutations of (0,1,2). The previous logical space has projector PQ. Here C is a family-label rotation. It is distinct from permuting three resolved carrier slots.

## A sharp obstruction

For any two-body Hamiltonian with this code among its ground states subtract the common ground energy and compress to the branch. The result H is positive, H PQ=0, and H belongs to the linear span of all E_ij E_kl. This span includes lower orders by the fixed number identity. For arbitrary physical two-carrier terms one may first average over simultaneous permutations and common R rotations without altering singlet matrix elements. The two possible R contractions are identity and interchange, reducing both to normally ordered family generators plus lower terms. Projection of frozen levels comes first.

The following normalized vector is orthogonal to the code:

    v = ( |300> + |030> + |003> + sqrt(6)|111> )/3.

Every element of that span annihilating PQ satisfies v^dagger H v=0. selector.py is a finite exact proof. Construct all 81 products on the ten occupations with square-root ladder factors. Flatten into columns and take an independent basis of size 36. Form the map H -> H PQ. Evaluate the functional on every basis vector of its 19-dimensional kernel over exact radicals. All values are zero. No symmetry of H under family permutations and no real-coupling assumption are needed. Positivity now forces H v=0, including in the original space if the code is exactly at its minimum.

## Three suffice inside the branch

Take H3=2I-P-Q. The projectors commute. Exact multiplicities at energies 0,1,2 are 2,6,2 respectively. Q is a sum of occupation projectors. In the Fourier basis of three modes, P is also a sum of occupation projectors, selected by the cyclic charge modulo three. Each projector onto occupation n in its own basis equals

    product_i binomial(N_i,n_i)

on the fixed three-quantum sector. The polynomial has degree three because the n_i sum to three. Fourier rotation maps bilinears to bilinears. Consequently a cubic polynomial in physical collective generators suffices. This conclusion is exact only in the specified branch. Freezing the levels and enforcing the original branch, the chosen mode axes and the relative strengths all require physical input.

## An address-independent replacement for an ordered comparator

The bare family cycle is identity on the two orbit sums. Its antisymmetric part vanishes there. Instead take X to be family transposition with the cofactor determinant sign, Z the cyclic Vandermonde of the minor counts divided by two, and Y=[Z,X]/(2i). They restrict to Pauli axes. The product U=Z(-Z+sqrt(3)X)/2 has U^3=I and (U-U^T)/(i sqrt(3))=Y on the code. This realizes the same two-dimensional orientation algebra without individual carrier labels. U is synthesized, not an identification of a projected slot volume with Y.

On two such memories 2I-X X-Z Z has a unique paired minimum of gap two and (Y1+Y2) annihilates it. Logical coupling is an extra operation. The unique pair is not itself a free clock bit. Reading or controlling an individual orientation must allow excursions out of this minimum or use an independently prepared degenerate pair. In particular compressing a single Y into the unique minimum gives zero.
