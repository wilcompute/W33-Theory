# Curvature and dual volume directly from quantum comparison records

Baseline 75944d6 (Life 0.77), incorporating winner-exchange and the previous scalar polar wave plus mixed Spin(5) tangent-connection work. There, shortest-plane orthogonal transport was supplied separately and scalar-identical flat alternatives existed. Here the same quantum comparison projectors generate this transport through their **specified Lüders instrument**, and their ordered non-Abelian holonomy has an exact four-pointer volume identity. The complete polar dual and its Euclidean measures also admit a direct Gram-only reconstruction. This does not derive which instrument nature chooses, the physical spacetime dimension, a gravity source law, a Lorentzian metric or a theory of everything.

## 1. The measurement itself supplies canonical transport

Let Γ_i (i=1,...,4) be the four mutually anticommuting Hermitian involutions of the previous Clifford record model. For a unit n∈R⁴ write Γ(n)=Σ n_i Γ_i, P_n=(I+Γ(n))/2 and ρ_n=P_n/2. Comparing clean pointers yields

    p(n,m)=Tr(P_m ρ_n)=(1+n·m)/2.

But the effect P_m does not fix the measurement instrument. Choose the ideal Lüders instrument, successful Kraus operator P_m. The Clifford relation immediately gives

    P_n P_m P_n = p(n,m) P_n.

For n·m>−1, normalized successful transport

    W_mn = P_m P_n / sqrt(p(n,m))

is an exact isometry on the two-dimensional range of P_n, with success probability independent of every logical state in that range. On the input support it is identical to the full Clifford unitary

    U_mn=(I+Γ(m)Γ(n))/sqrt(2(1+n·m)),
    W_mn=U_mn P_n.

The unitary is the shortest-plane spin rotor taking n to m, identity geometrically on their common orthogonal complement. It conjugates Γ(n) to Γ(m). Thus ideal record formation through the comparison projector selects the shortest-geodesic connection without a separately programmed edge rotation. This is a genuine implementation of the previous connection, on the clean rank-two support, conditional on successful outcomes. It does not implement the entire ten-coordinate mixed-state wave without additional coherent controls; it is a different, postselected protocol.

For any connected sequence of clean comparisons (no adjacent antipodes), the ordered product of normalized partial isometries is an exact isometry and the success probability is the product of p factors. This is the known mechanism of unitary holonomies by direct degenerate projections; its explicit application to the repository's isoclinic Clifford pointers gives the following exact formulas.

## 2. Triangle holonomy and intrinsic solid angle

Let g_ij=n_i·n_j=2p_ij−1 denote the complete comparison Gram matrix. For triangle A=(0,1,2,0) denote the normalized isometric product by W_A, now acting unitarily on the initial logical qubit. The loop is contained in the Spin(3) stabilizer of n_0, which acts as the ordinary two-dimensional special unitary spinor representation on P_0.

Writing a=g_01, b=g_12, c=g_20,

    (1/2) Tr_(P0)(W_A) = (1+a+b+c)/sqrt(2(1+a)(1+b)(1+c)).

Proof: the normalized product is P_0 P_2 P_1 P_0 divided by sqrt of the three transition probabilities. The Clifford trace identities imply Tr(P_0 P_2 P_1)/2=(1+a+b+c)/4. Therefore the displayed half trace is exact, with no spectral approximation. The signed rotation angle depends on orientation; its half-cosine is the standard spherical triangle solid-angle relation. In particular the squared half-sine equals det G_012/[2(1+a)(1+b)(1+c)], directly by expanding the determinant of the 3×3 Gram submatrix. This measures the triangle's nontrivial holonomy magnitude from its scalar comparisons, **if** the Lüders instrument has been realized.

## 3. Main theorem: non-Abelian curvature detects local four-volume

Consider two nondegenerate geodesic triangles A=(0,1,2,0) and B=(0,1,3,0). Let [W_A,W_B]_grp=W_A W_B W_A† W_B†. Define

    D_A=(1+g01)(1+g12)(1+g20),
    D_B=(1+g01)(1+g13)(1+g30).

Then

    1−(1/2) Tr_(P0)([W_A,W_B]_grp)
        = det G_0123 (1−g01²)/(2 D_A D_B).

This formula also holds for degenerate triangle limits by continuity where edge probabilities are nonzero. Assume the shared edge is not parallel or antiparallel when interpreting the noncommutativity criterion.

Proof: for two SU(2) rotations of angles α,β and unit Pauli axes s,t, direct Pauli multiplication gives half trace of the commutator equal to 1−2 sin²(α/2) sin²(β/2) |s×t|². The Spin(3) tangent holonomy axes of the triangles are normal to their tangent two-planes, proportional to u1×u2 and u1×u3 at n0, where u_i=(I−n0 n0^T)n_i. The squared sine between these axes is

    |s×t|² = (1−g01²) det G_0123/(det G_012 det G_013).

Indeed the numerator is ||u1||² times the squared determinant of the three tangent vectors; the denominator is the product of the squared cross products. Schur complement of the base Gram entry g00=1 identifies their Gram determinants with the displayed principal minors. Combining with the two triangle half-sine formulas cancels the three-pointer determinants. Since each conditional transport is in SU(2), half trace one implies the identity exactly.

Consequences:

* For a nondegenerate shared edge, the two loop operations commute iff the four pointer vectors are linearly dependent.
* Their commutator defect is directly proportional to the **square of the primal four-dimensional cone-simplex volume**: det G_0123=(24 Vol_4(0,n0,n1,n2,n3))². Therefore a coherent commutator experiment can recover the absolute four-volume of a locally spanning quartet after dividing by the known scalar comparison factors.
* This is not a curvature tensor of arbitrary physical spacetime; the curvature is that of the supplied isoclinic pointer sphere and the chosen instrument.

For orthogonal n0,n1,n2,n3, each triangular sequence succeeds with probability 1/8, each spin rotation angle is π/2, and the commutator half trace equals 1/2 exactly. The two orders AB vs BA have the same success probability 1/64. A coherently controlled comparison of these orders from the initial maximally mixed logical qubit gives the ancilla '+' probability (1+Re Tr(commutator)/2)/2=3/4, conditional on success; conjugating or reversing the commutator does not change its real trace. This uses an ancilla and coherent control that erases which-order information between the successful paths. Classical comparison logs do not perform this interference.

## 4. Strict limit of ordinary adaptive comparison histories

For any initial state supported on P_n, measuring {P_m,I−P_m} has probabilities p(n,m),1−p(n,m) independent of that logical state. Either nonzero-probability branch maps isometrically into a new rank-two pointer support P_{±m}. Consequently the outcome distribution of every finite sequence, including history-dependent choices of subsequent clean projectors, depends only on its pointer labels and never on the initial logical qubit. This follows by induction even when both outcomes are retained. Such histories cannot diagnose the group commutator or determine that an alternative instrument did not rotate the logical state arbitrarily inside each output support. The comparison outcome statistics do not imply the Lüders instrument. The coherent order test or a previous active mixed-record tomography measurement is genuinely extra access.

## 5. Arbitrary logical spin rotations with only pointer comparisons

Choose n0=e1, n1=e2 and n2=cosθ e2+sinθ e3, with 0<|θ|<π. The triangular loop on P_e1 is exactly

    W_A = [cos(θ/2) I + sin(θ/2) Γ3Γ2] P_e1.

It has success probability (1+cosθ)/8. By permuting the two tangent directions among e2,e3,e4 these rotations generate the complete logical SU(2). This is a measurement-and-postselection model with supplied pointer preparations and order, not autonomous or fault-tolerant computation.

Importantly every edge of angular length ℓ can be subdivided into m equal geodesic steps with identical normalized transport and success probability cos^(2m)(ℓ/(2m)). The spin rotations compose exactly on a common plane. The three-edge success for this triangle at subdivision m is

    [cos^4(π/(4m)) cos²(θ/(2m))]^m,

which tends to one. The exponent of its leading loss is [π²/8+θ²/4]/m. At m=64 the tested five angles (0.1,0.5,1.0,2.5,−0.7 radians) obtain successes 95.72–98.09% without changing the normalized logical operation. The increased comparison count and supplied projectors are the price of this near-deterministic limit.

## 6. Dual reconstruction without geometric coordinates

A separate exact fact now connects the full comparison Gram table to polar geometry and its local measures. Assume distinct spanning unit pointer vectors in R⁴, the origin in the interior of their convex hull, and simplicial generic facets. No absolute frame is needed; the Gram matrix determines them up to global O(4), including an undetectable reflection. Let K=conv{n_i}, K°={y:n_i·y≤1 for all i}.

For each candidate four-index set F with nonsingular Gram block G_F, solve

    a_F=G_F^{-1} 1.

It is a primal facet iff G_{j,F} a_F ≤1 for every j; then the corresponding polar vertex is y_F=Σ_(i∈F) a_Fi n_i. Thus the entire facet incidence and polar vertex Gram are obtained directly from the comparison table:

    y_F·y_H = a_F^T G_{F,H} a_H.

No factorization of G into explicit coordinates is needed. Degenerate nonsimplicial facets require deduplicating multiple sets yielding the same dual vertex; this was not included in the generic verifier.

The primal volume is

    Vol_4(K)=Σ_F sqrt(det G_F)/24,

the sum of its cone-simplex volumes from the origin. Every summand can alternatively be estimated by the commutator theorem in §3 and the local comparison factors.

To compute all dual ridge areas and cell volumes without geometric coordinates, the ridge for primal edge (i,j) is the convex polygon of y_F for F containing i,j. Adjacency of vertices on that polygon is exactly sharing three primal facet indices. Triangulate it by its vertex barycenter z and every adjacent pair y_F,y_H. Triangle areas are one half the square root of the 2×2 Gram determinant of y_F−z,y_H−z. For the polar 3-cell at i, n_i itself is strictly interior to the cell in its supporting hyperplane (all other dot products are strictly below one). Each ridge triangle together with n_i gives a tetrahedron; its 3-volume is one sixth the square root of the Gram determinant of three displacement vectors. This computes V_i, the true polar 3-cell volume. Finally Vol_4(K°)=Σ_i V_i/4, since every supporting hyperplane has unit distance from the origin.

This also proves relation to the previous calibrated polar weights. If A_ij is the ridge area and c_ij=g_ij, the perpendicular distance from n_i to the supporting ridge hyperplane within its cell is (1−c_ij)/sqrt(1−c_ij²). Setting M_ij=A_ij/sqrt(1−c_ij²) gives

    V_i=(1/3)Σ_j M_ij(1−c_ij).

This is the earlier exact polar cell law, now obtained by direct Gram arithmetic rather than external geometric coordinates. The complete comparison graph supplies an absolute unit-sphere scale by definition, not a physical unit of length. Noise robustness, sparse incomplete comparisons and generic dimension selection remain unproved.

## 7. Executed verification

The verifier generates 2,000 four-pointer samples, including intentionally rank-three samples; one near-antipodal case is excluded by a recorded threshold, leaving 1,999 actual triangle/commutator trials (499 rank-three). It computes actual complex Clifford projectors and compares rotor, isometry, triangle trace, group-commutator trace and success formulas. The largest residual is 2.80e−13 (near numerical conditioning limits). Both signs of the rotation angle are tested; exact geodesic subdivision replays all five supplied angles at m=1,4,16,64. 

The Gram-only reconstruction uses solely G as its input; geometric coordinates and independent SciPy hulls are used afterwards for verification. It tests 8,12,24,40 pointers. For the 40-pointer instance there are 193 polar vertices and 233 ridges. The primal 4-volume is 2.0905188660, the dual 4-volume 8.0641076990, and all cell volumes agree with independent coordinate hulls within relative 4.35e−13. On the regular 16-cell its primal volume is exactly 2/3 and the dual tesseract volume exactly 16. These finite experiments verify the formulas, not stability under arbitrary noisy data.

Literature: D.K.L. Oi, *Unitary Holonomies by Direct Degenerate Projections*, https://arxiv.org/abs/1402.1104. General geometrical phases and geodesic rule: https://arxiv.org/abs/quant-ph/9705019. Experimental projection-based control comparator: https://arxiv.org/abs/2108.08549. These precede the current work. The specific Clifford-pointer group-commutator determinant identity and Gram-only polar volume computation are derived above, without a claim of historical priority. geometry.py requires NumPy and SciPy; geometry.json is its actual emitted output. No physical hardware or full repository CI run.

