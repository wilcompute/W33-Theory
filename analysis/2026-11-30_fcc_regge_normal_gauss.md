# An FCC normal-displacement obstruction and its discrete Gauss correction

The [FCC body-diagonal deficit constraint](2026-11-30_fcc_regge_nyquist.md) has a geometric nonlinear definition on a spatial cell. It does not preserve the flat spacetime vertex-displacement orbit once vertex shifts can bend the slice in time. A finite flat embedding gives an explicit counterexample at second order. The missing term is the signed hyperbolic area of the cell's timelike normal polygon. Subtracting that area gives an exact flat-embedding test and a candidate geometric completion of the constraint.

## Normal gauge shifts on flat spacetime generate intrinsic deficit

Keep the FCC spatial corner positions and send each corner \(v\) to \((hf_v,Pv)\) in Minkowski spacetime, where \(P\) is the FCC primitive frame. For sufficiently small \(h\) this gives a spacelike six-tetrahedron cell. It extends to a displaced, still flat four-dimensional Regge embedding by keeping nearby time layers fixed and applying sufficiently small vertex shifts. The change in spatial squared edge lengths is exactly

\[
\delta s_{vw}=-h^2(f_w-f_v)^2 .
\]

Use the exact intrinsic deficit derivative \(\mathrm d\epsilon_{\rm body}=-\sqrt3\,C\) from the previous calculation. Taylor expansion gives

\[
\epsilon_{\rm body}=\sqrt3\,h^2\,Q(f)+O(h^4),
\qquad Q(f)=\sum_{v,w} C_{vw}(f_w-f_v)^2 ,
\]

where the sum uses the oriented cell edge stencil once per edge. The symbolic \(8\times8\) height form has eigenvalues \(2,1,1,-2,0,0,0,0\). Its kernel is precisely the affine height functions. For \(f=Ui j+Vi k+Wj k+Tijk\) on corner coordinates \((i,j,k)\in\{0,1\}^3\), the affine part is immaterial and

\[
Q=-T^2/2-T(U+V+W)-UV-UW-VW .
\]

A height at just the far corner yields \(\epsilon_{\rm body}=-\sqrt3\,h^2/2+O(h^4)\). On an even spatial torus the checkerboard height \(f_v=(-1)^{v_1+v_2+v_3}\) gives \(Q=16\) in every primitive cell. More generally the summed quadratic form has Fourier multiplier \(2\operatorname{Re}\prod_i(1-z_i)\) for \(|z_i|=1\). Thus the defect survives periodic summation. Any smooth constraint depending only on the intrinsic edge lengths with differential proportional to \(C\) has this second-order normal variation. Its higher intrinsic derivatives contribute only at fourth or higher order along the same displacement. This is a local obstruction to extending the linear normal gauge directions using an intrinsic-only constraint. The repo's earlier Lorentzian four-simplex calculation checks flatness of the spacetime hinges under an ambient displacement. Here the nonzero deficit is on the induced spatial slice. [Nonlinear Regge displacement and pseudo-constraints](https://arxiv.org/abs/0912.1817) · [Repo Lorentzian hinge control](toe_20261104_lorentzian_four_simplex_deficit_branch_falsifier.py)

## A geometric correction from the normal polygon

For a flat embedded fan around the spacelike body edge \(e\), each incident spacelike tetrahedron has a future unit timelike normal \(n_i\) lying in the Lorentzian space \(e^\perp\). The normals, ordered around the hinge, form a geodesic polygon on the unit hyperboloid \(H^2\subset e^\perp\). At the shared face between two tetrahedra the transverse ray lies in both tangent planes. The minimal boost between the normals fixes that ray and acts on the tangent planes by hyperbolic parallel transport. This agrees with the intrinsic isometry that glues the two transverse sectors. The product of the gluing maps gives the rotation by the intrinsic deficit. The hyperbolic parallel transport around the closed normal polygon gives its signed area, with the sign fixed by the fan orientation. Thus in a neighborhood of the flat fan

\[
\epsilon_{\rm body}=\Omega(n_1,\ldots,n_6)
\]

for flat ambient geometry, with the rotation lifted continuously from zero. The signed-area formulation also accommodates a folded or self-intersecting polygon through an oriented triangle sum. The replay computes each triangle using a Lorentzian Gram identity for its half-area and checks the equality against a separate intrinsic dihedral-angle calculation. [Hyperbolic parallel transport and the Wigner rotation](https://arxiv.org/abs/gr-qc/0501070) · [Oriented hyperbolic triangle area](https://arxiv.org/abs/1307.2567) · [Discrete Gauss–Codazzi in Regge geometry](https://arxiv.org/abs/1709.08373)

At leading order the normal polygon is the polygon of piecewise-affine height gradients projected perpendicular to \(e\). The symbolic determinant sum proves that its area is \(\sqrt3\,h^2 Q(f)\) for arbitrary corner heights. The numerical replay checks finite displacements, 20 generic embedded fans with both spatial and temporal vertex shifts, and a common finite Lorentz boost. The intrinsic deficit and the independent area calculation agree within \(5\times10^{-15}\) in these tests.

The candidate constraint is \(\epsilon_{\rm body}-\Omega=0\) on this flat sector. The area begins at quadratic order in the normal perturbations. It therefore gives the same linear constraint and preserves the [linear pole tests with the curvature kinetic correction](2026-11-30_fcc_regge_curvature_kinetic.md). For a purely normal shift above a fixed flat reference layer the signed vertical edge lengths \(s_v^{\rm time}=-(\tau+hf_v)^2\) recover the heights exactly as \(\sqrt{-s_v^{\rm time}}-\tau\). The replay verifies this edge-only reconstruction on the anchored flat family.

At quadratic order the area correction can also be computed from the edge lengths without anchoring either layer. Use the 19 spatial edge variations on the upper cell and the eight existing time-carrying edges from the lower cell's minimal corner to every upper corner. Solve the upper spatial length equations for tangential vertex shifts, modulo a rigid motion. For the bridge to an upper corner \(v\), subtract its predicted tangential change \(2v^Tg_{\rm s}\widehat u_v\) from the observed squared-length shift, then divide by \(-2\tau\). The result \(\widehat f_v\) differs from the true upper time shift by an affine function of \(v\). The ambiguity includes the lower anchor motion and the choice of upper rigid motion. Since the height form annihilates affine functions, \(\sqrt3\,Q(\widehat f)\) is the exact quadratic correction on arbitrary flat infinitesimal vertex displacements of both layers. The replay verifies this operator identity over the rationals. This specifies a local length-only counterterm to the necessary order. Different extensions away from the flat displacement subspace remain possible. An exact unanchored curved construction still needs spacetime transport of the normals.

## Consequence for the curvature kinetic term

If the [curvature kinetic square](2026-11-30_fcc_regge_curvature_kinetic.md) is extended by replacing each linearized spatial deficit with its full intrinsic value alone, it changes on a bent flat spacetime orbit. Between a flat layer and the one-corner bent layer the contribution of the unweighted body deficit to \((\Delta_t\epsilon)^2\) is \(3h^4/4+O(h^6)\). The positive square survives even though the ambient Regge curvature stays zero.

For the flat body-edge fan the Gauss-subtracted square removes this contribution. Expanding that square gives a cubic cross term proportional to \(-2(\Delta_t\epsilon^{(1)})(\Delta_t\Omega^{(2)})\). A targeted mixed test varies the intrinsic body diagonal squared length independently by \(d\), while holding the flat normal reference fixed. The deficit starts with \(-\sqrt3\,d-\sqrt3\,h^2/2\), so the intrinsic square contains \(3dh^2\). Subtracting the normal area makes that coefficient zero. Centered finite differences approach \(3\) and \(0\) respectively, with final values \(3.00013\) and \(5.46\times10^{-5}\). This fixes one interaction in the anchored test. A general four-dimensional action still needs a covariant prescription for comparing normals through curved spacetime, a cubic Ward-identity check, and an interacting constraint analysis.

Replay with python analysis/toe_20261130_fcc_regge_normal_gauss.py.
