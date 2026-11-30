# Full magnetic transfer for FCC time normals and the cost of Landau projection

The [FCC normal-frame gluing construction](2026-11-30_fcc_normal_quantum_gluing.md) retained the lowest hyperbolic Landau level for each nonzero rotation charge. The full transfer is positive and carries the same curvature phase. Its higher levels and continuum matter at short times. In this boundary model the full ultraviolet heat trace scales as \(t^{-3/2}\), while the projected trace scales as \(t^{-1}\).

## Full kernel and spectral checks

In the unit-curvature convention, the charged normal Hamiltonian has bound energies

\[
E_{m,j}=(2j+1)b-j(j+1),\qquad
b=|m|,\quad 0\le j<b-\tfrac12 ,
\]

with diagonal density \((b-j-\tfrac12)/(2\pi)\) per unit hyperbolic area. The continuous energy is \(b^2+\tfrac14+p^2\). Its density for integer \(m\) is \(p\tanh(\pi p)/(2\pi)\). These are the established hyperbolic Landau formulas. At \(m=0\) they give the scalar heat trace in the previous gluing calculation. [Comtet's spectrum](https://www.sciencedirect.com/science/article/pii/0003491687900984) · [Magnetic spectral measure](https://scoap3-prod-backend.s3.cern.ch/media/files/21327/10.1007/JHEP08%282017%29136_a.pdf)

The full off-diagonal heat kernel can be written as the geodesic transport phase times the radial integral

\[
h_m(t,r)=
\frac{\sqrt2\,e^{-t(b^2+1/4)}}{(4\pi t)^{3/2}}
\int_r^\infty
\frac{s\,e^{-s^2/(4t)}\,T_{2b}(\cosh(s/2)/\cosh(r/2))}
     {\sqrt{\cosh s-\cosh r}}\,\mathrm ds.
\]

Here \(r\) is the hyperbolic distance and \(T_{2b}\) is a Chebyshev polynomial. The phase uses the same sign convention as the coherent overlap, with conjugation for negative charge. The radial integrand is positive, so keeping the full magnetic spectrum preserves the phase around the normal polygon. In the replay the radial integral reproduces the spectral diagonal to \(7\times10^{-15}\). An independent integration over intermediate disk normals verifies off-diagonal semigroup gluing at four charges to \(9\times10^{-16}\). The finite six-link phase agrees with the coherent result. Positivity of the full transfer follows from the self-adjoint nonnegative magnetic Hamiltonian. [Integral kernel of the hyperbolic Landau Hamiltonian](https://arxiv.org/abs/2609.12999)

## When the projected transfer is controlled

Write \(\delta_m\) for the distance from the lowest level to the next part of the spectrum. For \(|m|=1\) there is one bound level and \(\delta_1=1/4\) to the continuous threshold. For integers \(|m|\ge2\), \(\delta_m=2|m|-2\). The relative operator-norm error in replacing the semigroup of a single charge by its lowest-level part is exactly \(e^{-t\delta_m}\), including when the next spectral point is a continuum threshold. A constant rotor energy cancels in this ratio.

At \(t=1/8\) the \(|m|=1\) local diagonal ground fraction is \(0.11528\) and its relative operator error is \(0.96923\). Reaching one-percent relative error requires \(t\ge18.4207\) for this charge, and \(t\ge2.3026\) at \(|m|=2\). These statements concern each charged sector on its own. With the rotor \(m^2/2\) included, the neutral block retained exactly, and the norm taken over the entire bundle, the relative error is \(e^{-3t/2}\). The full norm has its bottom at the neutral continuum \(1/4\); the omitted spectrum starts at \(1+1/4+1/2=7/4\) from \(|m|=1\). None of these normal-sector times has been calibrated to physical FCC proper time.

## The full transfer is the heat operator of a three-dimensional bundle

In upper-half-plane coordinates, the normal and compact-angle Hamiltonian is the positive scalar Laplacian of

\[
\mathrm ds^2=\frac{\mathrm dx^2+\mathrm dy^2}{y^2}
             +2I(\mathrm d\chi+\mathrm dx/y)^2 ,
\]

up to the orientation convention for the connection. Fourier reduction in \(\chi\) gives the magnetic Hamiltonian at charge \(m\) plus \(m^2/(2I)\). This is a Riemannian metric on boundary configuration space. The replay computes its scalar curvature directly as \(-2-I\). Its volume measure is \(2\pi\sqrt{2I}\) times the convention \(\mathrm d\mu_{H^2}\,\mathrm d\chi/(2\pi)\). At \(I=1\), the full heat trace density thus has leading term \(\sqrt{2\pi}/(4\pi t^{3/2})\) and relative first correction \(-t/2\). The independent magnetic spectral sum approaches the latter coefficient with estimate \(-0.499991\).

The leading power also follows directly from the discrete plus continuous density. For charges \(b\sqrt t\) bounded, the discrete sum becomes a midpoint Riemann sum giving \((1-e^{-tb^2})/(4\pi t)\) at leading order. The continuum supplies \(e^{-tb^2}/(4\pi t)\). The rotor sum then gives the extra \(t^{-1/2}\). After lowest-level projection the two charged towers supply \(1/(\pi t)\) and the retained neutral sector supplies \(1/(4\pi t)\). Consequently the retained fraction has leading behavior

\[
\frac{\operatorname{tr}_{\rm area}\mathcal T_{\rm projected}}
     {\operatorname{tr}_{\rm area}\mathcal T_{\rm full}}
\sim \frac{5}{\sqrt{2\pi}}\sqrt t
\qquad(I=1).
\]

The calculated fraction is about \(1.24\%\) at \(t=3.90625\times10^{-5}\). Projection therefore changes the short-time spectral dimension of this boundary operator from three to two. Its low-energy use requires a blocking scale. This observation concerns the normal-frame configuration space of one hinge. A spacetime spectral dimension and a physical choice of \(I\) would require the coupled bulk theory.

Replay with python analysis/toe_20261130_fcc_normal_magnetic_spectrum.py.
