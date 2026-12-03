# A fine-locality obstruction for repair of the nested Regge Gaussian

**Result.** The two nested routes on the same curved final mesh generate different mixed Hessian entries across pairs that have no common fine hinge star. A product of simplex-local or hinge-star-local measure factors cannot reconcile the **full** normalized fixed-coarse Gaussian response, even if coefficients are separately chosen for each route. A wider, ancestry-aware term can repair it exactly at quadratic order.

## Scope and test

Use the previous fixed-boundary Euclidean model with 10,368 final simplices and 5,746 interior squared edges. The direct, 2→3 and 3→2 routes share the same final mesh, coarse background and edge restriction $R$. The normalized fine Gaussian is on $V=\ker R$; the same regulator $\lambda I$ is used on $V$. A simplex-local factor depends on the squared edges of that fine simplex. A hinge-star-local factor may depend jointly on all squared edges of the fine simplices incident to that hinge. Either class can have arbitrary smooth functions, arbitrary coefficients for each factor, and coefficients different between the routes; the coefficients must not implicitly depend on further fine edges. Also allowed is any factor depending only on coarse lengths, which is constant on $V$. Quadratic terms are taken at the same embedded background; moving to another vacuum is a different test.

Write a product of positive local factors as $\exp[-M_i]$ per route. For any fine edges $a,b$ occurring in no common fine hinge star, $\partial_a\partial_bM_i=0$: every addend omits at least one of them. This includes simplex-local factors. If both coordinate axes $e_a,e_b$ are separately in $V$, projection to $V$ cannot change that mixed entry. Then no such measure can cancel a nonzero difference in $H_i$ relative to another route. For invertible positive Gaussian operators, equality of the **whole** normalized covariance on $V$ would imply equality of those operators by inversion, contradicting the entry. This part does not require the large-$\lambda$ expansion. For the individual mixed port, one has $[C_i(\lambda)-C_d(\lambda)]_{ab}=-(H_i-H_d)_{ab}/\lambda^2+O(\lambda^{-3})$ with fixed finite counterterm Hessians, so the mismatch in that specific port also persists for large enough common regulator. Matching a selected scalar at a single finite regulator is not excluded.

## Replayed witnesses, including held-out backgrounds

The script assembles the prior analytic Hessian and builds exact combinatorial support sets for every fine hinge star. The selected edge pairs also have distance 3 in the graph joining two squared-edge coordinates when their edges belong to a common fine simplex. Indices use the reproducible ordering of the script. Both axes of each pair are separately in $V$.

| Fine index pair | Direct mixed H | 2→3 mixed H | 3→2 mixed H |
| --- | ---: | ---: | ---: |
| 492, 908 | 0 | −590.342932657 | 0 |
| 374, 842 | 0 | 0 | −885.514398986 |

Now change original coarse interior squared edge $(0,1)$ by ±0.01, preserving the boundary and lifting the background exactly by barycentric squared-length interpolation. The only nonzero entries on the same two pairs are respectively [−586.353162319, −594.415509785] and [−879.529743478, −891.623264677]. The absence of a fine common star and the restricted coordinate supports remain exactly the same. The Geometric Hessian values are evaluations of analytic derivatives in floating point, not interval certificates.

With no added measure factor, and with common $\lambda=43310$, integrating out all but the indicated two edge ports gives mixed covariances:

| Fine index pair | Direct | 2→3 | 3→2 |
| --- | ---: | ---: | ---: |
| 492, 908 | $4.603\,10^{-12}$ | $3.570\,10^{-7}$ | $-4.398\,10^{-11}$ |
| 374, 842 | $4.603\,10^{-12}$ | $-4.079\,10^{-11}$ | $5.265\,10^{-7}$ |

Residual-based numerical linear-solve error bounds are below $1.2\,10^{-17}$ for these assembled operators. The port sources are labeled squared-edge lengths, not continuum diffeomorphism-invariant observables. Full covariance already fails, independent of whether any one curvature port can be fitted.

## A constructive wider-support repair and what it does not imply

On the embedding, any newly inherited and previously flat intermediate hinge has $A^{proxy}_h-A_h=\delta_h=0$. Hence the nested-minus-direct Gaussian action is exactly $\sum_h(d\delta_h\cdot v)(d(A^{proxy}_h-A_h)\cdot v)$. Add its negative as a hierarchy-aware counterterm at each coarse background and the entire vertical Hessian, all normalized Gaussian responses, and the vertical determinant agree. It directly removes the nested Gaussian correction, rather than providing an independently selected gravitational measure, and uses fine edges across the intermediate face and its subedge restrictions. These cross terms are exactly what hinge-star support forbids in the example. At the purely coarse level one could separately cancel a one-loop normalization by multiplying by its determinant ratio; the present obstruction concerns a stronger demand than fitting that scalar alone.

The conclusion concerns one particular live-angle proxy prescription and a specified local support class, not arbitrary finite radius, alternative auxiliary-variable formulations, perfect actions, or the continuum limit. Compare [Dittrich, Kamiński and Steinhaus, nonlocality in 4D discrete quantum gravity](https://arxiv.org/abs/1404.5288) for related but different Pachner-move results. Reproduce by running node regge_hierarchy_measure.js.
