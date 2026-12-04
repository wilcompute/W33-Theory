# Remove the real-lattice gauge doublers without giving up the finite-field rank fix

The [previous orientation-paired construction](../../retarded_gauge_index_controls/gauge/README.md) succeeded on selected odd characteristic-three tori by using a centered gauge gradient, but had extra real Brillouin-zone zeros at the corners. This pass replaces the gradient with the conventional forward link difference. The parity-odd perturbation is still Laurent-local, gauge invariant, and nonzero where it is needed on the selected finite-field lattices.

Set d_j=z_j−1, lambda_j=d_j^* d_j=2−z_j−z_j^-1, and L=sum lambda. The star transposes a matrix and inverts its Laurent variables. Let T=LI−d d^*. A second Laurent matrix is

`B_ij=epsilon_(ilj) (z_i+1)(1+z_j^-1)(z_l−z_l^-1)/8`

for i,j,l distinct, with zero diagonal. Its exact identities are B^*=B, B d=0, T B=L B, and B²=f T, where f=product_j(2+z_j+z_j^-1)/4. To derive these formulas choose half-link phases temporarily, U=diag(sqrt z_i), g_i=sqrt z_i−1/sqrt z_i, J(g) the cross product, and s0=product_i(sqrt z_i+1/sqrt z_i)/2. Then d=Ug, T=U J(g)^2 U^-1 and B=s0 U J(g) U^-1. The branch changes cancel identically in B, so no half-step or nonlocal operator is used to implement it.

Let A be multiplication by alpha=2+sqrt(2) in the integral quadratic basis, with positive trace kinetic metric G, as before. Write e_a for elementary symmetric polynomials of lambda. Choose h=e_3²+2e_2³ and epsilon=2^-20, and use

`K_±=T⊗I ± epsilon h B⊗A.`

This Laurent stencil has coordinate reach at most four. The forward-link Ward identity is exact. Proper signed permutations preserve each sign; an improper transformation exchanges signs, with the usual link-center gauge phase. The direct sum is cubic symmetric with nontrivial action on its orientation labels.

## Real rank and positivity

For unit-circle z, 0≤f≤1, T is L times the transverse projector, and B has operator norm sqrt(f L). The ratio of the parity perturbation to the transverse stiffness is at most epsilon*(7/2)*(55/729)*12^(11/2)<.218, since each lambda is nonnegative, L≤12, and h≤(55/729)L^6. Both sign models have positive transverse stiffness at every nonzero real momentum, not merely near the origin. In particular B vanishes at the seven nontrivial corners, while T has rank two there in each internal branch. The leading unit cone is common to all copies. This is a check on the quadratic spatial symbol with the stated positive kinetic metric, not a claim about interactions.

## Characteristic-three rank

Take rectangular boxes whose sides are odd and prime to three and whose joint root-of-unity field F has odd degree over F3. Choose the unique half-link phases within the relevant odd-order subgroups. Then s0 is nonzero; the compositum with F9 splits A into alpha=2±i, whose squares ±i lie outside F. Each internal branch is conjugate to J(g)[J(g)+tI] with t=±epsilon h s0 alpha and det[J(g)+tI]=t(t²−L). If h is nonzero this factor is invertible. If h vanishes and L also vanishes, then e_2=−(lambda_1−lambda_2)^2 in characteristic three and h=e_3²+(lambda_1−lambda_2)^6; nonsquareness of -1 in F forces all three lambda values to vanish. Therefore for every nonhomogeneous momentum with h=0, L is nonzero and J(g)^2 has rank two. The test independently evaluates each nontrivial Fourier momentum on the side-13 torus using exact F729 arithmetic. All 2,196 have full quotient rank, including the 96 isotropic momenta where the unperturbed stiffness fails. On side 2 the diagonal (-1,-1,-1) is still bad modulo three.

This fixes real-lattice corner doublers of the **engineered multivector comparator**, not the extra internal copies or the no-go for one ordinary cubic vector. It does not derive a compact link quantum model, a photon pole in the spin-one model, or spin-two gravity. The vanishing of a standalone lattice parity-odd kernel at some real momenta is not a problem here because the parity-even part carries full quotient rank there; compare [Berruto, Diamantini and Sodano](https://arxiv.org/abs/hep-th/0004203).

Replay with `python nearest_gauge.py` (SymPy). The code verifies exact Laurent identities, the explicit real corner ranks, and the finite-field census.

## A separate obstruction even for one scalar symbol

Let any Laurent polynomial over F3 have leading Taylor term at z=(1,1,1) a nondegenerate ternary quadratic, with no constant or linear term. It cannot be clean on **all** odd-volume odd-degree tori, even without imposing cubic symmetry. Consider its pullback by squaring all three coordinates. At the identity the resulting leading quadratic is still nondegenerate, since 2 is invertible. Over the algebraic closure a rank-three quadratic cannot be the product of two linear forms. In a factorization of the pullback Laurent polynomial there is therefore just one geometric irreducible factor vanishing at the identity, appearing once: two nonunits there would give a factorization of the initial quadratic. Frobenius preserves that unique factor's zero set, so it gives a geometrically irreducible surface defined over F3. Remove the (finite) points mapping to the homogeneous momentum. By [Lang–Weil](https://doi.org/10.2307/2372655) the remaining open surface has an F_(3^d)-rational point for every sufficiently large d.

Its image lies in the square subgroup of F_(3^d)^*, of order N=(3^d−1)/2. For odd d, N is odd and its splitting degree divides d, hence is odd. The image witnesses an unwanted zero on that side length. This rules out one rank-three quadratic scalar polynomial throughout the *whole* favorable arithmetic class, not on a sparse chosen prime-power tower. It does not apply to a determinant whose leading term is a higher power of the quadratic. The replay `square_torus.py` illustrates it with the nearest-neighbor Laplacian and a symmetric higher-order perturbation on two explicit odd tori; the general conclusion uses the proof, not extrapolation from the census.
