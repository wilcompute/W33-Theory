# Round 600-cell from graph alone: exact Dirac–McKay edge spectrum, intrinsic holonomy and protected lowest spin quartet

Intake: parallel master eec4bbbcfa7079ae206f69653f8267461826136e reserved 13147; 13140–146 found grown spherical worlds with H4 symmetry, intrinsic local maps and spin signs (13145), spherical electron spectra, and stiffness/neutral-gap limits. Earlier Rocky reciprocal_frames packet supplied a different A15 defect test. I examined analysis/toe_pass13145_frames.py and PASS13140/13141/13145/13146_ROUND.md, plus repository searches for 600-cell spectral embedding, spin lift sign cochain and Levi-Civita quaternion. This construction is a complementary *exact control*, on the 120-vertex center 600-cell, not on the 5880/6600/12360-site grown worlds. It replaces local MDS/Procrustes approximations with the graph spectral embedding and nearest-geodesic parallel transport. No coordinate data supplied to reconstruction after the graph is formed.

Primary literature: C. Bär, **The Dirac operator on space forms of positive curvature**, J. Math. Soc. Japan 48 (1996) 69–83, https://www.jstage.jst.go.jp/article/jmath1948/48/1/48_1_69/_article/-char/en (round sphere spectrum ±(n/2+k)); Jihyun Choi and Jae-Hyouk Lee, **Binary Icosahedral Group and 600-Cell**, Symmetry 10 (2018) 326, https://doi.org/10.3390/sym10080326 (binary icosahedral quaternion realization; bibliographic title/DOI used here). For the bi-invariant connection and transport formula see https://arxiv.org/abs/2403.16411, the standard canonical Cartan–Schouten connection. J. McKay, **Graphs, singularities, and finite groups**, Proc. Symp. Pure Math. 37 (1980) 183–186, https://www-users.cse.umn.edu/~reiner/ReadingSeminars/McKaySeminar2016/McKaysOriginalPaper.pdf. McKay correspondence itself is established mathematics; our explicit Dirac/Wilson joint-spectrum identification uses it but is independently verified by exact traces.

## 1. Recover the continuous spherical metric from scalar adjacency

Take the regular 600-cell point graph A. An exact oracle builds its vertices as ± coordinate axes, 16 half-sign four-tuples, and 96 signed even permutations of (0,1,φ,φ−1)/2, φ²=φ+1. All graph edges are selected by exact dot product φ/2. A has 120 vertices, 720 edges, and 1200 triangles. The exact minimal polynomial annihilating A is
```
x(x−12)(x−3)(x+3)(x+2)(x²−6x−36)(x²−4x−16).
```
Scalar spectrum with multiplicity:
| adjacency eigenvalue | multiplicity |
|---|---:|
|12|1|
|6φ|4|
|4φ|9|
|3|16|
|0|25|
|−2|36|
|4(1−φ)|9|
|−3|16|
|6(1−φ)|4|

The reconstruction starts with *only A*. Take an orthonormal real basis U for the second-largest eigenspace (6φ), dimension four; X=√30 U. The oracle satisfies AV=6φV exactly over Z[φ]/2, with V^TV=30I by symmetry. Consequently reconstructed Gram XX^T=VV^T exactly, and X differs by a global O(4) transform. The implementation checks discrepancy below 6.7e-15 without aligning eigenvectors to coordinates. This recovers the unit spherical embedding, adjacency geodesic length θ=arccos(φ/2)=π/5, and all spherical distances from graph spectrum. Unlike a spectral fit based on a known coordinate realization, the only reconstruction inputs are graph and normalization. The theorem is conditional on regular 600-cell graph; not an arbitrary-manifold inverse theorem.

## 2. Intrinsic spin lift: exact curvature and unambiguous triangle signs

Interpret row X_i as unit quaternion q_i; G_i=ρ(q_i)∈SU(2) with quaternion units represented by −iσ. For adjacent i,j define s_ij=q_i^{-1}q_j. Geodesic transport from j to i in left frames is Ad(s_ij^{1/2}), with spin lift U_ij=s_ij^{1/2}, positive real part. This follows from ∇_X Y=[X,Y]/2 in a Lie group with bi-invariant metric. No independently supplied edge frame alignment. The global O(4) basis ambiguity merely changes the sphere isometry/frame convention; orientation reversal can exchange the Killing signs.

All spherical triangles are equilateral with angle α=arccos(c/(1+c)), c=φ/2; area a=3α−π. Geodesic parallel transport gives SO(3) rotation by a and SU(2) halftrace cos(a/2). On all 1200 triangles the verifier obtains a=.1798534997924781, halftrace=.9959593139531122, error 4.45e-16. Thus a directly computed orientation holonomy measures round curvature, not just numerical MDS turnings. The positive lift is unambiguous on these short triangles.

For arbitrary changed signs on these exact link lifts, sign parity of triangular spin traces is an exact mod-2 coboundary of unknown edge signs. The triangle-edge matrix has GF(2) rank 601; ker dimension 119 equals vertex gauge rank. Hence all sign flips can be repaired uniquely up to vertex signs, not only greedily on triangles. Five injections with 1,5,30,120,360 flipped edges created 5,23,136,426,630 negative triangles and repair reduced all to zero; residual signs verified to be vertex coboundaries. This demonstrates exact H^1=0 on this graph's triangle complex, not a solver for inconsistent approximate Procrustes rotations or a proof that untidy grown worlds have globally admissible lifts.

## 3. Why the lowest Dirac level is EXACT, and why it is not enough

Define a scalar wave Laplacian L=(12I−A)/(2θ²). The twelve tangent unit directions at a vertex form an icosahedron, sum n n^T=4I. This normalization matches the infinitesimal scalar Laplacian. Scalar first excitation is λ1=12 sin²(θ/2)/θ², giving sound-calibrated R=√(3/λ1)=θ/[2 sin(θ/2)].

Let K=A⊗I2, B=G†KG, G=diag(ρ(q_i)), n_ij=Im(s_ij)/sinθ, and centered geodesic edge Dirac amplitude before scalar-radius scaling be ρ(n_ij)ρ(s_ij^{1/2})/(4θ). It is Hermitian across reversed links. The quaternion identity
```
s−1=2 sin(θ/2) n sqrt(s)
```
gives the exact dimensionless operator
```
D R = (B−K)/[8(1−φ/2)].
```
Hereafter D denotes this scaled operator. D on a constant spinor is −3/2, because K has eigenvalue 12 and B eigenvalue 6φ there. On G† times a constant spinor the eigenvalue is +3/2, because the two eigenvalues exchange. These two doublets are the sampled round Killing spinors; the exact scalar-calibrated energies follow without fitting the Dirac coefficient. Direct transport assembly and algebraic matrix agree.

**Important falsifier:** despite these exact levels, the centered operator has 160 eigenvalues with absolute value less than 3/2, and no zero eigenvalue. Low-frequency doubling or spurious spectral branches are not ruled out by exact geodesic geometry or the correct sampled Killing levels.

## 4. Exact Dirac labels live on the affine E8 McKay tree

K and B commute exactly. Analytically A is convolution by the nearest-neighbor conjugacy class of binary icosahedral 2I; K and the spin-twisted convolution commute by centrality, and the verifier separately checks every matrix entry in quaternionic Z[φ]/4 arithmetic. The complete joint spectrum is supported on the ordered edges of the following tree, each pair listed once with both directions present:

|a=K eigenvalue|b=B eigenvalue|multiplicity per direction|
|---|---|---:|
|12|6φ|2|
|6φ|4φ|6|
|4φ|3|12|
|3|0|20|
|0|−2|30|
|−2|−3|24|
|−3|6(1−φ)|8|
|−2|4(1−φ)|18|

No other pairs occur. Exact proof by finite computation: A's polynomial above has nine distinct roots; B is unitarily conjugate to K. Integer-pair products in Q(φ) verify [K,B]=0 and all 81 mixed moments tr(K^a B^b), 0≤a,b≤8, against the table. Since distinct-root Vandermonde products are invertible, the table follows exactly; no reliance on numeric diagonalization. The trace identity is tr(K^a B^b)=2 Σ_ij (A^a)_ij (A^b)_ji (q_i·q_j), evaluated exactly using the oracle. Dimension sum is 240.

The scalar multiplicities are d_i², d_i=(1,2,3,4,5,6,4,2,3) along the path and branch. The tree is affine E8 with arms of lengths 1,2,5 from its trivalent vertex. Joint multiplicities equal d_i d_j. The Cartan matrix 2I−M has exact null vector d, and deleting the trivial node 12 gives positive-definite rank-eight Cartan matrix of determinant one (exact leading principal minors checked). This is the McKay correspondence in the actual geometric lattice Dirac operator, not just a match of 120 or 240 counts. The energy label is a directed difference along each McKay edge:
```
D_ab=(b−a)/[8(1−φ/2)].
```
The continuum S3 eigenvalues are ±(k+3/2) with multiplicity (k+1)(k+2) per sign. Our finite tree encodes representation-dependent dispersion, not exact full continuum tower.

## 5. A nearest-neighbor regulator preserving the Killing quartet exactly

Use the other invariant, a symmetric edge sum:
```
W=((12+6φ)I−K−B)/[8(1−φ/2)].
```
This is positive semidefinite by the exact joint spectrum, and its kernel consists exactly of the four sampled Killing spinors. It is local on edges plus a uniform onsite shift; the shift is graph-spectrally chosen to annul the lowest intended multiplet. It differs from the unshifted conventional Wilson Laplacian. In the supplied block-Dirac comparator, use singular values of D+i r W (equivalently the positive energies of a doubled Hermitian chiral block). Commutation makes every energy exactly
```
E_ab(r)=sqrt((b−a)^2 + r²(12+6φ−a−b)^2)/[8(1−φ/2)].
```
The lowest intended quartet remains exactly 3/2 for all r. All spurious eigenvalues are strictly above 3/2 when r exceeds the maximum of sqrt(max(0,9/4−D_ab²))/W_ab over nonkernel edges, which evaluates to .08566107809596848. Distinct low singular-value levels:
| r | first levels |
|---:|---|
|0|.3090^(36), .4635^(16), .6545^(48), 1.3090^(60), 1.5^(4)|
|.1|1.5^(4), 1.74117^(36), 1.86659^(48)|
|.2|1.5^(4), 2.23823028^(12), 2.78028110^(24), 3.13890401^(40)|
|.25|1.5^(4), 2.30308567^(12), 3.02870673^(24)|
|.5|1.5^(4), 2.78542824^(12), 4.60422738^(24)|

Seven actual 240×240 singular-value computations match joint predictions to at worst 9.6e-14. At r=.2 the first four multiplicities match the initial continuum absolute Dirac multiplicities 4,12,24,40, but energies beyond the Killing level are inaccurate; no regulator coefficient is derived from physical exchange. No claim of a chiral single Weyl, anomaly, refined spectral convergence, emergent S3 selection or gravity follows.

## 6. Replay and follow-up

Run `OPENBLAS_NUM_THREADS=1 python extra.py` (NumPy, SymPy); frozen extra.json. All actual assertions passed. Exact Q(phi) commutation, scalar polynomial and eigenvector equation, 81 mixed trace moments, affine E8 arms/Cartan, GF(2) rank and sign repair, reconstructed Gram, 1200 triangle holonomies, seven spectra. The next concrete test is recover the first four-coordinate isotypic space from each 13140 grown spherical graph, construct normalized local geodesic transport as above, then compare graph-gap/spectral embedding residuals and McKay spectral splittings as refinement increases. The exact 600-cell is a benchmark, not a continuum limit. The use of one scalar eigenspace to supply metric and one spin transport derived from it is encouraging, but does not yet derive metric dynamics or the microscopic update law.
