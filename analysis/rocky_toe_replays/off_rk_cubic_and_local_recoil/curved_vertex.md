# Curvature-resolving refinement and displacement of the original vertex

Use the earlier eight-simplex stationary interior star at fixed six-vertex coarse boundary, with two nonzero signed deficit classes. Pure Euclidean length Regge action, no matter or cosmological term.

## Exact result for geometry-preserving subdivisions

Let F be any one coarse curved triangle (deficit δ_F≠0). Its conforming subtriangles carry the inherited δ_F because all added dihedrals partition the coarse angle with distinct flat simplex sectors. Any new fine interior edge of the triangulated F gets contributions only from its two adjacent subtriangles in F: any other incident fine triangle has zero deficit on the inherited metric. The squared-length stationarity derivative is
`δ_F (cot α+cot β)/4`,
where α,β are opposite angles in those two subtriangles. This follows from Schläfli plus the derivative of area with respect to the opposite squared edge. If the derivative vanishes, α+β=π, so those two triangles are co-circular. If all new fine independent interior edge equations vanish, connectivity of the triangulation's internal dual graph propagates a common circle. It must be the circumcircle through the three old corners. No additional vertex in the original planar triangle or along the interiors of its sides lies on that circle. Contradiction. This covers boundary-only vertex insertion along old hinge edges as well as insertion inside a hinge, and cannot be repaired by cancellation with distinct curved coarse hinges.

The [edge-split replay](curved_hinge_split.js) resolves the original p−A and p−ray edges into 12 and 14 cells. Over t=.1,.25,.5,.7,.9 it leaves the physical metric and action unchanged but yields nonzero gradients, matching δ_F|e|/(4 h_F) for each new spoke to the opposite old vertex. The independent spokes prevent the original signed deficits from canceling.

An inherited geometry-preserving refinement also does not restore a displacement at old p by a covariantly constant field: two old curved hinges in the same coarse simplex have complementary fixed planes under Levi-Civita transport, so their common fixed displacement is zero. This is a holonomy obstruction to a parallel displacement, not to every field-dependent, metric-changing transformation.

## What happens when the fine equations are allowed to change the geometry

The [adaptive solve](curved_vertex_adaptive.js) solves the 11 free fine squared-edge equations with the old boundary held fixed. Five seed locations on p−A converge with maximum gradient ≤9.64e−10. Their action 98.80388126348 differs from the curved coarse action 98.66234533831. The residual deficits are 2.15e−5 to 3.94e−5; a flat bipyramid comparator with distinct p and Q on the normal line fits the squared lengths within 8.58e−5 and the action within 1e−13, with comparator deficits ≤2.32e−13. Thus these runs found the flat branch to numerical accuracy, not an old-vertex gauge direction on a curved vacuum. The alternate p−ray refinement retained residual gradient about .025 at best. A [symmetry-reduced search](curved_branch_search.js) across 19 branch/sign choices and 81 seeds per choice also found no accepted positively separated curved root. Neither search is a global no-root certificate for metric-changing refinements.

Compare [Dittrich–Steinhaus on triangulation independence](https://arxiv.org/abs/1110.6866) and [the 4D locality analysis](https://arxiv.org/abs/1404.5288). The present negative result is for geometric subdivision under the bare length action, not a statement about suitably modified actions or constant-curvature building blocks.

The additional [S4-symmetric branch search](curved_branch_search.js) enumerates the right versus flat alternatives for each center–center hinge band from the factorized edge equations. Nineteen distinct branch/sign choices with at least one right band, using 81 deterministic starts each, produced no accepted curved zero. Degenerate trial metrics are rejected by the driver. This search is numerical and leaves general non-symmetric or more distant roots open.
