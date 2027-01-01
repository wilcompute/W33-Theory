# Exactly flat null foam, a conditional dimension-selection theorem, and nonlinear hinge Bianchi closure

Extends the actual null star Regge hinge geometry in the preceding packet's dynamicglue.py: the cone over a boundary 4-simplex has perfectly matched faces but every internal timelike hinge has deficit pi. Repo search for "ideal regular tetrahedron hyperbolic Apollonian null reflection" returned no direct matches. Established mathematical background: the regular ideal tetrahedron reflection tessellation {3,3,6}, e.g. [Fominykh et al., A census of tetrahedral hyperbolic manifolds](https://guests.mpim-bonn.mpg.de/stavros/publications/printed/a_census_of_tetrahedral_hyperbolic_manifolds.pdf), and [Hamber–Kagel exact Bianchi identity in Regge gravity](https://arxiv.org/abs/gr-qc/0107031). The new comparison is with the native equal-rate signed-star inverse metric rather than a claim to discover these established geometries.

## 1. Only four spacetime dimensions allow a uniformly null-star finite flat hinge

Take a full negative star of K_(d+1) in d spacetime dimensions and the positive-spatial-sign metric from nullglue. There are d null displacement rays from a common apex, with identical positive interval s between every pair of distinct base vertices. In their coordinate basis the Gram matrix is s/2 (I_d - 11^T). The d-2 rays of an apex-containing codimension-two hinge span a timelike plane for d>=4. Its orthogonal complement is Euclidean two-dimensional. The dihedral angle comes from projecting the remaining two rays into that plane.

Set p=d-2. The hinge Gram block/s is (I_p-J_p)/2. The common inner products with the other two rays are all -1/2 in units of s. Removing the hinge component subtracts the cross term -p/[2(p-1)] from both the remaining diagonal and offdiagonal entries. Consequently

    cos(theta_d) = 1/(d-2).

With m equal cells around a completely surrounded timelike hinge, exact flatness requires m theta_d=2 pi, hence 2 cos(theta_d) is the sum of a root of unity and its inverse. This is an algebraic integer. Here it is rational, so it must be an integer:

    2/(d-2) in Z.

For integer d>=4, the only solution is d=4, theta=pi/3, m=6. The d=3 apex hinge is null, not the nondegenerate timelike case; the ideal-triangle limiting geometry has zero angle, not a finite-valence flat star of this type. Exact Schur complements and reflection identities checked for every d=4..16; the root-of-unity argument is all-dimensional. In particular a regular equal-rate null-star model cannot be equally flat at finite valence in arbitrary dimension, despite the earlier algebraic null-spoke cancellation for every K_n.

This is a **conditional local dimension discriminator**: it assumes every cell participating in a flat hinge is a uniform full-null signed star, a timelike nondegenerate hinge and finite integer valence. More general nonidentical simplex shapes, unequal rates, curved foam, other signatures or null hinges need not obey it. It selects neither topological dimension generally nor physical spacetime from unconstrained microscopic exchanges.

## 2. Actual integer Lorentz frame gluing, exactly six cells

At d=4 use normalized Gram G=I_4-J_4 (twice the physical Gram divided by s). A facet containing apex plus three base rays is timelike. Reflect the remaining ray in this face to unfold the adjacent cell. In ray coordinates the reflection S_i fixes all other columns and replaces column i by

    new ray_i = sum_(j != i) ray_j - ray_i.

Each S_i is an exact integer Lorentz isometry, S_i^T G S_i=G, S_i²=I. For each of the six pairs, (S_i S_j)^3=I with exact order three. The explicit alternating-reflection ring around rays 0,1 has six distinct four-simplices and six distinct projected normal-plane rays, each adjacent pair of normal rays having cosine 1/2. The frame returns exactly to I; no metric reconstruction or numerical rotation fit. This is not the earlier positive-deficit three-cell cone.

Since the Gram has (3,1) signature and the rays are inward future-null generators, their angular cross-section on a unit timelike hyperboloid is the regular ideal tetrahedron in H³. The four generators above are precisely its standard reflection walls at angle pi/3; established regular ideal tetrahedral tessellation fills H³. The corresponding ray cones fill the future timelike cone of ordinary flat Minkowski space (Milne foliation). Our finite simplex cells employ a finite ray length normalization; clipping each unbounded ray cone to its affine spacelike base gives a genuine flat simplicial patch with matching common facets and boundary. It does not tile all times in Minkowski with finite cells, and no regularity at the common apex is inferred.

Exact integer chamber BFS through reflection radius six gives:

| radius | distinct cells | paired facets | complete flat internal hinges |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 1 | 5 | 4 | 0 |
| 2 | 17 | 16 | 0 |
| 3 | 47 | 52 | 6 |
| 4 | 119 | 136 | 18 |
| 5 | 287 | 340 | 54 |
| 6 | 677 | 808 | 132 |

The largest patch has 548 distinct rays. Every chamber frame was exactly Lorentzian, every shared facet matched by the actual integer rays, future time sheet was preserved, no facet had more than two cells, no hinge had more than six cells, and every complete six-cell hinge had degree-two cycle adjacency. The partial-valence hinges on the patch boundary are not closed interior curvature defects.

## 3. A closed finite common-apex cone cannot be flat, even with uniform softening

For a closed combinatorial triangulated 3-manifold as link of the apex, let f_i count base i-simplices. Every base triangle has two incident tetrahedra, so f_2=2f_3. Euler characteristic is zero, so f_1=f_0+f_3. The total incidence of tetrahedra with edges is 6 f_3. At the exactly null star, an internal timelike triangular hinge lies over each base edge e and has deficit

    delta_e=(6-m_e) pi/3,
    sum_e delta_e = 2 pi(f_1-f_3)=2 pi f_0>0.

No uniform finite common-apex cone on a nonempty closed 3-manifold can have all those hinges flat. For common base interval s, each area magnitude is s/4, giving a positive sum of area-times-deficit magnitudes with signed deficits (pi s/2) f_0. This isn't a variation of the Regge action, nor includes boundary terms.

More strongly, mean edge valence <6 implies some edge has integer valence <=5. In the continuously soft two-rate star family of dynamicglue, exact matching of common-apex faces forces both the base interval and apex interval equal across a connected link, since both appear in every shared face. Hence all cells have uniform ratio q. In the timelike hinge range q<1/4 the dihedral maximum is arccos(1/3)<2 pi/5. Thus any valence <=5 hinge remains positively curved even allowing independently chosen soft rates that exactly match. At q<0, some valence-six hinges can become negatively curved, but all hinges cannot flatten.

Verified incidence identities on base boundary of the 4-simplex (5 vertices,10 edges valence3), boundary of the 16-cell (8 vertices,24 edges valence4), and actual Freudenthal periodic 3-tori of side 3,4,6. At L=6: 216 vertices,1512 edges,2592 faces,1296 tetrahedra; 864 edges of valence6 and 648 of valence4. Null-area deficit sum fixes 1296 units pi/3 even though many local hinges are exactly flat. This is not the same as the separate 4D projectivity winding obstruction. Infinite regular ideal tessellation evades this by cuspidal/infinite link, not by hiding deficits.

## 4. Exact nonlinear Bianchi closure in the curved five-cell cone

Use the actual cone over boundary 4-simplex again. For each neighboring cell pair, the transition taking coordinates of the destination into the unfolded origin chart is a label permutation matching shared rays followed by the reflection S_i of the omitted origin ray. All twenty directional transition matrices are exact Lorentz isometries and reverse edges are inverses.

The ten internal hinge loops (three neighboring cells around the hinge) return a Lorentz isometry fixing both hinge rays, and with characteristic polynomial (x-1)^2(x+1)^2: a pi rotation on the Euclidean normal plane. Each satisfies W²=I but W != I. These are actual curvature holonomies, not just projectivity label permutations.

At every radial edge from the apex to a base vertex, four incident cells have tetrahedral dual link. Label them a,b,c,d; write U_abc=G_ab G_bc G_ca with G_ab the coordinate transition from b to a. The ordered product identity

    U_abc U_acd U_adb = G_ab U_bcd G_ba

is exact; moving the right side's inverse to the left yields identity. Each term is a genuine hinge holonomy with the appropriate basepoint transports. Verified at all five radial edges with no approximations. The first two based hinge loops do not commute (largest exact commutator entry magnitude4), and the four untransported scalar deficits would all be +pi, so a naïve scalar-angle summation does not represent Bianchi closure. This is the established group-valued discrete Bianchi principle explicitly realized in the native nonzero-curvature Lorentzian geometry; indeed its exact cancellation follows algebraically from inverse face connections. It does not establish a first-class Hamiltonian constraint algebra, contracted dynamical Bianchi identity with physical stress, or Einstein variation.

## Interpretation and next constraint

The null-star exchange model now has a principled candidate curvature-free geometry precisely at four dimensions (the ideal regular tetrahedral unfolding), and a separate exact obstruction to making a compact finite closed common-apex link flat. A potentially useful next test would assemble multiple apices with time advance and dynamically selected valence6 interior, including physical finite-density matter and actual curvature defect action, and determine whether links close with bounded resources. The reflection unfolding itself supplies neither dynamic topology nor a clock law, gravitational potential, universal inertial speed or experimentally established constants. Zero intrinsic mismatch and group-valued Bianchi are kinematic checks; full gravity remains unproved.

Replay: OPENBLAS_NUM_THREADS=1 python hingeclosure.py. Dependencies NumPy/SymPy. All finite frame, reflection and Bianchi computations are integer/rational exact; no fitted angles or rounding decisions. JSON includes all ten hinge matrices, explicit six-cell ring, chamber ball census, closed-link incidence and d=4..16 symbolic tests.
