# Integrating the vertical curvature response on one curved Regge mesh

**Result.** Integrating 5,739 orthogonal vertical coordinates out still leaves different curvature responses on the same refined mesh. At fixed classical background the coarse-only Gaussian response agrees exactly. Along varying coarse backgrounds, however, the leading one-loop normalization is not even a constant.

The geometry, action, and face ancestry are the previous live-angle Regge replay. All three routes share the same final sixfold subdivision (10,368 Euclidean four-simplices, 5,746 interior squared-length coordinates), boundary, and curved vacuum. With interpolation $P$ and edge restriction $R$, $RP=I$. Six original interior coarse edges each collect six disjoint fine squared lengths; the vertical space $V=\ker R$ has dimension 5,740. The orthogonal projector onto it is denoted $\Pi$ (distinct from $P$).

## What agrees exactly

At every embedded coarse metric, $S_i(Px)=S_c(x)$ and $\nabla S_i(Px)=R^T\nabla S_c(x)$. Differentiating gives $H_iP=R^TH_c$. Thus in adapted coordinates $\delta s=Pt+w$ with $w\in V$, the quadratic action is block diagonal, with shared block $H_c$ and vertical block $H_{V,i}$. At a fixed background, normalized coarse response is exactly unchanged by marginalizing the unsourced vertical block. The same conclusion holds with any common regulator that keeps the two blocks separate; here the common positive regulator is $\lambda\|w\|^2/2$ and the measure is Euclidean on $V$. This is also a stationarity check for coarse displacements off the original vacuum, not an assumption about gauge invariance.

## What survives integrating out fine fluctuations

At the same labeled newly created interior hinge, take its deficit derivative $g$ and the unit vertical source $j=\Pi g/\|\Pi g\|$; $\|\Pi g\|=611.850872938$. Integrating all vertical modes orthogonal to $j$ gives the Schur stiffness $K_i=1/[j^T(H_{V,i}+\lambda I)^{-1}j]$. Multiplying the normalized variance by $\|\Pi g\|^2$ recovers the variance of the linearized deficit itself. The finite model uses the same fine labels, measure, source definition and regulator for all three paths.

| Route | Variance at $\lambda=43310$ | Retained Schur stiffness |
| --- | ---: | ---: |
| Direct | 0.0000232287498228761 | 43050.0998816 |
| 2 then 3 | 0.0000232436329013365 | 43022.5345687 |
| 3 then 2 | 0.0000232109988605389 | 43083.0230964 |

Sparse Hessians use analytic area and deficit first derivatives, the analytic area Hessian, and Schläfli to remove second derivatives of deficit. The observed symmetry error is at most $1.14\times 10^{-13}$. Gershgorin lower bounds for the assembled full Hessians are −43009.24, −43147.74, and −43209.82; they also lower-bound their restrictions to $V$. Hence all three regulated vertical Gaussian integrals converge. Using $\|r\|/(\lambda+G_i)$ gives computed residual-based absolute variance errors below $2.21\times10^{-17}$, a numerical linear-solve bound for the assembled matrices, not interval certification of all derivatives. Doubling and quadrupling the regulator preserves the signs; the leading variance shifts obey $\lambda^2\Delta C\to -j^T\Delta H j$ = +21.775020827 and −31.265251619.

## Background-dependent Gaussian normalization

Although the coarse covariance with the Hessian frozen is identical, the Gaussian integral contributes $+\frac12\log\det(H_{V,i}(x)+\lambda I)$ to the coarse effective action (units with statistical weight $e^{-S}$). Along a background family its leading difference is $\Delta\operatorname{Tr}_V H(x)/(2\lambda)+O(\lambda^{-2})$. Compute that trace directly from the rank-two analytic Hessian correction $d\delta\otimes d\Delta A+d\Delta A\otimes d\delta$ on newly flattened hinges, with the orthogonal projector in each inner product. Vary original interior squared edge $(0,1)$ only, keeping the boundary unchanged and lifting by exact barycentric squared-length interpolation. At zero displacement, $\Delta\operatorname{Tr}_V H$ is 102269.574919 and 229703.279782 for the two paths relative to direct. Centered derivatives at steps .01 and .005 are respectively (28077.83, 63129.54) and (28075.43, 63124.14). More decisively, the leading trace differences at the two distinct smooth coarse backgrounds $x_{01}\pm .005$ are unequal by 280.75 and 631.24 respectively. Thus for sufficiently large common $\lambda$, the one-loop path difference cannot be absorbed into a background-independent normalization. Scope: large-regulator Gaussian order with the same measure, no claim at zero regulator, with arbitrary measure counterterms, or in a continuum limit.

Reproduce with node regge_hierarchy_gaussian.js. The output includes the three regulator settings and five coarse background settings. Primary context: [Bahr and Dittrich](https://arxiv.org/abs/0907.4323) on perfect actions and [Dittrich, Kamiński and Steinhaus](https://arxiv.org/abs/1404.5288) on four-dimensional Regge Gaussian measures. This is a different fixed-boundary curved-mesh test.
