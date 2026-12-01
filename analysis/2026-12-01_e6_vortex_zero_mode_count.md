# No normalizable cubic fermion zero modes in the native E6 BPS vortex

The [winding-channel calculation](2026-12-01_e6_vortex_fermion_threshold.md) found that the five chiral modes of the winding-only Yukawa become nonnormalizable threshold states when the second Yukawa is switched on. Here a profile bound and an exact radial identity exclude every other angular sector as well. The result is zero square-integrable transverse fermion zero modes for the supplied smooth radial BPS vortex, the native \(\mathbf{27}\) cubic mass, two nonzero Yukawas, and the determinant–hypercharge kinetic mixing family \(|\epsilon|<1\). This applies to the fermion operator built in the repo. Additional electroweak or Majorana terms, a nonradial core, or other fields can change its hypotheses. Earlier work on cosmic strings also shows that additional Higgs condensates can remove fermion zero modes. [Davis, Davis and Perkins, *Cosmic String Zero Modes and Multiple Phase Transitions*](https://arxiv.org/abs/hep-ph/9705464)

## Bounds on the complete radial gauge profile

Write the positive BPS coupling matrix as \(C_{11}=C_{22}=d\), \(C_{12}=C_{21}=o\), with \(0<\rho=o/d<1\). The [native vortex model](2026-12-01_e6_vortex_profiles.md) has this form throughout the mixing family. Let \(u_i=\log f_i^2\), where the winding field \(f_1\) vanishes linearly at the origin, and use the radial Laplacian \(\Delta_r=\partial_r^2+r^{-1}\partial_r\). Put \(v=-u_1,\ w=u_2,\ X=1-e^{-v},\ Y=e^w-1\). Their equations are

$$
\Delta_r v=2d(X-\rho Y),\qquad
\Delta_r w=2d(Y-\rho X).
$$

If one of \(v,w\) had a negative minimum, its equation would force the other to have a negative minimum too. At the two minima one obtains \(Y_{\min}\le X_{\min}/\rho\) and \(X_{\min}\le Y_{\min}/\rho\), which are incompatible for negative values and \(0<\rho<1\). The wound component diverges positively in \(v\) at the origin, and \(w\) is smooth there, so the same minimum test handles the origin. Hence \(f_1\le1\) and \(f_2\ge1\).

Put \(z_1=1-a_1\), \(z_2=a_2\) and \(L_r=\partial_r^2-r^{-1}\partial_r\). Differentiating the magnetic equations gives

$$
L_r\binom{z_1}{z_2}
=2\begin{pmatrix}d&-o\\-o&d\end{pmatrix}
\begin{pmatrix}f_1^2&0\\0&f_2^2\end{pmatrix}
\binom{z_1}{z_2}.
$$

The sum of the negative parts obeys \(L_r(z_1^-+z_2^-)\ge2(d-o)(f_1^2z_1^-+f_2^2z_2^-)\) in the weak sense. This follows from differentiating the convex negative-part function and using the column sums of the coupling matrix. Its boundary values are zero at the origin and at infinity, so it vanishes by the maximum principle. With both \(z_i\ge0\), the sum \(z_1+z_2\) is subharmonic under \(L_r\) and is at most one by its endpoint values. At any positive maximum of \(z_2\), the second equation gives \(z_2\le \rho f_1^2z_1/f_2^2\le\rho(1-z_2)\). The resulting bounds are

$$
0\le a_1\le1,\qquad 0\le a_2\le\frac{\rho}{1+\rho}<\frac12.
$$

These estimates apply to a smooth vortex with the stated BPS endpoint data and require no numerical bound on the profile.

## A definite radial identity excludes all but two sectors

Each of the five coupled three-field blocks has common-field flux \(\alpha=-c(a_1+a_2)\). The exact weights give \(1/10<c<7/10\) throughout the mixing family. Let \(\sigma=\pm1\) be the transverse chirality sign, \(m\in\mathbb Z\) the common-field angular index, and \(n=(1,0)\) the Higgs winding. For amplitudes \(u,v_1,v_2\), the \(u\) radial diagonal is \(\sigma(m-\alpha)/r\), and the \(v_i\) diagonal is \(-\sigma(m+\sigma+n_i-\alpha-a_i)/r\). The Yukawa contributions are symmetric and cancel from the derivative

$$
\frac{d}{dr}\left[r(|u|^2-|v_1|^2-|v_2|^2)\right]
=\big[1+2\sigma(m-\alpha)\big]|u|^2
+\sum_i\big[1+2\sigma(m+n_i-\alpha-a_i)\big]|v_i|^2 .
$$

On the box given by the profile and charge estimates, the three coefficients have strictly the same sign for each of the following families:

| Chirality | Angular family | Sign | Smallest absolute coefficient bound |
|---|---|---:|---:|
| \(-1\) | \(m\le-1\) | \(+\) | \(3/10\) |
| \(-1\) | \(m\ge1\) | \(-\) | \(1/10\) |
| \(+1\) | \(m\ge0\) | \(+\) | \(1/10\) |
| \(+1\) | \(m\le-2\) | \(-\) | \(3/10\) |

Each coefficient is multi-affine in \(a_1,a_2,c\). Testing the eight corners of the closed box and using monotonicity in integer \(m\) proves the table over the infinite angular families. A solution regular at the origin has \(r(|u|^2-|v_1|^2-|v_2|^2)\to0\) there. For a square-integrable solution it also goes to zero along a sequence at infinity, since the radial norm integrates \(r\sum|u_i|^2\). Strict monotonicity then forces the zero solution in each table row.

## Exceptional channels and unpaired weights

For \((\sigma,m)=(-1,0)\), the massless tail behaves as \(r^{-1+c}\), so it is never square-integrable for this range of \(c\). The only square-integrable asymptotic direction is the exponentially decaying heavy direction. In the variables \(u,-v_1,-v_2\) it has positive entries near infinity, and backward radial evolution is cooperative. The \(v_2\) component is then singular as \(1/r\) at the origin when the unwound Yukawa is nonzero, as in the earlier winding-channel calculation.

For \((+1,-1)\), only the homogeneous \(v_2\) branch is regular at the origin. Choosing its coefficient positive, the first coupled terms generate positive \(u\) and \(v_1\) when both Yukawas are nonzero. Forward radial evolution is cooperative. At large radius the masses approach strictly positive constants and all diagonal terms are \(O(1/r)\), so the sum of positive amplitudes grows at least exponentially. Thus this last regular branch also fails square integrability.

The twelve unpaired native lines are massless in the cubic operator. The exact weight and flux calculation gives absolute flux at most one for every \(|\epsilon|<1\). Regular origin angular powers are integral, and the \(L^2\) condition at infinity is strict; the unit-flux case has logarithmic divergence. This excludes zero modes on all twelve lines. The combined count is zero, even though the massless spectrum reaches zero and a finite-radius numerical calculation could confuse the threshold tail with a bound state.

The [replay](toe_20261201_e6_vortex_zero_mode_count.py) certifies the exact angular coefficient bounds and the mixed flux bounds in the [data](../data/toe_20261201_e6_vortex_zero_mode_count.json).
