# The same curved Regge vacuum, with two different nested responses

The question is whether the stationary curved vacuum of the previous live-angle correction also fixes the fine response independently of how the identical final mesh is reached. It does not in this example. This is a fixed-boundary Euclidean Regge test, not a claim about continuum graviton propagation.

## Identical final mesh and action

Start with the previous eight-simplex curved vacuum. All paths use the **same** final sixfold alcoved subdivision (10,368 four-simplices and 5,746 fixed-boundary interior squared-length variables). Compare 1→6 directly, 1→2→6, and 1→3→6; the intermediate meshes have 128 and 648 simplices. In cumulative barycentric coordinates on a coarse simplex the mesh walls are $y_i=k/m$, $y_i-y_j=k/m$. If $m$ divides 6 all intermediate walls occur in the final arrangement. Thus each comparison varies the action, not the final triangulation or its vertex coordinates.

For an intermediate edge, take $R_n s=n\sum s_f$ over its $n$ equal subedges, with squared lengths as coordinates. For an intermediate triangular hinge, use the restricted intermediate area divided by $n^2$; if the intermediate hinge already descends from an original coarse hinge, first use its inherited parent-area proxy. Hinges that belong to no intermediate triangle retain their actual fine area. In every case multiply this area proxy by the *live final deficit*. Exact finite combinatorial checks enforce $n$ edges per intermediate edge, $n^2$ triangles per intermediate triangle, and the identical set of original descendant edges for direct and composed restriction. Hence $R_2R_3=R_3R_2=R_6$ on the corresponding paths.

On the embedded coarse locus, all proxies equal actual areas, up to 1.53e-16 in this check. All three actions gave 98.66234533831121 and the inherited curved-hinge deficits extend unchanged; the largest spurious curved deficit on a previously flat intermediate hinge was 3.91e-14. The correction's Schläfli argument continues to give the stronger identity throughout the embedded coarse locus, not merely at the vacuum: $S_{path}(Ps)=S_c(s)$, $\nabla S_{path}(Ps)=R^T\nabla S_c(s)$. The first-order differences in new intermediate area weights are multiplied by zero deficits on that locus. Thus $H_{path}P=R^T H_c$: all three paths agree exactly on the projected coarse tangent Hessian, and the mixed $\mathrm{im}(P)$-by-$\ker R$ block vanishes. The coarse Schur complement, whenever the complementary block is suitably invertible, is the same.

## Short-distance geometric response

For an intermediate face not inherited from the original coarse skeleton, write $\Delta A_h=A_h^{proxy}-A_h$. At embedding $\Delta A_h=\delta_h=0$ for these interior faces. An analytic directional Hessian difference therefore only needs first derivatives:
$
v^T(H_{path}-H_{direct})v=2\sum_h (D_v\delta_h)(D_v\Delta A_h).
$
Boundary-edge variations are fixed. The script evaluates $D_v\delta$ via the derivative of the inverse simplex Gram matrix, $D_v G^{-1}=-G^{-1}(D_vG)G^{-1}$, and checks these Hessian differences against three central-difference spacings. “Analytic” here describes the derivative formula; all displayed numerical values use floating point.

| Coordinate direction | 2→3 minus direct Hessian | 3→2 minus direct Hessian | Largest new interior-hinge deficit derivative |
| --- | ---: | ---: | ---: |
| 17 | +200.531696110 | 0 | +266.273914389 |
| 10 | 0 | +150.398772082 | +266.273914389 |
| 1104 | +54.679863647 | 0 | −249.337347475 |
| 1494 | 0 | zero to roundoff | −141.040463980 |

Both index 17 and index 10 are vertical ($Rv=0$) and generate new curvature, so they are not simply re-embeddings preserving flat fine hinges. For a genuinely curvature-defined source observable, hold the *same identified formerly flat hinge* in the same final mesh and take $j=\nabla\delta_h/\|\nabla\delta_h\|$. For the hinge selected by edge 17, $j^T(H_{2\to3}-H_{direct})j=-21.775020827$ and $j^T(H_{3\to2}-H_{direct})j=+31.265251619$. Consequently the common-regulator response $j^T(H_{path}+\lambda I)^{-1}j$ differs for sufficiently large positive $\lambda$ because the first differing coefficient is $-j^T(H_{path}-H_{direct})j/\lambda^2$. This source check probes a labeled discrete deficit and a regulated quadratic response, not an unregulated continuum propagator. A zero single-edge stiffness (edge 1494) by itself does not prove a gauge mode.

This falsifies hierarchy-independent **fine dynamics for these live-angle proxies**, even though the vacuum and full coarse restriction agree. It does not rule out a different, action consistently defined by integrating out the fine variables; an actual perfect action demands more than matching a stationary locus. For primary context see [Bahr and Dittrich on improved and perfect actions](https://arxiv.org/abs/0907.4323) and [Dittrich, Kaminski and Steinhaus on nonlocality in 4D discretization independence](https://arxiv.org/abs/1404.5288). Their settings need not imply the finite curved-mesh result here.

Reproduce with `node regge_hierarchy_m6.js`, comparing its output to `regge_hierarchy_m6.txt`.
