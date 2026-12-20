# From a signed ruling to four flux triplets

20 December 2026. Companion [physics checks](PACKET_AND_PARTNER.md). This revisits [the overlap selector](FAMILY_FLUX_TESTS.md), [the graph triplet](ANCHOR_TRIPLET.md), [Pass 11927](../../analysis/PASS11927_FOURIER_SPURIONS.md), [13021](../../analysis/PASS13021_ROUND.md) and the new [13022](../../analysis/PASS13022_ROUND.md) and [13023](../../analysis/PASS13023_ROUND.md). The fixed points in the parallel proposal and the square flux torus are different backgrounds. A square elliptic curve has no order-three origin-preserving automorphism.

**Result.** On the selected smooth orbit the cubic power of the ambient line bundle gives twelve sections. The actual signed stabilizer supplies free half-period translations. Descent produces four triplets. A level structure identifies nine sections with the graph harmonic and leaves three in a distinguished sector. Every Fourier compression within that sector is the previous three-flux answer after rescaling and a half shift. The power of the bundle, the level marking, the projected potential and the physical interpretation remain choices. We have not established a dynamical necessity for three generations.

## 1. Why an ordinary degree-three bundle fails upstairs

[ruling_torus.py](ruling_torus.py) constructs smooth representative 1 of ruling_orbits.json in the original frame. The determinant is −8g² with

    g=x²y−x²+y²+y,    v=2y+1+x²,    v²=x⁴+6x²+1.
    U=(v+1)/x²,    X=(U+1)/2,   Y=x(U²−1)/4,    Y²=X³−X.

These rational formulas are birational, with x=4Y/(U²−1) on the common open set. The reduced elliptic curve E has j=1728. For the Hesse equation h³+l³+z³=3a hlz, a=1+√3, take h+l+az=1. Put w=z−√3/6. Then 3(h−l)²=(36+24√3)w³−3w. This has the same Weierstrass model after rescaling. The square-torus wavefunctions independently recover 3a to numerical precision. The nine flexes include four nonzero pairs coming from 3X⁴−6X²−1=0 in Weierstrass coordinates.

[mark_obstruction.py](mark_obstruction.py) computes the effective order-eight action of the order-64 signed stabilizer on the two projective coordinates. It contains three free involutions. Two generators are (x,y) ↦ (1/x,−1/y) and (−1/x,(1−y)/(1+y)). The third is their product. Substitution in the bihomogeneous equation confirms that none of the simultaneous eigenline pairs are on E. A fixed-point-free involution of an elliptic curve is translation by a nonzero point of order two. These are therefore exactly E[2]. Under translation by p the degree-d Picard coordinate changes by ±dp. For odd d a nonzero half period cannot preserve the line bundle. Direct degree three on E breaks this symmetry.

## 2. An exact descent with no point deleted

Let L be O(1,1) restricted to the reduced (2,2) curve. Its degree is four. For the free covering π:E→E/E[2] of degree four, identify the quotient with E by doubling. L³ has degree twelve. The two projective involutions lift to commuting involutions on the four sections of L. In [descent_twelve.py](descent_twelve.py) their matrices are i X⊗J and i J⊗H/√2, where X exchanges the coordinates, J has rows (0,1),(−1,0), H has rows (1,1),(1,−1). Both factors anticommute separately. The products commute.

Let l,h,j,k be the four eigenforms output in descent_twelve.json. On E,

    j²=(1+√2)l²−√2 h²,    k²=√2 l²+(1−√2)h².

For each eigenform a the three sections a l², a h² and the product of the other three forms have its character. These 12 sections are independent modulo g times the four (1,1) monomials. The resulting 16 by 16 determinant is 72 mod 97 with i→22 and √2→14. This proves independence in characteristic zero. Equivalently the exact sequence for restriction subtracts four relations from 16. The invariant triple (U,V,W)=(l³,lh²,hjk) gives

    UW²=V[(1+√2)U−√2V][√2U+(1−√2)V].

On U=1 the roots are 0,d,2d with d=1+√2/2. This recovers the square quotient. Each character descends to a degree-three bundle, differing from the others by a flat two-torsion twist. A choice of lift can relabel the four characters. This construction uses holomorphic sections, with the same elliptic curve realized by a constant-curvature magnetic line bundle after choosing its origin and metric. See [theta groups and descent](https://www.math.u-bordeaux.fr/~damienrobert/pro/publications/academic/hdr.pdf).

## 3. A matrix intertwiner and what it means

Use a theta basis of level 12, index n=9r+4s mod 12 for r mod 4 and s mod 3. Let X advance, Z multiply by exp(2πin/12). Then X⁴,Z⁴ act as the qutrit Weyl pair on s. On the four-factor, simultaneous eigenstates of X₄²,Z₄² are

    b_rs=(|r⟩+(−1)^s |r+2⟩)/√2,   r,s in {0,1}.

Only b_11 is odd under four-factor inversion. Here parity acts on one factor only. This is not inversion of the entire curve.

[level_twelve.py](level_twelve.py) rephases b_00 by exp(−iπ/4). On the three even states the Fourier matrix F₄ and P₄ F₄ P₄†, with P₄(n)=exp(iπn²/4), become two coordinate exchanges. Together with −X₄²,−Z₄² they generate exactly the 24 signed triplet matrices M_g reconstructed from the ruling labels. The other factor carries H27. Their faithful product on nine has order 648. It is a direct product here, distinct from the single-qutrit Clifford construction of the same order.

For the 24 by 9 matrix C with rows vec(M_g)/√8, C†C=I. Let B contain the three even columns and R implement the index permutation. The 12 by 24 partial isometry

    W = R (B ⊗ I₃) C†

is stored in [level_twelve.json](level_twelve.json). W†W projects onto the old graph harmonic and WW† projects onto the even nine. We check all four graph generators and all 27 magnetic transformations. This combines a graph triplet with a multiplicity space carrying the qutrit. Choosing that action on multiplicity is additional structure. The Clifford operations need not be automorphisms of a fixed polarized curve.

A different identification in [flux_frame.py](flux_frame.py) uses the normalized nine Weyl operators as a basis of End(C³). The matrix coefficients preserve algebra multiplication with group convolution scaled by 1/√8 for the C normalization. Ordinary pointwise multiplication fails. This operator representation has neutral center under conjugation. It must not be confused with the charged left module of W. On a single identified three-space the signed matrices and the Weyl group intersect in a cyclic three and generate 216 monomial matrices. Their common symmetric cubic is xyz. Its zero locus is a triangle, unlike the smooth square Hesse curve. Compare [Pass 11114](../../analysis/w33_pass11114_hesse_mass_determinant.py), which studies a different mass determinant, and the [Hesse pencil](https://arxiv.org/abs/math/0611590).

## 4. Selecting three and testing all Fourier overlaps

[pin_triplet.py](pin_triplet.py) constructs a positive scalar potential in torus coordinates. With b=exp(−3π/2),

    f=2+b(cos 12πx+cos 12πy)+cos 12π(x+y).
    Π f Π=(2+b²)I−4b² P_odd.

Π is the level-12 lowest-band projector. The mixed Fourier wave contributes a minus sign because exp(iπ·36/12)=−1. Thus the lower triplet has an exact gap 4exp(−3π)≈0.00032279807 in unit potential strength. Keeping just the two axial cosines with unit coefficients retains the same lowest triplet and gives a larger gap 2b, but splits the other nine. Nine point penalties on a translated 3 by 3 grid give another rank-three kernel by the degree of the residual divisor. Its overlap with the odd projector depends on position. A count of three cannot select the same wavefunctions.

[descended_waves.py](descended_waves.py) reverses the qutrit coordinate in each sector. If either component of a Fourier index is odd, compression within the sector vanishes by the half translations. Otherwise

    Π_rs e^(2πi(2a x+2c y)) Π_rs
      = (−1)^(as+cr) exp[−π(a²+c²)/6+iπac/3] Z₃^(−c) X₃^a.

This follows from the level-12 Weyl formula by substitution and is valid for every integer a,c. The sign translates the quotient origin. We checked 289 waves in each of four sectors on a 72 by 72 grid and recovered the same Hesse relation in all four by a cubic nullspace calculation. Odd waves can mix different sectors. Suppression of such perturbations relative to the physical gap is still required.

## 5. The parallel quadratic phase and the arrow

[arrow_square.py](arrow_square.py) uses T₁₂(n)=exp(iπn²/12). Direct substitution gives T₁₂⁸=I₄⊗D, D=diag(1,ω,ω), ω=exp(2πi/3). Multiplication of n by 5 acts as I₄⊗J₃, with J₃ inversion. Together with X⁴,Z⁴ this realizes the order-162 group of Pass 13023 in every triplet. For modular conventions see [metaplectic flavor symmetries](https://arxiv.org/abs/2102.11286). This is a representation identity. Modular transport is not automatically an internal symmetry of the local interactions at fixed modulus.

Let V denote that triplet, σ(g) its permutation sign and χ=σ/det(V). The conjugate tensor square splits as

    V* ⊗ V* = V ⊕ χV ⊕ σχV.

The three orthonormal bases are the diagonal pairs, symmetric complementary pairs, and alternating complementary pairs. Thus χ(D)=ω occurs automatically for the symmetric off-diagonal bilinear if the arrow is such a composite. The alternating channel has exactly the extra reflection sign. All 162 matrices obey the identity. Coupling to two external V fields gives one invariant for each channel, with the alternating tensor requiring distinguishable factors or another antisymmetric index.

There are two obstructions. First, ordinary holomorphic multiplication kills the alternating pair. On the square torus the normalized Gram overlap of a diagonal and its complementary symmetric product is 0.22144549. The two channels fail to be orthogonal in the local product metric. Averaging the metric over the three phases cancels this mixing, which would require a physical symmetry or averaging mechanism. This overlap is not itself a fitted Yukawa or a strong-CP correction.

Second, [channel_lock.py](channel_lock.py) tests symmetric cubics on the nine alone. The graph S4 times H27 leaves two. The uniform phase and reflection extension leaves one. In the paired extension the multiplicity action is diag(1,χ,σχ), and imposing the graph action as well leaves zero. Indeed graph invariance requires three distinct row labels. The extra D factor is ω², while the allowed column triples contribute 1 or ω². Neither product is one. The pair construction shares H27 with the uniform extension but requires different physics beyond it. External fields or symmetry breaking are needed for a cubic in that case.

## Reproduction

Run in this directory with Python, NumPy, SciPy and SymPy. Each linked script prints its matching JSON. Run flux_frame before ruling_torus, and retain the existing repository dependencies in place. The grid computations check the analytic identities numerically. Finite group closure uses rounded matrix keys with explicit comparison checks. The mod-97 certificate and curve transformations use exact arithmetic. No simultaneous global compactification, mass hierarchy, CP phase or factor of three is derived here.
