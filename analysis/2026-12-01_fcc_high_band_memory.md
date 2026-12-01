# FCC tensor threshold and bounds on positive transfer approximations

The full spatial high band of the [smooth FCC cone](2026-12-01_fcc_smooth_exact_cone.md) starts at phase \(0.0742462\), attained as a limit at twelve symmetry-related momenta. A smooth cutoff produces a Euclidean tensor covariance proportional at large \(t\) to \(t^{-7/4}\exp[-0.0742462\,t-2\sqrt{0.0106066\,t}]\). This extends the [two-pole transfer calculation](2026-12-01_fcc_positive_memory_transfer.md) to a continuum of positive spectral weights. The baseline observable is the trace of the two canonical transverse-traceless polarizations, normalized by the scalar tensor-block slope in the pullback frame.

## Threshold across the whole zone

Set \(u=1/64,\ G=I+J,\ a=0.84,\ \Delta=0.12,\ c=\sqrt{u/2}\). The dispersion is \(\theta=\sqrt{uQ}\), with \(Q=\tfrac14\sum_b F(b\cdot p)\), where \(F\) is the wrapped, interpolated squared bond length from the repo's dispersion. Take the spatial gate \(w=\prod_b f(|\operatorname{wrap}(b\cdot p)|)\), with \(f=1\) up to \(a\), a flat logistic transition of width \(\Delta\), and \(f=0\) beyond. The complementary spectral weight is \(W=1-w^2\), as in the [quartic channel split](2026-12-01_fcc_cutoff_channel_completion.md). The temporal gate is omitted in this observable. All momenta with every spatial bond on the plateau have \(\theta\le a\sqrt{3u/2}<0.28\), so introducing the temporal gate would leave the lower edge intact.

The six bond angles are the differences of four circle phases, one pinned at zero. For an angle of circular length \(x\), \(F(x)=x^2\) on \([0,1]\) and \(F(x)\ge1\) beyond it. The second statement follows from \(4\sin^2(x/2)\ge1\) for \(x\ge\pi/3\). On \(1\le x\le\pi/3\), let \(s=(x-1)/1.4<0.04\). The amount interpolated away from the square is bounded by \(e^2e^{-1/s}\le16s^2\), and \(x^2-1\ge2.8s\) controls the resulting loss \(32s^2\).

Given an offending edge of length \(x\ge a\), each of the two other vertices has a pair of distances to its endpoints whose sum is at least \(x\). The sum of \(F\) over each pair is at least \(\min(x^2,1)/2\). Including the offending edge yields \(Q\ge\min(x^2,1)/2\). Equality at the high-band infimum requires a length-\(a\) edge with both other vertices at its unique short-arc midpoint. This gives \(p=\pm aGb/2\) for the six primitive bonds and \(\theta_*=ca\).

## A stretched exponential from the flat cutoff

Near each of the twelve points write \(x=b^Tp=a+y\), \(p=xGb/2+z\), \(b^Tz=0\). For \(0<\delta=\theta-\theta_*<0.0055\), the global bound first puts all angles below one. The quadratic chart then gives \(Q=x^2/2+z^TG^{-1}z\). Every other bond obeys
\[
 |b'\cdot p|\le x/2+\sqrt{2(\theta^2/u-x^2/2)}<a
\]
by using \(x\le(\theta_*+0.0055)/c\) in the first term and \(x\ge a\) in the second. Consequently only the \(b\) gate is active. The exact face Jacobian has \(\|b\|\sqrt{\det(G^{-1}|_{b^\perp})}=1/\sqrt2\).

The two residues from the canonical slope \(2\sin\theta/u\) sum to \(u/\sin\theta\). With the Brillouin volume normalized by \((2\pi)^3\), integrating the two tangent directions gives the exact near-edge density
\[
 \rho(\theta_*+\delta)=
 \frac{12\pi\sqrt2}{(2\pi)^3}\frac{2\theta}{\sin\theta}
 \int_0^{\delta/c} [1-f(a+y)^2]\,dy.
\]
Since \(1-f(a+y)^2\sim 2e\,e^{-\Delta/y}\), the integral to \(h=\delta/c\) is asymptotic to \(2eh^2e^{-\Delta/h}/\Delta\). Thus \(\rho(\theta_*+\delta)\sim D\delta^2e^{-\beta/\delta}\), where \(\beta=c\Delta\) and \(D\) is the product of the geometric factor, \(2\theta_*/\sin\theta_*\), and \(2e/(\Delta c^2)\).

The Laplace saddle \(\delta=\sqrt{\beta/t}\) gives
\[
 C(t)\sim D\sqrt\pi\,\beta^{5/4}t^{-7/4}e^{-\theta_*t-2\sqrt{\beta t}}.
\]
A sharp cutoff at the same edge gives \(\rho\propto\delta\) and \(C(t)\propto t^{-2}e^{-\theta_*t}\). A control observable with an additional \(z^TG^{-1}z\) weight suppresses the smooth density by a further \(2\theta_*\delta^2/(u\beta)\). The active tangent ellipse has squared radius of order \(\delta^2\), because the flat gate confines \(x\) within order \(\delta^2\) of its maximum \(\theta/c\). This control changes the time power to \(t^{-11/4}\). The same argument can test symmetry-enforced zeros of source residues once those residues are calculated. [NIST DLMF, Laplace asymptotics](https://dlmf.nist.gov/2.3)

For a smooth residue trace at each face, the leading coefficient uses the mean of the twelve face traces in place of \(u/\sin\theta_*\). The replay projects the [two conserved simplex stress probes](2026-12-01_fcc_positive_memory_transfer.md) onto the tensor pole independently at each signed face. The two residue eigenvalues are positive at each face. The spectral gap to the other gauge-complement modes makes the summed trace smooth locally even if the eigenvalues split. These momentum-resolved stress probes therefore have the same leading time dependence, with the coefficient given in the certificate. The tangent-zero control illustrates how a different source can change that power.

## A smooth threshold with a divergent expansion

For the edge-relative resolvent \(H(s)=\int_0^\infty\rho(\theta_*+\delta)/(s+\delta)\,d\delta\), all right derivatives at \(s=0\) are finite. However, the magnitude of the order-\(n\) Taylor coefficient is the inverse moment
\[
 \left|\frac{H^{(n)}(0^+)}{n!}\right|
 =\int_0^\infty \rho(\theta_*+\delta)\delta^{-n-1}\,d\delta
 \sim D\beta^{2-n}\Gamma(n-2).
\]
The substitution \(x=\beta/\delta\) gives the gamma integral. Detunings away from the edge give only exponential growth in \(n\). This expansion has zero radius despite the smooth one-sided limit. An expansion about zero absolute frequency lies a positive distance from the edge and has a nonzero radius. The two expansion points test different effective descriptions.

## Positive finite-time bounds

The positive continuum measure implies reflection positivity and infinite rank for the Hankel matrices of integer-time covariances. For any finite polynomial degree, the Hankel form integrates its squared modulus over an interval of positive spectral density. A finite set of poles has finite rank.

For finite-time estimates, push the measure forward to \(\lambda=\exp[-(\theta-\theta_*)]\in(0,1]\), so \(e^{t\theta_*}C(t)=\int\lambda^t\,d\mu(\lambda)\). Starting from the normalized square-root weights, Lanczos constructs the Jacobi matrix of this transferred measure. An \(N\)-point Gaussian rule integrates moments through \(2N-1\). A Gauss–Radau rule with the endpoint fixed at \(1\) integrates through \(2N-2\). For every remaining nonnegative integer time, Hermite interpolation gives the two signs. The Gaussian remainder has a squared node polynomial times a nonnegative derivative. The Radau remainder has an extra factor \(\lambda-1\) and therefore has the opposite sign. Both approximations retain positive spectral weights. The same bounds apply to the exact continuum measure with its exact moments. [Golub and Meurant, *Matrices, Moments and Quadrature II*](https://www.gerard-meurant.fr/cgestbit_1997.pdf)

Finite Gaussian rules push their first phase above \(\theta_*\) and eventually decay too fast. The Radau rule inserts an atom at the correct phase and eventually decays too slowly. On the \(128^3\) grid the sixteen-site pair brackets the grid covariance at \(t=384\) within a relative width \(4.3\times10^{-5}\). This width measures chain compression of that grid. Grid convergence at \(t=384\) was outside the control window. The chain construction extends the repo's [finite-volume Potts continued-fraction control](toe_20261201_causal_feshbach_potts.js) to a continuum reservoir. [Chin, Rivas, Huelga and Plenio](https://arxiv.org/abs/1006.4507)

Replay with `python analysis/toe_20261201_fcc_high_band_memory.py`. The [certificate](../data/toe_20261201_fcc_high_band_memory.json) compares three Brillouin grids, checks moment matching and the brackets on the finest grid, and checks the density, Laplace, and inverse-moment asymptotics in scaled variables. Grid convergence is checked separately from the quadrature bounds. This is a free Euclidean calculation. An interaction that sources this band, the response to a single local conserved length operator, and the Lorentzian tail each require additional calculations.
