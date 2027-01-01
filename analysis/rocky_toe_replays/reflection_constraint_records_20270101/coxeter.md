# Selection of the ideal tetrahedral reflection geometry from a local record-conserving move; obstruction to flat simplex dynamics

Checked recent parallel Pass13179 (252d01c7 and PDF follow-up c1abe035): its three supplied positive costs can select an entangled-copy matter vacuum, but their microscopic origin remains open; real-time gravity keeps time real and changes the metric, vacuum term is still excluded. This packet tackles the separate null geometry move law, building directly on dimselect.py of dimension_protected_exchange_20270101. Background: [Davis, geometric simplices](https://people.math.osu.edu/davis.12/second_edition.pdf#page=110), and the geometric ideal-triangulation [2–3 Pachner move](https://drops.dagstuhl.de/storage/00lipics/lipics-vol244-esa2022/LIPIcs.ESA.2022.78/LIPIcs.ESA.2022.78.pdf). The result does not derive a full spacetime action or quantum gravity.

## 1. Why a locally record-conserving replacement is forced to be reflection

Take a nondegenerate all-null full negative star in d spacetime dimensions (d>=4). Use its apex as origin. Suppose a reversible elementary replacement preserves the d-1 rays of a shared timelike facet, and the missing ray is replaced by another future-null ray with **the same intervals to each shared ray and apex**. This preserves the local incidence bond geometry, not merely the shared-face metric. Let u be the old missing ray. The d-1 inner products with the preserved rays fix the component parallel to their nondegenerate timelike span. Only its spacelike normal component remains undetermined. Its norm is fixed by nullity, and hence has exactly two possibilities: the original u or its reflection across the timelike facet. Choosing a new cell on the opposite side forces the latter. Thus local record conservation of all missing-to-shared intervals forces congruent reflection unfolding. No Coxeter relation or global shape regularity was assumed. Ordinary face matching **alone** is weaker and does not imply this conservation; we have specified a concrete physical rule candidate, not derived it from quantum exchange.

This can be tested directly in ray coordinates. For Gram G, M=G^-1, the reflection fixing every basis ray except i is

    R_i = I - 2 M[:,i] e_i^T / M_ii.

It satisfies R_i²=I and R_i^T G R_i=G. All exact projection-derived reflected rays matched this formula for the four candidate 4D shapes below.

## 2. Flat local reflection cycles rule out every dimension above four without Coxeter assumptions

Because every base exchange weight is strictly positive, every apex-containing timelike codimension-two hinge is acute (the inverse Schur complement offdiagonal is negative; see previous dimselect.py). Congruent reflection across its adjacent facets repeats the same angle theta around it. A full, nonoverlapping finite flat fan of m cells requires theta=2pi/m, so m>=5. This allows odd valence and does NOT demand a Coxeter fundamental chamber with theta=pi/k.

Normalize the facet normals to unit spacelike norm. Their Gram C has diagonal1 and C_ij=-cos(theta_ij). At any ideal null ray, d-1 surrounding normals lie in its null-orthogonal complement and are linearly independent; their Gram is necessarily PSD of rank d-2 (nullity one). Put c5=cos(2pi/5)=(sqrt(5)-1)/4.

* For d>=6, 1^T C_sub 1 <= (d-1)[1-(d-2)c5]<0. Impossible.
* For d=5, C_sub is 4x4. PSD requires the sum of its six pair cosines <=2. If any angle has valence m>=6, the sum is at least 5 c5+1/2=2.04508497>2. Thus all six must have m=5. But then C_sub=(1+c5)I-c5 J is positive definite (smallest eigenvalue 1-3c5=.0729490), contradicting necessary rank3. Impossible.

This improves the previous dimension theorem, which had to assume the global Coxeter fundamental chamber property. Under the local shape-preserving reflection move, strict sign topology and actual complete flat hinges, no such congruent ideal-ray foam exists in d>4. The previous arbitrary irregular fan counterexamples are still valid: they close at one hinge, not simultaneously around every hinge of an ideal simplex.

## 3. Four-dimensional closure selects the regular geometry, even with odd candidate fans

At a null vertex of a 4D cell, its three unit surrounding normals project into a Euclidean two-dimensional quotient with a positive linear dependence. Their pair angles are pi-theta_ij; consequently the three dihedral angles sum pi (the Euclidean cusp triangle condition). For finite hinge valences this gives

    1/m1+1/m2+1/m3=1/2, each m_i>=5.

Sorted solutions are exactly (6,6,6) and (5,5,10): the smallest integer can only be 5 or6; if 6, all6; if5, the second is at most6, giving 5,10 as the only integer pair. Exhaustively enumerate all 3^6=729 possible assignments of {5,6,10} to the six facet pairs. Four pass all four ideal-vertex triples. One is (6,6,6,6,6,6), the other three put valence10 on opposite pairs (a perfect matching of four labels) and valence5 on the other four pairs.

All four candidate Gram matrices do have valid Lorentzian ideal ray simplices with strict signed-star edge weights: the three irregular alternatives are not merely invalid local Gram patterns. They nevertheless fail the actual reflection closure.

To unfold a hinge use alternating R_i and R_j, fixing its d-2 existing rays, and apply exactly m moves. For an even m, the original frame returns. An odd m=5 normal-plane fan has five sectors, but after the fifth move the normal plane undergoes a reflection about the bisector of the original sector. Returning to the original simplex would require exchanging the two missing rays projectively while fixing the hinge rays. This necessitates symmetry of the simplex under that transposition. In a candidate with valence10 on a perfect matching, every valence5 pair exchanges labels from different matching pairs. That transposition destroys the valence10 matching, so is not a symmetry. Therefore the odd ring cannot return the same simplex, even allowing permutation of its two missing ray records and arbitrary positive ray scale.

Exact algebraic-integer replay constructs all four normal Grams from cos(2pi/m), their exact inverse ray Grams, all 16 facet reflections and all 24 alternating hinge products. Every m6 or m10 loop returns exact identity; all twelve m5 loops return an eight-nonzero-entry Lorentz matrix rather than a positive monomial ray permutation. This explicitly checks the actual closure rather than only angle sums.

Hence the only local shape-preserving reflection rule admitting complete flat hinges everywhere is the d=4 regular ideal tetrahedral angular shape. Its known {3,3,6} unfolding from hingeclosure.py supplies sufficiency. Radial normalization can still vary if it preserves the local shape. The argument is conditional on exact flatness, all-null geometry, congruence generated by the interval-conserving replacement, and strict positive base weights. General unequal shapes across faces, other signatures, zero/negative base weights, or allowing defects need not satisfy it. No dynamic principle yet forces these assumptions in nature.

## 4. Actual Pachner 2→3 move exits the selected signed sector, even in perfectly flat Minkowski space

The resulting reflection-selected angular geometry may be too rigid for local gravitational dynamics. Test an actual geometric bipyramid made by two adjacent regular ideal tetrahedra in the hyperbolic angular section. In 4D ray coordinates let G=I-J, initial four rays e0,e1,e2,e3, and neighboring missing ray v=e0+e1+e2-e3. All five are future-null, shared-ray intervals exactly match. The two original ideal tetrahedra have base triples plus e3 or v. The actual 2→3 retriangulation replaces their shared triangular face with an interior edge (e3,v), and forms three tetrahedra around it, one for each pair of shared rays. This is a **geometric** retriangulation of the angular flat patch: normalize rays to the common spacelike affine slice sum coordinates=1, and the exact determinant volume sum is 3/2 before and after. The unbounded ray cones likewise coincide. Do not confuse this with replacing unnormalized clipped simplices whose outer endpoints are not on one common base plane.

For each new tetrahedron the ray metric and reduced inverse are exactly

    K = [[0,-1,-1,-1],[-1,0,-1,-1],[-1,-1,0,-3],[-1,-1,-3,0]],
    M = [[2,1,-1,-1],[1,2,-1,-1],[-1,-1,2/3,1/3],[-1,-1,1/3,2/3]].

It has dihedral cosine -1/2 around the new interior edge, hence angle 2pi/3 in each cell, and the three sum exactly 2pi. But there are two negative base-edge weights in each tetrahedron (because M_01>0, M_23>0); two of its four apex-edge weights become positive (row sums 1,1,-1,-1). The full-star signed-exchange sector is exited despite exact geometric flatness and null apex rays. This agrees with the general obstruction that three acute dihedral angles cannot add to 2pi. Rescaling any vertex ray by a positive real number preserves offdiagonal signs of M by diagonal congruence, so this specific defect cannot be hidden by changing ray normalization.

Similarly a 1→4 subdivision in the angular tetrahedron requires introducing an interior ray, which cannot be null. A strict positive combination of at least two different future-null directions is timelike. Explicit initial centroid w=(e0+e1+e2+e3)/4 has w²=-3/4. The inverse 4→1 and 3→2 moves would start in already disallowed exactly-flat strict-star cells. A broader fixed-boundary retriangulation by congruent regular ideal tetrahedra alone is also frozen: any given boundary facet and side determine its unique regular angular tetrahedron completion, independent of radial normalization; repeatedly peel that unique cell from both triangulations, extending through face adjacency. Thus finite regular patches cannot support arbitrary local internal triangulation dynamics while holding exact boundary geometry and all shape conditions fixed.

This describes a genuine tension between precise kinematic selection and dynamical freedom. A candidate physical evolution needs virtual sign-changing, nonnull, curvature or irregular-shape sectors that cost finite rather than infinite energy, or more general metric-changing moves. A no-overlap reflection rule is not a complete dynamical spacetime mechanism.

Replay: OPENBLAS_NUM_THREADS=1 python coxeter.py (SymPy and NumPy). 729 valence assignments, exact 4 candidate rays/16 reflections/24 loop products, all-d analytic PSD bounds with finite check d5..16, exact five-cell old/new Pachner Gram tests and clipping normalization. No full gravitational constraint closure, topology-change law, universal constants or experiments derived.
