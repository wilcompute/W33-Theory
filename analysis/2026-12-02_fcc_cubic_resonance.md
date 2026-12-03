# FCC cubic resonances, conserved residue freedom, and hard recoil

The smooth FCC model permits exact on-shell scalar–scalar–graviton coupling in part of the band that the protected continuum vertex discards. The existing patched vertex supplies a nonzero conserved tensor residue there by falling back to the Ward lift of the simplex length vertex. A smooth transverse deformation removes those cubic residues without changing the cubic Ward identity. The hard four-scalar escape persists under this deformation, which separates two possible mechanisms for populating discarded modes.

The [parallel material-recoil model](rocky_toe_replays/current/fcc_recoil.md) obtains an exact Abelian material-current balance by including elastic displacement dynamics, with extra physical acoustic poles. It uses a different action and dispersion. The [parallel tensor-clock calculation](2026-12-02h_gravity_clock_source_modules_matter_deformation.md) obtains first-class linear updates with actual scalar stress, but the supplied reciprocal Hamiltonian develops higher-order constraint residuals. The result here uses the FCC smooth cone and tests the freedom in its cubic Ward identity directly on shell.

## The whole-zone three-wave resonance set

For the six FCC bond covectors \(b\), write \(d_b(p)=|\operatorname{wrap}(b\cdot p)|\) and \(h(x)=\sqrt{F(x)}\), using the [smooth bond energy](2026-12-01_fcc_smooth_exact_cone.md). The common scalar and tensor phase is
\[
\theta(p)=\frac{\sqrt u}{2}\left\|(h(d_b(p)))_b\right\|_2,\qquad u=1/64.
\]
The bound \(F(x)\le x^2\) makes \(\theta\le\sqrt{3u/2}\,\pi<0.49\), so no three positive phases can wrap around the temporal Brillouin circle.

Two facts about \(h\) control spatial wrapping. First, \(h(x)/x=1\) through \(x=1\) and decreases strictly beyond it. Its square blends \(1\) with \(\operatorname{sinc}^2(x/2)\) using the decreasing cutoff \(\chi\). Second, \(h\) increases strictly on \([0,\pi]\). The square and sine regions are immediate. In the transition, let \(t=(x-1)/1.4\). The derivative of the blended square is
\[
 F'(x)=2x\chi+2\sin x(1-\chi)
 -\frac{\chi(1-\chi)}{1.4}\left[(1-t)^{-2}+t^{-2}\right]
   \big[x^2-4\sin^2(x/2)\big].
\]
The certificate encloses this expression on 1,960 overlapping-endpoint rational intervals covering \(0.01\le t\le0.99\), giving a lower bound above \(0.89\). On either endpoint strip write \(s=\min(t,1-t)\). Then \(\chi(1-\chi)\le e^2e^{-1/s}\), and \(s^{-2}e^{-1/s}\le10^4e^{-100}\). The negative contribution is below \(10^{-36}\) while the positive part is greater than one there.

For one bond, put \(a=d_b(p),\,b'=d_b(q)\). Circle distance gives \(d_b(p+q)\le a+b'\). If \(a+b'\le\pi\), monotonicity and the decreasing quotient give \(h(d_b(p+q))\le h(a+b')\le h(a)+h(b')\). For \(a,b'>0\) the second inequality is strict if \(a+b'>1\). If \(a+b'>\pi\), then \(h(a)+h(b')\ge(a+b')h(\pi)/\pi>h(\pi)\). The norm of the six components therefore obeys the triangle bound even with reciprocal-lattice shifts.

For nonzero \(p,q\), equality of the two phase norms forces the nonnegative bond vectors to be proportional by the equality case of the Euclidean triangle inequality. Their supports coincide. On every nonzero bond, equality then forces same-sign principal angles with summed magnitude at most one. The primitive coordinate bonds imply \(q=\alpha p\) with \(\alpha>0\) in the principal chart, and no coordinate wraps. Conversely, positive collinear pairs with all total bond angles of magnitude at most one are exact resonances. This classifies additive three-wave resonances on the full torus, including crossings expressed with positive frequencies. The argument adapts the dispersion-based kinematic test used for three-phonon scattering. [Spohn, phonon Boltzmann equation](https://arxiv.org/abs/math-ph/0505025)

## The cutoff changes the cubic tensor residue

The [continuum pullback](2026-12-01_fcc_continuum_vertex_pullback.md) cancels the longitudinal collinear stress on the physical spin-two screen. The existing patched cubic uses a triple weight \(w\) for that term and \(1-w\) for the earlier Ward lift. On collinear fixtures with total maximum bond angles \(0.75,\ 0.90,\ 0.98\), the two scalar legs stay protected while the total graviton has weights \(1,\ 1/2,\ 0\). The positive pole coefficient \(J^\dagger_{\rm TT}(\partial_\theta K_{\rm TT})^{-1}J_{\rm TT}\) is zero, \(8.92\times10^{-7}\), and \(6.32\times10^{-6}\), respectively, up to numerical tolerance. The scalar on-shell Ward residual is below \(10^{-14}\) for this patched vertex. The bare derivative of the [actual simplex length action](toe_20261130_fcc_scalar_ward_vertex.py) has a nonzero screen contraction too, but a nonzero Ward residual prevents giving that contraction a gauge-independent residue interpretation. [Hamber and Williams, simplicial gravity and scalar matter](https://arxiv.org/abs/hep-th/9308099)

## A Ward-preserving test of what the pole depends on

At total momentum \(k=p+q\) let \(P(k)\) be the orthogonal projector onto the complement of the four displacement directions. Replace the patched vertex \(J\) by \(J-\alpha(p,q)P(k)J\). The real smooth multiplier \(\alpha\) equals one on the collinear resonant set with total bond maximum in \([0.84,1]\). It vanishes below total bond maximum \(0.8\), outside a small periodic continuation of the coordinate chart, and for larger relative angles. The support avoids \(k=0\) and phase chart seams. The correction is scalar-leg symmetric and obeys the Fourier reality condition. Its divergence vanishes identically, including off shell. The projector is a momentum-space construction, so the resulting interaction is not claimed to be finite range or selected by the microscopic length action.

For an additive resonance with a graviton in the transition or discarded band the multiplier is one by the classification above, and the projected source is zero. For the positive-frequency fusion fixtures below the cutoff the original continuum source already has zero tensor residue. For crossed processes with a soft graviton and a high scalar, the argument classifies the momenta but the deformation need not remove the low graviton residue. In the tested discarded fusion case the deformed residue is below \(10^{-22}\). The existence of two vertices with identical cubic divergence and different on-shell tensor residues shows that this Ward constraint alone does not determine the high graviton coupling.

The distinction survives a two-scalar phase-space integral. Fix the discarded graviton at total bond maximum \(0.98\), and take the scalar momenta \(p=tk+z,\ k-p=(1-t)k-z\) with \(t\in[0.35,0.65]\) and \(z\) orthogonal to \(k\) in the spatial inverse metric. In the same metric write \(K=\|k\|,\ r=\|z\|\). The excess phase is
\[
 \theta(p)+\theta(k-p)-\theta(k)
   =\frac{\sqrt u\,r^2}{2Kt(1-t)}+O(r^4).
\]
The two-dimensional transverse phase-space factor \(r\,dr\) therefore gives a finite right limit for the density at the two-scalar threshold. The replay integrates the pole weight over this restricted phase space, using the exact radial Jacobian and following the conserved source projection at each tested phase. The patched model has a positive limit of \(9.91\times10^{-8}\). The chosen deformation projects out that source in the angular plateau, including for small positive detuning. This diagnostic measures a restricted part of a two-scalar spectral cut with unit incident scalar weights and a fixed tensor-pole normalization.

## Nonzero four-scalar recoil with both vertices

A nonaxial perturbation of the [earlier recoil](2026-12-01_fcc_cutoff_channel_completion.md) puts every exchanged character in the ordinary divided-difference evaluation domain. Its two incoming legs have cutoff weight one. The high outgoing scalar spatial covector is \((1.533446712,\ 0.013,\ 0.005)\) and has weight zero. The four-momentum defect is below \(3\times10^{-17}\). Evaluating the three gravitational exchange diagrams gives amplitudes \(-0.0750033+0.0174572i\) and \(-0.0189081+0.0183013i\) with the patched and deformed vertices, respectively, in the repo's oriented Fourier convention. The exchange result agrees between orthogonal and edge-pivot gauges to \(3\times10^{-15}\) in both cases. This calculation covers the exchange diagrams. A quartic scalar contact or a full generally covariant completion would require its own action and checks.

Replay with `python analysis/toe_20261202_fcc_cubic_resonance.py` and compare the [certificate](../data/toe_20261202_fcc_cubic_resonance.json).
