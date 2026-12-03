# Native Wilson gap closings with plaquettes held pointwise fixed

Use the native W33 80-site cell on a 4×4 transverse cover, binary plaquette mask 7140 at amplitude .035 over one unit of transverse flux, spatial Wilson r=6, m=1.5. Insert only flat xy Wilson angles θx,θy using exp(iq θ_j/4) on charge-q transverse links, while wind z and temporal torons. Every contractible Wilson loop is identically unchanged along these paths, with no plaquette rebranching. The even temporal-phase crossing is the z-dependent chiral Schur block D; the odd temporal crossing cannot close because the real part of γ5H is rΔ+(2−m)I. Each oriented simple zero of D in (path parameter t, charge-z angle) changes the charge-six winding by ±1, hence the physical z/time Chern by ∓36.

## Single transverse Wilson angle
Choose θx=0, θy=(π/6)t, 0≤t≤1. Numerical Laurent-pole counting gives charge-six winding 5→6 at
t≈.906382140177448, physical θy≈.4745805788208, charge-z angle ≈−.00474546675392. Newton contraction for the scalar Schur complement around the isolated singular vector certifies one simple zero in half widths 7.8125e−7 in t and 3.125e−6 in charge-z angle. Contraction .416005, normalized displacement <7.25e−7, central real Jacobian determinant +6.4246801, next singular value .365845. This is a certified local simple crossing; complete path exclusions are a separate calculation.

The local transverse critical wall has tangent dθy^crit/dθx=.36435886, dθz^charge/dθx=.00108887 by the 2×2 Schur Jacobian (det(y,z)=12.27023515). Numerical continuation θx=−.02,−.01,0,+.01,+.02 gives θy=.4658031610,.4705779530,.4745805788,.4778920810,.4805910395, with scalar residual <5e−16. Local existence follows by the nonzero Jacobian; these continuation points are not a whole two-dimensional toron phase-diagram certificate.

## Prior compensation diagonal
Choose (θx,θy)=t(−π,3π/2), 0≤t≤1. Charge-six fields are periodically gauge-equivalent with exact period 2/3; shifting t adds charged holonomy angles (−4π,6π). The six located roots in the first period have distinct locally certified simple zeros (contraction constants all <.770). The first three repeat once in the remainder, giving at least nine simple closings on the whole path with no curvature change. The Laurent pencil pilot gave no further winding changes; global exclusion if required comes from independent rectangle screening, not root sampling alone.

| t in first period | charge-z angle | winding jump | local Jacobian det |
| ---: | ---: | ---: | ---: |
| .0633207568513 | −.0051563400570 | +1 | +64.515842 |
| .1362420399710 | −.0052324731205 | −1 | −72.106793 |
| .3245626789074 | −.0047431596635 | +1 | +75.138172 |
| .4246805911876 | −.0057358963891 | −1 | −52.969634 |
| .5326290948993 | −.0070004135796 | +1 | +71.751726 |
| .5653853068106 | −.0054422207135 | −1 | −97.270558 |

Repeated t≈.7299874235180,.8029087066376,.9912293455741. The root boxes have half-width no greater than 3.125e−6 in t and 1.25e−5 in z. Numerically the other four charges show fixed windings (1,−4,2,−3) on both paths. The diagonal endpoints were independently angular-certified earlier (family +36 and 0), so their net change is not merely a pilot inference.

## How to reproduce
Standalone wilson_flat_toron_map.py (OPENBLAS_NUM_THREADS=2). Flag --pilot works by finite-rank Laurent pencil and reports both paths quickly; default --simple runs adaptive gap certificates, local root boxes, and wall continuation; --diag tests the diagonal complement with the exact 2/3 period. Earlier flat covariance replay is wilson_flat_compensation.py.

The adaptive test uses disjoint chord derivative rates L_t=(r+40)|q|max|θ'_j|/4, L_z=r+40. Near a nearly singular centre, SVD and Schur elimination of its single low mode yield a sharper scalar Taylor bound with a high-sector remainder ρ²/g_high; elsewhere direct Weyl interpolation suffices. Newton contraction bounds similarly follow from differentiating the scalar Schur complement. Evidence uses floating linear algebra with explicit analytic interpolation margins, not formally interval-rounded numerics. Results are finite rough-native toron families. They do not contradict sufficient small-field admissibility or settle a global all-field measure.

Primary context: Nathaniel Craig's October preprint https://arxiv.org/abs/2610.09093 on smooth admissible rectangular-lattice chiral measures, and Xing-Bo Yuan's Dec 1 preprint https://arxiv.org/abs/2612.01398 claiming an extension to compact connected groups under cubic and Witten anomaly cancellation at standard Wilson coefficients on rectangular four-tori. These papers should be treated as recent preprints and do not cover the rough, nonrectangular W33 operator used here.


The separate angular endpoint check for the one-axis path finds lower-charge gaps bounded below by .11077, .04110, .09205, .06680, respectively, at θ=(0,π/6). The q=6 endpoint is gauge-equivalent to the compensated diagonal endpoint, so the one-axis endpoints also have family Chern +36 and 0. An additional path-wide exclusion may be stronger; it is not needed for the stated lower bound on the number of simple crossings.
