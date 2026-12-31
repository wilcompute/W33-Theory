# Cross-lineage refinement defeats bounded treewidth — but immutable K5 records obstruct it

This builds on the parallel [entropy_constraint_20261231/front.py](https://github.com/wilcompute/W33-Theory/blob/a135d4b62ce4cbe6ddc607e822ba4f56aa4e9961/analysis/rocky_toe_replays/entropy_constraint_20261231/front.py): reproducing marked lineages remain separated by bounded bags even when their population doubles. It also uses the original [exchange_volume](https://github.com/wilcompute/W33-Theory/tree/fa32c7a37c5e812289645b2037667f95a85a83cb/analysis/rocky_toe_replays/exchange_volume_20261231) and our [physical_exchange_and_response](https://github.com/wilcompute/W33-Theory/tree/facd4c53d43d8d583d92dc8326ad78694dfd25f8/analysis/rocky_toe_replays/physical_exchange_and_response_20261231) work. That last packet constructed distributed refinements on supplied increasing covers. Here the geometry grows in graph complexity from a **single fixed compact seed**, without supplying a new period or more copies. Its physical size and initial topological dimension remain supplied and unchanged.

Run `OPENBLAS_NUM_THREADS=1 python space.py`. The saved certificate contains exact integer orientation and volume checks for local operations on the actual toroidal seed plus three explicit graph-minor witnesses.

## 1. Local reversible cross-lineage construction

Do one barycentric refinement by stellar subdivision of every original tetrahedron, then every original triangular face, then every original edge. Tetrahedral birth is 1→4 as before. The other two births are shared across old lineage boundaries.

**Face birth.** Insert a point x just inside one tetrahedron, arbitrarily close to the face centroid. The segment joining x to the opposite vertex of the second tetrahedron meets the face interior, hence the 2→3 bipyramid flip is convex and legitimate for sufficiently small normal displacement. Move x to the exact face centroid after the flip. Both old tetrahedra are subdivided into three, and all final tetrahedra have positive volume.

**Edge birth.** Let an old edge uv have cyclic link vertices w_0,...,w_{n−1}; its incident tetrahedra are uvw_iw_{i+1}. Insert x just off the edge midpoint within one of the incident tets. Starting with its two exposed faces containing uv, sweep the link in both directions by 2→3 flips meeting x. A 2→3 removes one tetrahedron from the current uv-valence and connects x to the next ring vertex. Stop when uv has valence three. The final 3→2 removes uv, leaving x connected to both endpoints and all n ring vertices. Move x onto the midpoint.

For any nondegenerate, embedded flat edge star a sufficiently small generic off-axis insertion makes these moves convex: project the local star to the plane normal to uv. The cyclic directions of the w_i enclose the origin, with consecutive angular gaps strictly below pi. Choose the radial direction of x strictly inside one sector and not opposite any w_i. Grow both sweep fronts toward the sector containing the opposite radial direction. Each crossed ray lies between x and the next ring vertex along an angular interval shorter than pi. Thus their joining segment crosses the appropriate shared face at a point whose normal distance from uv tends to zero with the displacement of x and whose axial coordinate tends to the midpoint. For sufficiently small displacement this intersection is strictly inside the triangular face. The sole unflipped wedge contains the opposite radial direction. Hence the triangle with x and its bounding w's contains an intersection point of uv, strictly in both interiors; this is the convex 3→2. After the swap, moving x to the midpoint gives exactly the two nondegenerate children of each original incident tetrahedron. Their orientation remains positive for small enough initial displacement and throughout the final linear relocation, since determinants are affine in the moved point. This argument presupposes an ordinary embedded flat star, not a general singular complex.

For an n-valent edge this takes 1 insertion, n−2 forward flips and 1 inverse flip; total n topological exchanges. It is explicitly an interaction between previous lineages, not a disjoint self-reproduction inside a private parent bag. It requires a 3→2 operation, unlike the strictly forward previous eligibility automaton. For the specific toroidal example every selected displacement is fixed at 2^-12 times the offset between the intended location and its chosen interior point. Every input coordinate is a rational multiple of 1/(24*4096). The signed determinants and volume sums, and all segment/triangle bipyramid interior signs, are checked with unbounded integer arithmetic. Floating point is only used to prioritize the next strictly feasible sweep.

The native Császár × circle seed has flat metric diag(A2,1) with A2 [[1,-1/2],[-1/2,1]], periods [[7,-2,0],[0,1,0],[0,0,3]]. Results:

| Quantity | Before | After |
|---|---:|---:|
| Vertices | 21 | 546 |
| Edges | 147 | 3570 |
| Faces | 252 | 6048 |
| Tetrahedra | 126 | 3024 |
| Physical volume | 21 sqrt(3)/2 | 21 sqrt(3)/2 |
| Max degree after | | 74 |

The local update count is **525 1→4, 1470 2→3, 147 3→2**. There are additionally 399 position relocations (not included in the 2142 topological exchanges). All 2142 integer volume checks, 1617 exact strict bipyramid tests, and 399 integer relocation volume/orientation checks pass. Minimum crossing barycentric coordinate is 3.05126e−5; maximum floating-point volume residual in developed determinant units is 8.33e−17. All 3024 final tetrahedra agree exactly with the independently enumerated barycentric chains. The maximum degree is not bounded uniformly by this construction; old high-valence vertices can grow their stars on iteration.

This provides a geometric recipe for an established stellar subdivision, not a new topological equivalence theorem. For independent context, see [Pachner moves on geometric triangulations and interior displacements](https://msp.org/pjm/2010/248-1/pjm-v248-n1-p.pdf) and [Shewchuk, constrained Delaunay and regular triangulations by flips](https://people.eecs.berkeley.edu/~jrs/papers/cdtflip.pdf).

## 2. Arbitrarily large cubic-grid minors, not just more private branches

Repeat barycentric refinement of a fixed tetrahedral chart. Its maximum mesh diameter shrinks by at least the factor 3/4 per round: a pair of vertices in one barycentric tetrahedron are the barycenters of two nested faces F ⊆ F'; writing the second barycenter as a convex combination of the first and the barycenter of added points gives a distance at most (1−|F|/|F'|) times the previous diameter, at most 3/4.

Embed any finite cubic grid as an ordinary graph of segments within a small cubic region inside the parent tetrahedron. Choose pairwise disjoint small balls around grid vertices and disjoint narrow tubes along grid edges away from their designated endpoint balls, with positive separations between nonincident regions. Once the simplicial mesh is sufficiently fine, its 1-skeleton has connected vertex sets covering each ball and routes along every tube, disjoint except for the appropriate endpoint regions: the tetrahedra meeting a connected path form a connected simplicial union, and their vertices are within one mesh diameter of that path. Contract each endpoint region and each connecting route. This yields the finite cubic grid as a minor. Since the grid size was arbitrary, repeated refinement of the same bounded parent region has unbounded treewidth. No larger physical cover has been inserted.

An independent mesh generator makes barycentric refinements of the single standard tetrahedron and searches for internally vertex-disjoint paths between branch nodes. The saved witness lists every node and path. A separate certificate pass checks distinct branch nodes, physical graph adjacency, disjoint internal nodes, distinct path endpoints and all intended grid edges.

| Refinement rounds | Total chart vertices | Tetrahedra | Cubic grid | Edges routed | Internal routing vertices | Longest path |
|---:|---:|---:|---:|---:|---:|---:|
|2|149|576|2×2×2|12|14|4|
|3|2745|13824|3×3×3|54|119|8|
|4|61649|331776|4×4×4|144|971|17|

The four-wave direct mesh construction is not a replay of every Pachner step in the whole torus; the one-round actual toroidal sequence and local geometric proof are the separate certificate that these refinements can be realized by the stated move alphabet plus relocations.

The new result resolves the bounded-treewidth objection to representational 3D refinement if cross-lineage shared edges and faces may be rewritten. It does not explain why the initial chart has dimension three, how its physical size grows, why mesh degree stays bounded, or why nature should choose this schedule.

## 3. An exact obstruction to immutable K5 labels

The previous [record-gluing](https://github.com/wilcompute/W33-Theory/tree/0a88749323e68aeaf6abccff9ddece1d4cbf8bca/analysis/rocky_toe_replays/record_gluing_20261231) law assigns compatible K5/Pentagram labels by a missing fifth color on a K4. The geometric refinement cannot simply inherit this color rule unchanged.

Start from an already globally four-colored tetrahedral mesh, with a representative tet colored a,b,c,d. (The original K7 seed is not globally five-colorable, so this is a deliberately more favorable initial condition.) Every tetra center must receive the missing fifth color f. The two face centers adjacent to edge ab in this tetra then have respectively colors c and d: each is determined by the face's three original colors and the neighboring tetra-center color f.

The final edge-center vertex must be adjacent to a,b, both of those face centers, and the original tetra center. These five neighbors already have all five colors. No available color remains. The script verifies all 120 orderings of a,b,c,d,f. This obstruction assumes immutable existing colors and the missing-color completion rule; it is not a theorem about arbitrary Pauli-frame transport. The full barycentric mesh itself admits a canonical four-coloring by rank of its parent simplex (all 3024 final cells checked). Thus **recoloring is possible after refinement**, but it is not the same as transporting the old record through every intermediate move. A coherent relabeling or additional protected register has to be designed. This identifies a genuine missing link rather than claiming autonomous K5-compatible growth.

## 4. Entropy/curvature distinction sharpens

The equilateral deficit counter for a closed triangulation, in units of pi, is D=2E−6 acos(1/3)T/pi. The actual intrinsic curvature of the constructed embedding is zero throughout: local convex moves and legal relocations retriangulate the same flat spatial region, and the periodic metric and volume remain unchanged. Nevertheless the equilateral count changes by +32.9199132918. Therefore neither exchange count, graph refinement, cell growth nor this deficit count alone can distinguish flat metric refinement from physical curvature. This remains true after the bounded-front obstruction is overcome. The entropy-constraint analysis has already found that an assumed *metric* Einstein term requires a completion to the full vacuum constraint; this result is an independent geometric warning about supplying the curvature observable itself.

A particularly useful future direction is coherent recoloring/recoupling constrained to preserve the input-output Pauli process on each overlap, combined with metric refinement and finite-resolution stress readout. Success requires showing that a shared-lineage operation transports logical information and not just the final combinatorial geometry. A genuine autonomous volume-birth law must be distinguishable from the exact flat refinement exhibited here.
