# Exact anomaly completion and a geometric origin of the neutrino deformation

The latest visible no-leftover rank-four bundle has c2=3 in the quintic hyperplane units. The previous hidden k=6 construction supplies six, not seven, units. This pass constructs and tests the required k=7 hidden field, determines the actual torsion question of the folded quintic, screens visible/hidden restrictions on its coordinate-pair lines, and identifies a geometric reason the known neutrino deformation changes the Yukawa pattern. This is distinct from last pass's soft-spurion/proton obstruction. Pass 13200 was reserved but no completed 13200 analysis was present when we checked.

## 1. Stable hidden k=7, and integral Bianchi completion downstairs

Use the band map F: O^18 → O(1)^7. Its two successive three-band blocks use (x0,x1,x2) and (x3,x4,7x0). Set J to pair each first-block coordinate j with second-block 8-j, with opposite sign on reverse. It is an integral unimodular antisymmetric matrix. The entrywise convolution identity F J F^T=0 is exact. Set g=J F^T. The cohomology U of O(-1)^7→O^18→O(1)^7 is rank four and symplectic. Since one of the two three-tuples is nonzero at every projective point, the corresponding band rows are independent by multiplication of nonzero one-variable polynomials; F surjective and g injective even on ambient P4. Its Chern character gives c2(U)=7 H².

The k=6 construction had clock-invariant pairing immediately. Here pairing charge k+4=11 modulo five, so twist the middle/target character labels by +2; the pairing has 11+4=0 mod5. Source charges are minus target charges. hidden7.py verifies all equivariance identities and all rational degree-zero exterior complex ranks. For each clock character 0..4, H0(U)=0, H1(U)=(3,4,3,3,4). The exterior-square H0 has exactly one generator, the invariant nondecomposable symplectic bivector, proving no nonnegative-slope destabilizing line or rank-two subobject by the Picard-one Hoppe test (dual rank-three follows symplectic U≅U*). The bundle is stable on the smooth cover, hence its descent is stable.

The hidden group is Spin(11) as before, with at least three invariant spinor 32s and three vector 11s. One-loop b0≤27−3×4−3=12 while they remain light, substantially below the pure-gaugino value. No hidden mass mechanism or condensate scale is derived.

**Integral topology of the folded quintic.** For X the smooth simply connected quintic cover, H1(X;Z)=0, H2(X;Z)=Z by Lefschetz and the order-five action is trivial on H2 because it preserves the hyperplane. The homological Cartan–Leray E2_{p,q}=H_p(Z5,H_q(X;Z)) for the free action has in total degree two only E2_{0,2}=Z, because H2(Z5,Z)=0 and H1(X)=0. The only possible nonzero incoming differential is d3 from H3(Z5,Z)=Z5 to Z, necessarily zero. No outgoing differential is possible. Thus H2(Y;Z)=Z and the cover-to-quotient map on H2 is the edge isomorphism. There is no torsion curve charge despite π1=Z5 (H² has a Z5 torsion summand, which is a distinct statement). Poincare duality gives H^4(Y;Z)=Z torsion-free, and pullback on H^4 injective because transfer times pullback is multiplication by five. Consequently the actual visible and hidden second Chern classes cancel c2(TY) integrally: upstairs c2(V)+c2(U)=3H²+7H²=10H²=c2(TX), and injectivity proves the downstairs identity. This is the ordinary integral cohomology Bianchi condition, not a complete differential-cohomology/field-equation solution.

Torsion homology cannot separate equal-degree instantons downstairs, unlike familiar Z3×Z3 examples. A flat B-field character on H2 has no independent torsion phases. The Wilson line also restricts trivially to each genus-zero curve. The usual cancellation issue cannot be avoided merely by calling this a folded quintic.

## 2. Visible ambient singularities: why cancellation is not settled

The maps of both monads extend algebraically to P4, but the visible monad is NOT the restriction of a locally free ambient bundle in the displayed construction. Indeed F_visible=(f1,f2,f3,f4,f0,x0) fails surjectivity where x0=0 and all cubics vanish. For the prior actual rational aligned seed, use slice variables a,b,c,d (weights 1,2,3,4). Exact chart Groebner bases show that the a=1 chart has ideal

    b+2d²/3, c²+2d³, cd, d⁴.

This is a fat point of length five at the a-axis; basis 1,d,d²,d³,c has Z5 weights 0,3,1,4,2 in the affine chart, each character once. The b=1 and c=1 charts are empty; the d=1 chart has a single reduced d-axis point. Both are excluded from X by the quintic pure powers. Thus the CY monad is locally free even though the ambient complex fails at these points.

This is a substantive caution to a naive Beasley–Witten argument: the theorem's ambient vector bundle hypothesis is not automatically met. A different ambient extension, or a valid GLSM with compact auxiliary moduli satisfying its residue theorem, has not been excluded. A proof of noncancellation therefore also does not follow. Primary sources: Beasley–Witten https://arxiv.org/abs/hep-th/0304115; CICY instanton and quotient analysis https://arxiv.org/abs/1707.07214; torsion-curve escape https://arxiv.org/abs/0801.4154.

## 3. Exact visible/hidden line zero-mode screen

Use aligned seed from 02f92615, on the smooth Fermat quintic x0^5+a^5+b^5+c^5+d^5=0 or a small nonzero Dwork product deformation of it. Each of the 375 pair-lines is specified by one omitted coordinate, partition of remaining four into pairs, and two fifth-root phases. The Z5 action has no curve stabilizer, since a nonidentity finite automorphism of P1 has fixed points, and the ambient action on X is free. There are 75 quotient orbits. These are NOT all rational curves. For smooth nonzero Dwork parameter these 375 are isolated: normal-section derivative spans the six binary quintic degrees, four from relative pair normals (exponents 0,1,4,5) and two from the omitted-coordinate normal (product term gives exponents 2,3). This standard calculation gives normal O(-1)^2; additional line families still exist. See Candelas et al. https://arxiv.org/abs/1206.4961.

Visible restriction twisted by -1 has H0 of middle O(-1)^5+O(1) of dimension two, and source H1(O(-2)) dimension one. They map to H0(O(2)) dimension three by ordinary multiplication and one connecting column. In affine line coordinate z, split g(z)/z into nonnegative and negative parts. Then F times its nonnegative part is a degree-two polynomial because Fg=0; its opposite equals F times negative part, checked exactly. Thus determine h0(V|line(-1)) by a 3×3 rank. Dual twist -2 detects negative splitting sizes and source H1 maps determine visible positive sizes. Exact arithmetic in Q(ζ5) gives all 375 lines, with quotient splitting counts:

- 54: (0,0,0,0)
- 6: (-1,0,0,1)
- 15: (-1,-1,0,2).

For hidden restriction, middle O(-1)^18 has no H0 or H1, source H1(O(-2)^7) and target H0(O(0)^7) each dimension seven. Connecting matrix is F(U) J F(V)^T for line U+zV. Exact symmetry follows FJ F^T=0; rank gives h0(U_hidden|line(-1)). Quotient zero-mode counts are 59 with h0=0, 15 with h0=1, one with h0=7.

The JOINT h0(V(-1)),h0(U_hidden(-1)) screening gives:

    (0,0):49, (0,1):5, (1,0):1, (1,1):5,
    (2,0):9, (2,1):5, (2,7):1.

Joint absence of these bundle zero modes is only a necessary screen for an uninserted determinant contribution in the stated representation comparator. It is not evaluation of the complete E8 current algebra Pfaffian, other zero modes, determinant normalization, global signs, insertion correlators, or full curve sum. A charged Yukawa insertion can have different zero-mode saturation conditions. No instanton masses or couplings are inferred from counts alone.

## 4. Exact neutrino deformation is a fat-point-to-free-orbit transition

The previous jan1j rational deformation changes A12[d²] by -2t, A13[a²] by -3t/2-t², A14[c²] by 4t/3, f0[a²d] by 5t-t², and the quintic coefficient q of d⁵ to 1−27t³/4−t⁴/6. This preserves both Higgs functional relations, keeps up/down/lepton rank one and opens rank-one neutrino for nonzero t.

Here identify its ambient geometry. For t≠0, the following five explicitly exhibited reduced basepoints in chart a=1 satisfy every cubic exactly:

    b=−2d²/3, c=−4d⁴/(3t), d⁵=−9t²/8.

Symbolic polynomial remainder verifies all identities over Q(t). Under Z5 the affine d multiplies by ζ³, so these five distinct points form a single free orbit. The d-axis remains reduced generically. At t=0 the projective base scheme has length six as established above. Properness gives a finite morphism in a neighborhood of that finite fiber; length is upper semicontinuous by the finite module presentation. Six exhibited distinct points on nearby nonzero t therefore exhaust the generic fiber. They split the length-five fat fixed point into a free orbit with the same regular character multiplicities. This is an actual geometric origin for the deformation direction, not a tensor fit. The quintic restricted to the orbit is exactly

    (1−9t²/8)(1−27t³/4−t⁴/6).

Thus near zero they remain off the quintic; at t=±sqrt(8/9) the monad actually fails surjectivity on X (assuming a smooth quintic there; in any case it is no longer the intended locally free bundle). If q vanishes the d-axis also enters and the diagonal quintic assumptions fail. No energy principle selects t.

### One new joint instanton candidate opens linearly

The deformed diagonal quintic has q d⁵. The pair-line ratio involving d acquires ρ with ρ⁵=1/q(t). Since q has simple roots and a valuation of 1/q is -1, the polynomial ρ⁵-1/q is irreducible over Q(ζ5)(t). For each line, compute exact visible determinant (for x0 not omitted, it is, up to sign, Σ U_i f_i(V)) and hidden seven-dimensional determinant; evaluate their polynomials modulo ρ⁵−1/q by clearing denominators. This is exact generic nonvanishing, not sampling.

Generic quotient screen: visible60/75, hidden60/75, joint50/75, compared with 54,59,49 at t=0. Six formerly visible-blocked orbits open; five of them remain hidden-blocked and one genuinely new joint candidate appears. Another orbit becomes hidden-unblocked but its visible zero modes remain. The unique newly joint orbit omits b and pairs (x0,a),(c,d), with equal phases μ=ν. Since ρ=1+O(t³), its visible determinant first derivative can be computed at fixed ratios and is 4ζ^{2μ}/3 (in this chosen determinant convention). All five cover lifts have nonzero derivative. Thus the neutrino deformation opens a concrete joint instanton screening channel at linear order, though phase-normalized summed superpotential and actual stabilization remain unknown.

## Replay

python hidden7.py, python lines.py, then python deform.py, with NumPy not required and SymPy exact arithmetic. All passed. deform.py reads lines.json and source_aligned.json; source data are prior aligned rational polynomial only with commit provenance. No external files. The reports distinguish curve screens, rigorous topology and candidate physics. No push, complete CI, nonzero instanton amplitude, physical masses or TOE claimed.
