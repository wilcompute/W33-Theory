# Exact line residues, ambient cup obstruction and a minimal common flavor source

## Parallel reconciliation

Reviewed Pass13206 [63e4c98](https://github.com/wilcompute/W33-Theory/commit/63e4c9803f8773f503d1c8dcedc17b6577abeeb2) and Pass13207 [8a3aed0](https://github.com/wilcompute/W33-Theory/commit/8a3aed03264fe11572c7a136d801d111a8b4c381), especially `toe_pass13206_vtd/source/ways.py`, `toe_pass13207_lines/lift/who/whole/onesource/even.py` and the torn-points Life section. The earlier eight-observable fit omitted Vtd and J; both fall as q^-2 in the sampled two-knob family. A tiny assumed complex source can repair these, the two light masses and other quantities, but the twelve-observable best fit uses 54 free real source numbers and is not predictive. The harmonic ruler worsens the old fit. The 61-member tree proton census is a meaningful structural result; the line sum used incomplete sets of 1049 and 1044 of 1053 lines and random polynomial numerator controls, not a computed physical Pfaffian with charged insertions. The manuscript explicitly leaves simultaneous ambient switching unproved. We give an exact strengthening of the residue statement and a new obstruction relevant to that caveat. The split-spectrum two-loop gap correction is acknowledged but not independently recomputed.

## 1. Exact line residue threshold and deck sectors

The Grassmannian of lines G=Gr(2,6) has dimension eight. With tautological rank-two bundle S, the line scheme of a bicubic is the zero scheme Z of a section of E=(Sym^3 S*)^2, rank eight. Assume a transverse section, so Z consists of reduced isolated lines. The canonical line K_G=O(-6), det E=O(12), therefore the residue line K_G tensor det E=O(6). Independently,

    length Z = integral_G c_8(E)
             = [x^5 y^4] (x-y)(product_{i=0}^3 (i x + (3-i)y))^2
             = 1053.

The Grothendieck residue functional on H^0(Z,O(6)) is dual to the constant section of O_Z, so its kernel has dimension 1052. Every ambient holomorphic degree-six numerator restricts into that kernel. There is an exact converse: the restriction image of H^0(G,O(6)) has rank 1052, and restriction of H^0(G,O(d)) is surjective for every d>=7. This is stricter than the numerical residue controls of Pass13207.

Proof by Koszul hypercohomology and Borel-Weil-Bott: decompose exterior powers of Sym^3 S as
wedge^0=1, wedge^1=Sym^3 S, wedge^2=(Sym^4 S det S)⊕det^3 S, wedge^3=Sym^3 S det^3 S, wedge^4=det^6 S. Tensor the two copies by Clebsch-Gordan. For Sym^r S det^s S twisted by O(d), BWB weight is (d-s,d-s-r,0,0,0,0). At d=6 the only total-degree-zero entries H^q(G,wedge^p E* tensor O(d)) with q=p are (p,q)=(0,0), dimension 13860, and (8,8), dimension 1. The latter has no possible incoming or outgoing differential, hence survives and is the exact one-dimensional cokernel of the restriction edge map. At d=7 only (0,0) lies on the diagonal; at d>=8 higher q vanish whenever the shifted weight is regular (the minimum second shifted weight is d-12+4>=0, and values 0..3 give repeated weights). The table is exact integer Weyl dimension arithmetic; the Euler sum is 1053 in every tested twist. No choice of numerical line locations is used.

The order-three deck action with two each of weights 0,1,2 has no fixed line whenever its action on the bicubic is free: a finite-order projective action on P1 fixes a point. Thus there are exactly 351 line orbits. A line-bundle fiber over a free orbit presents the regular representation, even with arbitrary compatible equivariant linearization. The residue obstruction is invariant for the natural equivariance (ambient det is one and the two cubics invariant). The exact restriction ranks by deck character are (350,351,351) in degree six, and (351,351,351) in degree seven and above. The script also computes the ambient character via Jacobi-Trudi at the deck roots of unity, using complete symmetric functions h_{3j}=j+1 and the other h_k=0. Degree-six ambient dimensions are (4626,4617,4617); all 1052 allowable evaluations occur. Degree-seven unrestricted *test* polynomials are not automatically physical numerators.

## 2. Hartogs and the higher-degree caveat

If a visible bundle is locally free on P5 minus finitely many torn points, the set of lines hitting one of these points has codimension four in G (lines through one point are P4). Thus a scalar holomorphic section of O(6) on the complement of the incidence of the tear extends globally by Hartogs/normality, and its sum still vanishes. Merely deleting the tear cannot yield an uncanceled scalar holomorphic O(6) line numerator. A Higgs-specific nonzero amplitude must use a genuine nonextendable class, a different determinant line/cohomological construction or divisor/singularity, not simply a punctured domain for a regular scalar. This is conditional on the scalar nature and determinant line of the amplitude; it is not a no-go for physical Higgs masses.

For degree d>0, convex-target stable maps to P5 have expected dimension 6d+2 and E_d=π_* f^*(O(3)⊕O(3)) rank 6d+2. Evaluation at a marked point onto P5 has fibers codimension five by homogeneity; forgetting that mark allows one extra dimension, hence incidence with a fixed torn point has codimension at least four even in the stable-map compactification. A holomorphic section of a line bundle on its complement also extends on the smooth normal stack. But for d>=2 the zero locus of the cubic sections includes degree-d multicovers of a line in X, a family of dimension 2d-2. It is not an isolated transverse zero scheme. Consequently an ordinary line-style isolated residue sum is not a proof of all-genus-zero cancellation. Virtual/derived residues and the actual worldsheet fermionic insertion theory are needed. See [Fulton–Pandharipande, Notes on stable maps](https://arxiv.org/abs/alg-geom/9608011), and [Beasley–Witten, Residues and World-Sheet Instantons](https://arxiv.org/abs/hep-th/0304115), whose physical theorem has compactness and regularity hypotheses. These observations do not contradict their theorem.

## 3. A local obstruction to unrestricted simultaneous ambient matter switching

This targets the condition explicitly left open in Pass13207, not its proven tree-level H^3(U,O)=0 statement. Let V be the monad O(-1)→O^6⊕O(1)→O(2) on U=P5 minus the finite tear, with left g and right f, f g=0. At any affine coordinate chart z_j=1 the g_j component is 1, so cancel the left line to obtain a free rank-six B' and an exact sequence on U_j

    0→V→B'→O→0.

The open affine chart loses only a finite zero scheme Z_j of codimension five; its intermediate H^1,H^2,H^3(O)=0 by local cohomology. Let α=δ(1) in H^1(U_j,V) from this sequence. Taking exterior powers gives

    0→wedge² V→wedge² B'→V→0,
    0→wedge³ V→wedge³ B'→wedge² V→0.

The second connecting map H^1(U_j,wedge² V)→H^2(U_j,wedge³ V) is an **isomorphism**, and is cup/wedge with α up to sign (compute the connecting map using local splittings). A ten polynomial t maps to t α; a bar ambient syzygy u with f·u=0 represents β via the first connecting map. Therefore if the syzygy t u is nonzero in Γ(V)/image Γ(wedge² B'), their ambient cup is nonzero. A sufficient certificate: quotient by g using u_j=0 gauge, then reduce the vector t u modulo the ideal (f) on that chart. Every wedge² B' boundary has a factor of f, hence vanishes in this quotient. **Nilpotent** residues of fat torn points matter, even when every value at the underlying reduced points vanishes. This argument does not assume a reduced or complete-intersection tear.

The rational verifier constructs the same seven-term weighted apolar quartic, syzygy-compatible f and g, and two apolar cubics as the native family (independent deterministic coefficients, not fitted). It computes ambient ten/bar classes by exact nullspaces and boundaries, certifies the tear is projectively zero dimensional and disjoint from X by monomial-leading-ideal dimension, and exhibits a nonzero product of physical sector-zero ten and sector-zero bar in the nilpotent quotient on the z5=1 chart. The ambient bar dimensions are (3,3,3). This is an exact obstruction to a universal claim that lifted matter classes are mutually unobstructed on the ambient U. In particular, the cup relevant to an e^c and a lepton doublet is nonzero in ambient H²(wedge³V) in this fixture. With an E8 gauge polarization having the nonzero 10×bar contraction into the 5, it is a second-order Maurer-Cartan obstruction to independent simultaneous holomorphic switching of those directions; adding higher-order fields cannot remove a nonzero cup class. This is a statement about the specified gauge-deformation construction. We have not certified the full rational member's smooth/free CY or all physical charged-insertion hypotheses; consequently do not infer an actual LLe instanton amplitude or proton decay. On X the triple of ambient lifts still vanishes by H³(U,O)=0, and the nonzero ambient obstruction may restrict to zero on X. This sharpens rather than cancels the tree protection theorem. A proof of Beasley-Witten cancellation for charged insertions by this route must handle the active obstruction or use a route not requiring simultaneous ambient deformation.

## 4. Rank-three and CP from one correlated rank-one source, not 54 fit numbers

For any rank-two 3x3 matrix M, det(M+ε x y^T)=ε y^T adj(M) x exactly. Thus a rank-one source suffices precisely when its left and right vectors overlap the respective null directions (with conjugations appropriate for the bilinear vs singular-vector convention). The lightest singular mass scales linearly in |ε| if the coefficient is nonzero and the other two singular masses remain nonzero. A shared left vector x in two sectors is possible whenever the two left null planes do not exhaust the common family space; this does not determine x from the geometry.

An exact deliberately non-fitted comparator uses U0=diag(0,2,5), D0=R diag(0,3,7) with rational real orthogonal R (first column (3,4,0)/5, so Vtd=0). A single complex source iε with common left x=(1,1,1) and right vectors y_u=(1,0,0), y_d=(1,1,0) gives

    det U = 10 i ε,
    det D = (147/5) i ε,
    d/dε Tr([UU†,DD†]^3)|0 = -(14936140800/2197) i.

Both missing masses, Vtd and physical CP appear at linear order; the ε→0 slopes in the supplied units are 1, 1.4, 0.179487 and J=-0.0305872 respectively. By contrast if both right vectors lie exclusively in their original zero-mass columns, the complex scalar cancels from both Hermitian products; their commutator cube has trace zero for all ε. A genuine oriented interference with at least one already massive channel is required. This is a new constrained proof-of-principle, not a native instanton-derived source, and the coefficients or signs must not be interpreted as predictions.

## Replay

Run `python line_residue.py`, `python tear_cup.py`, `python shared_source.py` (NumPy and SymPy, exact rational/algebraic core; tiny-source SVD is a numerical control). Frozen adjacent JSON files generated by each script. No modifications to parallel work. The line residue/higher degree analysis uses established algebraic-geometric theorems with explicit assumptions and exact arithmetic for the project-specific bundle and deck weights.
