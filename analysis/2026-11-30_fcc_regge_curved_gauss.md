# Curved FCC Gauss transport has an exact cubic path ambiguity

The [normal-polygon Gauss correction](2026-11-30_fcc_regge_normal_gauss.md) extends to a transport formula on a curved FCC slab, with a distinction between quantities that can be recovered independently of the path and quantities that require it. Projection to the intrinsic face rotation gives the same answer through the future and past sides. Composing the ambient transports first gives different rotations in a curved example. The difference reaches the squared-curvature term at cubic order.

## Local transport from the edge lengths

The spatial body diagonal lies in six spatial tetrahedra. Each has one incident four-simplex in the future primitive product cell and one in the past cell. The future simplices share the future far vertex as apex. The past simplices share the past minimal vertex. Adjacent spatial tetrahedra meet at a spacelike triangle. The two natural ambient paths between their frames cross the timelike tetrahedron formed from that triangle and the chosen apex.

Reconstruct each four-simplex from its ten signed squared lengths in its spatial tetrahedron's rest frame. Across an ambient face use the proper orthochronous Lorentz transformation \(U_\pm\) matching its three tangent vectors and the oriented unit normal. Independently, let \(L\) be the spatial rotation matching the two shared triangle tangents, lifted to preserve unit time. Both maps agree on the triangle, so \(B_\pm=U_\pm L^{-1}\) fixes its spatial tangent plane pointwise. Its two-dimensional normal space has signature \((-,+)\), and \(B_\pm\) is a pure boost. For the same reason \(U_+U_-^{-1}\) is a pure boost fixing the shared triangle in the target frame. Removing the minimal boost from \(U_\pm n\), with \(n\) the target unit time, therefore recovers the same \(L\) on both paths. These are local Lorentz frame statements, and the replay checks them for the actual perturbed FCC edge lengths. [Lorentzian Regge hinge angle geometry](https://perimeterinstitute.ca/personal/rsorkin/some.papers/163.lor.trig.pdf) · [Discrete Gauss–Codazzi transport](https://arxiv.org/abs/1709.08373)

## Order of projection around the edge

Compose the six intrinsic maps to obtain \(R\), and compose the six chosen ambient maps to obtain \(H\). Both stabilize the base body edge. In the orientation of the script the angle of \(R\) is minus the intrinsic Regge deficit. The exact product identity

\[
H=X R
\]

has \(X\) equal to the ordered product of the local boosts, conjugated by the intervening intrinsic rotations. The code independently accumulates this product using \(X_{j+1}=B_jL_j X_j L_j^{-1}\) and checks equality with \(HR^{-1}\). Since \(Xn=Hn\), the same minimal boost removes the time-axis motion from both. The remaining rotations in the plane normal to the body edge obey

\[
\theta_{\rm ambient}=\theta_{\rm extrinsic}+\theta_R
\]

on the branch connected to flatness. In the bent but ambient-flat control \(H=I\) on either side and the extrinsic part is the normal-polygon angle of the earlier flat calculation. In the curved length control the ordered future and past ambient polar rotations are \(0.27869\) and \(0.26905\) radians, while the intrinsic rotation is \(0.26926\) radians for both. Comparing normals around a curved fan therefore requires a transport prescription. The path-independent intrinsic angle is recovered by factoring out the boosts at each crossing before taking the product.

The difference of the ambient loops is also an ordered product of the six spacelike-triangle deficit boosts. If \(F_i=U_{+,i}U_{-,i}^{-1}\) is the boost across the two-sided loop for triangle \(i\), the accumulated loop difference satisfies \(D_{i+1}=F_iU_{-,i}D_iU_{-,i}^{-1}\). The code measures the triangle rapidities and verifies that \(D_6=H_+H_-^{-1}\). This ties the discrepancy to the curvature of the actual strip of four-simplices between the paths.

## The first path ambiguity in this fixture affects a cubic action

Keep the spatial lengths and past apex lengths flat. Perturb only four future apex squared lengths by \(\eta\) times the rational vector \((9/20,-8/25,7/25,-11/50)\), in the order far corner, minimal corner, first-axis corner, and opposite second–third face corner. In the upper half each simplex expresses the apex in its own spatial frame. With the spatial metric fixed, its first-order spatial motion \(y'_i\) follows from the three squared-length pairing equations. The first boost vectors are \(b_i=(y'_{i+1}-y'_i)/5\), so their sum vanishes. The second-order Wigner rotation comes from their ordered commutators:

\[
\theta_{\mathrm{future}}-\theta_{\mathrm{past}}
=\frac{\eta^2}{2}\sum_{i<j}\widehat e\cdot(b_i\times b_j)+O(\eta^3)
=\frac{7907\sqrt3}{2000000}\eta^2+O(\eta^3).
\]

The rational calculation gives the coefficient exactly after removing the unit edge norm. Three finite transports approach the coefficient as the step is reduced. This also explains why identifying two local transports that differ by a boost does not give a multiplicative quotient retaining the angle. Nonparallel boosts generate a rotation by their commutator. [Wigner rotation from Lorentz boosts](https://arxiv.org/abs/gr-qc/0501070)

Now also vary the spatial body-diagonal squared length by \(d\). Its linear intrinsic rotation is \(+\sqrt3\,d\), from the [previous spatial derivative](2026-11-30_fcc_regge_nyquist.md). The past path contains no dependence on \(\eta\), and the two paths agree at linear order. The coefficient of \(d\eta^2\) in \(\theta_{\mathrm{future}}^2-\theta_{\mathrm{past}}^2\) is therefore \(23721/10^6\). The replay measures the same coefficient using centered finite differences of the curved length data. A quadratic curvature term based on one path or the other can thus differ at cubic order even though its linear calibration is identical. An interacting completion still needs a geometric choice of ambient ribbon, a two-sided rule, or additional holonomy data, followed by its Ward-identity test. The calculation supplies the explicit difference such a prescription has to account for.

Replay with python analysis/toe_20261130_fcc_regge_curved_gauss.py.
