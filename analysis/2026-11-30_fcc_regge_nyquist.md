# The FCC Regge cell constraint is geometric, and its wave band has no uniform time-step bound

The local constraint that removed the extra scalar in the [Lorentzian FCC calculation](2026-11-30_fcc_lorentzian_regge.md) is exactly the variation of a spatial Regge deficit. It therefore has a nonlinear geometric definition near the flat cell. The constrained Lorentzian action still fails a separate test. Along one Brillouin-zone line a wave frequency diverges as the Nyquist character is approached. No positive time step in spatial lattice units stabilizes all momenta on that line.

## The compatibility row differentiates the internal Regge deficit

The primitive spatial parallelepiped has eight vertices and 19 edges in its six-tetrahedron Freudenthal triangulation. The body diagonal is the sole interior edge. At the flat FCC metric the vertex-to-squared-length map has rank 18. The six rigid motions account for its kernel, and a single stress row annihilates its image. Differentiating the sum of the six dihedral angles around the body diagonal gives

\[
\mathrm d\epsilon_{\rm body}=-\sqrt3\,C,
\]

where \(C_i=(z_j+z_k)/2,\ C_{ij}=-(1+z_k)/2,\ C_{123}=1\) are the existing translation coefficients. The factor uses the stated FCC primitive units and squared edge variations. In each tetrahedron the squared dihedral denominator is \(3\), so the derivative is exact over the rationals after removing \(1/\sqrt3\).

The interior deficit vanishes for every sufficiently small embedded deformation of the cell. Its derivative with respect to the body diagonal squared length is \(-\sqrt3\ne0\), so the implicit function theorem determines that length smoothly from the other 18. The embedded length map already has rank 18. Its local image therefore fills the zero-deficit hypersurface near the flat point, up to rigid motions. This supplies a nonlinear single-cell metric compatibility constraint. Neighboring cells can still have curvature along their shared skeleton.

The rank also fixes the linear constraint uniquely up to scale among single-cell conditions that vanish on all embedded lengths and have a nonzero derivative. At the flat solution the unconstrained action is stationary and the constraint multiplier vanishes. Changing the higher-order terms of such a constraint therefore gives the same restricted quadratic action. A repair of the wave instability has to change another part of the linearized construction.

The distinction between the nonlinear deficit and its derivative matters even for an exactly flat embedding. Moving only the far corner by \(h\) times a primitive spatial vector leaves the six tetrahedra embedded. Applying the linear row to its full squared-length change returns \(-h^2\). A nonlinear evolution would have to use the deficit itself or an equivalent nonlinear elimination. In a three-dimensional Regge action the internal edge variation would impose this deficit equation. Here the zero-deficit condition is a geometric choice on each spatial cell, with preservation by the four-dimensional equations and selection by the substrate still to be established. [Regge at the linear elasticity complex](https://arxiv.org/abs/1106.4266) · [Distributional meaning of Regge curvature](https://academic.oup.com/imajna/article/44/5/2698/7502804)

## Exact dispersion through the Brillouin-zone boundary

Choose spatial characters \((1,z,z^{-1})\) with \(z=e^{ik}\) and \(c=\cos k\). Fix the time edge, the second and third primitive spatial edges, and the first–second spatial face diagonal. This gauge slice is valid for \(t\ne1\), \(z\ne1\), where \(t\) is the temporal multiplier. Use the compatibility row to eliminate the body diagonal. Its coefficient is one, so the elimination stays regular at \(z=-1\). Starting from the exact four-dimensional Regge Hessian, the remaining \(10\times10\) matrix polynomial has the determinant

\[
\det(tH_{\mathrm{red}})
=-\frac{27\,t^9(t-1)^2(1-c)^3}{2048u^8}\,
P_c\!\left(\frac{2-t-t^{-1}}{u}\right),\qquad u=\tau^2,
\]

\[
P_c(\lambda)=(1+c)^2\lambda^2
-4(1-c)(4c^2-5c+9)\lambda
+16(1-c)^2(5-c).
\]

This identity is verified over the rational function field of the time spacing and the two characters. Its discriminant is \(16(1-c)^4(16c^2-4c+61)\), and both \(\lambda\) roots are positive for \(-1<c<1\). For a physical root to lie on the unit circle the leapfrog relation \(t+t^{-1}=2-u\lambda\) requires \(0\le u\lambda\le4\).

For \(k\) near zero, \(\lambda_\pm=2k^2+(11\pm3\sqrt{73})k^4/24+O(k^6)\). The common leading term is the continuum value from the inverse FCC metric on primitive phases \((0,k,-k)\). The first lattice corrections already split the two branches.

As \(c\) tends to \(-1\), the smaller root approaches \(8/3\), while the larger root is asymptotic to \(144/(1+c)^2\). In terms of \(\delta=\pi-|k|\), the large root grows as \(576/\delta^4\). The determinant drops to first degree in \(\lambda\) exactly at \(z=-1\), leaving just one finite branch there. Thus arbitrarily close to that point the growing multiplier is unavoidable for any fixed \(\tau>0\). This is an exact obstruction to a resolution-independent Courant bound for the constrained update. Similar care with symbols is needed for time stability of other discrete gravity equations. [Finite difference stability for Einstein evolution](https://pure.mpg.de/rest/items/item_150536_2/component/file_150534/content?download=true)

On even periodic sides \(N\), the character one step short of Nyquist gives the necessary time-step bound \(\tau\lesssim \pi^2/(3N^2)\) in spatial lattice units. This is an asymptotic upper bound from one line. An independent numerical \(12^3\) grid control excludes the origin and tests a fourth temporal sample against the determinant polynomial fitted from three samples. At \(\tau=1/8\) it finds 112 off-unit-circle characters and nine near a degree drop. The scan illustrates the exact obstruction and does not certify the remaining Brillouin zone.

The scalar removed by spatial-cell closure and the wave branch that loses its highest temporal coefficient are distinct defects. The latter shows why success at selected wave vectors cannot establish a common stable evolution. An implicit integrator, a different choice of spatial cells, or a changed kinetic operator would each have to address the missing finite branch at Nyquist and check the full energy signs. These calculations concern the supplied Regge action with its added spatial deficit equation.

Replay with python analysis/toe_20261130_fcc_regge_nyquist.py.
