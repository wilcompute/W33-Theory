# Curved three-family completion and a nonzero-level test

16 December 2026. This pass distinguishes a curved bundle result, an internal spectral calculation and a conditional test of gravitational universality. The [previous torus background](TOE_20261216_FLUX_RESPONSE.md) fails the heterotic integrated Bianchi test. Its flat spectrum cannot simply be used on the curved manifold.

## 1. A different hidden completion on the Tian-Yau quotient

Use the repository's [balanced visible model](TOE_20261211_BALANCED_THREE_FAMILY_TIANYAU_YUKAWA_UNLOCK.md) on the free order-three quotient of an anticanonical hypersurface in two Fermat cubic surfaces. Use the corrected action with weights (0,0,1,2) on each surface. This construction is distinct from the earlier [hidden line and inverse pair](TOE_20261211_NATIVE_SIXER_YONEDA_HIDDEN_CONNECTED_STRIP_MULTICLOCK.md), which already cancels the topological charge. Here we use two identical hidden summands and an inverse square, chosen to control bulk cohomology. We are transferring the three-copy condition, not transporting a literal torus bundle by a map of spaces.

Take the invariant intersection matrix and hyperplane vector on each surface from [the integral coordinates](explore_pass12882a_balanced_tianyau_bundles.py),

\[
 G=\begin{pmatrix}-3&3&3\\3&-2&-1\\3&-1&-2\end{pmatrix},\qquad H=(-1,-1,-1).
\]

Write e=(0,1,0), r=(0,0,1). The visible three line classes are (-2,-3,-2 | 1,1,1), (1,0,1 | -1,-1,-1), (1,3,1 | 0,0,0). Retain compatible flat characters from the [visible Yukawa calculation](TOE_20261211_TIANYAU_BALANCED_YUKAWA_COMPUTED.md). Take hidden classes D,D,-2D with D=(r,-r). All classes admit linearizations, and the last character can be chosen for trivial determinant. The visible and hidden sums each have determinant one. The hidden structure group reduces to a circle inside SU(3).

**Exact common slope wall.** Let u be the unique root in (0.86,0.87) of

\[
 2u^4-207u^2+240u-54=0.
\]
Set \(t=(8u-6)/(3-u^2/2)\), \(J=(H-ue,\ t(H-ur/2))\). Each surface root has square -2 and is perpendicular to H. Its intersection with a surface line has absolute value at most one by Hodge index on the perpendicular space (the projected line has square -4/3). Thus J is positive on all lines on each factor and is ample. The quotient intersection of (a,b) cubed is \(a^2(b.H)+b^2(a.H)\). Polarization and polynomial reduction give J² times each of the six summands equal to zero. The sums are polystable at this wall.

**Integrated Bianchi.** Pairing c2(T) with (a,b) gives 4(a.H+b.H) downstairs. The residual after the visible sum pairs as (-6,0,0,-6,0,0). The hidden sum contributes -3D² with exactly these pairings. The [prior Cartan-Leray calculation](toe_20261211_tianyau_integral_bianchi_extension_obstruction.py) gives torsion-free fourth cohomology. Thus the residual vanishes integrally. No five-brane charge is required for this pair. [Verifier](toe_20261216_curved_wall.py) and [data](toe_20261216_curved_wall.json). This uses the ordinary tree-level bundle normalization. A differential solution for the three-form, corrections to slope conditions, moduli stabilization and the complete gauge spectrum are separate issues.

**Hidden cohomology argument.** On either surface the degree-zero root r and its inverse are acyclic by Riemann-Roch, negative degree for the Serre dual and absence of a nontrivial effective degree-zero class. Their twists down by H are acyclic by duality. This suffices for D and -D by the hypersurface exact sequence.

For 2r or -2r the only nonzero surface group is H¹ of dimension three, likewise after subtracting H. Consider the smooth elliptic hyperplane x2=0. It contains all three fixed points. On the surface the fixed tangent weights are omega and omega squared, giving the same Lefschetz denominator at each point. Since r is acyclic, the three fiber characters must sum to zero and hence are distinct. Their squares remain distinct. A trivial line bundle restricted to this elliptic curve would have a single constant character on its fixed fibers. Thus the restrictions of both ±2r are nontrivial degree-zero lines and acyclic. Multiplication by x2 is therefore an isomorphism on the indicated H¹ groups. On the other surface use y3=0, with the same properties. The invariant product section x2 y3 consequently makes the 9 by 9 ambient multiplication map invertible by Kunneth. The section is reducible, but its nonzero determinant proves invertibility on a nonempty Zariski open set. This intersects the smooth free and visible open conditions in the irreducible invariant section space. Hence generically ±2D are acyclic upstairs and downstairs. The same argument does not cover 3D, so hidden singlets are not settled. This argument is analytic, separate from the intersection script.

## 2. Why the spectral response changes on transfer

The three visible indices are -1, the cubes are -12,-6,0 and the c2(T) pairings are 12,0,-12. The cyclic difference indices are -8,-8,-2. In fact for any three line classes a+b+c=0 of index -1 on a Calabi-Yau threefold, Riemann-Roch gives

\[
 \chi(a-b)=3-a^2b,\quad
 \chi(b-c)-\chi(a-b)=6+b^3=-c_2(T)b/2 .
\]

Consequently equal directed difference indices would require every summand orthogonal to c2(T). In these surface coordinates this requires k+l=0 for k=a_x.H/3 and l=a_y.H/3. Then -1=k(a_y²-a_x²)/2. The squares have the same parity by surface Riemann-Roch, so k is ±1. Three such k cannot sum to zero. This rules out the torus pattern of equal *directed* indices on this entire invariant lattice under the balanced assumptions. It is not a no-go for all possible absolute multiplicities.

The [exact extension quiver](toe_20261211_tianyau_exact_extension_two_arrow_branch.py) supplies the concentrated root multiplicities 8,8,2. At the split wall the absolute Cartan response now has 198 charged complex directions, with exponent 54 on each |x_i| and 16,16,4 on the three cyclic absolute differences. Parametrize the traceless unit circle projectively by (1,t,-1-t) divided by its norm. The log derivative numerator up to scale is

\[
 12t^6+32t^5-35t^4-122t^3-31t^2+36t+12 .
\]

The six numerical stationary points give the leading squared spectrum (.2185113,.6617522,.1197365) and its first/third swap. The omitted chart point x1=0 has zero response. This determinant is a split-bundle probe. A nonsplit deformation need not conserve the same Cartan grading.

## 3. Full internal Landau tower on the flat comparator

[All-level calculation](toe_20261216_landau_response.py) uses a chosen commuting squared shift m² times the squared Cartan weights in the internal Dirac Laplacian. For three independent two-plane oscillators with magnitudes b_i the heat factor is the absolute index times product coth(b_i s), since each plane has a single zero level and paired positive levels. Absorb flux units into s and put r=m² in these units, t=rs. Let b and c be the absolute eigenvalues of A and A-B from the earlier torus. Their products are 1 and 9. The other weights in each class have the same frequency multiset.

For y=(x1 x2 x3)² the squared weights and squared differences have cubic Laplace denominators

\[
 D_f(z)=z^3+z^2+z/4+y,\qquad
 D_a(z)=z^3+3z^2+9z/4+1/2-27y.
\]

Write f,g for inverse Laplace transforms of their reciprocals. They are positive convolutions of three decaying exponentials. The derivative of the log response counting one of each conjugate pair is

\[
 27\int_0^\infty [K_b(t)f(t)-K_c(t)g(t)]dt ,
 \quad K_b=\prod_i\coth(b_i t/r),\quad K_c=9\prod_i\coth(c_i t/r).
\]

A conjugate pair of squared determinants with a half power gives the same convention. The zero-level contribution is 27/y minus 243/(1/2-27y). The program integrates only the remaining exponentially decaying tail numerically, through 60r. The derivative decreases strictly since differentiating the two resolvents gives negative convolution squares in the combined derivative. Its poles at the two endpoints have opposite signs. The maximum stays interior. At small t, f=t²/2-t³/6+..., g=t²/2-3t³/6+..., and both K start with r³/t³. Thus the internal derivative integrand tends to 9r³. Adding four continuous momenta multiplies by a factor proportional to t^-2. The resulting angular dependence requires ultraviolet subtraction. This is a failure of a regulator-independent physical mass prediction from the displayed determinant.

| r | Maximizing y | Squared spectrum |
|---:|---:|---|
| 0.1 | .01388913 | .07799, .27545, .64657 |
| 1 | .01399955 | .07898, .27393, .64709 |
| 3 | .01502135 | .08887, .25932, .65181 |
| 10 | .01800712 | .13563, .19976, .66460 |

[Two lower cutoffs and gradients](toe_20261216_landau_response.json). The exact kernel value 1/72 shifts. This is a flat-background check including the nonzero internal spectrum, not the unknown curved spectrum or a physical Yukawa calculation. Chiral multiplicities on the quotient do not supply partners for a general symmetry-preserving bilinear. With the repo's nonzero xyz cubic a Higgs direction gives a symmetric zero-diagonal matrix with determinant twice the product of off-diagonal entries, permitting full rank after suitable breaking. The normalization and the required physical breaking remain undetermined.
