# Matter amplitudes: Pfaffian numerator, Grassmannian residue obstruction and a hidden elliptic jumping locus

This pass follows the actual rank-four visible and rank-four symplectic hidden monads of the preceding vacuum-selection pass. The source snapshot is the same rational aligned seed; the visible and quintic deformation is the same explicit t path, not a new fitted Yukawa direction. I read the latest parallel Pass13201 report, analysis/PASS13201_CHARM.md at e5ecb0b: its 3662 pattern scan isolates a single (up, neutrino)=(2,1) class with heavy charm and at most one neutrino coupling; the class has V_tb=0 for light charm, excluding it. The existing class N charm-neutrino lock and second-small-parameter proton enhancement remain unresolved. Our different route computes holomorphic determinant sections before seeking nonperturbative texture repair. No phenomenological masses are inferred.

## 1. Both bundle determinants have explicit Grassmannian formulas

Let S denote the tautological rank-two vector bundle on G=Gr(2,5), and let U,V be a frame of a line, with Pluecker coordinates p_ij=U_i V_j-U_j V_i. Write P=(p_01,p_02,p_03,p_04). In the previous visible monad O(-1) -> 5O + O(2) -> O(3), the four coupled cubic forms f_i satisfy f_i=Σ_j A_ij(x)x_j where A is the explicitly reconstructed skew quadratic form; the fifth is f0, and the final map coefficient is x0. After twisting by O(-1) the effective 3x3 connecting matrix is the one derived in the previous pass (two middle sections and one source H1). Its signed determinant, fixing one overall sign convention, is precisely

    D_V(P,p) = f0(P)+Σ_{1≤i<j≤4} A_ij(P) p_ij.

For example if U0=1,V0=0 then this is f0(V)+Σ_i U_i f_i(V); in a general frame it is the same degree-three relative invariant. To derive it on U0≠0, replace V by V−(V0/U0)U, so the new second column is P/U0; expand the 3x3 determinant using the x0 coefficient and antisymmetry of A. The denominator U0 cancels because U_i P_j−U_j P_i=U0 p_ij. The equality extends polynomially everywhere. The verifier checks 48 independent framed connecting-matrix identities including rational nonunimodular basis changes. This is an actual global cubic section of O_G(3), not just a zero-mode count.

For the hidden monad O(-1)^7 -> O^18 -> O(1)^7, define X_U(T)=U0+U1 T+U2 T², Y_U(T)=U3+U4 T+h U0 T², here h=7, and similarly for V. The alternating quartic

    w(T)=X_U(T)Y_V(T)−X_V(T)Y_U(T)

has coefficients

    (w0,w1,w2,w3,w4)=(p03, p04+p13, p14+p23, p24−h p01, −h p02).

The exact 7x7 source H1 to target H0 connecting matrix F(U) J F(V)^T has (i,j) entry w_(8−i−j) (0-based, missing coefficients zero). Reversing columns produces the pentadiagonal Toeplitz matrix w_(2−i+j), an identity checked bilinearly on all 25 pairs of coordinate vectors. Thus the hidden determinant D_U is a seventh-degree Pluecker section of O_G(7). This formula remains valid for any positive integer band height k with 7 replaced by k in the Hankel indexing; the physical anomaly choice remains k=7.

## 2. Actual algebraic free-vector-representation Pfaffian numerators, up to normalization

The visible SU(4) structure algebra embeds as Spin(6), whose orthogonal vector is Lambda^2 V. The hidden Sp(2) (rank-four fundamental, also written Sp(4) in complex matrix notation) embeds as Spin(5), vector Lambda^2_0 U. On the respective Spin(16) vector realizations, complement vector components are trivial on a rational curve. For the standard free worldsheet fermion realization when a Spin(16) lift is used, these associated real-vector Pfaffians are the relevant algebraic comparators, rather than uncritically calling the fundamental determinant the full E8 Pfaffian. See the primary worldsheet formula discussion https://arxiv.org/abs/hep-th/9907041 and https://doi.org/10.1016/S1631-0705(03)00037-9, and the determinant/Pfaffian line context in https://doi.org/10.1007/BF01231486 (Beauville-Laszlo-Sorger, Picard group of moduli of G-bundles on a curve).

Here we can compare the actual algebraic numerator sections without assuming them equal. On the line family where the visible complex is locally free, the excluded lines meet one of finitely many ambient basepoints; lines through a fixed point have codimension three in G. Thus regular sections of algebraic determinant lines extend across the excluded subset, and line bundles extend uniquely on smooth G (codimension ≥2). The hidden bundle is ambient-locally-free. Relative spin choices can be made locally; the determinant squares below avoid any assumed global Pfaffian sign. The needed determinant line degree follows directly from derived pushforward of O(k−1) on P(S): for k≥1, degree of det H0 is k(k−1)/2, and for k≤−1 the same degree follows from inverse det H1 by Serre duality. k=0 is acyclic. A determinant section lies in the inverse of this determinant-of-cohomology line. Apply this to the monad K classes and their second exterior-power classes multiplying the lambda-generating functions. The fundamental determinant degrees are 3 and 7, the orthogonal vector determinant degrees are 6 and 14.

The fundamental determinants are reduced:
- For visible, outside the codimension-two locus of lines contained in x0=0, normalize U0=1,V0=0. The direction V is in P³ and U mod V is the rank-three affine fiber. D_V is linear in U; the common-zero scheme of the four coefficients f1..f4 is finite, checked by rational Groebner in all four direction charts at t=0. Upper semicontinuity implies the same on a generic neighborhood of the deformation. Thus over a dense open of directions the divisor is a reduced affine hyperplane bundle and has no extra vertical divisor. It is irreducible and reduced on G.
- For hidden, the p01=1 chart gives a polynomial of degree14 in six affine coordinates with 464 monomials. Its gcd with its partial derivative in the first coordinate is exactly 1 over Q by direct computation. The complement is the irreducible Schubert divisor p01=0, and U=e1,V=e4 gives a nonzero hidden determinant (Toeplitz matrix I). Hence the whole divisor is reduced, whether or not it has multiple components.

Birkhoff-Grothendieck splitting gives a direct comparison of the zero loci. For visible splitting degrees a1,..,a4 of zero sum, h0(V(-1)) is sum of the positive a_i and h0(Lambda²V(-1)) is |a1+a2|+|a1+a3|+|a1+a4|. Both vanish exactly at trivial splitting; the latter is always even. For hidden splitting a≥b≥0, degrees (-a,-b,b,a), h0(U(-1))=a+b, h0(Lambda²_0 U(-1))=2a, again with identical zero set and even positive values. At every jumping divisor the orthogonal determinant section vanishes to order at least two, since a matrix determinant vanishes to at least its corank on a transversal curve. It has twice the fundamental divisor class; the latter is reduced and every effective nonzero divisor has positive degree on the Grassmannian. Therefore, in these algebraic determinant-line identifications,

    det_Dirac(Lambda² V(-1)) = c_V D_V²,
    det_Dirac(Lambda²_0 U(-1)) = c_U D_U².

Here c_V,c_U are nonzero overall normalization factors independent of the line in the chosen algebraic frame (can vary with bundle moduli and chosen frame). Locally chosen algebraic Pfaffian numerators are consequently D_V and D_U up to overall factors. This is substantially stronger than the previous joint zero-mode screen. It does NOT yet fix the physical heterotic E8 current algebra normalization, spin lift and equivariant phase choice, determinant-line comparison with the physical bosonic measure, insertion correlators, or all relative physical weights after quotient. No blanket physical cancellation assertion follows from numerator identification alone.

## 3. The anomaly is exactly the Grassmannian residue degree

A quintic equation restricts to a section s of rank-six E=Sym^5 S* over G of dimension six. Its isolated transverse zero locus has 2875 lines: the verifier calculates the top Chern integral as coefficient [x^4 y^3] of (x−y) product_{i=0}^5(ix+(5−i)y), giving 2875.

The determinant bundle is det E=O_G(15), and K_G=O_G(−5). The product D_V D_U has degree 3+7=10, exactly K_G⊗det E. This is not arbitrary: in this example the visible/hidden Chern completion 3+7=10 translates into the exact worldsheet line-moduli residue degree. On the simple zero locus, the well-defined algebraic Jacobian-weighted trace is

    R = Σ_{C line on X} D_V(C)D_U(C)/det(ds|_C).

By the global residue theorem for a regular vector-bundle section on a compact smooth variety, R vanishes for every transverse generic quintic. In Koszul form, restriction H0(G,K_G⊗det E) -> H0(Z,omega_Z), followed by the trace to H6(G,K_G), is the zero map; the local coordinate trace weights are 1/det(ds). See Griffiths' original global residue theorem https://publications.ias.edu/sites/default/files/residues.pdf and Ein–Lazarsfeld https://arxiv.org/abs/1909.08493. This argument only requires the explicitly polynomial determinant numerators on G. In particular, the previously established visible ambient-basepoint obstruction to invoking the usual Beasley-Witten ambient-bundle hypothesis does NOT evade this particular algebraic residue cancellation.

This is a conditional cancellation theorem for a specific numerator and Jacobian denominator, not an identification of that comparator with the physically normalized total instanton superpotential. Establishing the latter would require checking the full gauge/current and normal-sector determinant identifications, choice of global anomaly trivialization, GSO/orientation and the relative weight of all curves. The theorem concerns transverse section zeros; it does not replace the treatment of positive-dimensional families of lines at the highly special Dwork pencil. Primary context: https://arxiv.org/abs/hep-th/0304115, https://arxiv.org/abs/1206.4961, https://arxiv.org/abs/1707.07214.

## 4. Actual 375 Dwork isolated-line Jacobians and deck phase

On x0^5+x1^5+x2^5+x3^5+q x4^5−5 psi product x_i=0 choose a line with one coordinate missing, other coordinates paired U_i=1,U_j=A,V_k=1,V_l=B. The six-dimensional tangent matrix differentiates the six binary quintic coefficients against the independent perturbations of the three complementary coordinates. Its determinant in the consistently ordered coordinate frame is exactly

    J_line=5^6 psi² A^10 B^10 q^(2 if x4 appears else 0).

On every actual pair-line the root conditions simplify this to the identical 15625 psi², provided q,psi nonzero. This is checked symbolically in all 15 line-pair charts, no floating numerical fit.

The numerator cubic has deck character zeta (its monomials all have weight1 modulo five); the hidden determinant has weight0, by the actual symplectic equivariance. The geometry Jacobian is invariant: ambient determinant of diag(1,zeta,zeta²,zeta³,zeta⁴) is1, and degree ten removes all chart renormalization phases. Consequently, under the deck translation one gets

    (D_V D_U/J_line)(g C) = zeta (D_V D_U/J_line)(C).

All 75 five-lift orbit sums vanish EXACTLY in Q(zeta), both at the rational seed and over the generic algebraic deformation extension R^5=1/q(t). The checker independently reproduces the previous 49->50 joint-eligible orbit count, including the unique new orbit of (missing x2,pairs (x0,x1),(x3,x4), equal phases). Its opening is not a nonzero scalar contribution to this deck-averaged comparator. A quotient-relative phase compensator would have to carry the inverse character to define a nonzero scalar channel; the present algebraic numerator alone instead transforms as a section. This is a warning, not a claim of a physical discrete anomaly. The complete E8 trivialization/phase and relative physical weights are not supplied; one cannot fix them by arbitrary rephasing of individual curves.

## 5. Hidden maximum-zero locus is a reducible elliptic normal quintic

The maximum hidden H0=7 happens exactly when all five quartic coefficients vanish. Their linear kernel cuts the Pluecker Grassmannian by five hyperplanes. Write a=p01, b=p04, c=p12, d=p14, e=p34. The kernel sets p03=p02=0, p13=−b,p23=−d,p24=h a. The five Pluecker quadrics reduce to

    a d = b d = 0,
    h a² + b c = 0,
    a e − b² = 0,
    h a b + c e − d² = 0.

For nonzero h, scheme-theoretic Groebner intersection shows this is the REDUCED UNION of a twisted cubic (d=0) and a conic (a=b=0). Explicit parameterizations in [a:b:c:d:e] are

    cubic: [r²s : r s² : −h r³ : 0 : s³],
    conic: [0 : 0 : r² : r s : s²].

The components meet transversely at [0:0:1:0:0] and [0:0:0:0:1] only. The Hilbert function is 1,5,10,15,...; the exact Hilbert polynomial of the union is 5n, degree five, arithmetic genus one. Thus this particular hidden monad's maximum-jump line geometry is a two-component nodal elliptic normal quintic degeneration, not just a coincidence of five or seven. The Grassmannian dimension-six and degree-five index are precisely what force the elliptic curve class for a general five-hyperplane section.

This also explains why the maximum-zero orbit opens so slowly under the native neutrino path. Realizing the component frames on P4, the cubic's restriction of the Dwork equation has mixed coefficient −5 h psi r^4 s^4; with h,psi nonzero it contains no CY line (the two endpoints also fail the pure powers). The conic restriction is

    (r^5+s^5) y^5+(r^5+q s^5) z^5.

Exactly five lines occur at q=1, and none when q≠1. These are the five cover lines which previously gave one hidden maximum-zero quotient orbit. Their splitting is now established exactly by H1 matrices for twists O(-k), k=1,..,8: h0=(7,6,5,4,3,2,1,0), giving U|_C = O(-7)+O+O+O(7).

Continue those five pair-lines with A=−zeta^mu, B=A R, R^5=1/q(t). The hidden matrix is now (B−A) times the reversal, giving D_U=(A−B)^7. The exact deformation has q(t)=1−27t³/4−t⁴/6, hence

    R−1 = (27/20)t³ + t⁴/30 + O(t^6),
    D_U = zeta^(2 mu) (27/20)^7 t^21 + O(t^22).

This gives a geometric order-21 suppression of a genuine hidden holomorphic Pfaffian numerator, with no assigned high-order local term. But all these particular lines satisfy x0=0 and retain visible zero modes; they give no uninserted joint numerator. The effect is a concrete high-order *bundle determinant* hierarchy, not a mass spectrum. Whether charged insertions or other saddles use it is open.

## Replay

Run python residue.py, python elliptic.py, python pfaffian.py. All use exact rational/symbolic arithmetic, with frozen JSON outputs. source_aligned.json is the provenance-preserving snapshot from the prior rational aligned seed. The full 2875-line trace vanishing is analytic, not a computational enumeration of all lines. All 375 isolated Dwork chart line classes and both deformation screens are independently evaluated. No full physical E8 worldsheet coefficient, observed fermion spectrum, or TOE claimed.
