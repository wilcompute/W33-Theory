# One gravitational normalization across Newton, tidal, optical and tensor responses

The earlier FCC action has an exact shared free dispersion and a fixed-displacement Ward identity. These alone do not identify the gravitational coupling. I tested the same action with independently normalized static densities, transverse null beams, a local lapse curvature readout and a radiating transverse stress. The comparison uses the prior simplex-integrated stress map and the actual edge Hessian, with the four displacement null directions removed before inverting. The centered-metric dual supplies a separate quadratic control. [Shared free cone](2026-11-30_fcc_shared_graviton_cone.md) · [FCC conserved source](2026-11-30_fcc_conserved_exchange.md) · [Singer physical units](2026-12-06_singer_physical_units_and_followups.md)

## Five measurements in common units

Fix the physical lattice spacing \(a\), time unit \(a/c_\gamma\) from the common free cone, and stress unit \(\hbar c_\gamma/a^4\). The remaining coefficient is \(g_G=G\hbar/(c_\gamma^3a^2)\), with \(c_\gamma\) identified with the limiting speed in the matched gravitational theory. In the positive-sourced-response convention, the weak-field metric response has overall strength \(16\pi g_G\) multiplying the inverse of the quadratic operator used in the replay. In particular, for unit dimensionless static density the Einstein prediction is \(h_{\hat0\hat0}=8\pi g_G/\lambda\), where \(\lambda\) is the dimensionless spatial wave symbol. The longitudinal component of the electric Riemann tensor is \(\lambda h_{\hat0\hat0}/2=4\pi g_G\) in the sign convention used here. This identifies the physical normalization given a dimensionless stress and independently chosen clock. It supplies no absolute lattice spacing or microscopic source charge.

Let \(D^{\mu\nu}\) be a unit temporal density. Let \(B_\pm^{\mu\nu}=\ell_\pm^\mu\ell_\pm^\nu\), with \(\ell_\pm=(1,\pm e_\perp)\) null and transverse to the exchanged momentum. Each fixture is an exactly conserved Fourier component. Let \(P\) be a unit-norm, spatial transverse traceless stress. The massless Einstein numerator is

\[
\mathcal E(T,S)=T_{\mu\nu}S^{\mu\nu}-\tfrac12\,{\rm tr}(T){\rm tr}(S).
\]

The \(DD, DB_+, B_+B_-, B_+B_+\) entries are respectively \(1/2,1,4,0\). The \(PP\) wave-pole numerator is one. Static inversion on the gauge quotient gives the first three calibrations of \(g_G\) after dividing out these factors and the spatial Green symbol. Reconstructing the lapse from the solved edges gives the tidal calibration. Differentiating the actual temporal kernel on shell and multiplying its residue by \(2\sin(p_0)/u\), with the existing squared time spacing \(u\), gives the fifth calibration from the tensor pole. These are independent measurement channels of one supplied free action. The density readout and the tidal measurement share the same source but use different sinks. [Weinberg on soft spin-two exchange and direct current terms](https://doi.org/10.1103/PhysRev.138.B988)

On three directions, the geometric simplex port puts all five calibrations within \(2.36\times10^{-4}\) relative of the common value at character scale \(0.015\). Removing the leading quadratic error with the two finest scales brings that maximum to \(1.22\times10^{-7}\) on these fixtures. This extrapolation is a numerical check of the limit, without a global error enclosure. A small apparent same-beam exchange of order \(8\times10^{-4}\) to \(1.7\times10^{-3}\) remains at the finest single scale after removing the static pole denominator. It is a sensitive finite-resolution control. The centered-metric dual, constructed to be exactly conserved in the momentum-dependent spatial metric, gives the full Einstein static matrix to \(10^{-9}\) across the tested momenta and makes the same-beam entry vanish. Selecting that dual does not derive the geometric matter coupling.

## A scalar trace channel cannot hide behind Newton calibration

Matching a \(DD\) force alone can absorb an extra healthy massless scalar into the fitted Newton constant. The null beams and transverse traceless stress have zero trace, so they fix the spin-two response independently of scalar trace exchange. In particular the linear massive Fierz–Pauli numerator has trace coefficient \(1/3\). In the \(m^2/\lambda\to0\) comparison it differs from the massless Einstein numerator by \(+\mathrm{tr}(T)\mathrm{tr}(S)/6\). After normalizing to the same density force, its density–light signal is \(3/4\) of the Einstein result. This is the linear discontinuity and does not apply to nonlinear screening regimes. [de Rham, Massive Gravity](https://arxiv.org/abs/1401.4173)

For multiple independently normalized matter probes, first remove the tensor exchange calibrated by the trace-free channel. A family of healthy scalars coupled to species traces has a residual coefficient matrix

\[
R(s)=\sum_\alpha
\frac{s}{s+m_\alpha^2}\,b_\alpha b_\alpha^{\mathsf T},\qquad s=|\mathbf q|^2>0,
\]

after multiplying by the massless static denominator. With fixed real couplings \(b_\alpha\), this is positive semidefinite and increases in the Loewner order as \(s\) grows. Off-diagonal signs can vary, while every quadratic form is nonnegative. Positive trace modes cannot cancel the positive extra helicity-zero contribution of a linear massive graviton after the spin-two channel has fixed the normalization. This yields a test across several source species and momenta. Local contact terms, momentum-dependent source form factors and extra tensor exchanges must be measured or subtracted separately before using this criterion. The finite-resolution same-beam signal supplies one numerical control on that subtraction.

The calculation verifies the gravitational normalization of the supplied linear FCC action. Dynamical inertial stress, the universality of its metric vertex, and the numerical value of \(g_G\) remain to be derived from the microscopic exchange model.

[Python replay](toe_20261206_fcc_gravity_normalization.py) · [Numerical certificate](../data/toe_20261206_fcc_gravity_normalization.json)
