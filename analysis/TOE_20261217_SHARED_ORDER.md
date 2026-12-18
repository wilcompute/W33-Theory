# Shared dark modes, a rank obstruction and an E6 coordinate system

All script names below have prefix toe_20261217_ and write the adjacent JSON. Start with dark_tetra.json from the earlier exchange study. This pass asks whether the line-by-line prescription survives identifying the four occurrences of a site.

## No single Bloch vector per site

Let B be point by line incidence, A = BB^T - 4I. Require unit vectors at the 40 sites and inner product -1/3 for each pair on each of the 40 lines. A line sums to zero. Thus the Gram matrix G is supported on ker B^T. P = 8I - 4A + J (J all ones) satisfies B^T P = 0, rank 15 and P/9 satisfies all imposed entries. The real dimension of ker B^T is 15 by the matching rank minors in tetra_proof. The affine space of candidate symmetric matrices has dimension 20. The 100 independent constraints on 120 symmetric coordinates give the upper bound and the frame below gives the lower bound.

In three dimensions a line c is a regular tetrahedron spanning the space. Its frame operator is 4I/3. Necessarily

    G[:,c] G[c,:] = (4/3) G.

Homogenize with G = z0 P/9 + sum za Fa and multiply the right side by z0. The 21 variables give 231 symmetric quadratic monomials. tetra_proof retains only 15 outside rows and columns per line. The quadratic system has rank at least 224. Relax to the kernel of 224 independent rows, with symmetric matrix basis R1,...,R7. For any solution z, every slice of z tensor z tensor z belongs to this kernel. Thus Tijk = sum_l Rl[i,j] W[l,k]. Enforcing Tijk = Tikj has rank **147 on 147 unknowns**. Consequently the cubic tensor vanishes, impossible for z0 = 1. Each off-diagonal coefficient combines both orders and each diagonal is counted once. The modular computations at 101 and 1009 certify characteristic-zero impossibility. At each elimination stage one can keep only the independent pivot rows modulo the prime and lift this relaxed system over the rationals. All denominators are units at the prime, so the final full-column minor stays nonzero over the rationals and reals.

one_dark_site and tetra_relations are numerical discovery scripts. Independent permutations of the three channels at each site impose a second restriction. With exactly one standard S3 doublet at each site, their external tensor product is irreducible under the direct product group. Every effective operator on this sector respecting those independent permutations is scalar, even after symmetry-preserving virtual corrections. The two-site commutant grows from dimension one to three when only simultaneous permutations remain. This assumes no additional multiplicity spaces.

## The forced six-dimensional solutions

An ovoid meets each line once. ovoid_roots recovers one example by rounding a numerical solution. ovoid_rigidity independently enumerates all 36 ten-point independent sets, without the optimizer. If all ovoid sites carry -e0, every other vector is e0/3 plus a transverse vector of squared length 8/9. Every transverse coordinate lies in the kernel of the 40 by 30 restricted line matrix. It has dimension five. The 30 norm equations have rank 15 on its symmetric forms. They uniquely fix the transverse Gram matrix, with rank five. In root coordinates the answer is

    -e0 on the ovoid, (e0 + 2(e_i - e_j))/3 elsewhere, 1 <= i != j <= 6.

The six e_i here are perpendicular to e0. Their differences span a five-space. All 30 directed A5 roots occur exactly once, and the three on each line form a directed triangle. The exact check reconstructs simple roots and verifies every line. Thus dimension six is necessary and sufficient under this collapse. In general the minimum is between four and six.

## The whole 20-dimensional deformation space

ovoid_polytope computes D_o = 9 G_o - P for every such solution. Their sum vanishes. Their Frobenius Gram matrix has eigenvalues 31104 (20 times) and zero (16 times). This is a tight frame spanning every affine deformation. By the fixed diagonal constraints on each collapsed face these solutions are extreme in the feasible PSD set (unit vectors with inner product one stay identified in each convex summand).

e6_frame generates 72 roots by simple reflections and supplies a permutation to the 36 positive representatives r_o of length squared two. The ovoid intersection-four graph is the orthogonality graph with A^2 = 9I + 6J. For all 1296 ordered pairs

    tr(D_o D_b) = 1728 [3 (r_o . r_b)^2 - 2].

Equivalently the D_o are isometric to 72 times the traceless parts of the root outer products in orthonormal coordinates. This identifies a linear metric space with traceless symmetric 6 by 6 matrices. It does not identify positivity cones or imply a continuous E6 gauge symmetry. Compare TOE_20261216_EXCHANGE_CARRIER.md. The distinction between the 15-dimensional site kernel and the 20-dimensional space of Gram changes is essential.
