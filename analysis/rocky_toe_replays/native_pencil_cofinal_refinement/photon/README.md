# Variance-informed narrow photon band

The Hamiltonian remains the conventional source-free spin-1 link control, $H=.02\sum E^2-A$ on a supplied cubic torus. This packet is not a W33 photon construction. The question is whether the economical paired estimator can resolve concentration around the prior pilot speed 1.4. The target is $x=E/\widehat q\in[1.15,1.65]$, with $\widehat q=2\sin(\pi/L)$, fixed before the fresh seeds. The separation $h=.7$ gives 12.5% more *squared* edge separation in $z=e^{-hx}$ than $h=.5$. In fact the geometric edge spacing $e^{-h x_{\min}}-e^{-h x_{\max}}$ peaks at $h=\log(x_{\max}/x_{\min})/(x_{\max}-x_{\min})\approx .722$, close to this choice. This is not a proof of optimal statistical efficiency. Thirteen time origins spaced .22 in scaled time replace seven spaced .30. Left and right time differences are paired at each origin; paths are not counted multiple times for uncertainty.

Set $a=e^{-.7(1.65)}, b=e^{-.7(1.15)}, z_*=(a+b)/2$ and $r=(b-a)/2$. The ground-state weighted moments are $G_j=\int z^j\,d\mu$, where $G_0$ is the weight of the initial differenced filter, **not** total undifferenced spectral weight. If all weight lies in band, then $D/G_0=\int (z-z_*)^2\,d\mu/G_0\leq r^2=.0043580$. More generally, $F_{\mathrm{band}}\geq 1-D/(G_0r^2)$. Direct $D$ uses shifted mixed-lag times; it equals the combination of same-lag moments only in the ground-state limit, not pathwise. Finite-$T$ boundary effects at large L are not bounded by this pass.

The code dumps 24 blocked rows per estimator and independent chain. It compares against the same-path seven-origin symmetric estimator. Explicit all-in and all-out positive models do not rely on optimizer exhaustion; each atomic witness is itself evaluable. Mahalanobis norms are diagnostics against the covariance of four independent chain means, not calibrated probabilities. See [Lawrence, Model-free spectral reconstruction via Lagrange duality](https://arxiv.org/abs/2408.11766) and [Certified spectral functions from lattice Monte Carlo data](https://arxiv.org/abs/2606.09791).

## Primary run

| Cubic size | $G_0,G_1,G_2$ | Direct $D$ ± conservative SE | Paired/symmetric work×variance $G_0,G_1,G_2,D$ | All-in / all-out witness residual norm |
|---|---|---|---|---|
| 6 | .01330994 / .00495339 / .00193585 | .0001644 ± .0002561 | .128 / .070 / .113 / .139 | .141 / ≈0 |
| 8 | .01316606 / .00533607 / .00197652 | −.0000529 ± .0002401 | .146 / .200 / .203 / .354 | .644 / .826 |

SE is the larger of the between-chain and pooled four-block-grouping estimates. The per-draw extra CPU cost was 4.25% and 4.74%. Neither all-in nor all-out is excluded. The negative L8 sample deviation does not mean negative ground-state variance. First-lag effective speed is 1.412 at L6 and 1.290 at L8, while the next-lag estimate is 1.342 and 1.419 respectively. The data do not establish a pole or a common two-polarization dispersion. In the exact L2 transfer calculation at the central time origin, symmetric and paired $G_j$ differ by at most $1.92\times10^{-7}$ at production time extent; direct $D/G_0=.00205518$. This calibrates the central estimator, not projection or mixing at L6/L8.

## Why precision is severe

Compare a one-line measure at $z_*$ with an equal-mass doublet at $z_*\pm d$, for $r<d<\min(z_*,1-z_*)$. They have identical $G_0,G_1$; the doublet adds only $G_0d^2$ to $G_2$. With a fixed set of analytic time filters, the signal difference is $O(d^2)$. Under a fixed nonsingular Gaussian covariance for those measurements, the per-independent-sample information is $O(d^4)$. This indistinguishability example is scoped to those measurements, not a general lower bound. At current direct-noise levels the optimistic work multipliers to certify 50% band weight assuming zero true deviation, ideal block scaling, and no projection error are **92× at L6 and 187× at L8**. This suggests enlarging the operator basis rather than only taking more measurements at nearby times.

## Reproduction

Construct worldsheet_half.hpp from the previous packet's [halves.md](https://github.com/wilcompute/W33-Theory/blob/0b4a1f8a98dc3964187f42a76b6ea458f66d870c/analysis/rocky_toe_replays/conditional_photon_auxiliary_gravity/halves.md) instructions. Compile with g++ -O3 -std=c++17 -I<directory containing worldsheet_half.hpp> paired_band.cpp -o paired_band. For each L=6,8 and seed 6113,7251,8722,9356 run WORLD_CENTERS=1 ./paired_band L 500 4800 1 24 2.65 .22701767 SEED and store as L<L>_s<SEED>.txt. Analyze using OPENBLAS_NUM_THREADS=1 python band_analysis.py (NumPy, SciPy); optionally pass the prior packet directory to replay its pilot. The exact L2 transfer calibration benchmark_band.py takes the earlier spin1_exact enumerator executable as argument.

### Longer-projection L6 control

Four 3600-draw runs with warmup 650 and scaled tail 3.85 instead of 2.65 (same seed labels, different path measure) returned G0/G1/G2 = .0135772/.0053341/.0020202, direct D = .0001129 ± .0002345 (between-chain SE), and first/second effective speeds 1.335/1.387. Both exact-support extreme witnesses remain compatible, with nominal whitened norms .289 and .517. The original and longer-tail means differ by less than 1.3 combined between-chain standard errors when treated as independent (a scale comparison, not a paired test). This is a sensitivity check, not a finite-T bias bound. Replay with the longer-tail logs using OPENBLAS_NUM_THREADS=1 python band_analysis.py --longer-tail.
