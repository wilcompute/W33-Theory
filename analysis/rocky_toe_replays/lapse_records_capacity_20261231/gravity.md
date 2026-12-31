# Exact leading normal-normal lapse bracket, and a reciprocal matter obstruction

## Scope and baseline

The endpoint-coupled native Freudenthal gravity symbol at master f32b92d resolves constant-lapse linear constraint preservation and has an exact Einstein spatial Hessian and normalized long-wave DeWitt kinetic tensor. It is a supplied continuous-time canonical quadratic comparator. Here we promote the lapse to an independent scalar at each vertex. The central result is POSITIVE for pure geometry at the first nonzero perturbative order, but NEGATIVE for a natural scalar matter discretization at the next matter order. This neither closes the full nonlinear hypersurface algebra nor derives an information-system TOE.

## 1. Exact arbitrary-lapse normal bracket

Use 7 oriented positive binary edge directions e, ordered lexicographically, g=I−J/4, r=Hc and c_e=l_e²(1+z^e). For phase z define S_e(z)=1+z^(−e), D_e(z)=1−z^(−e), with both diagonal in e. The previous kinetic symbol is M(z)=S† A S+D† B D. For real vertex lapse N, take kinetic density K(N)=1/2 Σ_x N_x[(Sp)_x^T A (Sp)_x+(Dp)_x^T B (Dp)_x], i.e. each coefficient belongs to the common vertex, not an arbitrary edge midpoint. Let the linear scalar curvature constraint C(N) have gradient r(N). This local assignment determines the first nonzero momentum term in the normal bracket of C+K+quadratic potential. The curvature-curvature and kinetic-kinetic brackets vanish at this order. Linear scalar constraints alone commute; the new check is between linear curvature and quadratic momentum.

For two Fourier lapses N_z and M_w with product phase zw, define u(z)=A S(z)r(z) and v(z)=B D(z)r(z). The gradient with respect to p of the O(p) normal bracket is

 F_e=(1+z^e w^e)[u_e(z)−u_e(w)]+(1−z^e w^e)[v_e(z)−v_e(w)].

The overall sign reverses when the scalar curvature constraint is assigned the physical ADM potential sign −C. The previous stable normalized kinetic satisfies exact Laurent identities

 u_e(z)=z^e+z^(−e)−2,
 v_e(z)=z^e−z^(−e)+e·W(z),

where W_a=v_axis(a)−(z_a−z_a^-1). For all 7 directions, these are polynomial identities, not low-momentum fits. In fact each of the 19 basis solutions of the entire 56-coefficient endpoint constraint kernel obeys the same forms with a common scalar multiplier α on the first terms and a solution-dependent W. Linear combinations preserve the identities. The new verifier computes the original rational 262×56 system, its kernel and all 19 identity pairs.

Let p=z^e and t=w^e. The scalar algebraic identity

 (1+pt)(p+p^-1−t−t^-1)+(1−pt)(p−p^-1−t+t^-1)=0

eliminates the non-gradient terms exactly. Thus F_e=(1−(zw)^e)e·[W(z)−W(w)] and

 F=G(zw) ξ,   ξ=−(1/2) g^-1[W(z)−W(w)],

with G_e(z)=2(z^e−1)e^Tg. There is no nonlocal division by coordinate differences; no singular axes; the formula covers ALL momenta including product zw=1. In real space the shift is a local bilinear expression of the two lapse fields and a fixed fourteen-shift odd difference operator W. The normalized member has W=−2ik+O(k³), so ξ=i g^-1(k−l)+O(k³+l³) in the C+K sign convention. Using the physical −C sign produces the conventional sign of the ADM normal bracket for the chosen Poisson convention. Both the derivative coefficient and g are the same as the long-wave metric derived earlier. This is a meaningful arbitrary-lapse property beyond the constant-lapse constraint, but only the O(p) normal-normal term is proved. The O(qp), nonlinear shift algebra, field-dependent metric structure function, and Hamiltonian evolution with higher-order constraints are open.

## 2. Scalar matter: seven independent currents violate the three-component shared shift at finite wavelength

Use the native positive Freudenthal scalar with one canonical (φ_x,π_x) per vertex, volume v0=1/2 and link weights w_e=3/8 for Hamming weight 1,3, 1/8 for Hamming weight 2. This is the prior dual/Hodge comparator; its exact spatial tensor is Σ w_e ee^T =g^-1/2, ensuring the same leading scalar cone as the gravitational and electromagnetic sectors. With independent vertex lapse N, the natural endpoint-averaged minimal scalar Hamiltonian is

 H_m(N)=Σ_x N_x π_x²/(2v0)+Σ_(x,e) w_e (N_x+N_(x+e))(φ_(x+e)−φ_x)²/4.

This assumes no gravitational-momentum dependence in the matter Hamiltonian. At flat q=p_grav=0, metric-dependent matter corrections to this leading quadratic Hamiltonian cause no extra Poisson terms at matter order two (the gravitational kinetic derivative vanishes, and C is a function of q). For opposite momenta z and z^-1, the normal bracket is

 {H_m(N_z),H_m(M_z^-1)}=Σ_e [w_e/(2v0)](z^e−z^-e) J_e,
 J_e=Σ_x π_x(φ_(x−e)−φ_(x+e)).

For real cosine/sine lapses from the same wavevector, multiply this by −1/(2i), giving coefficients −w_e sin(k·e)/(2v0). Translation-invariant quadratic currents J_e are independent on the 4³ periodic lattice: the φ and π shifts are independent matrix entries, and each e differs from all other ±e. The seven sine functions of the lapse modes are also independent; exact rank seven from the 64 integer-quarter-turn modes. A common spatial shift ξ for the gravitational and matter systems has only three components at total momentum zero. Any scalar momentum constraint linear in that shift has a span of dimension at most three, regardless of the choice of local derivative in it. It cannot reproduce the rank-seven family of matter normal brackets. This remains true for any nonzero weights on the seven links. More generally merely truncating to three distinct axes cannot repair this particular shared shift: W has all seven binary direction pairs in its Laurent support and rank 3. Three independent scalar currents would force equality of row spaces, which is impossible unless all unused shift coefficients vanished. Fewer than three independent link directions cannot provide a positive nondegenerate scalar cone in three dimensions.

A completely explicit witness uses the following real cosine/sine lapse pairs of quarter-turn wavevector k=(π/2)n and combination weight:

 n=(0,0,1): 85/137
 n=(0,1,0): 85/137
 n=(0,1,1): −392/137
 n=(1,0,0): 1.

The gravitational shifts cancel exactly under the weighted sum. The scalar seven directional sine coefficients in lex order are (−307/137, −307/137, 170/137, 1, −170/137, −170/137, 307/137). Evaluate at π_0=1, φ_(0,0,1)=1 and all other matter variables zero. The combined scalar bracket is exactly −(307/137)(3/8)=−921/1096. A direct real-space Hamiltonian bracket on the 4³ torus gives −0.8403284671532848, matching exactly within roundoff. This rules out an identity with the universal gravitational shift in the stated natural minimally coupled ansatz at matter-quadratic order; it is not a universal no-go for all modified scalar theories. It is an off-shell algebra comparison at a specified flat gravitational phase point, not a solution of nonlinear gravitational constraints with matter sources.

At long wavelengths the seven sine coefficients reduce to projections onto three momenta and the scalar generator reduces to the standard continuum one with coefficient (1/v0)Σ w_e ee^T=g^-1. The obstruction therefore specifically concerns finite wavelength and does not invalidate the continuum cone found earlier. A successful repair would require collective rather than independent link matter kinetic terms, nonminimal gravitational momentum terms, additional constraint channels, or a changed lattice representation of lapse transformations. In particular, one should solve the analogue of the exact Laurent closure equation for the full mixed matter-gravity Hamiltonian instead of separately fitting wave speeds.

## 3. Parallel work, verification and limits

Pass13155 (e9f6437) derived a weak-field static shared-light matter relation and improved free-body orbit estimates to .978±.048 of smooth theory after removing idle pushes. Those are important dynamical comparators, whereas the present test supplies an independent exact arbitrary-lapse algebra; it detects a reciprocal matter obstruction not testable by a single orbit or dispersion metric. At the time of reading, f32b92d remained master and Pass13156 was not yet present. Related primary literature: Bonzom and Dittrich, Dirac's discrete hypersurface deformation algebras, https://arxiv.org/abs/1304.5983, and Dittrich/Höhn, https://arxiv.org/abs/0912.1817. They establish discrete Hamiltonian constraint frameworks in specified geometric sectors; this calculation is specific to the seven-edge spatial Freudenthal regulator.

Replay OPENBLAS_NUM_THREADS=1 python gravity.py. NumPy/SymPy only; self-contained rational curvature assembly from previous verified packet, exact symbolic Laurent identities for all 19 constant-lapse kinetic solutions, exact gravitational shift and scalar rank witness, and direct real-space bracket. Frozen gravity.json includes W coefficients, witness and computed ranks. All assertions passed. The complete nonlinear pure gravity or dimension-independent matter coupling is not solved, no physical TOE is claimed.
