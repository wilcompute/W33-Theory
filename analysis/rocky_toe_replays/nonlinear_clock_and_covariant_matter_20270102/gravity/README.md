# Flat Pachner refinement is not Maxwell dynamical covariance: exact Whitney kernels

## Context and scope

The previous pass established exact finite integer curl-Poisson transport through 1↔4 and 2↔3 Pachner moves, including transformed Hodge tensors, co-moving energy projectors and geometry momentum. The unresolved issue is whether that purely canonical transformation agrees with a *geometrically determined* Hodge after the move. Here a standard conforming lowest-order Whitney/edge finite element gives a sharp test on flat embedded tetrahedra. No gravitational dynamics, nonlinear refoliation algebra, microscopic Hodge selection or continuum photon is assumed to have been derived.

Compared against repository paths `analysis/rocky_toe_replays/clock_arity_light_vacuum_20270102/gravity/README.md` (canonical Pachner transport), `analysis/rocky_toe_replays/exchange_records_and_physical_gaps_20261231/photon.py` (Whitney Hodge on a torus), `analysis/toe_20261201b_whitney_sphere_heat.py` (Whitney heat convergence), `analysis/TOE_20261204_CSASZAR_ASSOCIAHEDRON_BRIDGE.md` (integer electric Gauss transport), and `analysis/rocky_toe_replays/curved_hinge_transport/README.md` (Regge move response). Additional GitHub searches for Whitney, Pachner Hodge, Pachner Maxwell and centroid were made at the search-index commit d128f73b8cf; these related precedents do not establish the rank identities below. Literature context: [He and Teixeira, Dual formulations of mixed finite element methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3185384/) for Whitney Maxwell mass/curl matrices; [Dittrich and Höhn, Canonical simplicial gravity](https://arxiv.org/abs/1108.1974) for changing canonical phase spaces/constraints; [Dittrich and Steinhaus, Time evolution as refining, coarse graining and entangling](https://doi.org/10.1088/1367-2630/16/12/123041) for evolving phase space and perfect discretizations. The explicit cross-rank, centroid condition and symmetric bipyramid defect are the current calculations, not claims of novel general FEM theory.

## 1. The exact 1→4 block structure and its dynamical memory

On tetrahedron T with volume V and affine barycentric coordinates λ_i, the Whitney edge vector is W_ij=λ_i∇λ_j−λ_j∇λ_i. Fix its line-integral coordinate and define the electric mass and magnetic stiffness by

    M_ef=∫W_e·W_f,   K_ef=∫curl W_e·curl W_f.

All integrals are exact using ∫λ_iλ_j=V(1+δ_ij)/20 and curl W_ij=2∇λ_i×∇λ_j. The source-free harmonic Maxwell comparator solves (K−ω²M)a=0 on the M-orthogonal complement of gradients. Treating the boundary edges as externally prescribed instead corresponds to a driven boundary response, not the same physical source-free problem.

Insert an arbitrary strictly interior vertex n of T and perform the 1→4 subdivision using affine embedded subtetrahedra. Let I map each coarse field onto fine edge integrals. It is an exact injection of Whitney fields because a coarse affine skew-linear vector field restricts to the corresponding local fine Whitney space. Therefore IᵀM_f I=M_c and IᵀK_f I=K_c exactly. This explains why static injection tests can look fully covariant.

Let B be the three interior radial edge coordinates after projecting out the gradient of the interior hat ψ_n. In the frame (I,B), write

    M=[[M_c,C],[Cᵀ,D]],  K=[[K_c,0],[0,A]],

where A is positive definite. The stiffness cross vanishes exactly: the coarse curl is constant, and the interior radial basis fields have zero tangential boundary trace, hence their integrated curl is zero by Stokes. The gradient of ψ_n is also M-orthogonal to every coarse W by integration by parts, since the latter has zero divergence. This is a real geometric Hodge, not the Hodge defined by prior canonical transport.

The fine dynamical boundary kernel after eliminating radial oscillators is exactly

    S(λ)=K_c−λM_c−λ² C(A−λD)^−1 Cᵀ,   λ=ω².

At low frequency the new term is −ω⁴ C A^-1 Cᵀ+O(ω⁶). The pole residues of C(A−λD)^-1Cᵀ are positive semidefinite (spectral decomposition with D positive). Thus generically an instantaneous coarse clock/Hodge does not capture finite refinement: retained registers need auxiliary oscillators or a frequency-dependent history kernel if the physical fine geometry is used. This is a direct exact instance of information retained in history rather than in the static local energy.

For a driven boundary, the cross C has rank exactly three for every nondegenerate T and strictly interior n. Write t_i=λ_i(n) and ψ_i=λ_i−t_iψ_n, the fine vertex hat associated to old vertex i. For the raw interior radial W_in=ψ_i∇ψ_n−ψ_n∇ψ_i,

    ∫W_in=−2∫ψ_n∇ψ_i=−(V/2)∇λ_i.

The boundary term vanishes as ψ_n=0 on ∂T, and ∫ψ_n∇ψ_n=0. Constant coarse vector fields alone therefore already pair with the three independent radial directions. Projecting out the sum of all four radial cochains (an interior gradient) does not affect C.

## 2. Exact centroid theorem, with Gauss treated correctly

The physically transverse coarse subspace of an *isolated* tetrahedron is three-dimensional, and is exactly the coarse Whitney vectors

    A_Ω(x)=Ω×(x−c),

where c is the tetrahedral centroid. All gradients of coarse vertex hats are constant vectors, and these rotations have zero vector mean. To remove all gradients on the fine side, project the B basis also off the injected coarse gradients; this changes its electric norm but not the physical cross or its stiffness.

For all Ω,

    ∫A_Ω·W_in = −2∫ψ_n A_Ω·∇λ_i
               = −(V/10) ∇λ_i·[Ω×(n−c)].

Proof: the second term from ψ_i−λ_i is a zero integral of A_Ω·∇ψ_n². The normalized ψ_n-weighted mean of x on the subdivided tetrahedron is (n+4c)/5, obtained by adding exact first moments of the four subtetrahedra weighted by their volumes t_iV. This proves that, on the isolated source-free Gauss quotient, **the mass cross vanishes iff n=c; otherwise it has rank exactly two and its null direction is rotation about n−c**. An off-center move leaves the ambient Euclidean metric and all deficits unchanged but produces a different physical dynamical kernel. This is a finite restriction on discretization covariance even in a completely flat domain.

For T with vertices 0,e_x,e_y,e_z, the coarse physical squared frequencies are (40,64,64); at centroid subdivision they remain exactly the first three fine eigenfrequencies, with additional (69.56521739,69.56521739,146.28571429). At n=(1/10,1/5,3/10), the fine values instead are (39.89009678,56.25581470,63.38537842,63.89479402,70.41546281,182.68062909). The rank-two physical ω⁴ coefficient has trace 2923/195900000 in the verifier basis. Small displacements 1/100 and 1/1000 along an axis give correction traces 7.97161e−8 and 7.92262e−10, as expected from C linear in the displacement. These traces are basis-dependent; rank, the decoupling condition and actual generalized eigenfrequencies are not.

The centroid theorem does **not** extend automatically to an assembled mesh: global Gauss transversality does not imply vanishing vector mean on each tetrahedron separately. On the actual bipyramid with opposite apices (1/3,1/3,±1), centroid-refining only the upper tetrahedron has physical cross rank two (trace of ω⁴ coefficient 31/93184); coarse squared frequencies (26.666667,34.285714,45.714286,60,73.846154) become (25.797531,31.523196,45.714286,60,65.776720,73.846154,85.880435,115.061696). A global spectrum does not stay invariant merely because the local insertion is at the centroid.

Scaling all lengths by ℓ gives M,C,D∝ℓ and K,A∝1/ℓ. The low-frequency correction C A^-1 Cᵀ therefore scales as ℓ³, i.e. relative to the ordinary ω² mass term an O((ωℓ)²) effect at fixed shape. Rational homothety by two verifies ×8 response coefficient and quarter squared frequencies. A fixed-shape low-frequency continuum limit can suppress the defect, but it is not exact finite covariance.

## 3. Even static magnetic boundary energy fails through actual 2↔3

Take a flat convex bipyramid based on 0,e_x,e_y and apices (1/3,1/3,±h), h>0. The old two-tetra mesh has nine boundary edges. The new three-tetra mesh has the same boundary plus one internal apex-apex edge. Minimize the new magnetic energy over that edge, i.e. form its exact Schur stiffness. The difference Δ=K_new,Schur−K_old, computed in the common oriented boundary cochain basis, has characteristic polynomial

    det(z I−Δ)=z⁷[z−10h+10/(3h)][z−10h+10/(9h)].

This is an exact symbolic identity at arbitrary positive h, derived from the Whitney integrals above. Four global gauge directions and three constant-curl directions lie in the nullspace. The two remaining defect eigenvalues are

    10h−10/(3h),    10h−10/(9h).

The zeros occur at incompatible values h²=1/3 and 1/9. No positive h in this entire symmetric family gives exact static boundary-energy equivalence. At h=1 the positive eigenvalues are 20/3 and 80/9, whereas 1/3<h<1/√3 yields one positive and one negative. This is not a universal sign/effect favoring any move; different shapes give different preferences, despite identical continuum domain and curvature. An asymmetric bipyramid was checked as well (rank two defect; eigenvalues 13.95445,15.40184). The defect is independent of the choice of internal coordinate because it is a boundary Schur response. One cannot repair it by a redefinition of the new edge alone.

## 4. Missing local energy when eliminating the physical modes

For coarse x and auxiliary y in the source-free projected or driven-boundary canonical space, use the exact kinetic matrix M and stiffness K above. Then

    M_c x''+C y''+K_c x=0,
    Cᵀ x''+D y''+A y=0.

The separately assigned coarse and auxiliary energies obey

    dot E_c=−x'ᵀ C y'',  dot E_a=−y'ᵀ Cᵀ x'',
    dot(E_c+E_a+x'ᵀCy')=0.

A local scalar source built from coarse-only energy misses the hidden work even in an initially flat geometry, unless the physically relevant C vanishes. This complements the previous total tensor+matter current Ward calculation: a conserved gravitating source must track discarded refinement modes and cross kinetic energy (or an exactly equivalent history). Five nontrivial rational q,q' per subdivision check the total cancellation exactly. No universal gravitational coupling is claimed by this bookkeeping.

A formal finite oscillator zero-point sum is also recorded, to illustrate that real geometric refinement changes the microscopic vacuum spectrum; it is regulator dependent and no cosmological constant is extracted.

## Replay and interpretation

Run `python -B refinement.py` (SymPy, NumPy, SciPy). It tests five rational interior positions, an exact dilation, a glued-centroid counterexample, two fixed bipyramids, and the symbolic arbitrary-h bipyramid. Five rational work tests per subdivision and four nonzero frequency exact driven-Schur comparisons per isolated subdivision are included. For physical eigenfrequencies only the small generalized SPD eigenproblems use floating computation. The curvature-free affine embedding, Whitney Hodge and ordinary Maxwell kinetic action are physically standard but supplied. These results falsify a tempting equivalence between combinatorial canonical moves and geometric Maxwell energy; they neither rule out improved perfect/nonlocal actions nor prove finite nonlinear gravity impossible.

The next discriminant is a microscopic rule selecting or transporting the extra oscillator susceptibility and induced memory jointly with geometry (perhaps from exchange records themselves), and demanding exact boundary-response coherence across multiple moves. A scalar clock rate and curl-Poisson map alone cannot enforce this.
