# Quantum gluing with Lorentzian normals, curvature phases, and magnetic levels

The [positive-type test for FCC holonomies](2026-11-30_fcc_quantum_transport.md) rules out every nonconstant smooth central scalar weight on the edge-normal Lorentz group. Carrying the normal as part of the boundary data gives a different construction. Its charged kernels are Lorentz covariant and glue exactly. Their phase reproduces the [FCC Gauss normal polygon](2026-11-30_fcc_regge_normal_gauss.md). Their modulus supplies attenuation required by positivity. A magnetic Laplacian gives these kernels a Hamiltonian interpretation.

## A positive kernel on normal and rotation data

A future unit time normal in the Lorentzian complement of a spatial edge lies in \(H^2\). Use the disk coordinate \(z\), invariant measure \(\mathrm d\mu=4\,\mathrm d^2z/(1-|z|^2)^2\), and compact frame angle \(\chi\). For a positive integer charge \(m\), define the normalized overlap

\[
k_m(z,w)=\left[\frac{\sqrt{(1-|z|^2)(1-|w|^2)}}{1-\bar z w}\right]^{2m},
\quad k_{-m}=\overline{k_m},\qquad
P_m(z,w)=\frac{2|m|-1}{4\pi}\,k_m(z,w).
\]

These are the disk coherent-state kernels of the discrete series. Their positive Gram expansion is the binomial series in \(\bar z w\). Under a Lorentz Möbius transformation \(g\), set \(j_g(z)=\bar b z+\bar a\) in the \(SU(1,1)\) lift. The overlap acquires the phase \(2m[\arg j_g(w)-\arg j_g(z)]\). Transform the frame angles by \(\chi\mapsto\chi-2\arg j_g(z)\) and that phase cancels in \(e^{im(\psi-\chi)}P_m(z,w)\). The ambiguity of the double cover changes the frame by a full turn. This implements simultaneous Lorentz covariance without using a scalar class function of the full ambient holonomy. [Disk coherent states and the discrete series](https://arxiv.org/abs/1810.10399) · [Coherent-state identity and analytic representation](https://arxiv.org/abs/quant-ph/9607022)

The charged gluing law is exact:

\[
\int_{H^2}P_m(z,u)P_m(u,w)\,\mathrm d\mu(u)=P_m(z,w).
\]

Indeed angular orthogonality pairs equal powers and the radial monomial norm is \(4\pi\,\mathrm B(n+1,2|m|-1)\). This gives the stated normalization. For the neutral charge, take the scalar hyperbolic heat kernel \(p_t(d)\), which has the diffusion semigroup law. A single positive boundary operator on the combined data has kernel

\[
\mathcal T_t((z,\chi),(w,\psi))
=p_t(d(z,w))
+\sum_{m\ne0}e^{-t(|m|+m^2/2)}
           e^{im(\psi-\chi)}P_m(z,w).
\]

Fourier orthogonality in the intermediate angle reduces gluing to the scalar heat law and the charged projections. Thus \(\mathcal T_t\mathcal T_s=\mathcal T_{t+s}\) on the chosen sector, and the kernel is real by summing conjugate charges. Its zero-time limit is the orthogonal projection onto all neutral states and the charged coherent subspaces. The full magnetic heat operator before projection also contains higher normal excitations. Positivity holds for this boundary system. A reflection-positive measure on all interacting Regge lengths would require coupling this operator to the bulk geometry. The replay checks the scalar heat convolution, five charged gluing integrals, and a finite Lorentz change of frame. [Hyperbolic heat kernel](https://www.ams.org/journals/proc/2018-146-04/S0002-9939-2018-13952-0/S0002-9939-2018-13952-0.pdf)

## A curvature phase carries a modulus cost

For a closed polygon of normals, the phase of \(\prod_i k_m(z_i,z_{i+1})\) is \(m\Omega\), where \(\Omega\) is the signed hyperbolic area. Its modulus is

\[
\left|\prod_i k_m(z_i,z_{i+1})\right|=e^{-|m|\Gamma},\qquad
\Gamma=2\sum_i\log\cosh(d_i/2).
\]

The phase follows by summing oriented disk triangle phases. The code computes the same area independently from the spacelike dihedral angles of the actual six-tetrahedron FCC fan embedded in Minkowski space. At 20 finite fans the phase and modulus agree with the geometric formulas to \(1.1\times10^{-14}\). The parallel exact tetrahedral Bianchi check concerns the ordered ambient group product. That identity would constrain a construction that couples these boundary kernels across several hinges. [Geometric phase of coherent states](https://arxiv.org/abs/math/0408233) · [Parallel Bianchi control](2026-11-30_topological_flavor_rotor_gap_Bianchi_contours.md)

The modulus matters. A normalized Hermitian Gram kernel with all diagonal entries one and all pairwise moduli one has parallel feature vectors. Its phase around every triangle must vanish. More explicitly, a three-normal Gram determinant with equal off-diagonal modulus \(r\) and triangle phase \(\phi\) is \(1-3r^2+2r^3\cos\phi\). With \(r=1\) this equals \(2(\cos\phi-1)\), which is negative for nonzero phase modulo a full turn. The phase-only replacement in the FCC controls gives a minimum Gram eigenvalue near \(-0.045\). For small phases the equal-modulus condition requires \(1-r\) to be at least \(|\phi|/\sqrt3\) at leading order. Small equilateral coherent-state triangles attain this leading value. For a regular \(N\)-gon the coherent attenuation per unit absolute deficit tends to \(|m|\tan(\pi/N)\); the replay checks triangles and six-sided polygons.

## Rough normals retain a linear-in-charge energy

On a fixed geodesic loop, subdividing every edge into \(n\) equal pieces keeps the phase but sends \(\Gamma\) to zero as \(1/n\). This is a fixed-path product. Gluing integrates intermediate states and preserves the kernel through its projection law. A path with quadratic variation behaves differently. For an isotropic normal walk with tangent variance \(2D\,\Delta t\) per coordinate, \(\Gamma\simeq\sum_i d_i^2/4\) tends to \(D t\) as the time spacing shrinks. At \(D=0.7\) the 512-step control gives mean \(0.7007\) and standard deviation \(0.0310\) over 3,000 walks. This is an independently supplied tangent-walk control. It does not derive a probability measure on dynamical Regge lengths.

For a given \(\Gamma\), the angular factors \(e^{-\Gamma |m|}e^{-t m^2/2}\) form a positive heat–Poisson convolution on the circle. The first factor is the wrapped Cauchy semigroup. The Gauss phase acts by translating this angular kernel. The convolution positivity statement concerns the unshifted heat–Poisson transfer.

There is a Hamiltonian realization of the same linear term. The hyperbolic frame connection

\[
\mathcal A=2\,\frac{x\,\mathrm dy-y\,\mathrm dx}{1-x^2-y^2}
\]

has curvature \(\mathrm d\mathcal A=\mathrm d\mu\). For \(D=\mathrm d-im\mathcal A\) and \(m>0\), the covariant Laplacian energy is \(m\|\psi\|_\mu^2+\|(D_x+iD_y)\psi\|^2_{\mathrm dx\,\mathrm dy}\), by integration by parts and the curvature commutator. The saturating sections are \((1-|z|^2)^m f(z)\) with \(f\) holomorphic. The opposite connection sign gives their conjugates. With the kernel variable convention above, \(P_m\) is the corresponding conjugate projection for \(m>0\). The replay checks the commutator and Landau eigenvalue \(|m|\) symbolically. Adding a compact rotor of unit inertia gives the energy \(|m|+m^2/2\) used in \(\mathcal T_t\). The hyperbolic Landau level itself is established mathematics. The application here relates it to the exact Gauss phase, the positivity cost, and refinement of FCC time-normal data. How the normal degree of freedom couples to the three-dimensional graviton and satisfies the interacting constraints remains open. [Hyperbolic Landau spectrum](https://www.sciencedirect.com/science/article/pii/0003491687900984)

Replay with python analysis/toe_20261130_fcc_normal_quantum_gluing.py.
