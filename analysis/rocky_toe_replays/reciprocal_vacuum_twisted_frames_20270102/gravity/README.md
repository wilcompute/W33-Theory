# Closed face records, twisted coframes and a nonlinear geometric shift obstruction

This pass continues the actual Whitney flux-current test in the preceding `reciprocal_dimer_memory_20270102/gravity` packet. Arbitrary finite compensating matrices could conceal the obstruction by indiscriminately gauging field directions. Instead we enlarge actual geometry from globally integrable vertex coordinates to genuine tetrahedral coframes determined by their oriented area vectors. We distinguish **area closure**, **shared oriented area vectors**, **metric shape matching**, **integrable vertex displacements**, and **physical nonlinear curvature**. A new exact scalar-graph construction realizes the nonvertex compatible coframes, while exposing why they do not provide linearized gravity. A separate nonlinear bracket calculation then tests natural averaged geometric shift fields rather than imposing an arbitrary constraint algebra.

The distinction between area and shape matching is standard in [Freidel and Speziale, Twisted geometries](https://arxiv.org/abs/1001.2748) and [Dittrich and Speziale, Area-angle variables](https://arxiv.org/abs/0802.0864). Our common-frame *oriented vector* requirement is more restrictive than usual area matching alone. The rank decomposition, Whitney-specific current audit, exact scalar graph lift and volume-preserving finite bracket obstruction below are separate project-specific results; we are not identifying them with the full loop-gravity phase space.

## 1. Every closed area-vector perturbation determines a cell coframe

On a nondegenerate embedded tetrahedral triangulation of a ball let D be triangle-edge incidence and C tetrahedron-triangle incidence. Every Cartesian component of a closed area-vector variation belongs to im(D)=ker(C) by contractibility. With V vertices and E edges, this provides 3N independent directions, N=E−V+1. On any tetra take three independent reference face vectors A_f. A variation dA defines a unique linear map J_c such that dA_f=J_c A_f; closure guarantees consistency on the fourth face. The corresponding infinitesimal coframe L_c is uniquely

    J_c=(tr L_c) I−L_c^T,
    L_c=(tr J_c) I/2−J_c^T.

For two adjacent tets c,d sharing f, let W=L_c−L_d and n be the oriented face-vector normal. Since J_c n=J_d n, W^T n=(tr W)n. Thus W maps the tangent plane into itself and its tangent trace vanishes. In any two-coordinate tangent basis U the induced matrix is a member of sl(2,R). Its symmetric metric variation is

    δg_f = U^T(W+W^T)U,

with trace zero relative to g_f=U^T U, and its remaining antisymmetric component is a local in-plane twist. This is a geometric identification, not an unconstrained linear matter-space compensation.

If all full tangential jumps vanish, edge-vector variations agree from every incident tetra, and sum to zero around each triangle. On a ball they integrate to global vertex velocities. Therefore full jump rank = 3(E−V+1)−(3V−3). For m strictly interior 1→4 subdivisions starting at one tetra, E=6+4m, V=4+m, giving exactly **6m** independent frame defects beyond global vertex shifts.

### Complete linear shape-matching theorem

Suppose only the symmetric metric jumps vanish. Then every remaining tangential jump is a rotation of the tangent plane: W x = ω_f × x for x tangent, with ω_f parallel to n_f, oriented from one cell to the next. Around each interior edge, sum these oriented jumps acting on the fixed nonzero edge e. It telescopes to zero, so (sum ω_f)×e=0. Each face normal is perpendicular to e, hence sum ω_f=0. On the dual graph with the dual faces attached these cycles generate all cycle relations for a triangulation of a ball (equivalently the interior dual cell complex is simply connected). Thus ω_f=r_c−r_d for cell vectors r. Removing the skew map x→r_c×x makes all edge variations globally integrable. Further, r_c−r_d is normal to each shared face, i.e. r has continuous tangential components. Integrate r along each edge to a single scalar edge cochain; it is closed because r is constant in every cell. Exactness on the ball gives a continuous PL scalar φ with r_c=∇φ|_c.

Consequently **every linear area-vector variation satisfying full metric shape matching is the sum of a vertex variation and the skew-gradient variation from a single PL scalar**. Conversely each such sum is compatible. The scalar-gradient map has rank V−1, and its intersection with the vertex variations consists exactly of the three constant axial rotations (if its jumps vanish then r is constant on the connected dual graph). The total shape-matched dimension is

    (3V−3)+(V−1)−3 = 4V−7.

This proves a geometric shear mismatch rank 3E−7V+10, and precisely V−4 residual nonvertex shape-matched directions. For nested insertions the shear rank is **5m** and the residual dimension is **m**. Importantly skew gradients have zero linear metric variation. Thus every compatible infinitesimal metric variation is already an ordinary embedded vertex displacement. There is no extra linearized curved metric or physical spin-2 direction about flat space in this common-oriented-area-frame ansatz. This is not a theorem about all Regge gravity: independent transported frame normals that need not match as ordinary vectors may evade it.

### Actual Whitney local energy currents

The preceding Whitney bracket gives δA= D B (T_j K_i−T_i K_j) Q R for the three constant-curl probes. It has exact closed areas. Reconstruct L_c by the formula above and calculate actual face metric jumps. Exact rational controls:

| geometry | full defect rank | shear rank | current rank in full defect | current rank in shear | current pairs violating shape |
|---|---:|---:|---:|---:|---:|
| centroid 1→4 | 6 | 5 | 5 | 5 | 6/6 |
| offcenter 1→4 | 6 | 5 | 6 | 5 | 6/6 |
| asymmetric 1→4 | 6 | 5 | 6 | 5 | 6/6 |
| two nested 1→4 | 12 | 10 | 12 | 10 | 21/21 |
| three nested | 18 | 15 | — | — | — |
| four nested | 24 | 20 | — | — | — |
| triangular bipyramid (2 tets) | 3 | 2 | 1 | 1 | 1/1 |
| same bipyramid (3 tets) | 6 | 5 | 2 | 2 | 3/3 |

For example centroid first bracket δg_00 on oriented face (2,3,4) equals 422452/25921. Because metric strain is invariant under spatial frame rotations, this is a stronger obstruction than the previous vertex-shift nonmembership: a rotational frame connection alone cannot repair even that one current. It would need actual metric-changing gravitational terms or different local energy. Generic offcenter currents span the entire six-dimensional nonvertex space in this test; after two insertions they span all twelve.

There is a natural nonnegative local mismatch cost without choosing artificial component weights:

    V_f=tr(g_c^{-1}g_d)−2 ≥ 0,

where g_c,g_d are the shared-face metrics. Their determinants agree because the actual oriented face areas agree. Their relative eigenvalues are positive reciprocal numbers, so the inequality is exact, with equality iff shapes match. Its quadratic Taylor term is tr[(g_f^{-1}δg_f)^2]/2. Summing these invariant quadratic forms has exactly rank 5m on nested meshes, verified rationally. It penalizes the shear defects but leaves the m compatible residual twists (and vertex shifts) flat at quadratic order. A positive local penalty is not a first-class constraint and does not create precisely two physical tensor modes.

## 2. Exact nonlinear scalar graph lift: finite compatible twists generate actual Regge curvature

The shape-matched infinitesimal scalar is not simply a gauge artifact at finite amplitude. On any tetrahedral triangulation of an embedded region, choose one continuous vertex scalar φ. On each tetra let r_c=∇φ|_c and set

    C_c = I−[r_c]_×,
    F_c = sqrt(det C_c) C_c^{-T}.

Here [r]_×x=r×x. C_c is the exact cofactor of F_c and det C_c=1+|r_c|²>0 for all real φ. For a common face area vector a, the jump of r is normal to that face, so C_c a=C_d a. Every face has a single global oriented area vector, and each tetra closes exactly. The actual intrinsic metric is

    g_c=F_c^T F_c=det(C_c) C_c^{-1} C_c^{-T}=I+r_c r_c^T.

Thus every edge satisfies **l'_{ab}²=l_{ab}²+(φ_b−φ_a)²** and every shared face metric matches exactly. It is the induced graph metric of a genuine hypersurface in R^4. For φ=0 on boundary vertices all boundary lengths AND oriented area vectors remain unchanged. This integrates all residual scalar tangent modes of section 1 into an actual nonlinear curved geometry without adding unrelated matrix coordinates. The rank tests also verify zero quadratic compatibility obstruction for all independent and mixed scalar directions up to four nested insertions.

For a regular tetra with original vertex positions (±1,±1,±1) of positive sign product and inserted centroid 0, choose outer φ=0 and center φ=λ. All six original edges have squared length 8; the four radial squared lengths are 3+λ². The local metric has two unit eigenvalues and one 1+3λ² eigenvalue. Writing u=λ², every radial dihedral angle is

    θ_r=arccos((u−1)/(2+2u)),
    ε_r=2π−3θ_r =2√3 λ²+O(λ⁴),

with positive deficit for any λ≠0. Volume ratio is sqrt(1+3λ²). At λ=1, each curvature deficit is π/2 and total volume doubles; the boundary geometry is unchanged. Thus this twist is not a coordinate relabeling. Its linear metric variation vanishes at λ=0 but the quadratic curvature is nonzero. At general nested geometries we verify the cofactor, every edge and shared-face metric and closure exactly through 13 tets and four independent nonzero heights. The finite deficits themselves are computed from actual embedded 4D coordinates and standard dihedral geometry numerically.

This is a scalar embedding sector, not an unrestricted spin-two medium. A positive kinetic energy for φ could be supplied, but neither its form nor coupling is derived by the cofactor identity.

## 3. Curvature from twist, yet no quadratic curvature action

A further distinction arises when one uses the geometrically appropriate variational Regge action with boundary term (normalization omitted):

    S=Σ_interior l_e ε_e+Σ_boundary l_e ψ_e,
    ψ_e=π−sum incident dihedral angles.

The [Hartle-Sorkin boundary terms](https://web.physics.ucsb.edu/~quniverse/papers/boundary_terms_regge84-wSorkin.pdf) and Schläfli identity remove the angle variations in dS. On a fixed-boundary graph-height path λφ, each l_e−l_e(0)=O(λ²), while ε_e=O(λ²) because the base is flat. Consequently

    dS/dλ=Σ_interior ε_e dl_e/dλ=O(λ³),
    S(λ)−S(0)=O(λ⁴).

This is an all-mesh analytic consequence for nondegenerate fixed-boundary graph paths. It is crucial not to infer quadratic propagating gravitational energy from local curvature of order λ². The boundary term cancels the naive quadratic contribution.

For regular example, boundary exterior angle is ψ_e=π−2 arccos(sqrt(2/[3(1+u)])). Hence

    S(u)=4 sqrt(3+u) ε_r(u)+12 sqrt(2) ψ_e(u),
    dS/du=2 ε_r(u)/sqrt(3+u),
    S(u)−S(0)=2u²+O(u³)=2λ⁴+O(λ⁶).

The symbolic derivative and coefficient are checked. At λ=.001, numerical ΔS/λ⁴=1.999998000002375. Across five geometry cases and five amplitudes, 60-digit arithmetic independently differentiates the full Regge action and compares its derivative to the hinge formula (max errors below 2e−63). This computes a *spatial* curvature functional, not the full Lorentzian Einstein action or a gravitational time evolution. It shows the inadequacy of this scalar sector for a harmonic graviton without additional variables.

## 4. Nonlinear tangent shifts: finite Frobenius failure and exact overgauge count

The graph hypersurface supplies a natural geometric notion of normal and tangent in the continuum. In a finite PL curved complex however the incident-cell normals n_c=(-r_c,1) at an interior vertex need not agree. There is no nonzero vector normal to all incident tetra tangent planes unless their gradients are all identical (normal spaces are distinct lines). Every curved vertex tested fails this common-normal test; affine controls have a common normal.

Consider the natural volume-weighted average of the actual facet normals, expressed through their graph slope R_v,

    R_v = (Σ_{c∋v} Vol_c r_c)/(Σ_{c∋v} Vol_c).
    T_(v,a) = ∂/∂x_(v,a) + R_{v,a} ∂/∂φ_v.

These are actual motions in the tangent plane of the averaged normal, not arbitrary transformations of matter. We hold the outer tetra fixed; x and φ of each of m interior vertices are independent embedding coordinates. The canonical generator is T·P. For any two such vector fields, their Lie bracket has zero horizontal x component since each horizontal coefficient is constant. If a bracket is nonzero it is purely vertical, and cannot lie in the span of the 3m tangent fields (unless zero). The associated canonical Poisson bracket of momentum-linear generators has the same rank and possible sign reversal.

A conserved functional reveals exactly how much adding these brackets as constraints would overgauge:

    I = ∫_base φ dx = Σ_c Vol_c Σ_{v∈c}φ_v/4,
    w_v=Σ_{c∋v}Vol_c/4 >0,
    dI = Σ_v w_v(dφ_v−R_v·dx_v)   [fixed boundary].

The latter follows by varying the PL graph at fixed base point: δφ(x)=Σ λ_v(x)(δφ_v−r_c·δx_v), and the tetra integrals of the barycentric hats are Vol_c/4. So every T preserves I and every bracket does also. The bracket between distinct v,w has support at only those two vertices, hence if nonzero it is proportional to w_w e_v−w_v e_w. A same-vertex bracket must vanish because it has support at one vertex and preserves I. Define the active graph of interior vertices to include edge vw iff any of their nine ordered axis combinations has a nonzero bracket. After invertible diagonal rescaling the vertical bracket span is exactly the standard edge-difference span. Thus for any such graph

    rank(vertical brackets) = m−number_of_active_components.

This is a finite exact all-size theorem for the chosen averaged normals. Rational tests of successive refinements give:

| interior m | curved nonclosing pairs | vertical rank | tangent + bracket rank | affine nonclosing pairs |
|---:|---:|---:|---:|---:|
|1|0|0|3|0|
|2|9|1|7|0|
|3|12|2|11|0|
|4|15|3|15|0|

At m=2, [T_(4,x),T_(5,x)] has vertical components (88/243,−20/27), with exact volume weights annihilating the pair. At all tested curved depths 2–4 the active graph is connected, so the first bracket closure already spans the entire level set tangent ker dI (dimension 4m−1). Rank remains maximal in an open neighborhood. If one imposed all these momentum-linear generators as first-class gauge constraints, this would leave only one local embedding canonical pair, destroying independent scalar curvature degrees from the refinement. It is not a physical shift algebra with independent metric dynamics.

This provides a concrete nonlinear obstruction distinct from the previous matter-current ideal: **even actual averaged tangent shifts of compatible curved PL geometry do not close into tangent shifts**. The failure is not present at affine graphs. Different discrete transport definitions or independent metric/coframe/frame-connection variables may avoid it. In particular our theorem neither rules out continuum diffeomorphism symmetry nor establishes a general no-go for discrete gravity.

## Replay and scope

Run each of these independent Python bodies; they write adjacent JSON:

* `frame_jump.py` (SymPy, NumPy) exact rational Whitney-derived current/shear witnesses, scalar-gradient decomposition, positive mismatch Hessian rank, second-order integrability, nested and 2↔3 bipyramid controls. `whitney_reference.py` supplies the prior local integral routine only.
* `twist_graph.py` (SymPy, NumPy) exact nonlinear cofactor and geometry checks, double-precision finite deficits. Nine geometries/amplitudes.
* `regge_soft.py` (SymPy, mpmath) exact symbolic regular action and 60-digit variational Schläfli controls.
* `frame_brackets.py` (SymPy) exact nonlinear tangent Lie bracket, common-normal test, integrated-height conservation and weighted active-graph rank. Eight curved/affine cases.

No fitted gravity coupling, quantum continuum limit, universal metric stress-energy coupling, exact nonlinear physical normal-constraint algebra or positive linear spin-two dynamics is claimed. The important advance is the exact mathematical identification of what extra nonvertex coframe directions actually mean, which nonlinear geometry they can produce, and why the most immediate use of them as first-class shifts fails.
