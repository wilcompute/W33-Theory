# Compact normalized charge dressing: phase topology obstruction and multiscale amplitude criterion

Reviewed last accessible supplied commit 1dd4ddd94 (Life v0.22) https://github.com/wilcompute/W33-Theory/commit/1dd4ddd94; current master history endpoint inaccessible through public web. Primary relevant prior art: Fröhlich–Marchetti https://arxiv.org/abs/hep-th/9812004 on gauge-invariant charged fields built by fluctuating Mandelstam strings (3D XY auxiliary measures); this motivates, rather than makes novel, auxiliary XY construction. Our contribution is the Hamiltonian normalized response criterion, exact phase-only obstruction, multiscale amplitude sufficient condition and native compact controls. Fixed-coupling compact phase precedents Guth https://doi.org/10.1103/PhysRevD.21.2291 and Fröhlich–Spencer https://doi.org/10.1007/BF01213610 remain Euclidean cases, not a transfer proof for native Hamiltonian. No claim of solved compact Coulomb phase.

## 1. Setup and exact normalized Dirichlet energy

Finite grounded connected graph, interior incidence D, G=(DDᵀ)^−1, P_T=I−DᵀGD. Compact rotor gauge angles θ∈T^links, H_g=(U/2)E² + V(θ), E=−i∂; V=−KΣ_p cos(c_p·θ), gauge invariant, each edge belongs to at most m faces uniformly in volume. At fixed U>0,K finite, unique smooth positive vacuum Ω real gauge invariant, energy Eg and DEΩ=0. Let complex scalar dressing F(θ) transform F(θ+Dᵀα)=e^(iα_x)F(θ), so ΩF lies exactly in static unit charge sector (one flux exits grounded boundary). For F in weighted H¹, exact ground transform:
 ε(F)=〈ΩF,(H_g−Eg)ΩF〉/||ΩF||²
 = (U/2) 〈||∇F||²〉_(Ω²) / 〈|F|²〉_(Ω²).
Gauge covariance gives D∇F=iδ_x F weakly. Orthogonal split yields
 ε(F)= (U/2)Gxx + (U/2)〈||P_T ∇F||²〉/〈|F|²〉.
This identity keeps integer compact charge and explains the desired normalization: need bounded transverse response, not solely bare path overlap. All finite graphs exact and no gauge fixing required.

## 2. New theorem: phase-only compact dressings necessarily carry divergent string energy

Any finite-energy unit-modulus equivariant f:T^E→S¹ has integer winding vector n∈Z^E with Dn=δ_x. This holds for H¹, not just smooth. Proof: j=−i f̄∇f real L². Weak curl j=−i d f̄∧df=0 (bounded H¹ product rule by mollification, derivatives tangent to S¹ and hence wedge zero). Hodge/Fourier decomposition of closed L² 1-form on torus gives j=n+∇φ with n constant real, φ real periodic H¹. Then e^(−iφ) f∈H¹ solves ∇=i n times itself; periodic nonzero solution forces n integer. Gauge equivariance implies D j=δ_x weakly and hence Dn=δ_x by averaging. For almost every coordinate circle, integral of j_e is 2πn_e because φ periodic in slices. Integer-flow decomposition implies Σ n_e²≥dist(x,ground): there is unit directed path to boundary, residual cycles/flows only add squares.

Key local ground-density contrast bound uniform in volume: for any link e, two starting angle configurations differing only θ_e, apply vacuum Feynman-Kac at fixed time τ:
 e^(−τEg)Ω(θ)=E_θ[exp(−∫_0^τ V(B_s)ds) Ω(B_τ)].
Other coordinate Brownian paths are independent of link e. Separate V=V_not(e)+V_touch(e), with |V_touch|≤K m. Condition on all other paths; local time-integral weight between e^(−Kmτ) and e^(Kmτ). Integrate over local endpoint using circle heat kernel pτ of U/2 ∂². Ratio of the resulting Ω values at fixed other coordinates bounded
 C=e^(2Kmτ) sup_{a,b,z} pτ(a,z)/pτ(b,z)<∞,
uniform lattice volume. Positivity of Ω and other weights makes comparison valid without assuming factorization. Thus conditional density Ω² along any single coordinate circle has max/min ratio≤C². Normalized weighted integral of |∂_e f|² at fixed others is at least C^-2 times the uniform circle integral of j_e², and this ≥C^-2 n_e² by Cauchy. Sum edges:
 ε(f) ≥ U/(2C²) ∑ n_e² ≥ U dist(x,ground)/(2C²).
This diverges for a bulk charge at any fixed finite U,K and bounded face incidence. If |F|≤1 and pointwise |F|≥η>0 uniformly, its phase f is H¹ and |∂F|²≥η² |∂f|², denominator≤1, so same bound multiplied η². Weighted H¹ equals ordinary H¹ for each finite graph since Ω strictly positive smooth compact.

Explicit C bound from wrapped Gaussian heat kernel:
 sup/min≤e^[π²/(2Uτ)] [1+2Σ_{j≥1}e^{−(2j−1)²π²/(2Uτ)}].
Choose τ=π/(2√(KmU)) for K>0; log C≤2π√(Km/U)+small log-tail. At U1,K10,m6 certified string coefficient from this bound ~2.66265e−43 per lattice step: extremely conservative but positive. At K0 take τ→∞, Ω uniform, coefficient exactly U/2. Therefore even a genuine deconfined compact phase cannot have an everywhere-unit-modulus finite-energy static charge dressing; its normalized wavefunction ratio must possess zeros or near-zero regions (no uniform pointwise amplitude floor). This is a restriction on dressing ansatz, NOT confinement of arbitrary physical charged states. A phase discontinuity with H¹ unit modulus is covered by the proof; non-H¹ states have infinite variational energy. This rigorously identifies amplitude as essential rather than merely a normalization nuisance.

## 3. Conditional auxiliary XY dressing and normalized response criterion

Grounded auxiliary site φ variables ∈U(1), boundary phase0, conditional measure proportional exp[λΣ_e cos(φ_head−φ_tail−θ_e)], λ>0. F_x(θ)=〈e^(iφ_x)〉_(aux|θ). Under gauge shift θ+Dᵀα change φ→φ+α, giving exact equivariance. The ratio to conditional partition includes neutral auxiliary loops and is not a fixed unnormalized bare Wilson path sum; closely related to established fluctuating-string/XY measures (Fröhlich–Marchetti). Define regularized phase F_ε=F/(|F|²+ε²)^(1/2), ε>0, bounded≤1, smooth and equivariant, but retains zeros/weak modulus. Exact derivative
 ∂_e F=λ Cov_aux[e^(iφ_x), sin(φ_head−φ_tail−θ_e)]
 and ∂_e F_ε=∂F/s−F Re(F̄∂F)/s³, s=sqrt(|F|²+ε²).
Thus |∂F_ε|²≤λ² |Cov|²/(|F|²+ε²), and projected transverse form criterion in section1: if ground-weighted denominator≥c>0 and normalized connected response has volume-uniform ℓ² bound (e.g. shell response L² per edge decays (1+r)^−2 in 3D), finite charged energy follows. This is a concrete auxiliary observable to verify; neither bound established for native fixed-ratio compact ground. Uniform pointwise |F_ε| floor is forbidden as above. In noncompact harmonic auxiliary model, φ mean GDθ, covariance independent θ, F=const e^(i(GDθ)_x); normalized f has exactly longitudinal derivative (Coulomb energy), but not globally periodic on compact torus. Compact vortices/zeros are the missing energy response.

Near a regular zero of complex F (rank-two real Jacobian), coarea coordinates z=F give a local phase-gradient contribution ~1/(|z|²+ε²) and typical energy growth log(1/ε) as ε→0; norm deficit behaves ε² log(1/ε). This is a local regular-zero diagnostic, not a theorem all zero sets are regular. Simply normalizing toward unit phase can diverge despite norm→1. On a grounded tree the auxiliary XY conditional variable increments independently distributed; F_x=e^(i Wilson path phase) [I1(λ)/I0(λ)]^dist. Regularized normalization changes only constant magnitude, exact energy U dist/2, loops crucial.

## 4. Corrected multiscale normalized transfer sufficient condition

Choose vertices x_j moving from charged x to ground, block scales R_j growing geometrically, functions f_j with gauge character ρ_j=δ_(x_j)−δ_(x_{j+1}) (terminal ground omitted), |f_j|≤1. E.g. conditional compact XY two-point functions within blocks, free auxiliary boundary except terminal ground, with amplitude regulator. Product F=∏ f_j telescopes to exact source-to-ground charge. Without independence,
 〈|F|²〉≥1−Σ_j〈1−|f_j|²〉.
Critical correction: cannot ask full gradient energies of point-to-point transfers to decay like1/R_j while norms remain near1. Each transfer has unavoidable longitudinal Gauss cost ||DᵀGρ_j||²〈|f_j|²〉; resistance between distinct vertices bounded below at bounded degree, so summing those full costs is impossible. Instead cancel all longitudinal gradients exactly:
 D∇F=iδ_x F,
 P_T∇F=Σ_j (P_T∇f_j) ∏_{k≠j} f_k.
By Minkowski,
 sqrt(〈||P_T∇F||²〉)≤Σ_j sqrt(T_j), T_j=〈||P_T∇f_j||²〉.
Therefore
 ε(F) ≤ U Gxx/2 + [U/2](Σ_j sqrt(T_j))²/[1−Σ_j ε_j],
where ε_j=〈1−|f_j|²〉 and sum deficits<1. Geometric R_j with T_j=O(R_j^-a) for any a>0 and summable defects suffice for uniform charged energy. No independence or support-overlap assumption on nonlocal P_T. Local full gradient longitudinal endpoint fields telescope; finite total source energy is not accumulated at each scale. This is exact sufficient criterion for normalized multiscale dressing at fixed compact coupling. Constructing local block functions with decaying transverse response yet summable average deficits remains open. Phase-only theorem rules out pointwise positive floor but not rare small-modulus configurations. Tree/fixed disjoint block chains are negative controls: repeating equal transfer blocks is not this scale-decaying criterion.

## 5. Finite rotor / auxiliary tests and neutral flux control
Numerical replay on grounded tetra (three interior vertices, fourth grounded, all four face cosine terms) from dec29m neutral compact rotor ground in integer flux cycle basis; gauge fix boundary link angles zero only for integration (full six derivatives computed before setting), direct angular quadrature of conditional auxiliary XY φ and compact ground angular density Ω². Values/precision below. Separate actual neutral compact rotor sine-flux spectral replay checks finite shell modes, not a spatial photon pole. No fixed-coupling charged bound/propagating photon proven. No push.

Geometric lower control for corrected multiscale criterion: if f_j depends only on block edge set B, pointwise minimal supported flow gives ||∇f_j||²≥|f_j|² ρ_jᵀG_Bρ_j (G_B pseudoinverse for free block). Subtract global longitudinal cost to get ||P_T∇f_j||²≥|f_j|² ρ_jᵀ(G_B−G_global)ρ_j. Native free primitive n³ blocks, endpoints at (n/4,n/2,n/2), (3n/4,n/2,n/2), compare periodic size8n via Fourier Green. n8,16,32 free resistance .189479440,.186958601,.186588369; periodic .175098903,.180813822,.183682973; excess .014380537,.006144779,.002905396; n×excess .115044,.098316,.092973. CG residuals <9e−12. This numerical geometry comparator supports O(1/R) minimum transverse tail target (not proof compact response saturates), while full longitudinal cost remains constant.

Compact auxiliary controls Na12 gauge-angle grid, Nφ16 auxiliary phases, λ=.5,1,2,4, U1 K=0,.3,1,3,8; λ1 Ward residual<1.8e−13, λ2<1e−8, λ4 coarse alias residual6.6e−5 exploratory. At K3 projected exact static charge gap .250230028, previous bare electrical path trial .291938. λ2 ε=.2 normalized conditional trial energy .251189969, norm .948225467; ε=.5 .251180060. λ1 has min raw modulus²1.1144e−7 on grid; ε=0 phase-only energy 1.27531 at K3 and1399.70 at K0, strongly sensitive to angular grid (not certified divergence of specific function). ε=.05 norm .9942511, energy .254234873; ε=.2 .254136752. Refine Na16,Nφ20 λ1 K3 ward<1.14e−14, ε0 energy .686427 (grid sensitivity), ε=.05 .254201960, ε=.2 .254136696 (stable regulator). At K8 some trial estimates below projected Ritz charged energies because ground/charge integer flux cutoff not exact; not a variational contradiction. No certified thermodynamic estimate. The finite graph demonstrates regulator improves charged trial while retaining near-unit mean norm.

Neutral compact tetra actual sine-loop flux spectrum, U1: K0 dominant peak1.5 weight1 (electric loop, not photon); K=.3 peak1.444778 weight.7430; K1 peak1.680115 weight.8572; K3 peak3.042842 weight.9430; K8 R6 peak5.255708 weight.9818 vs harmonic2√8=5.656854, neutral flux cutoff boundary6.1e−6. All three independent cycle modes included; two face probes, aggregate near-degenerate numerical cutoff split. Finite shell oscillator approaches harmonic with K, no spatial momentum/thermodynamic linear pole shown.

Live GitHub connector fetched current master SHA 800c88ea7de13dfb61862428c043ae5e52a74960 (Pass13128 reserved, Claude track). Metadata returned but no file/diff payload; prior visible compact packet read. Primary auxiliary random-string precedent Fröhlich–Marchetti cited above. Wrapped heat kernel contrast numerical checks: U1,K3,m2 coefficient2.13834e−14; native m6,K10 coefficient2.66265e−43, K45 coefficient1.05440e−90. These tiny but nonzero lower bounds explain why phase-only obstruction can be invisible in practical finite weak-coupling numerics.

Replay dec29n_photon.mjs (auxiliary quadrature, heat contrast, resistance), dec29n_photon.flux.mjs, JSON. No push.

Final λ2 refined Na16,Nφ20: Ward residual6.34e−13, K3 ε=.2 norm .948225496 and trial .251185179 (stable from .251189969), ε=.5 .251180025. ε0 changes from .275070 to .251346 due singular sampling; K0 ε0 from185.89 to6.08, while ε=.5 .988957. This emphasizes not to infer actual phase-only integrability/energy from a finite angular mesh near zeros. Regulated results stable at K3. Complete JSON updated.

