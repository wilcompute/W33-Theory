# 3+1 dimensional common-cone selection, charged constrained matter and anisotropic Hodge rigidity

Baseline master 75944d6 (Life 0.77). Reviewed its claims L896-L915: native Pascal acoustic multiplicities and all-degree common cone, Hodge removal of flat bands, preservation of Maxwell constraints, and the explicit L901 anisotropic face reweighting splitting the transverse cone. The preceding dec30gg gravity result L907-L908 supplied exact 1+1 dilaton gravity constraint closure and a moving-matter test; winner-exchange and three-hidden-coordinate projected stress results L880-L895 remain complementary, but not a canonical metric construction. Here we supply a **3+1 generally covariant ADM comparator with charged matter and dynamical electromagnetic fields** and obtain exact conditional constitutive restrictions. These are continuum results and scoped finite spectral tests, not a derivation of the ADM phase space from native records.

## 1. Metric, charged matter and electromagnetic constraints

On a spacelike 3-torus let g_ij be positive definite, π^ij its symmetric conjugate momentum density, r=sqrt(det g), π=g_ij π^ij. Use gravitational units 16πG=1; Lambda may be arbitrary. A real charged doublet q and conjugate p are coupled to canonical A_i,E^i via D_i q=∂_i q+e A_i Jq, J=[[0,-1],[1,0]], F_ij=∂_i A_j−∂_j A_i. The local lapse constraints are

    H_g[N] = ∫N[(π^ij π_ij−π²/2)/r − r(R−2Λ)],
    H_s[N] = ∫N[a p^T p/(2r)+b r g^ij(D_i q)^T(D_j q)/2+r W(q)],
    H_e[N] = ∫N[α g_ij E^i E^j/(2r)+β r F_ij F^ij/4].
    H = H_g+H_s+H_e.

Here a,b,α,β are positive dimensionless coefficients relative to the chosen geometric unit cone; W initially gauge invariant. Use

    D_g[v]=∫π^ij L_v g_ij = −2∫ v^i g_ik ∇_j π^jk,
    D_s,c[v]=∫v^i p^T D_i q,
    D_e,c[v]=∫v^i E^j F_ij,
    G[χ]=∫[E^i ∂_i χ−e χ p^T Jq]
         = −∫χ(∂_i E^i+e p^T Jq).

G generates δA_i=∂_i χ, δq=−eχJq, δp=−eχJp. The full coordinate Lie shift D[v]=D_g[v]+∫(p^T L_v q+E^i L_v A_i) satisfies

    D[v]=D_g[v]+D_s,c[v]+D_e,c[v]+G[v^i A_i].

Thus covariant shift and true coordinate shift agree on the Gauss surface, but differ off shell; ignoring this distinction produces a spurious failure of gauge-gravity closure.

## 2. Full normal-normal calculation

Use s^i=g^ij(N∂_j M−M∂_j N). In gravity, only the second-derivative-of-lapse part of δ_g H_g matters in the antisymmetrized normal bracket:

    δ_g H_g[N] derivative part = r[−∇^i∇^j N+g^ij Δ_g N],
    δ_π H_g[N]=2N(π_ij−π g_ij/2)/r.

In dimension three, contracting gives −2π^ij Hess_ij N after the trace cancellation. Consequently {H_g[N],H_g[M]}=2∫π^ij(N Hess_ij M−M Hess_ij N)=D_g[s], by integration by parts with symmetric π. The determinant, curvature, kinetic metric derivative and cosmological terms proportional to N cancel under interchange; this is the usual ADM bracket, here explicitly tracked with the momentum density.

The scalar gradients are δ_p H_s=N a p/r and δ_q H_s=−D_i(N b r g^ij D_j q)+Nr W_q. Their antisymmetric bracket is exactly ab D_s,c[s]. Maxwell gradients are δ_E H_e=N α gE/r and δ_Aj H_e=−∂_i(N β r F^ij); their bracket is αβ D_e,c[s]. All cross terms between species cancel: matter metric dependence is algebraic and the gravity δπ is lapse-proportional; scalar A dependence is algebraic and electromagnetic δE lapse-proportional. Gauge-covariant derivatives may contain derivatives of matter but not derivatives of A. Thus

    {H[N],H[M]} =
        D_g[s]+ab D_s,c[s]+αβ D_e,c[s]
      = D[s]−G[s·A]+(ab−1)D_s,c[s]+(αβ−1)D_e,c[s].

For ab=αβ=1 and gauge-invariant W, the remaining brackets are the usual coordinate and internal gauge transformations:

    {D[v],H[N]}=H[L_v N],
    {D[v],D[w]}=D[[v,w]],
    {G[χ],H[N]}=0,
    {D[v],G[χ]}=G[L_v χ],
    {G[χ],G[η]}=0.

They follow from D generating ordinary Lie transformations on covariant tensors and densities, H being an integrated scalar density, and G generating its internal symmetry. The scalar with minimal coupling and Maxwell have vacuum principal squared speeds ab and αβ in geometric units. Hence the standard ADM+Gauss algebra selects their common **quadratic vacuum** cone. It does not follow from Lorentzian-looking propagation or a local current alone. The derivation extends to compact non-Abelian gauge groups with invariant internal inner product, covariant gauge derivative replacing ∂ in the gauge variation, and the non-Abelian Gauss bracket. This latter extension is algebraic, not numerically verified here; no quantum anomaly or chiral matter claim.

## 3. Exact weakly-on-shell charged moving counterexamples in 3+1

All fields below are periodic in x and constant in y,z, so quote integrated brackets per transverse area (2π)^2. The spacetime comparator has spatial metric g=I on the initial slice (not zero extrinsic curvature). Put

    q=(.3 sin x,.2 cos x), p=(.2 cos 2x,.1 sin 2x),
    A=(0,.4 sin x,0),
    E=(e[.005 sin x+(.035/3) sin 3x], .15 cos 3x,0).
    charge e p^T Jq=e[−.005 cos x−.035 cos 3x].

Then G=0 exactly. For the covariant currents one has

    D_s,c,x=.02 cos x+.04 cos 3x,
    D_e,c,x=.03 cos 2x+.03 cos 4x,
    D_s,c,y+D_e,c,y=−(E^x A_y)', third component zero.

Define P=1+.01 sin x+(.02/3)sin 3x+(.015/2)sin 2x+(.015/4)sin 4x; T=−E^x A_y/2. The spatial gravitational momentum matrix is

    π=[[P,T,0],[T,Q,0],[0,0,Q]],
    Q=(P²/2+2T²+h_s+h_e)/(2P).

Indeed P' is half total x-current, T' half total y-current, and P is strictly positive, so D_g cancels the charged matter and electromagnetic momentum exactly. Its Hamiltonian density is P²/2+2T²−2PQ, precisely canceling both positive matter energies (Λ=0). Therefore H=D=G=0 for ANY a,b,α,β and the supplied potential. No numerical root solver or external source is necessary.

With N=1,M=sin x or M=sin 2x the scalar and gauge current Fourier supports separate. The full bracket per transverse area is respectively

    (ab−1) .02π,          (αβ−1) .06π.

These are exact nonzero anomalies on a complete constraint surface for incompatible principal cone coefficients. No possibly field-dependent linear combination of the original vanishing constraints repairs these cases. Tests at 16 and 32³ nodes for coefficient cases (b,β)=(1,1),(.45,1),(1,.7),(.45,.7), a=α=1, confirm all formulas. Maximum sampled H,D,G residual <3e−15; nonzero bracket −.03455751918949 for scalar mismatch and −.05654866776462 for electromagnetic mismatch. Off-diagonal π_xy in the construction is required by genuine moving charge, not a neutral approximation.

## 4. The stronger anisotropic Hodge/constitutive theorem

The Pascal Hodge result L901 shows that face weights can split photon polarizations while leaving scalar graph unchanged. We derive which local quadratic continuum constitutive forms can share one gravitational HDA; this is a new target constraint for the discrete Hodge refinement, not an assertion that the latter already satisfies it.

Let magnetic b^i=(1/2)ε^ijk F_jk be the coordinate vector density (and E the electric momentum density). At any spatial point permit general positive definite quadratic form

    h(E,b)=1/2[E^T C E+2 E^T T b+b^T D b],

where C,D are symmetric positive, the full block matrix is positive definite, and coefficients depend locally on geometry or gauge-invariant scalar values only. A lapse gradient calculation using δ/δA=curl(N h_b) gives the normal bracket

    {H_e[N],H_e[M]}=∫(N∇M−M∇N)·(h_E × h_b).

For usual gravitational structure functions this requires

    (C E+T b) × (T^T E+D b) = g^{-1}(E×b)

for every local E,b. Set b=0: C E is parallel to T^T E for every E, so the invertible linear map T^T C^-1 is a scalar multiple of identity (prove by testing basis vectors and their pairwise sums). Hence T=tC. The bilinear-in-E,b condition becomes

    (C E) × [(D−t²C)b] = g^-1(E×b).

Now set E=b in this bilinear coefficient: the same parallelism proof gives D−t²C=k C, k>0 by the Schur complement. The pure b term automatically vanishes. The identity (C E)×(C b)=det(C) C^-T(E×b) then forces k det(C) C^-T=g^-1. Since all matrices are real and positive, this is precisely the family

    C=α g/r,
    T=t α g/r,
    D=(α^-1+t²α)g/r,
    α>0, t real.

Conversely substitution proves the desired bracket pointwise. The gauge quadratic energy is therefore exactly a geometric Hodge form on shifted electric density E+t b, with reciprocal electric and magnetic coefficients. **No independently adjustable anisotropic face response survives this continuum closure requirement**, except a change of the shared metric itself. Impedance α and an axion-type pseudoscalar t remain free (and could depend on gauge-invariant scalar fields, without altering this derivative-of-lapse identity). A constant t is the usual canonical electric displacement shift. Distinguish coordinate density matrices here from inverse matrices in a chosen Hodge face basis; linking them requires the actual primal-dual conversion, not matching numerical spectra.

Exact SymPy integer/rational tests: three different nontrivial metrics g=L^T L, nine choices of α,t per metric, 49 pairs of probe vectors yield 1,323 exact vector identities; every anisotropic magnetic perturbation examined has an explicit rational failed identity, including cases with E=b where the required answer is zero. This directly turns the parallel anisotropic Hodge split into a strict potential falsifier of common continuum gravitational constraints for a supposed quadratic gauge sector.

## 5. Crucial limit: nonlinear electrodynamics need NOT have the same perturbation cone

Do not overstate the common cone theorem. In the flat metric normalized Born-Infeld Hamiltonian,

    h=√[1+E²+b²+|E×b|²]−1, R0=1+E²+b²+|E×b|²,

one has u=√R0 h_E=(1+b²)E−(E·b)b and w=√R0 h_b=(1+E²)b−(E·b)E. Direct expansion yields u×w=R0 E×b, and therefore the normal bracket has the same geometric form, even though the characteristic cone about a finite magnetic background is different. This identity is exact for arbitrary fields, verified on 400 integer probe pairs.

At background E=0,b=B ẑ, R0=1+B², the electric Hessian is diag(√R0,√R0,1/√R0), magnetic Hessian diag(1/√R0,1/√R0,1/R0^(3/2)). A plane wave perpendicular to B has both polarizations v²=1/R0, while parallel waves have v²=1. For B=1,2,4, perpendicular speed squared is 1/2,1/5,1/17. Thus an anomaly-free nonlinear gravity-gauge system can have a background-dependent signal cone. The metric matching established above is **for local positive quadratic constitutive Hamiltonians**, or the vacuum principal part of compatible nonlinear ones, not a universal statement about propagation in every background.

## 6. Gauge closure restricts mass structure, not mass values or coupling magnitudes

For a quadratic charged doublet mass potential W=1/2 q^T M q, M symmetric, gauge shift gives

    {G[χ],H[N]} = (e/2) ∫N r χ q^T[M,J]q.

It vanishes for arbitrary fields exactly if [M,J]=0 (for e≠0). For the two-dimensional charged real irrep this means M=m²I: a hard unequal mass in an unbroken charged doublet spoils Gauss closure. In larger compact representations the analogous condition is an invariant mass bilinear (blocks on irreps and multiplicities); quartics/Yukawa interactions must be invariant tensors, and spontaneous symmetry breaking is a separate dynamical mechanism.

A weak counterexample uses the exact charged on-shell construction in section 3, with W increased by the anisotropic mass adjustment and Q recomputed. For χ=sin 2x, N=1, e=.8, M=diag(.7,1.1), the Gauss-normal bracket per transverse area is .030159289474462. A direct finite gauge transformation of A,q,p followed by a central derivative of the actual energy recovers .030159289471365 at 48³ nodes, with sampled H,D,G residuals ≤7.48e−15. Setting both masses .7 gives zero to finite-difference error (<1.12e−11 in the two controls). The constraints can vanish while their algebra fails. Closure allows arbitrary common m, arbitrary e and arbitrary α,t compatible with the quadratic form. It does not determine the fine structure constant, particle mass ratios, gauge group choice, chirality or Newton coupling.

## 7. Generic nonflat test and provenance

The executable tests canonical variations on 12³, 24³ and 36³ grids with a smooth conformal metric g=e^(2λ)I, nonconstant λ(x,y,z), general symmetric π including offdiagonals, moving charged matter, nonflat gauge links and electric fields. At 36³ nodes the gravitational, scalar and gauge normal contributions are respectively −3.200343853833826, −.354032746536225 and −.073417534727201, reproduced from the geometric momentum constraint formula to ≤4.45e−16. Independently evaluating the coordinate Lie shift and Gauss term agrees to ≤5.33e−15 (nonzero Gauss off-shell). Changing impedance α=.4, β=2.5 and scalar a=.7,b=1/.7 leaves the total bracket unchanged. Breaking the products to ab=.5, αβ=.8 gives mismatch .191699880213553, as predicted. The smooth spectral differentiator is nonlocal and its finite-grid product rule is not exact for arbitrary states; earlier dec30gg work already exhibited high-mode finite defects. None of these numerical checks certify an exact finite native HDA.

Primary literature for context:
- Hojman, Kuchař, Teitelboim, *Geometrodynamics regained*, https://doi.org/10.1016/0003-4916(76)90112-3.
- *On the Canonical Structure of First Order Einstein-Hilbert Action Coupled to Bosonic Matter*, https://arxiv.org/abs/0803.3651, explicitly addresses extra gauge generators in bosonic-matter gravitational constraints.
- Deser and Sarıoğlu, *Hamiltonian electric/magnetic duality and Lorentz invariance*, https://doi.org/10.1016/S0370-2693(98)00163-4.
- Gibbons and Herdeiro, *Born-Infeld Theory and Stringy Causality*, https://arxiv.org/abs/hep-th/0008052, distinguishes Born-Infeld effective and Einstein cones.

The present result is a constructive exact 3+1 continuum comparator, a local constitutive classification and on-shell failure criterion relevant to native Hodge physics; no priority claim over ADM, canonical electromagnetism, or Born-Infeld. The critical open work is deriving the signed trace part, tensor conjugate momentum, full discrete normal deformation and Gauss/matter generators from quantum record exchange rather than supplying these canonical variables, and proving their finite local algebra/refinement together.

