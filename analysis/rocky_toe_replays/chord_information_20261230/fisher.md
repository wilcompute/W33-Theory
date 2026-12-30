# Chord-record Fisher metric and the reciprocal isotropy obstruction

Continuation of parallel Life 0.71 pointer.py, flow.py and dual.py.
Use the rank-two rho_n comparison in midpoint.md. The binary
probability p=(1+n·m)/2 supplies a local precision metric.
For tangent dn (n·dn=0), the Fisher form of the comparison is

    (dp)^2/[p(1-p)] = (v_nm·dn)^2,
    v_nm=(m-(n·m)n)/sqrt(1-(n·m)^2).

Thus each comparison supplies one unit rank-one directional projector.
On the geodesic tangent toward m it saturates the pointer's quantum
Fisher information, which is the unit round-sphere metric because
squared Uhlmann fidelity is cos²(ell/2). No exchange rate, physical
metric normalization, or gravitational constant is yet selected.
Independent comparison attempts with nonnegative frequencies w_ij
sum their Fisher information. Local isotropy normalized to the unit
metric requires at each vertex i

    sum_j w_ij v_ij v_ij^T = I_3.

Reciprocal exchange additionally demands the *same* w_ij=w_ji
at both ends. This is a global linear feasibility condition, not
automatic from local isotropy. On the regular 600-cell the twelve
nearest tangent directions are isotropic by vertex symmetry; exactly
w=1/4 yields I in 3 dimensions. In general the existence of
local positive normalized weights does not imply reciprocal ones.

The verifier constructs actual 600-cell vertices and spherical
convex-hull neighbors; five random hulls and three perturbed 600-cell
hulls. It minimizes the maximum coordinate residual of the symmetric
3-by-3 moment constraints by LP, separately and jointly. At
perturbation .001, .01 and .05 all 120 vertices are each locally
feasible, but the optimal global reciprocal maximum residual is
.000263386, .003629041 and .021386446. A near-regular graph
therefore can possess every local normalized Fisher frame and yet
fail to support a globally reciprocal precision schedule.
A positive dual lower-bound witness checks the numerical optimum
(after adding a small trace-direction margin and normalizing).
These are floating LP certificates for explicitly generated
geometries, not interval-certified exact algebraic feasibility
claims; the regular case follows from symmetry. The coordinate
residual depends on tangent bases, but zero feasibility does not.
512 directional finite differences verify the actual binary Fisher
formula at ~1e-10 error. No claim that this Fisher normalization
is required by nature: it is an additional precise falsifier if
one proposes unit isotropic information transfer per reciprocal
exchange count. A repair could allow varying vertex masses,
anisotropic response, additional links, or nonreciprocal scheduling;
all have distinct physical consequences.
