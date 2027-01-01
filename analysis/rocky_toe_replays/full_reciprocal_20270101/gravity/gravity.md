# Full nonlinear continuum constraint closure, a metric-jet uniqueness certificate, and the charged Hopf obstruction

Continuation of the spin-3/2 reciprocal disagreement cone and Hopf cotangent reduction. The preceding work obtained the canonical kinetic coefficient 1/2 in dimension3 and exact curvature selection in a diagonal metric depending on one spatial coordinate. Here we remove that restriction at the continuum level, give an exact normal-coordinate jet certificate, directly test truly non-diagonal fields with all metric momenta and matter currents, and expose the difference between a continuum variational derivative sampled on a grid and the actual finite Hamiltonian bracket.

## 1. Unrestricted second-derivative potential uniqueness: exact local jet quotient

Assume a canonical spatial metric g_ij and symmetric contravariant momentum density π^ij, and require its momentum constraint to generate spatial diffeomorphisms. The normal constraint must be a scalar density. Restrict the pure-metric potential to local total derivative degree at most two, no background tensors, linear in second derivatives and quadratic in first derivatives, with constant coefficients in locally orthonormal units. This excludes f(R) with nonlinear powers, higher-derivative effective gravity, independent connection fields etc. (These are model restrictions, not consequences of the native discrete exchange.)

At any point choose normal coordinates g=I, ∂g=0. All second-order terms then become linear functionals of the second metric jet

    h_ij,kl = ∂k∂l g_ij,   symmetric in ij and kl.

There are 6×6=36 real jet coordinates in dimension3. A cubic coordinate transformation preserving metric and first derivatives has 3×10=30 coefficients C^i_jkl, symmetric in its three lower indices. Its induced second-jet change is h_ij,kl → h_ij,kl+C^i_jkl+C^j_ikl. In these same coordinates the Ricci tensor is linear:

    2 Ric_ij = Σ_k (h_kj,ki + h_ki,kj − h_ij,kk − h_kk,ij).

The verifier builds the complete integer 36×30 cubic gauge matrix G and the 6×36 doubled-Ricci matrix L. Exact ranks and composition are

    rank G=30, rank L=6, L G=0.

Therefore the jet quotient by all coordinate-gauge freedom is exactly the six-dimensional symmetric Ricci representation. Its only O3-invariant linear scalar is trace; invariance under merely the 48 signed coordinate permutations already forces all off-diagonal components zero and all diagonal coefficients equal (verified as an exact linear system). No separate first-derivative invariant survives normal coordinates. Restoring arbitrary coordinates gives a unique local two-derivative metric scalar R plus the arbitrary zeroth-order constant. The required density is consequently

    V = −κ √g R + Λ_c √g.

The overall κ and cosmological coefficient Λ_c are not determined by this uniqueness. This is the full tensor version of the prior diagonal restricted calculation. Hojman–Kuchař–Teitelboim's reconstruction of geometrodynamics has established general precedent (https://doi.org/10.1016/0003-4916(76)90112-3). The project's specific added ingredients are its spin-derived kinetic coefficient, explicit jet quotient and independent full nonlinear replay.

## 2. Exact full tensor off-shell closure fixes the kinetic normalization

Let d=3 (we keep d in one diagnostic) and use the canonical Poisson bracket. Consider the trial kinetic normal density

    H_K=(π_ij π^ij − β π²)/√g,   π=g_ij π^ij.

The preceding reciprocal spin representation supplies β=1/2; this is now independently tested against curvature. The velocity derivative v_ij=2(π_ij−β π g_ij)/√g. The full momentum constraint is

    D_i=−2 g_ij ∇_k π^jk (density covariant derivative).

Equivalently D[v]=∫π^ij L_v g_ij; it is the usual cotangent-lift moment map. Thus {D[v],D[w]}=D[[v,w]] by Lie representation and {D[v],H[N]}=H[v^i∂iN] for the scalar density H. No assumption of diagonal g or one-direction dependence is made.

The full metric variation on a periodic manifold is

    δ ∫ N√g R / δg_ij
       = √g [N(1/2 g^ij R−Ric^ij)+∇^i∇^j N−g^ij ΔN].

The kinetic and cosmological terms contain no metric derivatives; their local bracket parts cancel under antisymmetric smearing. Contract the remaining Hessians with v_ij. In any dimension the trace diagnostic yields

    (π_ij−β π g_ij)(∇^i∇^j N−g^ij ΔN)
     = π^ij ∇i∇j N + [(d−1)β−1]π ΔN.

Then integration by parts gives the exact full off-shell normal bracket, for W_i=N∂iM−M∂iN,

    {H[N],H[M]} = κ D[g^ij W_j]
      −2κ[(d−1)β−1]∫ W_i g^ij ∇_j π.

Here ∇_j π accounts for density weight one. At nonzero κ the unwanted trace-gradient term vanishes for every metric and momentum iff β=1/(d−1). In dimension3 this is exactly 1/2, independently selected by the earlier saturated three-record spinor dual cone. With β=1/2 the entire full continuum hypersurface-deformation algebra is recovered for every non-diagonal positive metric. κ>0 selects the usual Lorentzian sign convention, while κ's normalization and Λ_c remain unfixed. This is full continuum canonical GR under the specified covariance/action ansatz, not an autonomous discrete derivation.

## 3. Full reciprocal scalar and Maxwell common cone with Gauss correction

Use a canonical scalar (φ,Pφ), assumed minimally coupled:

    H_scalar=Pφ²/(2√g)+v²√g g^ij ∂iφ∂jφ/2+√g V(φ),
    D_i^scalar=Pφ ∂iφ.

Its normal bracket is v² D_scalar[g^ij W_j]. For the full three-component Maxwell vector A_i and electric density E^i, F_ij=∂iA_j−∂jA_i,

    H_E=U g_ij E^i E^j/(2√g),
    H_B=K√g g^ik g^jl F_ij F_kl/4.

Variation gives δH[N]/δA_i=−K ∂_j(N√g F^ji), δH[N]/δE^i=N U g_ij E^j/√g. Therefore the Maxwell bracket is

    U K D_cov^EM[g^ij W_j],  D_cov_i=F_ij E^j.

The true spatial diffeomorphism generator is D_diff_i=F_ijE^j−A_i G with Gauss G=∂_jE^j, so the required full identity is D_cov[v]=D_diff[v]+Gauss[v·A]. This correction is essential off Gauss shell. All gravity–matter cross terms cancel exactly since metric variations of minimally coupled matter are local and matter Hamiltonians contain no metric momenta or spatial derivatives of the metric. Independent matter canonical variables also commute.

Closure into one total deformation structure requires

    v²=UK=κ.

This recovers common gravity, scalar and Maxwell speed coefficient in the full non-diagonal geometry, not only the earlier stratified or diagonal models. Neither U,K separately nor absolute physical clock/spatial units are fixed. A compact interacting photon continuum is still not derived from this result.

## 4. Independent nonlinear three-dimensional tensor computation

Construct arbitrary periodically varying non-diagonal 3×3 metrics and symmetric momentum densities, with all six components active and a rigorously numerically positive metric (minimum sampled eigenvalue>.65 for smooth fields). Scalar and vector fields, two independent lapses, and non-diagonal Ricci components all vary along three coordinates. Evaluate full Christoffels, Ricci, lapse Hessians, kinetic and matter metric gradients and canonical brackets using spectral differentiation. The continuum formulas are evaluated independently from the algebraic trace identity; they are not used as a hardcoded answer.

| Grid | Full gravity bracket residual | Combined gravity+scalar+Maxwell residual |
|---|---:|---:|
| 9³ | 3.55e−15 | 1.19e−5 |
| 13³ | 3.55e−15 | 1.29e−8 |
| 17³ | 7.11e−15 | 6.47e−12 |
| 21³ | 3.55e−15 | 1.07e−14 |

At 21³ the total bracket is 20.769494851482982 vs target20.769494851482970. Metric cross term cancellation is exactly zero numerically at the same resolution. These particular spectral test functions make the gravity continuum-form contraction remarkably accurate even on small grids; this is NOT the actual finite functional gradient (see section5).

Wrong trace coefficient β=.42 gives a full gravitational bracket miss of5.16716284337. The independently evaluated analytic trace-gradient obstruction explains the difference with residual1.78e−15, directly validating the β=1/2 selection beyond a linearized metric.

Off Gauss shell (maximum divergence .38890948) the total bracket differs from the ordinary diffeomorphism generator by1.25233190494. Including the exact Gauss correction leaves residual1.02e−14. Thus Gauss correction is numerically distinguished, not assumed zero.

## 5. Finite HDA obstruction: compute the actual discretized action gradient, not a sampled continuum derivative

A major numerical issue is that the continuum curvature variational derivative assumes a Leibniz rule and cannot simply be called the derivative of the finite sampled curvature. The finite Hamiltonian defined by quadrature of sampled √g R with spectral derivatives is a different algebraic object.

We independently implement the exact tangent derivative of this finite object: δg⁻¹=−g⁻¹δg g⁻¹, δ√g, derivatives of every Christoffel term and every Ricci product, applying the actual finite spectral operator to each tangent. For each lapse the tangent direction is the other lapse times the canonical kinetic velocity, giving the true finite canonical HH cross bracket; no continuum Palatini derivative is used for this calculation. At 9³ an independent five-point central difference of the finite curvature functional agrees with the tangent result within3.93e−11.

| Grid | True finite HH bracket error, smooth fields | True finite HH bracket error, cutoff-frequency fields |
|---|---:|---:|
| 9³ | 1.46e−4 | 3.60287 |
| 13³ | 1.54e−7 | 6.44418 |
| 17³ | 1.16e−10 | 11.51485 |
| 21³ | 1.28e−13 | not tested |

For the rough fields the sampled *continuum* Palatini bracket falsely looks closed to ≤8.18e−14, while the true finite gradient emphatically fails. This is a concrete falsifier for claiming finite HDA from converged smooth-field tests alone. The rough family varies its frequency with resolution, and demonstrates failure of uniform closure, not failure of convergence for a fixed smooth metric.

Independent discrete D,D and D,H gradients also use the actual sampled D[v]=Σ π L_v g, integrating the spectral derivative by parts as a finite matrix operator, and for D,H use the exact curvature tangent derivative along L_vg. On 21³ smooth fields D,D error5.55e−17 and D,H error6.52e−14. In the cutoff family D,H errors at9³,13³,17³ increase from .04878 to .77526 to2.49751. The particular D,D test functions happen to give tiny residuals, but there is an independent exact-mode counterexample to uniform D,D closure: on odd q-grid in one direction define v=e^ix,w=1,f=e^(imx) with m=(q−1)/2. The spectral derivative wraps frequency m+1 to −m. The difference between the discrete commutator L_v L_w−L_w L_v and L_[v,w] on f has coefficient −qm multiplying e^i(m+1)x. Exact coefficients −10,−36,−78,−136,−210 at q=5,9,13,17,21, verified by independent DFT. Complex mode counterexample implies some real input combination also fails.

More generally a finite commutative pointwise site function algebra has no nonzero derivation: each site idempotent e_i gives D e_i=D(e_i²)=2 e_i D e_i, so D e_i=0, and the e_i span. Exact linear ranks n² across n2,...,9 verify this elementary obstruction. A nontrivial exact finite algebra cannot implement the unmodified continuum product-rule derivations on sitewise scalars. Noncommutative matrix exchange is a genuine possible alternative because commutators preserve matrix multiplication's Leibniz rule, but inner derivations preserve the fixed trace. If that fixed trace approximates coordinate-volume integration of scalars, only divergence-free continuum vector fields preserve it; general spatial diffeomorphisms require a dynamical measure/volume density, a different representation, or higher operations. No perfect finite action is yet supplied.

## 6. Charged Hopf shape variables produce an explicit on-constraint HDA anomaly

The previous homogeneous Hopf cotangent quotient gives canonical shape q,p when the right SU2 moment map μ=0. At nonzero retained coadjoint charge the symplectic structure carries Yang-monopole curvature. Use the exact north-pole bracket from the preceding packet: at p=(0,0,0,0,1),

    {q_0(x),q_1(y)}=−μ_1(x)δ(x−y)/2.

Interpret q as the five physical traceless log-metric coordinates. This *is* precisely the identification we test, not an assumption that any charged canonicalization must fail. Use the orthonormal traceless basis E0=diag(1,−1,0)/√2,E1=diag(1,1,−2)/√6, E2,E3,E4 offdiagonal xy,xz,yz. Choose on a periodic 3-torus:

* g=I (q=0), constant shape momentum north p, canonical trace momentum Pα=√6, so H_K=0 and D_ADM=0; set Λ_c=0.
* μ_1=c cos x cos y, μ_2=√(ℓ²−μ_1²), μ_3=0, with 0<c<ℓ (fixed nonzero coadjoint orbit length).
* Lapses N=cos x,M=cos y.

This has an explicit Hopf lift z=(1,0,...,0) at every point and vertical covector equal to the SU2 charge generators; the horizontal shape coordinates are zero. R=0, and no ordinary matter is present. At flat metric the curvature functional derivative along each traceless q_A is −κ E_A^ij ∂i∂j lapse. N and M project only onto E0,E1, and their antisymmetric product is κ² cos x cos y /√3. The additional potential–potential bracket due to the noncommuting q is therefore

    anomalous {V[N],V[M]} = −(κ²/2√3) ∫ μ_1 cos x cos y
                         = −κ² c π³/√3 ≠ 0.

The charged q-q kinetic correction vanishes at this flat null configuration: shape metric derivative is zero at the origin of traceless log coordinates (E_S=I+O(S²)), and the radial derivative proportional to H_K vanishes. The ordinary canonical HH part is D, zero for the constant momentum chosen. Thus the bare ADM constraints are violated dynamically **on their own common zero set** if this nonzero charged fiber is retained while its raw q is used as the metric. The independent periodic grid check at c=.2,κ=1 gives anomaly−3.580296437587823, in agreement with the exact expression. This is a conditional but concrete obstruction, not a rank argument or a claim that all charged reductions are impossible.

Possible local repair: the reduced cotangent one-form in a local section has θ=(x+⟨μ,A(p)⟩)·dp+θ_orbit. Set canonical q_can=q−⟨μ,A(p)⟩ and define metric using q_can instead. This absorbs curvature locally into canonical variables, with remaining coadjoint-orbit symplectic data. But q_can differs from the raw error-deficit shape and changes with gauge patches. Global triviality is also impossible: the unit-charge coadjoint orbit S² associated to the Hopf principal SU2 bundle gives the twistor space S7×_{SU2}S²≅CP³→S4, not S4×S² (in CP³ the H² generator has nonzero square, unlike the S² generator in the product). Additional connection/orbit contributions to spatial momentum constraints, or a real dynamical selection of the neutral sector μ=0, are thus essential. The charged anomaly does not exclude such a completed coupled theory.

## Replay / precise boundaries

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gravity.py

Uses NumPy, SciPy (none in the new verifier beyond environment dependencies), SymPy. Exact tests: 36×30 second metric-jet coordinate gauge, full Ricci quotient, signed permutations invariant, symbolic general-d β trace obstruction, charged bracket, finite derivation ranks. Numerical: all full nonlinear continuum derivative checks; independently computed actual finite tangent gradients, finite differences, full diffeo cross brackets, rough cutoff controls and explicit Fourier alias phases. All exact symbolic and numerical computations passed. These full continuum identities show the spin-derived local coefficient is the one demanded by conventional closure under stated locality/covariance assumptions. They do not establish an exact finite native exchange realization, select κ or Λ, or derive full Einstein dynamics independently of canonical phase-space and hypersurface-symmetry assumptions.

## 7. Conditional microscopic static curvature/gauge energy from one supplied syndrome spectrum

To look for a sign-correct curvature energy rather than simply imposing the constraint-selected potential, consider a gapped positive **scalar** syndrome oscillator field with supplied spatial covariant Laplacian L=−D²+ξR, mass m, and proper-time UV cutoff ε. Its static bosonic zero-point energy (one real trace normalization; charged complex scalar doubles the coefficients) is, up to geometry-independent subtraction,

    E_reg = −ℏ/(4√π) ∫_ε^∞ dt t^(−3/2) e^(−m²t) Tr exp(−t L).

This is the standard proper-time representation of (ℏ/2)Tr√(m²+L). Vassilevich's heat-kernel coefficient table (https://arxiv.org/abs/hep-th/0306138) gives, in dimension3, scalar a1=(1/6−ξ)R and connection contribution to a2=Ω_ijΩ^ij/12. For a U(1) charge q, Ω=i q F, so this contribution is −q²F²/12. Therefore the same static syndrome vacuum produces

    E_curv = −κ_ind ∫√g R,     κ_ind=ℏ(1/6−ξ)/(32π²) ∫_ε^∞ dt t^(−2)e^(−m²t),
    E_mag = +κ_F ∫√g F²,     κ_F=ℏ q²/(384π²) ∫_ε^∞ dt t^(−1)e^(−m²t).

The two signs are correct for a minimally coupled boson. Crucially, the curvature sign is not generic to positivity of the syndrome spectrum: ξ=1/6 removes this curvature coefficient; ξ>1/6 reverses it. Also the curvature coefficient has a power UV divergence while the magnetic coefficient has logarithmic divergence. The regulator, field species, nonminimal coupling, and metric Laplacian are supplied. No absolute or relative coupling derives from the tree/Clifford data. This is a conditional route to the spatial curvature energy *distinct from the passive adiabatic inertia* obstruction. It is standard induced-gravity/heat-kernel mathematics applied to the proposed syndrome vacuum, not a new generic heat-kernel theorem.

Independent exact-spectrum controls: unit S³, eigenvalues l(l+2)+6ξ, multiplicities (l+1)², compared to a flat cubic T³ of equal volume2π² (exact Fourier spectrum); Poisson-resummed sums at small t avoid cancellation. A quantized uniform magnetic flux on the flat torus gives Landau spectrum (2n+1)B+(2πk/L)² with unit flux degeneracy and B=2π/L². The exact heat trace is θ_circle/(2 sinh Bt), whose short-time magnetic correction has precisely the above sign. Compute regulated energy differences by convergent proper-time quadrature with mass2 at six cutoffs. At ε=.0003:

| case | actual spectral vacuum-energy difference | leading curvature/magnetic coefficient |
|---|---:|---:|
| S³ vs T³, ξ=0 | −206.73511934 | −206.54612885 |
| S³ vs T³, ξ=1/6 | +.00595531 | 0 |
| S³ vs T³, ξ=1/4 | +103.23129189 | +103.27306442 |
| One magnetic flux vs zero | +.05156343 | +.04740413 |

The dominant curvature terms converge with relative discrepancies .092% and .040%; the magnetic log convergence is slower (8.77% here). The vacuum on the positively curved space is preferred for the minimal scalar and disfavored for ξ=.25, despite both supplied operators being positive (mass2). This establishes the sign mechanism and its limitation by direct spectral calculation. It does not show the native microscopic syndrome Hamiltonian is this scalar Laplacian or generate a full relativistic stress tensor, and the two induced coefficients do not automatically satisfy the canonical common-cone normalization. The additional verifier is part of the same standalone gravity.py replay and its frozen JSON.
