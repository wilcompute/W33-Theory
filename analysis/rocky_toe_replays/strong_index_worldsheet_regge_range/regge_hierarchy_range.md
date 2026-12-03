# A Regge correction whose required fine-mesh range grows linearly

Hold the eight original curved Euclidean coarse 4-simplices and the first intermediate subdivision factor 2 fixed. For each final factor $m=2n$, compare the direct live-angle action $1\to 2n$ with the same final simplicial mesh reached by $1\to2\to2n$. The two routes share their embedded curved background, boundary, coarse restriction and coarse Hessian. They do not share their vertical Hessian. The lower bound on the repair range grows as the final mesh is refined, even though the physical coarse geometry stays fixed.

## Witness

Write global integer barycentric weights in original vertex-index order $0,\ldots,6$, with sum $2n$. Choose the intermediate edge between $(0,1,0,0,0,0,1)/2$ and $(1,1,0,0,0,0,0)/2$. Along this edge, fine edge $e_k$ joins integer vertices $(k,n,0,0,0,0,n-k)$ and $(k+1,n,0,0,0,0,n-k-1)$. For $k=\lfloor n/4\rfloor$ and $l=\lfloor 3n/4\rfloor-1$, each coordinate direction lies individually in $V=\ker R$: it is an interior fine edge not descending from any original coarse edge. The edge midpoints are separated along the common ancestral segment by $(l-k)/(2n)$ in units of original edge $(0,6)$, whose physical length is 1. This approaches 1/4. Intrinsic distance also stays bounded below: the original barycentric function $\beta_0$ is continuous and piecewise affine on the fixed finite nondegenerate coarse complex, so its finite global Lipschitz constant bounds physical distance below by the fixed $\beta_0$ difference divided by that constant.

In the graph with fine edges adjacent when they share a fine simplex, every step changes the first integer barycentric midpoint coordinate by at most 1: every final simplex has first-coordinate range at most 1. The graph distance is therefore at least $l-k$. A Gaussian log-measure factor with support diameter less than this cannot supply their mixed Hessian element; a support contained in a radius-$r$ ball has diameter at most $2r$. This is a support theorem, not a claim about how fast the corresponding covariance decays.

## Why the entry is exactly linear in n

For hinges newly inherited from a flat intermediate face, both fine deficit and proxy-minus-bare area vanish on the embedded coarse family. The nested-minus-direct Hessian entry only uses products of their first derivatives. The pair is on one intermediate edge, but no fine simplex can contain both edges, since their combined first-coordinate span is at least 2. The derivative of bare hinge area contributes only if the other edge is in that hinge; this would require both edges in a common fine simplex. Hence the bare-area parts give exactly zero on this pair. On every qualifying intermediate triangular parent containing this segment, the proxy area contribution is $A_{\rm mid}(R_n s)/n^2$ with $R_n s=n\sum s_f$ along the parent edge, so its derivative with respect to **either** fine segment is $\partial_{s_{\rm mid}}A_{\rm mid}/n$.

Use cumulative barycentric integer coordinates $Y_i$. In every original four-simplex meeting the chosen interior edge, the coarse order is $[0,1,u,v,6]$ and a port starts at $Y=(k,n+k,n+k,n+k)$. All incident fine simplices lie within one integer box step. For interior ports with $2\le k\le n-3$, translate $Y$ by this starting coordinate. The neighboring fine-simplex patterns, compatible original and intermediate faces, and list of non-inherited intermediate hinge parents are identical. Indeed, the intermediate wall arrangement consists of $Y_i\in n\mathbb Z$ and $Y_i-Y_j\in n\mathbb Z$, with the first type outside this local translated star and the second reducing to fixed relations between offsets. The locations of original zero weights outside $(0,1,6)$ also depend only on those offsets; the three ancestral weights remain positive. Thus the star is a fixed finite stencil, verified by exact integer incidences. The geometric angle derivative in integer units is independent of $n$, and converting back to derivatives in physical squared lengths multiplies it by $(2n)^2$. Combining with the area factor $1/n$, the two equal port stencils yield
$$
(H_{\rm nested}-H_{\rm direct})_{e_k,e_l}=n\,\kappa,\qquad \kappa\approx -196.78097755244823.
$$
A fixed-point BigInt interval replay, with all arithmetic rounded outward including square roots and inverse trigonometric bisection, brackets the vacuum parameter by $28.0562879723<x<28.0562879727$ and certifies $-196.911<\kappa<-196.651$. The derivative stencil uses 30 angle terms across six qualifying intermediate triangular parents. The exact structural scaling applies to buffered interior ports, not by extrapolating the finite numerical repetitions.

| Final factor $m$ | Distance lower bound | Physical midpoint separation along edge | Mixed $\Delta H$ |
| ---: | ---: | ---: | ---: |
| 6 | 1 (previous full graph found 3) | 0.166667 | −590.342933 |
| 16 | 3 | 0.187500 | −1574.247820 |
| 48 | 11 | 0.229167 | −4722.743461 |
| 192 | 47 | 0.244792 | −18890.973845 |
| 1536 | 383 | 0.249349 | −151127.790760 |

The high-factor rows enumerate only the local stars on an implicitly specified exact alcoved subdivision; they do not materialize trillions of simplices. The $m=6$ value independently reproduces the previous full sparse-mesh witness.

For any common regulator making both compared Gaussian integrals positive, equality of full fixed-coarse normalized vertical covariances requires equality of their precision operators on $V$. Since these port axes are individually in $V$, a finite-hop product of counterterm factors cannot supply this missing entry across all $n$. The lower bound concerns exact repair in fixed fine-hop units for this live-angle prescription with its first intermediate geometry held fixed. The raw coefficient uses squared-length coordinate axes; its growth is **not** a claim that any continuum-normalized observable has a divergent correlation or even a nonzero limiting residue. This does not settle coupling to auxiliary fields, a family in which the intermediate physical size itself shrinks, other measures, or Regge calculus in general. Related but different: [Dittrich, Kamiński and Steinhaus on nonlocality in 4D discrete quantum gravity](https://arxiv.org/abs/1404.5288).

Reproduce with node regge_hierarchy_range.js. The console output gives the stencil cases and the signed fixed-point interval.
