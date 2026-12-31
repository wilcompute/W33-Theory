# Exact infrared-quiet compact lifts and an intrinsic differentiability obstruction

Continuation of 2627115 (Life v0.91), `activation_record_dynamics_20261231/photon.md` and `autonomous_exchange_geometry_20261231/photon.md`. Current master adc1d623 reserves parallel Pass13158. The earlier dependent dual-cycle rounding gives quadratic noise trace O(hN) in the actual Wilson ground, but neither soft Fourier covariance nor a differentiable variational phase. This pass solves the *soft lift noise* problem by abandoning the string-rounding route: use independent integer shifts of link representatives. Then prove a general differentiability obstruction that explains why even perfect equal-time lift control cannot directly provide the missing electric response. Main sources: [Kogut–Susskind](https://doi.org/10.1103/PhysRevD.11.395), [Hoeffding's bounded-sum inequality](https://doi.org/10.1080/01621459.1963.10500830), [stochastic rounding analysis](https://doi.org/10.1137/20M1334796). These sources supply general background; the following specialized lift and derivative arguments are proved directly.

## 1. Independent link rounding solves soft noise without long cycles

Use periodic cubic lattice, L>=3, N=L^3, link-angle field A in U(1)^{3N}, oriented real curl C and principal plaquette angles b=wrap(CA). Let P_T be the orthogonal projector onto im C; m(A)=P_T sin b is the smooth transverse mean used by the prior stochastic lift. Set a*=C^+ sin b, the minimum-norm real link potential with C a*=m. Let a0 be *any* real link representative of A. Define independent integer shifts, with U_e independent U[0,1),

 t_e=(a*_e-a0_e)/(2π),    n_e=floor(t_e+U_e),
 B*=C(a0+2π n).

Every realization is an exact real curl, wraps to b, and has precisely zero dual divergence and harmonic sums. It is therefore an admissible compact magnetic lift. Its conditional mean is m(A), since E n_e=t_e exactly. The lift relative to b, (B*−b)/(2π), is integer. Unlike dependent dual-edge rounding, it need not stay within floor/ceil intervals of the corrected dual flow. That is what makes the shortcut possible.

For any real plaquette test f, put g=C^T f and ξ=B*−m. Conditional on the chosen representative, f·ξ is a sum of independent centered variables 2π g_e(n_e−t_e), each with interval length 2π|g_e|. Thus

 Cov(B*|A,a0)=4π² C diag({t_e}(1−{t_e})) C^T <= π² CC^T,
 E exp(s f·ξ)|A,a0 <= exp(π² s² ||C^T f||²/2).

Both are exact all-configurations statements and use no weak-field expansion. For a unit real transverse Fourier probe f at momentum k, ||C^T f||²=λ(k)=4 Σ_j sin²(k_j/2). Hence variance <=π² λ(k)=O(|k|²) uniformly in volume and *at any coupling*. Chernoff gives P(|f·ξ|>x)<=2exp[−x²/(2π²λ)], and the fourth moment at most 16 π^4 λ². All higher moments similarly scale as λ^{p/2}. This obtains the desired soft second/fourth moment without assumptions about long monopole pairing paths or martingale rounding cycle lengths.

The procedure makes a real lift in each draw without using a particular tree, and its curl noise is spectrally ultraviolet rather than infrared. It is independent of which integer shifts define a0: shifting a0 by 2πj shifts n by −j. Ordinary local gauge transforms can affect the kernel, but gauge averaging over independent Haar vertex phases φ (using a0=wrap(A+dφ)) gives an exactly gauge-invariant conditional kernel. Under this averaging each individual link representative is uniform on its circle, even though different links are correlated. The fractional part {t_e} is then uniform [0,1). Given φ, link changes are independent and centered at the same a*. Total covariance therefore simplifies to the exact identity

 Cov(B*|A) = (2π²/3) CC^T.

This is the exact gauge-averaged covariance at every A; including the random gauge introduces no extra mean covariance. Conditional mode variance for all transverse f is (2π²/3)λ(k). It is optimal among independent unbiased integer link rounders in each chosen Haar gauge: for an integer-valued Z with specified mean μ, variance >= {μ}(1−{μ}), with equality for floor/ceil interpolation. To see this, E[(Z−floor μ)(Z−floor μ−1)]>=0. No optimality against correlated/global lift kernels is claimed.

## 2. The genuine Wilson-ground consequence and what is not solved

The result applies configuration-by-configuration, hence directly when A is sampled from the actual compact Wilson ground. Charge conjugation centers m; using the prior exact all-direction frustration covariance of sin b, the total lifted covariance is bounded above by

 Cov(B*) = Cov(P_T sin b)+(2π²/3)CC^T <= O(h) P_T + (2π²/3)CC^T

in the weak-coupling units U=h, K=1/h. At any fixed weak positive h, the auxiliary lift noise vanishes quadratically as k→0. This is a real volume-uniform strengthening of the previous first/second **edge density** bounds, but in a DIFFERENT rounding ensemble. Its total noise trace is 8π² N on the periodic cubes, not O(hN), and it makes no assertion about sparse monopole strings, transport-path length moments or simultaneously achieving the former microscopic noise bound. The sine mean itself still only has the prior upper covariance and need not exhibit a sharp photon spectral pole. Auxiliary noise vanishing is not transverse *electric* Fisher information. The newly available handle is a gauge-invariant compact lift with an exactly known, controllable soft covariance, which avoids an entire potentially divergent cycle analysis.

## 3. A universal nonsmoothness theorem for stochastic lift dynamics

A natural thought is now to use this lift as a differentiable phase response generator. This fails even for an optimized correlated lift ensemble, for a basic integer reason.

Let any family of exact lifts B(A) have differentiable real periodic conditional mean M(A). Consider A(s)=A+s v in a locally real chart. At every plaquette p, for ANY joint coupling of samples B(A+s v) and B(A),

 D_p(s)=[B_p(A+s v)−B_p(A)−s(Cv)_p]/(2π)

is an integer, since both fields wrap to the specified compact curl. Its mean is μ_p(s)=[M_p(A+s v)−M_p(A)−s(Cv)_p]/(2π). Branch crossings in principal b do not affect this integer fact. By the integer variance inequality just proved,

 Var[B_p(A+s v)−B_p(A)] >= 4π² {μ_p(s)}(1−{μ_p(s)}).

Writing r_p=(D_v M−Cv)_p, the right side is 2π |s| |r_p|+o(|s|). Thus, whenever r_p≠0, the variance of the difference quotient diverges at least as 2π|r_p|/|s|. This applies even if a different optimal coupling is chosen for every s. No globally L²-differentiable random lift can have a smooth periodic mean whose derivative differs from the real curl. It is not specific to independent rounding or tree choices.

For the transverse sine mean, D_v M=P_T diag(cos b) g, g=Cv. Then

 g·r = −Σ_p (1−cos b_p) g_p².

For every nonzero curl variation g, the actual finite-volume positive Wilson ground density is absolutely continuous with full support. The right side is strictly negative almost surely. Its expectation is −(1−c)||g||² by cubic symmetry, c=<cos b><1 at every finite positive U,K. Fatou and |g·r|<=||g||_infty Σ|r| give the actual-vacuum averaged bound

 liminf_(s→0) |s|^(-1) E_A Σ_p Var[ΔB_p | A] >= 2π(1−c)||g||²/||g||_infty.

This is a nonzero noise coefficient at any fixed finite coupling. It does not bound any one transverse Fourier derivative because correlated jumps may cancel in such a projection.

A second argument makes the obstruction independent of the chosen smooth mean. For a unit change along a single link e, periodicity gives ∫_(0)^(2π) ∂_e M_p dA_e=0 with other angles fixed. Hence ∫|∂_e M_p−C_pe| dA_e>=2π|C_pe|. The preceding actual Wilson ground work established a strictly positive uniform one-link conditional Haar floor δ(h)>0. Therefore E_A |∂_e M_p−C_pe|>=δ(h)|C_pe|. Each cubic link is incident on four plaquettes, so

 liminf_(s→0) |s|^(-1) E_A Σ_p Var[ΔB_p|A] >= 8π δ(h).

This is a topological integer-sector obstruction to differentiability of a stochastic lift with smooth periodic mean at fixed coupling, not a no-go for constructing periodic complex phase functions, electric generator operators, or an actual photon. Smooth averaged moments and even arbitrarily good soft equal-time noise cannot themselves remove integer jumps. One must construct an admissible periodic phase directly (possibly with cut-dependent repair) or use dynamical spectral bounds not requiring differentiation of stochastic lifts.

For the independent link construction, shared uniform thresholds provide an exact control: on changing representative continuously by s v and target by Δa*, integer-shift differences have scalar mean (Δa*−s v)/(2π); their variance is exactly frac(μ)(1−frac(μ)). This coupling minimizes scalar mean square jump for each link but does not defeat the plaquette integer lower bound.

## 4. Computational controls

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py. FFT applies C^+ on real cubic cochains. On five periodic sizes L=3,4,8,16,32, 12,400 sampled gauge-averaged lifts verify exact wrapping, dual closure and harmonic sector up to roundoff. Chosen compact configurations are synthetic tests, not large-volume actual-ground samples; analytic statements hold for every configuration. Conditional mgf upper bounds are tested analytically on four gauges, two momenta and four parameters each lattice. At the lowest mode L=32: variance prediction .2528555748, observed .2583578362; fourth moment .2035999054 vs rigorous bound 2.3016939014. All mode covariances decrease at the predicted quadratic rate. Gauge reparameterization with the same thresholds reproduces exact lift up to machine precision.

A six-step derivative calculation on L=4 compares universal integer lower bound to shared link rounding. At the largest-mismatch plaquette, analytic small-step coefficient 2π|r_p|=1.7995974996, observed lower bound/step=1.7995974661 at s=1e−6. The derivative variance lower bound grew from 17.963 at .1 to 1,799,597.466 at 1e−6 despite exact smooth conditional mean. This numerical experiment independently confirms the singular difference-quotient scaling. It is not a physical measurement. All verifier output frozen in photon.json.

No claim of a fixed-coupling acoustic pole, experimental photon, uniformly bounded squared string lengths or a completed compact Coulomb-phase theorem. The missing problem is now materially sharper: equal-time soft auxiliary lift noise has an elementary exact solution, while converting real stochastic lifts into differentiable electric phases encounters an intrinsic compact integer obstruction.
