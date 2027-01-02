# The tear's non-Gorenstein socle forces the missing up-family rank

This pass strengthens the previous local cup witness to an exact local cohomological map, and produces a structural source obstruction independent of numerical kinetic rulers. We reuse the independent exact rational seven-term monad fixture from the preceding `reciprocal_vacuum_twisted_frames_20270102/flavor` packet (the copied `tear_reference.py` is unchanged). Smoothness and freeness of its full CY family are not certified by this fixture. Its finite ambient tear is exactly disjoint from the two cubics. No physical instanton amplitude, observed proton lifetime, or physical radiative mass is computed.

## Parallel reconciliation

Checked the latest Pass13208 [97210e61](https://github.com/wilcompute/W33-Theory/commit/97210e61f9a61588abd9491b9e02c21771047af0), including `analysis/PASS13208_UNLOOP.md` and the complete Life section `08zzzz_zzzz_unloop.tex`. It corrects Pass13207's suggestion that a Higgs-specific worldsheet source could repair masses: the stated GLSM field p has degree -2, so H^0(P1,O(-2n))=0 in every positive degree n. The proposed mass and proton suppression uses a physics-level localization argument (as they explicitly state), not solely the mathematical vanishing of H^0. We acknowledge the argument; we do not independently extend it to arbitrary determinants/nonzero-mode interactions or prove a full all-degree charged correlator theorem. See [McOrist–Melnikov](https://arxiv.org/abs/0810.0012), [Bertolini–Plesser](https://arxiv.org/abs/1410.4541), and [Beasley–Witten](https://arxiv.org/abs/hep-th/0304115).

They then fit supplied random complex superpartner mixings generating missing quark masses, Vtd and CP radiatively, with tension in unification and kaon phase. The algebra below provides a complementary exact explanation of why a successful source must leave the original scalar multiplication algebra. A radiative source using propagators and nonholomorphic scalar mixing can do so; our results do not prove that those physical loops work or preserve measured proton bounds. Their HYM solver and refit are not independently rerun here.

## 1. Entire tear algebra, not merely a polynomial-texture rank count

Use the monad O(-1)→O^6⊕O(1)→O(2) with maps g,f, fg=0. Set z0=0 from f6=z0. The closed tear scheme T has homogeneous Hilbert function (1,5,9,9,...). The chart ℓ=z1+…+z5=1 contains the whole length-nine tear: its standard monomial basis also contains exactly nine elements. The resulting finite commutative rational algebra R is verified by exact Gröbner reduction. The degree-two ten class spaces map isomorphically onto their three weight sectors of R (dimension three each); a trivialization by ℓ² is used only for computation.

The characteristic polynomial of multiplication by z2+2z3+3z4+4z5 is (t−3)^2(t−4)^7. Its two primary factors are supported respectively on the coordinate points e4,e5 (indices zero-based). The local dimensions are 2 and 7, and their socle dimensions are 1 and 3. Here socle means the annihilator of the maximal ideal.

For any scalar functional λ on a finite local algebra A, the pairing λ(ab) has radical containing ker(λ|soc(A)): writing b=b(0)+m, a socle element satisfies ab=b(0)a. Hence the rank is at most dim A−dim soc(A)+1. On the entire R this gives an **absolute maximum scalar trace rank 2+5=7**, irrespective of the choice of λ. The supplied apolar functional attains 7. The non-Gorenstein length-seven factor, not an arbitrary zero matrix element, imposes the deficit.

There is an additional fixed-geometry obstruction: degree-four p,q times all degree-one monomials span a rank-eight subspace of R under the homogeneous chart identification. Their annihilator is a unique scalar trace line, precisely the supplied apolar functional, before even imposing its deck weight. Thus varying only a scalar trace at that geometry offers no new direction.

## 2. The two missing up directions are forced by deck characters of the socle

The exact local Gröbner standard bases on z4=1 and z5=1 have weight multiplicities (1,1,0) and (3,2,2), respectively. The socle on z4=1 is weight one; on z5=1 it contains exactly one of each weight. Explicit generators at e5 are proportional to:

    weight 0: z3 z4
    weight 1: z4²
    weight 2: z1 − 5 z4.

Homogeneous degree-four source λ has deck weight 2; on e5 its local character is 2−4*2=0 mod 3. Therefore the nontrivial socle characters are necessarily annihilated by every deck-correct scalar trace. Homogeneous degree-two 10_c carries weight c+1; on e5 its local weight becomes c+1−2*2=c mod 3. The two radical directions are exactly in 10_1 and 10_2, whose pairing gives the physical up texture, not in a spurious extra sector. The standard-monomial basis chosen by exact elimination gives up matrix

    [[1,1,0],[0,0,0],[3,0,0]]

of rank two. Both explicit left/right null vectors vanish on the e4 factor and are the corresponding e5 socle lines. Any deck-compatible scalar source factoring through the *same* tear multiplication keeps these as null directions, even discarding the fixed p,q trace restriction. This rules out a whole class of hypothetical new rank-three scalar traces without needing a kinetic normalization. It is a structural theorem for this explicit tear algebra and the general stated socle condition, not a classification of every member of the family.

## 3. A stronger restriction on local differential insertions

The exact derivation space of the e5 algebra splits into dimensions (4,3,3) by deck character. The two nonzero-character parts annihilate the whole socle; the neutral part acts on all its three lines by the same scalar. The verifier solves every linear Leibniz equation against the exact multiplication table.

The obstruction is actually broader. Multiplication and every derivation preserve both the maximal ideal and socle of a finite local rational algebra in characteristic zero. One proof for derivations is to exponentiate over the complex numbers: exp(tD) is an algebra automorphism preserving the unique maximal ideal and its annihilator, hence D preserves both by differentiation. Derivations also fix idempotents; hence they preserve primary factors of a finite commutative algebra. Every operator generated by compositions/sums of multiplication and derivations therefore preserves these subspaces.

Both opposite physical ten sectors at e5 are nontrivial local characters, so they belong to the maximal ideal. Both light nulls belong to the socle and vanish at e4. For every such pair of operators, D(soc) E(m)=0 identically, regardless of the trace used after multiplication. Consequently any source which is a sum of scalar traces of products of these two independently transformed ten inputs still annihilates both light directions. This is an exact all-orders obstruction in this *class of local scalar differential insertions*, not a claim about arbitrary worldsheet operators or superpartner loops. It is why a genuine source should include a nonmultiplicative transition, e.g. a map into the dualizing module not generated by these operations; choosing its normalization, CP phase and protection is not solved. The previous common-left rank-one perturbation demonstrated algebraic sufficiency of a supplied nonmultiplicative source, but did not derive its existence.

## 4. Full affine local cup obstruction, including absence certificates

On the affine chart ℓ=1 containing all torn points, quotient B by the g line using sum of coordinates 1..5 (g_0=z0); eliminate coordinate 1. The f6=z0 generator is regular, so its Koszul complex eliminates z0. The remaining five equations in four variables are

    f0, f2−f1, f3−f1, f4−f1, f5−f1.

The last four form a zero-dimensional complete intersection J of affine length 11 (the four polynomials are a regular sequence in the regular ring of dimension four). Its first Koszul homology with all five generators is exactly Ann_{A/J}(f0), of dimension 9. This follows from the mapping cone of multiplication by f0 on the acyclic positive-degree Koszul complex of the four regular equations: the resulting H1 is the kernel of multiplication by f0 on A/J. The isomorphism maps a syzygy to its coefficient of f0 modulo J. This is the canonical module of the length-nine almost-complete-intersection ring (by change-of-rings duality, Hom_{A/J}(R,A/J)); no canonical-module computation is required for the verifier. See [Bruns and Herzog, Cohen–Macaulay Rings](https://doi.org/10.1017/CBO9780511608681) for basic Koszul and canonical-module algebra.

All earlier exact local connecting-map arguments apply on the punctured affine chart: H^1,H^2,H^3 of its trivial bundle vanish, since the removed finite scheme has codimension five. Cup with the first connecting class identifies H^1(∧²V) with H^2(∧³V). For a ten polynomial t and bar syzygy u, the full local obstruction is precisely multiplication of the canonical-module class [u0] by t modulo J. Because g0=z0, the g quotient cannot alter u0 after eliminating z0. This now gives necessary **and sufficient** vanishing of this affine local cohomological cup, unlike the previous sufficient nonzero nilpotent reduction witness. Local vanishing does not certify absence of additional global projective obstructions or higher-order E8 deformation terms.

We constructed three independent quotient representatives in every ambient bar sector and checked that all calculated boundaries map to zero. Local projection ranks are (3,2,3), giving union rank8 in the length-nine canonical module. The bilinear image ranks for ten sectors a (rows) and bar sectors b (columns) are

    [[3,2,2],
     [2,1,3],
     [1,2,2]].

The combined bilinear map has no simultaneous left radical and a one-dimensional right radical in bar1. In particular no nonzero bar0 lepton direction is locally unobstructed against *all* ten inputs; an entire one-dimensional bar1 combination does have zero local cup against every ten. The physical up light nulls have a strikingly selective interaction: ten1 light's local cup rank against (bar0,bar1,bar2) is (0,0,1); ten2 light gives (0,1,0). Both light nulls have zero local cup against every bar0 lepton class. This refines the earlier generic LLe obstruction; it is not a statement that the full proton is safe or that a new light mass insertion is allowed. We do not infer a physical instanton amplitude from these cohomological ranks.

## Replay

Run `python tear_structure.py`, `python cup_sector.py`, `python tear_derivations.py` (NumPy, SymPy, exact algebraic arithmetic). Each writes a corresponding frozen JSON. The prior `tear_reference.py` is an import dependency, reused unchanged and credited above; no separate run required. All three computations were executed and the exact ranks, null spaces, characters, multiplication constraints and source obstruction tests passed. No repo writes/pushes by this research front.
