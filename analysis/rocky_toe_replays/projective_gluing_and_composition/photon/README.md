# Two Euclidean frequencies distinguish a single scaled photon line

This is a discriminator for the fixed-detuning dressed Maxwell/plaquette-spin model and any other positive spectral measure. It also has an all-volume perturbative control for that model. It is not a nonperturbative proof of a sharp pole.

Let \(q\) be a transverse coordinate with bare frequency \(\omega\), let \(\rho_q\) be its positive-energy spectral measure, and let \(d\mu=2E\,d\rho_q\) (a probability by the kinetic sum rule). Set \(x=E/\omega\). The scaled Euclidean susceptibility is
\[
 F(s)=\omega^2 G_q(\omega\sqrt{s})=\mathbb E_\mu[(x^2+s)^{-1}].
\]
Choose \(a>0,d>0\), set \(u=(x^2+a)^{-1}\), \(m=F(a)\), and define
\[
 \mathcal D_{a,d}=\frac{F(a)}{1+d F(a)}-F(a+d)
  =\frac d{(1+dm)^2}\,\mathbb E_\mu\!\left[\frac{(u-m)^2}{1+du}\right].
\]
The equality is the exact Taylor remainder for \(u/(1+du)\). Consequently
\[
 \frac{\operatorname{Var}_\mu u}{1+d/a}\le
   \mathcal D_{a,d}(1+dm)^2/d \le \operatorname{Var}_\mu u.
\]
Only two Euclidean frequencies are required; neither high derivatives nor ultraviolet-tail subtraction enter. Two groups of weight \(w_1,w_2\) separated by a gap \(b\) in \(u\) contribute at least \(w_1w_2 b^2\) to \(\operatorname{Var}u\), by the independent pair formula. Error bars \(\epsilon_1,\epsilon_2\) on the two Euclidean samples give absolute defect uncertainty at most \(\epsilon_1+\epsilon_2\), as the denominator map is 1-Lipschitz for positive arguments.

A pure line has defect zero exactly. If the defect tends to zero in larger boxes, and \(F(a)\) converges, the full scaled oscillator-strength measure concentrates at one speed; use Chebyshev and invert the map from \(x\) to \(u\). In the nonnegative-detuning model the prior inequalities keep \(F(a)\) bounded below by \(1/(1+a+4hg^2)\) by Jensen, and above by \(1/(1+a)\) by Gaussian domination. Thus any subsequential line has a finite nonzero speed. Positive limiting defect rules out concentration into a single line carrying all oscillator strength, not a pole with an accompanying continuum.

## Explicit continuum versus pure-line control

With \(x^2\) uniform on \([1,1.35]\), all prior Gaussian bounds \(F(s)\le1/(1+s)\), \(s\ge0\), and the upper second-moment bound with \(4hg^2=0.35\) are satisfied. A pure line at \(x^2=1.1702983833\) satisfies the same bounds and exactly matches the continuum's \(F(1)=\log(2.35/2)/0.35\). Yet the continuum gives \(\mathcal D_{1,1}=0.0001475595772\), while the pure line gives zero. This is a separation example, not a fit to full lattice data.

## Perturbative control in all volumes

At the bare frequency \(\omega>0\) and fixed finite volume,
\[
 (H-E_0)^2 q|0\rangle=\omega^2q|0\rangle+h\,W|0\rangle.
\]
In the previously studied free dressed basis, the one-photon component of \(W|0\rangle\) is \(c\omega^2 q|0\rangle\), where \(c=4g^2 \exp(-2g^2\sigma^2)\) and \(\sigma^2\) is the local free magnetic variance. The same coefficient applies to both transverse polarizations on the cubic lattice. Write \(R=W-c\omega^2 q\) and use \(u_c(h)=(1+ch+a)^{-1}\). The exact spectral equation gives
\[
 (u-u_c(h))\langle j|q|0\rangle
 =-\frac{h\,\langle j|R|0\rangle}{(1+ch+a)(E^2+a\omega^2)}.
\]
Since the variance about the mean is no larger than the second moment about any chosen center, the exact squared identity and the bound on the Jensen defect give
\[
 \lim_{h\to0}\frac{\mathcal D_{a,d}}{h^2}
 \le \frac{2d}{(1+a)^2}\sum_{j\,:\,E_j>0}
       \frac{|\langle j|R|0\rangle_{\rm free}|^2}{E_j^3}.
\]
Here the free excitation energies are meant on the right. The resolvent cancels the apparent resonant denominator; no multiphoton nondegeneracy assumption is required. Infrared momenta are nonzero and the finite box has Gaussian oscillator confinement.

The spin-flip portion of the sum is \(\le4g^2\omega^2/\Delta^3\) because distinct flipped faces are orthogonal, \(\sum_p|\partial_q B_p|^2=\omega^2\), and the spin gap is \(\Delta>0\). For the spin-vacuum part, normal-order the sine. Its linear term was subtracted; only odd \(n\ge3\) photons occur. Let \(V=L^3\) and \(\Omega=2\sqrt{3}\), the maximum free lattice frequency. For a complex plane-wave coordinate the spatial sum of the n creation coefficients enforces momentum conservation and contributes \(V^{(1-n)/2}\omega\). A real cosine/sine splits into orthogonal momentum sectors (or a single self-conjugate momentum). Each magnetic creation coefficient contributes at most \(\sqrt{\omega_j/2}\) after the common \(V^{-1/2}\) factor; the sum over three face orientations costs at most three in the squared norm. The \(n!\) Wick permutations cancel one of the two factorials of the squared normal-order coefficient. The bound \(E^{-3}\le(27\omega_1\omega_2\omega_3)^{-1}\) cancels the first three frequency factors. At most \(2^n V^{n-1}\) ordered momentum/polarization tuples remain, cancelling the volume and factors of two. Hence the n-photon term is bounded by
\[
 (2g)^2\,\omega^2\,\frac{(2g)^{2n}\Omega^{n-3}}{9n!}.
\]
The odd-n sum converges with a constant independent of the lattice size. This establishes an \(O(\omega^2)\) bound on the coefficient of \(h^2\), in contrast to the divergent unfiltered squared-frequency moment. It does not control the higher-order remainder uniformly at fixed h.

Run `OPENBLAS_NUM_THREADS=1 python verify_resolvent.py` to replay the positive-measure example and the twelve fixed-detuning diagonalization controls. The latter use one oscillator and one spin, not the full three-dimensional lattice, so their narrowing is a normalization and sensitivity control only.
