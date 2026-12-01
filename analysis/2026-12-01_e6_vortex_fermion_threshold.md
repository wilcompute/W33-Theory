# The winding-sector E6 vortex fermion leaks into a massless channel

The [neutral-frame vortex](2026-12-01_e6_vortex_profiles.md) supplies a smooth radial gauge and Higgs background. Its native cubic mass retains rank ten through the core if the unwound Higgs Yukawa is nonzero, while the full $\mathbf{27}$ stays gapless. Here the signed native cubic reduces the transverse fermion problem to five repeated three-field blocks. In the angular channel that carries the winding-only zero mode, switching on the unwound Yukawa turns that state into a non-square-integrable threshold solution. This calculation is for the supplied classical vortex and cubic Yukawa. It does not enumerate all coupled angular sectors or the spectrum of a fully interacting string.

## Exact native blocks

Contracting the cubic with either of the two neutral weight vectors gives five signed pairings. The two pairings have precisely five common vertices. For each common vertex $\psi$ there are two other fields $\chi_1,\chi_2$, with mass term

$$
\psi\,[\, y_1 f_1(r)e^{i\varphi}\chi_1+y_2 f_2(r)\chi_2\,].
$$

The constant pairing signs can be absorbed into the $\chi_i$. Three such blocks have conventional common-field hypercharge $q=6Y=2$ and two have $q=-3$. The twelve other weight lines have no mass pairing in this background. In the unmixed Killing flux convention each coupled block has left-handed flux pairings

$$
(A_\psi,A_{\chi_1},A_{\chi_2})\ \longrightarrow\ (-2/5,-3/5,2/5)
$$

at infinity, with gauge phases measured in units of $2\pi$. The two conjugate fields in the transverse Dirac system see the opposite fluxes. All twelve unpaired lines have flux magnitude at most one. For the smooth radial background a massless Weyl component has an integer origin angular power and its power at infinity shifts by the flux. Square integrability with measure $r\,dr$ requires strict power less than $-1$, which rules out all those unpaired modes. The unit-flux equality is logarithmically divergent.

## The winding zero-mode channel

Let $a_1,a_2$ be the radial gauge profiles for the two neutral charges. Gauge-invariance of each cubic mass gives $A_{\overline\chi_i}(r)=A_\psi(r)+a_i(r)$, with $\alpha(r)=A_\psi(r)=-2(a_1+a_2)/5$ for all five blocks. Use a Cartesian spin frame, so the angular factors of the Weyl scalar amplitudes are integer. For chirality $\sigma$ and common-field angular integer $m$, the conjugate partner has angular index $m+\sigma+n_i$ with $n=(1,0)$. The winding-only localized mode is in $(\sigma,m)=(-1,0)$, where the radial amplitudes obey

$$
\begin{aligned}
u'&=\alpha u/r+M_1 v_1+M_2 v_2,\\
v_1'&=(-\alpha-a_1)v_1/r+M_1u,\\
v_2'&=(-1-\alpha-a_2)v_2/r+M_2u,
\end{aligned}
$$

with $M_i=y_i f_i$. At the smooth origin, $u,v_1$ have regular constant leading terms. The additional homogeneous $v_2$ solution scales as $1/r$ and is excluded. The regular origin space is two-dimensional. For $y_2=0$, the winding sector $(u,v_1)$ has an exponentially decaying solution with both components regular. This recovers one complex chiral mode in each native block in the winding-only limit. [Jackiw and Rossi, *Zero Modes of the Vortex-Fermion System*](https://osiris.df.unipi.it/~rossi/NuclPhys190_1.pdf)

For $y_2\ne0$, a rotation of $(v_1,v_2)$ at infinity yields one heavy component paired with $u$ and one massless component. The two $v_i$ equations have the same limiting diagonal coefficient, $-3/(5r)$. The light component thus decays as $r^{-3/5}$, and its integrated norm squared grows as $R^{4/5}$. The exponentially decaying heavy direction is the only square-integrable asymptotic direction.

That heavy direction cannot be regular at the core. Rephase the Yukawas to take $M_i>0$ for $r>0$. The decaying heavy direction has $u>0$ and $-v_1,-v_2>0$ at large radius. In those variables, radial evolution inwards is cooperative, preserving positivity. In particular $-v_2$ grows at least as its positive homogeneous solution toward the origin, where its diagonal coefficient is $-1/r+O(r)$. The resulting $1/r$ singularity excludes the only normalizable asymptotic direction. The subspace that excludes massive growth is two-dimensional, and its intersection with the two-dimensional regular origin subspace has dimension at least one. Since no intersection vector can be purely the heavy decay, the intersection is exactly one line and its light tail is nonzero. This distinguishes a threshold state from a bound mode without imposing a finite-volume infrared boundary norm. [Davis, *Destruction of Fermion Zero Modes on Cosmic Strings*](https://arxiv.org/abs/hep-ph/9901417)

The finite-radius boundary-value calculation in the replay normalizes $u(0)$ to one and suppresses the massive growing branch. At $y_1=1$, with $y_2=0.1,0.5,1$, it obtains respective coefficients about $0.16339,0.92973,2.44835$ after multiplying the light projection by $r^{3/5}$. Radii from 20 to 60 give the same power-law coefficients as the asymptotic estimate. The $y_2=0$ control has zero light projection.

## The leakage survives the kinetic-mixing examples

For the previous determinant–hypercharge kinetic mixing $\epsilon$ with $|\epsilon|<1$, $\alpha(\infty)=-2/5+\epsilon q/10$. It is negative for both common-field hypercharges. The light tail in the winding channel becomes $r^{-1-\alpha(\infty)}$, which still fails square integrability. The inward sign proof uses only a smooth flux profile and nonzero positive radial masses. It therefore also applies to the mixed BPS backgrounds in the previous calculation. The inverse-square-integrability test of the twelve unpaired weights above is specifically for the unmixed profile.

The result excludes current transport by the original chiral bound modes at nonzero unwound Yukawa in these five channels. It leaves other coupled angular channels, finite-energy scattering poles, and the full string-background matter Hamiltonian as separate tests.

Run the [replay](toe_20261201_e6_vortex_fermion_threshold.py) to reproduce the [native blocks and threshold profiles](../data/toe_20261201_e6_vortex_fermion_threshold.json).
