# The tomotope, the vacuum cut and a binary line geometry

## A reproducible distance certificate

Take the 128 labeled Golay extensions G of the 80 candidate check spaces in the earlier vacuum calculation, with the associated ten-dimensional CSS checks B. All counts below are for labeled completions. Code equivalence alone would destroy the relative information.

Their intersection C has dimension six. Self-duality gives C as the orthogonal complement of the sum. Equal columns of a basis pair the coordinates intrinsically. The simultaneous swap z is the unique nonidentity central element of the vacuum cut group. In every G, rank(1+z) is six and C is fixed pointwise, so C is exactly the fixed code. B contains C. A compressed tetrad incidence check gives 60 pairs of multiplicity one and six of multiplicity five. The December 10 tomotope flag codes gave 54 of multiplicity one and twelve of multiplicity three. Thus directly identifying these codes fails.

Here is a way to recover the useful structure **before** consulting a tomotope embedding or a distance label.

1. Pass to the quotient by C using syndromes against a basis of its orthogonal complement. Count the completions containing each nonzero coset. Each G contributes 63 such cosets.
2. Exactly nine occur 32 times. Retain those admitting a partner among the nine with disjoint completion support. Six survive, with three opposite pairs. All other pairs occur together eight times. This is the octahedral graph. Its induced cut-group action has order six with two vertex orbits of three.
3. The six vectors span a binary four-space V. Opposite pairs have the same sum. Adjacent pairs give six distinct sums, each twice, exactly the six cosets occurring 24 times. These span a hyperplane H. The four unused vectors including zero form a plane L. The remaining 12 points of PG(3,2) thus lie off a single missing projective line. The six octahedral vertices are V outside H and L.
4. Intersect G/C with V. The same intersection is obtained from B/C because B is contained in G and the computed sizes agree. Every nonzero intersection is a projective line skew to the missing line. All 16 possible lines occur. Indeed, fixing one complement, every other one is the graph of a binary two-by-two linear map into L. Four of these lines lie in H and twelve do not.

| Intersection | Distinct nonzero lines | Completions | CSS distance |
|---|---:|---:|---:|
| Line outside H | 12 | 12 times 8 | 2 |
| Line in H | 4 | 4 times 4 | 4 |
| Zero | 0 | 16 | 4 |

Thus distance four is equivalent in this family to the intersection lying inside H. The distance labels were checked independently against the earlier exhaustive dual-weight computation and repeated check columns. No claim about arbitrary Golay subcodes follows. The new 16 plus 16 refinement comes from incidence alone. No energy or physical vacuum measure has been assigned.

## How the historical tomotope detects precisely those six vertices

Use the actual row and column codes of the archived flag construction in [the embedding audit](2026-12-10_toe_tomotope_golay_embedding_audit/README.md). The distinction between the two codes matters even though their weight distributions agree.

Generate the cyclic Golay octad incidence graph, verify automorphism order 244823040 and close the fixed-point-free inversion of the projective line over 23 under conjugation. This gives 31878 marked involutions. For each, intersect its fixed code with each archived embedded code. The row embedding reaches dimension four. The column embedding reaches five in precisely three cases. These three marked structures are isomorphic by colored graph isomorphism, each with stabilizer 128. The search is exhaustive for this conjugacy orbit and these embeddings.

For each G transport the marked column code by **all** paired Golay isomorphisms taking the involution to z. BLISS supplies a representative and the source centralizer of order 7680 supplies the full orbit of 60 images. The check 7680/128 = 60 gives a second count. We verified every image lies in G and meets C in dimension five. Across 7680 incidences there are 840 distinct labeled images. Their completion multiplicities are as follows.

| Multiplicity | 4 | 8 | 12 | 16 | 20 | 32 |
|---|---:|---:|---:|---:|---:|---:|
| Images | 336 | 240 | 96 | 96 | 48 | 24 |

Each image S specifies one nonzero coset (S+C)/C. Membership of S in any completion is equivalent to membership of that coset because C is common. The 24 most frequent images give exactly the six supports above, four times each. The script compares all 128 bits for each support across the two constructions. This detects the same geometry from different input descriptions. Both use the same family of completions.

Each bad completion has two repeated-column pairs. Across the family these are the twelve pairs of z. Joining the two defects of a completion produces three disjoint squares. Expanding each square back to coordinates recovers exactly the three octads that are orbits of the dihedral factor below. Incidence between defect configurations and octahedral edges gives six disjoint four-cycles, every incidence with multiplicity four. Each defect configuration permits two antipodal edges. This octahedron is a derived incidence graph. Identifying it with an individual hemioctahedral facet would lose the distinction between six vertices and three antipodal classes.

## What the order 192 means

The published tomotope has four vertices, twelve edges, sixteen triangles and four facets of each type, tetrahedral and hemioctahedral. Its alternating facets give two flag sheets. Let T be its edge permutation group, order 96. The two sheets are T times a binary label b. The first two moves multiply on the right by rho0 and rho1, the third by rho(2+b) and the last toggles b. This reconstructs monodromy of order 18432. The uncolored flag graph already has automorphism order 96. All 15 partitions of the edge colors give the same count.

The vacuum cut A acts by conjugation on four Sylow three-subgroups as S4. The kernel K is dihedral of order eight, with five involutions and two elements of order four. In its centralizer a regular S4 on the 24 coordinates splits the projection. Hence A is S4 times D8. It has eight order-three elements versus 32 in T. No index-two subgroup works. The unique order-two normal subgroup is central, and its quotient, the image on the split completion orbit, has center of order four whereas T has trivial center. The two earlier order-192 spectra in the February H_vs_N_order_spectra archive both have 32 order-three elements as well.

There is nevertheless a regular action on the actual flags. Use the left tetrahedral subgroup generated by rho0,rho1,rho2 and the following eight right monodromy words, read from left to right, including the empty word.

    identity   3   0232   02323   21023212   210232123   321023212   0210232102

The right group is dihedral. To see the exhaustive construction with left factor fixed and right group containing the sheet switch, its sheet-preserving half must project injectively onto each sheet for freeness. The first projection must be an order-four subgroup disjoint from the left tetrahedral subgroup. Conjugation by the sheet switch exchanges projections. Thus the half is the graph of an involutive automorphism of that four-group. Exclude the identity to obtain a nonabelian group. There are 28 transversal subgroups and 60 resulting right groups. The script tests all 192 images of the base flag in each case. The displayed witness maximizes the number of pairs of a right element and a rank move whose conjugate is again a rank move, with 12 of 32. This is a mixed action by symmetry and transport. It does not supply a regular polytope cover or 192 graph automorphisms. No canonical isomorphism between the two direct products is asserted.

## Other physical tests

* The abelianization of A is elementary of rank three, as shown by its seven index-two kernels. The 24 coordinate and 24 split-completion permutation modules respectively contain one and three nontrivial real sign characters by the stabilizer test. In the latter case the three together with the trivial character form a rank-two group. Neither module provides three independent copy-exchange signs by this route. The regular flag representation has all seven. A matter coupling still needs an actual geometric action and kinetic normalization. Parallel Pass 12983 revised the earlier quark penalty for parity-commuting assignments. That separate phenomenological scan does not identify our signs with those charges.
* For the elementary Monster frame subgroup of rank k with m nonzero 2A elements, the invariant graded trace is (J + m T2A + (2^k - 1 - m) T2B)/2^k by averaging. Use the normalized Moonshine series with J = j minus 744, T2B = q^-1 product over n of (1+q^n)^(-24) plus 24, and T2A = T2B + 4096 q product of (1+q^n)^24. The character orthogonality sum over the annihilator of each frame gives m. All 1157625 frames give 32 (k,m) pairs. The seven rank-seven frames all have m=48 and 3348 invariant weight-two states. Their complete restricted character-sum histograms agree. Every projected graded trace agrees as a multiset across these seven since the trace of each element depends only on its Monster class. A thermal criterion using these traces alone cannot select one. This does not reconstruct twisted sectors or OPE coefficients.
* In the symmetric CSS construction with frame code D as both checks, distinct nonzero columns and the all-ones word exclude dual weights below four. Stabilizers start at weight eight or above. The fourth MacWilliams coefficient counts uncorrectable four-site flagged losses. It is 3300 of 194580 at rank seven and reaches 420 in other classes at different rates. The desktop double-counts by equal pair sums, dividing by three. No weight-five dual words occur, so the five-loss count is 44 times the four-loss count. Two distinct weight-four supports cannot fit inside five sites since that would give a dual word of weight two. This is an erasure model, with no fault-tolerant optical gate assumed.
* The normalized Cayley Laplacian on the rank-13 binary group generated by the 336 axes has nine eigenvalues given by twice the number of negative generator signs divided by 336. The gap is 128/336. The heat-trace spectral dimension is twice time times the heat-weighted mean eigenvalue. On a 1000-point log grid its peak is about 11.96. Both endpoint limits are zero. A finite diffusion test alone gives no derivation of Einstein dynamics or a spacetime dimension.

## Sources and reproduction

The attachments play different roles. Monson, Pellicer and Williams, [The Tomotope](https://bmonson.ext.unb.ca/fields/tom.pdf), Definition 3.1 and Example 4.3 supply the cosets and permutations. Monson and Schulte, [Semiregular polytopes and amalgamated C-groups](https://www.sciencedirect.com/science/article/pii/S0001870812000278), Example 4.11, supplies the alternating local structure and crystallographic reduction. Monson's Queenstown slides give the two facet types and semidirect description. The Abstract Polytopes catalog separates partial identifications and derived operations. Cunningham, Mixer and Williams, [Reflexible covers of prisms](https://cdm.ucalgary.ca/article/view/74917), uses the tomotope as cover-theory motivation. Its prism conclusions have not been transferred here.

Historical controls include January f06ad20ea, February e88ffa8ee, June 6d1906167, the archived matched-pair spectra, [the earlier D4 test](2026-12-10_toe_tomotope_golay_192/README.md), and [glue enumeration](2026-12-10_toe_all_tomotope_glue_extensions/README.md). The June 64-slot three-channel lift and the D4 arc construction count different objects. The 128 completions here come from the December vacuum cut, distinct from the earlier exhaustive glue problem.

From analysis in a disposable checkout with Python, NumPy, SciPy, SymPy and python-igraph, use the toe_20261218_ prefix and .py suffix. Run flag_graph, tomo_fixed, tomo_markings, tomo_transport, tomo_fibers and tomo in that order. Run project and frame_loss independently using the archived frame data. Assertions must be enabled. Imports can regenerate earlier companion JSON. BLISS witnesses can change with generator order. The counts and support comparisons are the reproducible claims.
