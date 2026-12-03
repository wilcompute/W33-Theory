# Null-cone gluing and string residues under spectral refinement

Three tests distinguish convergence of a smoothed observable from its unsmoothed spectral claim. A positive capped clock can still have a divergent gluing norm. A finite string tower can approximate forward scattering while retaining an infinite-spin tail at its first mass. Inserting the FCC high-band continuum into the string forward reconstruction instead produces a branch cut with an explicitly flat onset.

## The two external developments

Chandrasekaran's AI-assisted preprint reduces vacuum gravity on intersecting null cones and quantizes radiative and corner data. Sections 4.4–4.7 concern specific reflected amplitudes and gluing, while sections 5.1–5.3 use gravitational focusing to define a clock cap and discuss finite dimension and area. Section 7 expressly identifies further work on continuum evolution and the clock's domain. Mogni's comment challenges nonemptiness for the positive unsubtracted linearized clock and finite rank for a class of vacuum-subtracted clocks. Those hypotheses concern the actual shear algebra. The oscillator calculation below tests a different question that remains even in a regulator with a finite positive vacuum clock. [Chandrasekaran, v2](https://arxiv.org/html/2611.34924v2) · [Mogni](https://arxiv.org/html/2611.40520v1)

Huang, Wan, Wang and Zhou derive four-point exponential master equations from special six-point factorization under maximal supersymmetry and scalar parity. In gravity the forward measure remains free at that stage. With further analytic and dispersive conditions, finite spin at the first massive pole selects Virasoro–Shapiro in their product family. Cheung, Remmen, Sciotti and Tarquini give a complementary selection using required amplitude zeros, minimality and high-energy softness. These results supply more demanding tests than a finite list of low-energy coefficients or a cubic Ward identity. [Six-point analysis](https://arxiv.org/html/2610.02124v1#S4.SS5) · [Strings from Almost Nothing](https://doi.org/10.1103/cw4p-cqh7)

## A positive clock with finite vacuum value and divergent identity gluing

Take independent bosonic modes \(n\ge1\), a positive collar generator \(E=\sum_n nN_n\), and a positive clock \(Q=\sum_n n^{-p}(N_n+\tfrac12)\), with \(p>1\). The clock has finite ground value \(\zeta(p)/2\) and no subtraction is required for positivity. Let \(P_\ell=\mathbf{1}_{[0,\ell]}(Q-\zeta(p)/2)\), with \(\ell>0\). All sufficiently large one-particle modes pass. Gluing two copies with the identity on their accepted space has infinite squared norm. The collar makes it finite for every \(\beta>0\):
\[
 Z_\ell(\beta)=\|e^{-\beta E/2}P_\ell\|_{\mathrm{HS}}^2
 =\operatorname{Tr}(e^{-\beta E}P_\ell).
\]

The sharp cap leaves the leading divergence unchanged:
\[
 \lim_{\beta\downarrow0}\beta\log Z_\ell(\beta)=\pi^2/6 .
\]
For the upper bound drop the cap and use \(\beta\sum_{n\ge1}-\log(1-e^{-\beta n})\to\int_0^\infty-\log(1-e^{-x})\,dx=\pi^2/6\). For the lower bound keep modes above \(M=\lceil (2/(p\beta\ell))^{1/p}\rceil\). Their Gibbs mean excess clock is at most \(\beta^{-1}\sum_{n>M}n^{-p-1}\le\ell/2\). Markov's inequality accepts at least half the ensemble. Removing the first \(M\) modes costs at most \(O(M|\log\beta|)=o(1/\beta)\) in the logarithm.

For a smooth weight \(e^{-\tau(Q-\zeta(p)/2)}\) let \(Z_\tau(\beta)\) be the corresponding trace. With fixed \(\tau>0\),
\[
 \log Z_0(\beta)-\log Z_\tau(\beta)
 \sim\frac{\pi}{\sin(\pi/(p+1))}(\tau/\beta)^{1/(p+1)} .
\]
For one mode the log loss differs from \(\log(1+\tau/(\beta n^{p+1}))\) by at most \(\tau n^{-p}/2\), using \(0\le 1/x-1/(e^x-1)\le1/2\). The errors sum to \(O(1)\). Rescaling the remaining sum gives the integral of \(\log(1+y^{-p-1})\); integration by parts gives the coefficient above. At \(\beta=2\times10^{-6}\) the sharp-cap bounds give \(1.62696\le\beta\log Z_\ell\le1.64492\) for \(p=2,\ell=0.3\). The sharp-cap bounds are derived analytically; the reported evaluation truncates the collar sums at exponent 42. For the upper bound the omitted positive log tail is bounded by a geometric series of size below \(3\times10^{-13}\) at the finest collar. The model assumes the independently commuting oscillator clock and collar. Its result does not decide the spectrum of the coupled null-cone operator.

## A positive finite mass tower with unbounded spin at its first mass

In the published gravitational product, keep the first \(N\) unit-weight levels \(m_n^2=n\), with the lowest mass squared and \(\kappa^2\) normalized to one. Set \(z=1+2t\) at the first pole. The products in the first-residue formula telescope exactly:
\[
 R_{1,N}(t)=\frac{2}{(1-t)(2+t)}
 \prod_{j=2}^N\frac{(j+1)(j+t)(j-1-t)}{(j-1)(j-t)(j+1+t)}
 =\frac{4N(N+1)}{(2N+1)^2-z^2}.
\]
For every finite \(N\), its even Taylor coefficients in \(z\) are positive. Each even monomial has positive Legendre coefficients through its own degree, so every even spin occurs. For every fixed spin above zero the coefficient tends to zero as \(N\) grows. The residue tends uniformly to the constant one on the physical interval. At \(N=256\) the spin-two coefficient is \(2.5332\times10^{-6}\) and the spin-eight coefficient is \(4.1469\times10^{-24}\), both strictly positive. The difference in the normalized forward \(\zeta(5)\) moment is already just \(5.7754\times10^{-11}\). More generally the largest mass squared \(s_N\) in a finite unit-weight product leaves an uncanceled first-residue pole at \(t=s_N\), since there is no level at \(s_N+s_1\). Thus exact finite spin at the first mass fails for every finite member of this class. The check concerns the first residue and supplies no claim about all other residues or a completion at higher multiplicity.

## The FCC continuum in the same spectral transform

The repository's [high-band tensor spectrum](2026-12-01_fcc_high_band_memory.md) provides a positive non-atomic test measure. The [parallel block Krylov calculation](2026-12-03a_positive_memory_curved_vacuum.md) independently bounds the error of compressing its tensor-refinement covariance on the nonnegative Euclidean axis. Such bounds need a separate test for the analytic singularities of a scattering reconstruction.

For this comparison only, use the FCC phase as the spectral coordinate \(\sigma\) in Huang et al.'s Eq. 101, with \(d\mu(\sigma)=\rho(\sigma)d\sigma\) from the canonical tensor trace. With a real \(q\) above threshold the jump of the logarithmic generator is
\[
 H(q+i0)-H(q-i0)=2\pi i\,\mu([\theta_*,q]).
\]
For \(q\) just above \(\theta_*\), one can hold the other two channel arguments at fixed real transfer and its crossed value, both inside the gap in magnitude. The reconstructed amplitude then has boundary-value ratio \(\exp(2\pi i\,\mu([\theta_*,q]))\) across the cut. The FCC edge law gives
\[
 \mu([\theta_*,\theta_*+\delta])\sim
  \frac{D}{\beta_{\mathrm{edge}}}\delta^4e^{-\beta_{\mathrm{edge}}/\delta}.
\]
The branch jump is smaller than any power of \(\delta\) but nonzero immediately above threshold. This is an exact obstruction to using that continuum as the leading meromorphic string product measure. The phase in this test is a dimensionless surrogate. Identifying a real FCC scattering measure would require a derivation from its four-point amplitude with the proper kinematics, normalization and subtraction.

Replay with `python analysis/toe_20261203_clock_collar_string_residue.py`. The [certificate](../data/toe_20261203_clock_collar_string_residue.json) checks the clock bounds, exact residue telescoping, finite-level Legendre coefficients, and the scaled FCC discontinuity onset.
