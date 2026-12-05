# Curved de Sitter staggered gravity with exact constraint propagation

This is an actual curved-background extension of the [flat staggered test](https://github.com/wilcompute/W33-Theory/blob/178de8bbc2344b50269ba3b39413163d78bda56c/analysis/rocky_toe_replays/arithmetic_tower_and_staggered_tides/gravity/README.md), not a frozen local approximation to a curved mesh. Use the spatially flat slicing of unit-radius de Sitter, a(t)=-1/t, t<0, with compact spatial periods and continuous conformal time. The physical expansion and background curvature are present even though the spatial slices are flat. Results do not apply directly to spatially inhomogeneous or non-conformally-flat backgrounds, and do not prove nonlinear gauge closure.

## Linear identities on the actual offset lattice

Write the physical metric a²(eta+h), H=a'/a=-1/t, and use signature (-,+,+,+). Retain the actual offset lattice: h_mn belongs to e_m XOR e_n, xi_m to e_m, and e_0=0. The staggered D_i flips bit i, is local, and commutes with the other D and with time. H is spatially uniform and time derivatives satisfy the product rule. In Fourier convention the symbol is i p_i with p_i=(2/l)sin(theta_i/2), or its odd truncated-arcsin improvement. Multiplication by H or H² does not alter a field's offset. For each nonzero spatial momentum the normal modes of the freely evolving tensor sector retain two independent polarizations; the spatial stiffness has no extra zeros (each p_i vanishes only at theta_i=0). The time-dependent Hubble friction is retained rather than claiming a stationary dispersion relation.

Conformally reducing G[g]+3g and expanding at h=0 gives the covariant lower perturbation
```
E_mn = G_flat,lin[h]_mn + 2 H Gamma^0_mn[h]
       - eta_mn (3 H² h_00 + 2 H eta^ab Gamma^0_ab[h]).
```
Here Gamma is the linear connection of eta+h and spatial derivatives in these linear operators are the offset D_i. The 3H² term uses H'=H², crucial to this vacuum background. The infinitesimal conformal-metric gauge change is
```
delta h_mn = D_m xi_n + D_n xi_m - 2 H eta_mn xi_0.
```
The replay `exact.py` verifies with symbolic independent spatial symbols and arbitrary time functions that E annihilates all four gauge directions and obeys the exact discrete curved Bianchi identity
```
D^m E_mn - 2 H E_0n - delta_n0 H tr_eta E = 0.
```
Those polynomial identities apply to every momentum, including homogeneous mode, and hence to the periodic offset operator itself. For a source obeying the same divergence law let R=E-source. Once R_ij=0, the remaining constraint residuals obey R'_0i=-2H R_0i and R'_00=D_i R_i0-H R_00. Thus all four constraints, if initialized to zero, stay zero exactly. This test does not rely on a discrete spatial Leibniz rule; coefficients depend only on time and no nonlinear products of fluctuating fields are taken.

The local electric tidal readout is the orthonormal-frame linearized Weyl, a^-2 C_flat,lin[i0j0]. Bare Riemann perturbations are not gauge invariant on this curved background. The Weyl readout annihilates both the symmetrized gradient and the trace part of the background gauge shift, proved explicitly in the same exact replay. Outside the source the Weyl is the trace-free tidal curvature of the vacuum Einstein solution. For related continuum results see [Higuchi and Lee](https://arxiv.org/abs/0808.0642) and [Chu and Liu](https://arxiv.org/abs/2001.06695).

## A compact conserved source; the metric tail drops out of Weyl

From any compact scalar envelope construct a locally transverse trace-free spatial tensor, in Fourier notation, as P F P−P tr(PF)/2 where P=p² I−pp^T and F=diag(0,1,-1) times the envelope. The apparently transverse operation is polynomial and compact in real space (no inverse Laplacian). The spatial trace and divergence vanish, so taking source 0m components zero satisfies the actual curved Bianchi law. The scalar forcing of the TT equation is conventionally twice the lower spatial source, absorbed in the normalization of our replay. The diagonal 11 source coefficient is W=(p_y²−p_z²)(p²+p_x²)/2.

For this source the conformal-metric TT satisfies h''−2h'/t+omega²h=J, omega²=p². For t>s the unit-jump retarded kernel is
```
G(t,s)=(t s sin(omega(t-s))/omega
        + [sin(omega(t-s))−omega(t-s) cos(omega(t-s))]/omega³)/s².
```
The second term of this metric kernel is the interior de Sitter tail (on unwrapped R³). After the source has stopped, the electric Weyl kernel is a^-2(omega²G−G'')/4 and simplifies *exactly* to
```
t³/(2 s²) [s omega sin(omega(t-s))−cos(omega(t-s))].
```
These are the flat spatial wave propagator's time derivatives with curved time weights. Thus on the continuum this Weyl response for the compact TT source is strictly limited to the source light cones; the metric's interior-tail kernel drops out of the curvature. The zero tail refers to this retarded kernel after switch-off, not arbitrary matter-sourced curvature or all gravity observables. The finite lattice retains small nonzero prefront leakage: the same contour bound as the flat control applies to the analytic polynomial-times-cosine/sine kernel on any bounded conformal-time interval away from t=0, giving poly(1/l) exp[-c/l] ahead of every fixed comoving speed-one front for fixed stencil order.

Independent continuum check: integrate by parts twice in source conformal time to write the Weyl answer as -t³/2 times the flat retarded sine kernel forced by d/ds[f'(s)/s], followed by the local W operator. The code `radial.py` uses radial spherical means and derivatives to compute this result without Fourier evolution. The compact source is a normalized spatial radius .11 and time-range (-1.4,-1.2) C7 bumps, both of shape (1-u²)^8 on |u|<1, with detector (1/9,1/3,0). The nearest arrival in comoving units is -1.4+sqrt(10)/9-.11≈-1.158636. The tested times are earlier than any periodic image arrival.

The sixth-order grids give the following spot checks (normalization is a unit space-time source before applying W):
 
| grid | earliest test t=-1.195 | t=-1.000 | t=-.940 |
|---|---:|---:|---:|
|45| 3.1860e4 | -1.8555e9 | 2.9845e9 |
|63| 3.0488e3 | -2.2455e9 | 2.9667e9 |
|81| -3.4691e2 | -2.3234e9 | 2.9255e9 |
|99| -1.7351e1 | -2.3408e9 | 2.9147e9 |
|continuum radial| 0 | -2.3488e9 | 2.9095e9 |

The N99 postfront amplitudes in those two columns differ by 0.34% and 0.18%; no relative-error claim is made near zeros or for the whole waveform. The smaller prefront response here is still nonzero at finite spacing. Off-axis gradients, time evolution and both scalar/constraint identities are retained in the symbolic operator; the compact numerical forcing specifically exercises only the TT dynamical sector.

Replay: `python exact.py`, `OPENBLAS_NUM_THREADS=1 python pulse.py 27:1 45:1 63:1 45:3 63:3 81:3 99:3 117:0` (zero is a spectral comparator), and `python radial.py`. The dynamics remain free linearized Einstein theory on an externally chosen curved background, not Regge gravity or a W33-native clock.
