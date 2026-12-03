# Two cubic-symmetric branches with no spurious zeros on mixed refinement towers

The previous integral stiffness controls forced a tradeoff: three channels kept cubic symmetry, while two channels broke it at fourth order. Here two channels keep full cubic symmetry and can be made indistinguishable through tenth order in squared frequency while remaining free of nonhomogeneous zeros over characteristic three on a large family of rectangular lattices.

Set `l_i=2-z_i-z_i^{-1}`; write `e_j` for the elementary symmetric polynomials of the three l_i. On the real momentum torus l_i>=0, and over any field l_i=0 iff z_i=1. Take A as multiplication by the positive quadratic algebraic integer alpha=2+sqrt(2), in basis (1,alpha). The symmetric positive kinetic metric is G=[[2,4],[4,12]], invertible over F3 as well. For any positive odd integer j use

`K_j = e_1 I + (e_3^2+2e_2^j) A.`

Both real generalized branches of (G K_j,G) are positive off the homogeneous mode, since the conjugates 2±sqrt(2) are positive. The symbol is exactly invariant under cubic signed permutations. Maximum coordinate reach is max(2,j). Both branches share the unit quadratic cone. For j=3 the eigenvalues first split at order twelve in small momentum (the common cubic-lattice dispersion already has order-four anisotropy); raising the correction to any positive integer power moves the branch splitting to arbitrarily high order and keeps the same finite-field zero criterion.

For a rectangular periodic box let N=lcm(N_x,N_y,N_z), with every side prime to three, and let d=ord_N(3) (d=1 at N=1). If d is odd all Fourier phases lie in F_(3^d), which is linearly disjoint from F9. Modulo three each eigenvalue factor of the stiffness is e_1+alpha_i h, where h=e_3²+2e_2^j and alpha_i are the degree-two conjugates. A zero requires e_1=h=0. Now e_1=0 implies

`e_2 = -(l_1-l_2)^2` in characteristic three.

For j odd, h becomes e_3²+(l_1-l_2)^(2j). Minus one is nonsquare in F_(3^d), so e_3=0 and l_1=l_2. Also l_3=−2l_1=l_1, so e_3=l_1³ forces all three to vanish. This is an algebraic proof for all sizes in the class, including rectangular boxes whose sides use different primes. Sign twists, if present, also stay in the same field; under such a twist a shifted set that excludes the homogeneous momentum has no zero at all. The result does not allow arbitrary twists in even extensions or a side divisible by three (the latter is not semisimple).

The multiplicative order is odd for products of powers of 11, 13 and 23, with an optional factor of 2, for example: the first-power odd orders lift by an odd factor or do not change. This allows independent prime-power refinements along different axes, not just equal cubic side lengths. The same stencil has spurious points on the side-8 box: the exact F9 replay exhibits (i,1+i,1+2i) in one conjugate factor for both j=1 and j=3, where i²=−1. The side-8 example is consistent with the all-sizes obstruction. A restricted arithmetic family remains a genuine restriction; no emergent geometry, gauge constraints, or spin-2 representation is derived.

Replay: `python cubic_two_branch.py` (SymPy). It checks the polynomial identity, exact sample orders, and the F9 off-family zero census. For the splitting-field order, see the primary finite-field construction in [Nöcker, Fact 7.13](https://digital.ub.uni-paderborn.de/hsmig/download/pdf/2481#page=106).
