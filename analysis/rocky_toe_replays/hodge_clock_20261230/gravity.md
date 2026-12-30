# Coupled metric-matter closure and its exact common-cone selection in 1+1 dimensions

Baseline: master 2443697, `analysis/rocky_toe_replays/winner_exchange_20261230/README.md`, plus the previous chord-information and dec30ff gravity reports. The parallel winner experiment explicitly distinguishes density from integrated mass and uses a supplied normalization for matched rest sources. The previous dec30ff test found that local matter H_i alone generate the full quadratic algebra and their nearest-neighbor shift family fails to close; a canonical metric shift repairs the mixed continuum bracket but does not supply a normal generator. Here we construct the missing normal generator in a **supplied, genuinely coupled 1+1 dimensional dilaton gravity comparator**. We solve its continuum constraint closure exactly and evolve moving matter on a curved metric. No 3+1 graviton or derivation from records is claimed.

## 1. Canonical metric and a compensating gravity constraint

On a spatial circle, take the canonical pairs (λ,P), (Φ,Π), and (q,p). The spatial metric is g_xx=e^(2λ), with ρ=e^λ (the physical length measure); write a=e^(-λ). Φ is an independent gravitational dilaton, not the matter scalar. For smooth periodic fields define

    D_g[v] = ∫ v(P λ' + Π Φ' − P') dx,
    D_m[v] = ∫ v p q' dx,
    H_g[N] = ∫ [−N a PΠ − N' a Φ' + N ρ V(Φ)] dx,
    H_m[N] = ∫ N [a(A p²+B q'²)/2 + ρ W(q)] dx.

A,B positive constants for now. This is not the positive matter Hamiltonian misidentified as a constraint. The gravitational kinetic form −PΠ has both signs; it permits nontrivial H=H_g+H_m=0. Under D_g, λ transforms by vλ'+v' and Φ, q by ordinary scalar transport vΦ', vq'. Their conjugate momenta are densities. In particular the correct spatial metric transformation is δg_xx=v(g_xx)'+2v'g_xx. This derives from canonical action, not changing weights after an evolution.

For A=B=1 the construction is the standard generally covariant class with action (up to spatial/time boundary terms)

    S = ∫ sqrt(-g) [ Φ R/2 − V(Φ) − g^{μν} ∂_μ q ∂_ν q/2 − W(q)] d²x,

and line element ds²=−N²dt²+ρ²(dx+v dt)². To check the gravitational ADM split directly, let Lλ=dot λ−vλ'−v', LΦ=dot Φ−vΦ'. Eliminating P,Π from canonical p dot q−NH−vD gives −ρ Lλ LΦ/N + N' a Φ'−Nρ V. This is the integration-by-parts form of the displayed ΦR/2 action. E.g. the spatial curvature term follows by integrating −Φ(N'/ρ)' once; the homogeneous temporal term gives −ρ dot λ dot Φ/N. Standard dilaton gravity is not a new discovery; the goal is a sharp comparator and an explicit closure-selection test for the native modular stress program.

## 2. Exact continuum constraint algebra

Use {F,G}=∫(δ_qF δ_pG−δ_pF δ_qG) for each pair. The gravitational variations are

    δ_P H_g[N]=−NaΠ, δ_Π H_g[N]=−NaP,
    δ_λ H_g[N]=NaPΠ+N'aΦ'+NρV,
    δ_Φ H_g[N]=(N'a)'+Nρ V'.

Let f=NM'−MN'. Both potential terms cancel in the antisymmetrized Poisson bracket. The λ,P pair yields ∫a²f ΠΦ'. The Φ,Π pair yields ∫P[a² f'+a a' f]. Since a' = −aλ', integration by parts converts the last expression to the remaining D_g term. Therefore

    {H_g[N],H_g[M]} = D_g[a²(NM'−MN')].

The matter contribution independently gives

    {H_m[N],H_m[M]} = AB D_m[a²(NM'−MN')].

The cross matter-gravity bracket cancels under N↔M because matter depends on λ but not its conjugate momentum, and its λ variation and the gravitational momentum derivative are both lapse-proportional with no lapse derivative. Thus the full bracket is

    {H[N],H[M]} = (D_g+AB D_m)[a²(NM'−MN')].

The remaining brackets follow from the tensor-density transformations of the two terms in H_g (notably (aΦ')' is a density) and H_m:

    {D[v],H[N]}=H[vN'],
    {D[v],D[w]}=D[vw'−wv'].

These are exactly the classical hypersurface deformation relations, with canonical structure function g^xx=a². For AB=1 they are a first-class system even for moving matter and a nonconstant metric. Choosing V and W arbitrary smooth potentials preserves closure; they are not determined by it.

## 3. Common signal cone is selected, even weakly on the constraint surface

On constant flat background N=1, v=0, eliminating p gives the scalar principal equation ddot q=AB q''+lower derivatives. Thus AB is the squared matter signal speed in geometric units. AB=1 follows from the demanded standard first-class normal bracket, not from fitting a speed. More strongly, AB≠1 fails even weak closure: there are exact periodic constraint data where H=D=0 and their normal bracket is nonzero.

Choose

    λ=Φ=0, q=.3 sin x, p=.2 cos 2x,
    P=1+.03(sin x+sin 3x/3), P'=p q',
    Π=[A p²+B(q')²+0.7q²]/(2P),

with V(0)=0 and W=.35q². P is nonzero, so both constraints vanish pointwise. Smear with N=1, M=sin x. Their bracket is

    {H[1],H[sin x]} = (AB−1) ∫cos x p q' dx = (AB−1) .03π.

At A=1, B=.45 the bracket equals −.05183627878423, and B=1.7 gives .06597344572539, despite initial H,D residuals below 1.28e−15 in the finite sampled controls. At B=1 the bracket is zero to numerical precision. Therefore an unequal-cone scalar cannot be added to this specific gravitational constraint family as a first-class coupling. This excludes field-dependent linear combinations of the original vanishing constraints as a repair on these data, not all possible deformed theories.

### Interacting multi-scalar generalization

Let Q,P_m be an internal vector of scalar canonical fields and momenta; replace the principal matter energy by

    H_m[N]=∫N [a(P_m^T A(Q,Φ) P_m + Q'^T B(Q,Φ) Q')/2 + ρ W(Q,Φ)] dx,

where A,B are positive symmetric matrices depending **on scalar arguments Q and Φ only**, not on momenta, λ, or derivatives. Take D_m[v]=∫v P_m^T Q' dx. Terms from local derivatives of these matrices, or of the potential, cancel under N↔M; integration by parts of the gradient variation leaves precisely

    {H_m[N],H_m[M]}=∫a² f P_m^T A B Q' dx.

Dependence on Φ also cancels in the antisymmetrized cross bracket because δ_Π H_g[N]=−NaP. Thus A B=I is sufficient and necessary for the demanded common normal bracket on arbitrary fields. It allows an arbitrary positive target metric B=A^-1, arbitrary nonlinear potential, and dilaton-dependent matter couplings, with a common principal speed. The two-field numerical comparator uses a genuinely field-dependent rotated diagonal A with eigenvalues exp(±.4 Q₂), rotation angle Q₁+.3Φ, a quartic coupling .15 Q₁² Q₂², and B=A^-1. Its 64 and 128 point smooth tests reproduce the standard bracket within 2.23e−16. Setting B=.7A^-1 leaves a .470482730444 defect, correctly predicted by the generalized expression to 1.12e−16. Closure gives a universal principal cone in this class but does not determine the interaction potential, target metric, Newton coupling, or species spectrum.

## 4. Actual nonlinear constrained evolution with reciprocal moving matter

Use the compatible AB=1 initial data above, V=.1Φ², W=.35q² and nonconstant lapse N=1+.1 cos x and shift v=.1 sin x. Hamilton's equations are evolved from the same H,D with RK4; the matter source enters the geometry's momentum automatically:

    dot P|matter = N[a(p²+q'²)/2 − ρ W(q)].

Removing q,p at fixed geometry and gravitational momenta changes this derivative by maximum .0715 in the smooth spectral control, in agreement with the exact expression to 2.1e−17. After time .2, the metric log change reaches .03011398 and the matter field changes by .04913147. The scalar is not a frozen source; the metric is not a fixed auxiliary layout.

At 64 spectral sites, dt=.0005, the final normal and shift residuals are 2.11e−13 and 5.89e−14. Independently from the dilaton equation, reconstruct the actual metric curvature from its extrinsic curvature K=−aΠ:

    R=2[(dot K−v K')/N+K²−a(aN')'/N].

With dot K obtained from the Hamiltonian metric momenta, this has maximum |R|=.08953636 at 64 sites and satisfies R=2V'(Φ)=.4Φ to 9.72e−17 at the final state. The 128-site results give maximum curvature .08955326 and residual 5.70e−14. This verifies nonzero invariant spacetime curvature in the supplied 1+1 theory; changing λ alone would not have done so. The curvature follows from the supplied dilaton potential, not an emergent Newton constant; the scalar exerts stress through the metric/dilaton equations, not a claimed 4D equivalence principle.

## 5. Finite lattice boundary: exact continuum closure is not exact finite locality

Central differences approximate the full three brackets at second order for the smooth generic state. For n=16,32,64,128,256, the normal bracket errors are .111679,.033959,.00890984,.00225444,.000565309. At n=256 the mixed and shift errors are .000276276 and .000200028. Constraint drift in the central-difference evolution also falls quadratically under refinement; max H drift .00214089,.000578767,.000146280 at 32,64,128. Smooth Fourier spectral tests at n≥32 have three bracket errors ≤5.57e−14 in these cases, but this is not proof of exact finite closure; the differentiation is nonlocal and aliasing matters. The separate high-mode controls have spectral bracket defects .02149,.06074,.53681,2.73493 at n=16,32,64,128 (these are different near-cutoff profiles, not a fixed-profile convergence sequence). Exact finite local hypersurface-deformation symmetry still requires an improved geometry/dynamics discretization.

The report is grounded in the established canonical-dilaton gravity literature and the known distinction between continuum and discrete gauge constraints. Relevant primary references:

- D. Grumiller, W. Kummer, D. Vassilevich, *Dilaton Gravity in Two Dimensions*, https://arxiv.org/abs/hep-th/0204253.
- C. J. Isham, K. Kuchař, *Representations of spacetime diffeomorphisms. I. Canonical parametrized field theories*, https://doi.org/10.1016/0003-4916(85)90018-1.
- B. Bahr, B. Dittrich, *(Broken) Gauge Symmetries and Constraints in Regge Calculus*, https://arxiv.org/abs/0905.1670.
- B. Dittrich et al., *Time evolution as refining, coarse graining and entangling*, https://doi.org/10.1088/1367-2630/16/12/123041 (discussion of perfect discretization with local embedding maps for a 2D massless scalar).

The primary computational checks ran using the exact Python body preserved here; finite numerical residuals are double precision, not interval certification. No native finite record construction, 3+1 tensor gravitational dynamics, quantum constraint regularization, or unique physical constants have been derived. The 1+1 dilaton gravity metric sector has no local propagating spin-two graviton. The major next step is to derive the canonical λ,P,Φ,Π data and gravitational normal generator from coherent comparison records themselves, then test the corresponding full 3+1 bracket and tensor mode—not merely interpret the supplied comparator as the TOE.

