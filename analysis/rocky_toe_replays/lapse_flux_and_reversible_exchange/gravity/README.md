# Metric-sensitive lapse loops on nonuniform triangulated embeddings

This is a **kinematic embedding control**, not a spacetime action, Hamiltonian constraint construction, or W33 gravity derivation. It tests the local structure function of the normal-normal bracket, rather than optical focusing. See [Teitelboim's derivation relating constraint commutators and spacetime structure](https://doi.org/10.1016/0003-4916(73)90096-1). Run **OPENBLAS_NUM_THREADS=1 python replay.py** with NumPy and SciPy; printed JSON contains the numerical replay.

## Exact finite-stencil bracket

Place a triangular spatial patch in 2+1 Minkowski space. The parameter grid has unequal spacings in both directions and alternating diagonals. Average each incident triangle's affine gradient with its parameter-area weight to form sparse vertex stencils $D_{ia,j}$. The stencil differentiates a constant to zero and affine coordinate functions exactly. Individual embedded faces and each reconstructed vertex tangent plane are spacelike on the initial examples.

Define two reconstructed tangents $E_{ia}=\sum_jD_{ia,j}X_j$, intrinsic metric $g_{iab}=E_{ia}\cdot E_{ib}$, and future unit vertex normal $n_i$. A lapse $F$ defines the normal field $V_F(X)_i=F_i n_i(X)$. Differentiating $n_i\cdot n_i=-1$ and $n_i\cdot E_{ia}=0$ gives the exact identity

$$
 \delta n_i=-E_{ia}g_i^{ab}\sum_jD_{ib,j}(n_i\cdot\delta X_j).
$$

For an applied sequence $+M,+N,-M,-N$ the second-order displacement is $B=D V_N[V_M]-D V_M[V_N]$ with

$$
 B_i=E_{ia}g_i^{ab}c_{ib},\qquad
 c_{ib}=\sum_j D_{ib,j}(N_i M_j-M_i N_j)(-n_i\cdot n_j).
$$

This is exactly tangential in the reconstructed vertex frame, without a mesh limit. It has **both** the inverse metric and a finite-stencil relative-normal overlap. For smooth refinement the overlap tends to one among near vertices, recovering $g^{ab}(N\partial_b M-M\partial_b N)$ in the same ordering convention. The inverse metric is not the identity and cannot be inferred from incidence or lapse values alone.

## Finite maps and a metric-blind falsifier

Each supplied finite step is the implicit midpoint map $X'=X+\epsilon V_F((X+X')/2)$. The solves use small-step fixed-point iteration, with up/down reversal checked near machine precision. Four steps give the stated bracket at order $\epsilon^2$; closing the four-step sequence with its step-sign-reversed copy cancels the odd third-order term and gives residual $O(\epsilon^4)$ before division by $2\epsilon^2$. This does not assert exact tangential closure of the finite motion. Its higher-order normal residual is measured in the replay.

On 49/169/625 vertices and 72/288/1,152 triangles, the parameter-patch area ratios are 11.46/23.14/25.75. At the finest mesh and $\epsilon=.0008$, the paired-loop bracket error is 0.0000102269, compared with 0.653474 for replacing the intrinsic inverse metric and overlap by the reference-chart identity, or 0.00448509 for omitting only the normal overlaps. Scaled normal residual is $1.04615\cdot10^{-6}$. The finite-stencil bracket's interior error against the analytic continuum embedding is .07299, .02297, .008654 across the three meshes. This is refinement evidence, not an interval certificate.

A cleaner falsifier uses the same triangulation, lapse data, and *exactly the same vertex normals* on two flat embeddings: $X=(0,u,v)$ and $\widehat X=(0,2u,v/2)$. In the same fixed chart the x component of physical tangential displacement halves and the y component doubles. The metric-blind predictor on the stretched patch errs by 1.33990, whereas the actual normalized paired loop matches the exact bracket within $4.083\cdot10^{-7}$. This comparison rules out the supplied metric-blind predictor and, by identical input data, any predictor of chart displacement using only graph, chart, lapse and normals with no metric or tangent lengths. It does not disprove every possible estimator that includes additional embedding/transport information.

## Inverse calibration with two loops

On the curved patch use $N=1$ and $M$ equal to each of the two parameter coordinates. The two resulting chart drifts give a matrix $V$; let $C$ be the matrix of the corresponding overlap-corrected gradients. The identity gives $V=g^{-1}C$, suggesting the independent loop estimate $VC^{-1}$. The chart drift is read in the known basis $(E_1,E_2,n)$ without weighting by the target $g^{-1}$. On the $L=8$ mesh, local minimum determinant of $C$ is 1.00589, and the estimate matches the induced inverse metric within $1.264\cdot10^{-5}$; replacing $C$ by the identity misses by .0508862. This is a calibration conditional on a frame, known normal overlaps and two selectable lapses, not metric emergence from a bare graph.

A material next test is to replace the supplied embedding-derived normal maps by a candidate microscopic tick and ask whether independently extracted lapse generators reproduce **both** this structure function and consistent mixed normal/tangential brackets with matter. A numerical curvature spectrum or a loop that happens to be reversible cannot substitute for either check.
