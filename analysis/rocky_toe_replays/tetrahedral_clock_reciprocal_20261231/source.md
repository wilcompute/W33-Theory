# Weak spin-two binding-equivalence and radiative self-stress: a non-spherical constructive comparator

The preceding source pass tested Nordström scalar gravity: a genuine covariant variational action can make its active source equal total bound energy, yet its conformal null rays do not bend, so scalar binding equivalence is not sufficient to select physical gravity. This pass tests the corresponding weak Einstein spin-two coupling using non-spherical stress-supported configurations, and explicitly includes the Newtonian gravitational field's own stress in a radiative source. It identifies which field-energy/stress terms must be retained together rather than inferring gravity from a mass-sensitive scalar phase. The weak Einstein tensor field and Newtonian matter equations are supplied; they are not derived from W33 or the information exchange law.

Primary context: [Will and Wiseman, relaxed Einstein equations and effective field pseudotensor](https://arxiv.org/abs/gr-qc/9608012), [Blanchet-style compact binary GW review / weak wave flux](https://arxiv.org/abs/0903.4877), and [Komar mass and pressure volume identity](https://arxiv.org/abs/1302.4407). The standard virial, Komar, quadrupole and light-deflection laws are not claimed new. The project-specific controls are their combined non-spherical anisotropic realization, the explicit independent extended pair cross-stress integral and quantitatively failed omission, and the comparison against the scalar-equivalence mechanism of the prior pass.

## 1. Non-spherical reciprocal stress and binding-energy active mass

For a static asymptotically flat Einstein solution (supplied GR), Killing lapse N and induced metric h, the Komar mass equals the volume integral of active stress

    M_K=∫ N sqrt(det h) (rho+trace S) d³x,

where rho and S are the local orthonormal energy density and spatial stress of all material, with no untracked external supporting apparatus. In weak slow gravity, N=1+Φ+O(G²), h_ij=(1−2Φ)δ_ij+O(G²), so N sqrt(det h)=1−2Φ+O(G²). Let rho=rho0+epsilon with rho0 proper rest density, epsilon=O(G) internal energy, S=O(G). The proper rest mass is M_b=∫ rho0 sqrt(det h)d³x and internal U=∫ epsilon sqrt(det h)d³x. Then

    M_K=M_b+U+∫rho0 Φ d³x+∫tr S d³x+O(G²).

Newtonian static equilibrium div S=−rho0 grad Φ, ΔΦ=4pi G rho0, implies by integration of x·div S

    ∫tr S=∫rho0 x·grad Φ=−W,
    W=½∫rho0 Φ <0.

The second equality follows from pairwise symmetrization of the Newton kernel, or its scaling virial. Thus

    M_K=M_b+U+W+O(G²).

The trace of supporting stress cancels half the apparent doubled potential contribution. Omitting pressure/support yields a first-order error of W rather than a higher-order approximation. This is the weak spin-two version of the earlier binding energy requirement. It does not require a spherically symmetric hydrostatic perfect fluid, and it is important that any material supporting stress is counted.

### Actual anisotropic triaxial source

To avoid merely assuming a spherical perfect fluid, use a uniform ellipsoid with semiaxes (a_1,a_2,a_3), mass M=1, density rho0=M/(4pi abc/3). Classical interior potential and shape factors are

    Δ(u)=sqrt(Π_i(a_i²+u)),
    I0=∫_0^∞ du/Δ,
    A_i=abc ∫_0^∞ du/[(a_i²+u)Δ],
    Φ(x)=−pi G rho0 abc I0 + pi G rho0 Σ_i A_i x_i².

Thus ∂iΦ=2pi G rho0 A_i x_i. Supply the diagonal anisotropic stress

    S_ii=pi G rho0² A_i a_i² (1−Σ_j x_j²/a_j²), S_ij=0 for i≠j,

throughout the ellipsoid, zero outside. All principal pressures are positive in the interior, vanish at the boundary, and ∂_i S_ii=−rho0 ∂iΦ exactly. This is a valid static Newtonian stress-supported configuration; a constitutive material equation selecting these stresses or an actual complete higher-order Einstein solution is not supplied. Each tensor virial component independently holds, and the binding energy is the exact Newtonian expression W=−3 G M² I0/10. Numerical volume integrals independently verify the pressure virial and potential energy for four shapes.

For axes (3,.7,.4), as G decreases from .04 to .000625 the formal weak-field Komar integral minus M_b+U+W decreases from −.00332859 to −.0000007726566, scaling as G². At the final point the binding W=−.0003029286 while dropping all support stress gives error −.0003040944, a leading-order effect. The code evaluates the algebraic first-order lapse/metric factors without truncating products to reveal convergence, but does not claim that their O(G²) terms equal the actual exact GR solution. Internal energy is assigned proportional to the local stress trace for this comparator; the identity does not depend on its particular order-G coefficient.

## 2. The geometric field itself carries reciprocal stress and energy

Newtonian gravitational self stress can be written

    S^g_ij=(∂iΦ ∂jΦ−δij |grad Φ|²/2)/(4pi G),
    ∂j S^g_ij = rho0 ∂iΦ.

This cancels the matter force in its momentum equation. A local gravitational energy and flux consistent with ordinary material energy accounting are

    e_g = rho0 Φ+|grad Φ|²/(8pi G),
    F_g = j Φ−dotΦ grad Φ/(4pi G),       j=rho0 v.

Using ΔΦ=4pi G rho0 and ∂t rho0+div j=0, direct differentiation gives

    ∂t e_g+div F_g=j·grad Φ.

The material energy equation has the opposite gravitational work term, so the sum is locally conserved. Integrated over isolated space the gravitational energy equals W because integration by parts gives ∫grad²/(8pi G)=−½∫rho0 Φ. The local energy density is not gauge-invariant or everywhere positive; it is one Newtonian field-plus-source split. The relation is a genuine reciprocal field contribution, not a bare particle-lapse multiplier. In full GR the nonlinear effective source is not an invariant local gravitational stress tensor, but the weak conserved relaxed source must include its appropriate field contribution.

The verifier evaluates these two identities pointwise for analytic finite-width moving Gaussian matter densities and their exact Newtonian potentials and currents. The local energy identity depends only on Poisson and continuity, so the prescribed Gaussian motions need not solve a full material Euler system; the test is a field identity and checks the work term that the material equation must cancel. It is not a dynamical gravitational simulation.

## 3. Extended pair cross-stress and spin-two radiation

For two pointlike well-separated masses m1,m2 at relative separation vector r n, the cross contribution to the integrated Newtonian field stress is finite after removing each body's own self-stress. Integration by parts of the divergence identity gives

    ∫ S^g_cross ij =−G m1 m2/r * n_i n_j.

This is not an assumed extra spin-two source: it is the field's reciprocal transfer needed for local total stress conservation. For an actual pair of smooth Gaussian densities of width σ we independently compute it by Fourier transforming their Newtonian potentials. In a frame with relative separation along z the cross tensor has transverse and longitudinal diagonal components

    pref = 2G m1 m2/(3pi),
    transverse = pref ∫_0^∞ e^(−σ² k²)[−j0(kr)+2j2(kr)] dk,
    longitudinal = pref ∫_0^∞ e^(−σ² k²)[−j0(kr)−4j2(kr)] dk,

where j_l are spherical Bessel functions. This follows by angular integration of k_i k_j/k^4 in the product of the two Fourier gradients. Its trace is exactly the smooth pair interaction energy −Gm1m2 erf(r/(2σ))/r. As σ/r→0, the δ term cancels and the longitudinal tensor tends to the point expression. In the tested σ/r=.015 controls the longitudinal ratio is .9991. Fifteen direct quadrature tests verify the trace and convergence, independently of the point-particle virial proof. Individual divergent point self energies are not included in this cross calculation; for real extended bodies, their stresses and self binding must be incorporated into the physical component masses.

### Circular binary and a concrete wrong-radiation test

In the leading Newtonian circular binary comparator with supplied Einstein tensor dynamics, reduced mass μ=m1 m2/(m1+m2), separation r, and Ω²=G(m1+m2)/r³, let n be radial and t tangent. The material kinetic stress integrated over space is

    K_ij=μ r² Ω² t_i t_j.

The gravitational cross stress above is −μ r²Ω² n_i n_j. Adding them gives exactly

    τ_ij=μ r²Ω²(t_i t_j−n_i n_j)=½ d²I_ij/dt²,
    I_ij=μ r² n_i n_j.

This identity is the quadrupole conservation relation; it could not follow from the accelerated material kinetic stress alone, since an accelerating isolated particle subsystem is not conserved separately. The trace of τ vanishes for a circular orbit (orbital virial).

In the far wave zone, use the supplied weak Einstein equation for the radiative field:
 
    h^TT_ij=(4G/R) Λ_ij,kl(n_obs) τ_kl(t−R),
    with Λ(S)=P S P−P tr(P S)/2, P=I−n_obs n_obs^T.

The tensor projector leaves two transverse tracefree polarizations. The usual positive outgoing energy flux from the quadratic radiative stress is

    dE/(dt dΩ)=R²/(32pi G) hdot^TT:hdot^TT.

The field explicitly depends on the direction and on noncommuting tensor shear, not only on rest mass or scalar clock phase. Here τdot_full=2 τdot_kin alone. In the circular comparator omitting field stress therefore halves the oscillatory TT amplitude and makes the computed luminosity **exactly one quarter** of the correct leading quadrupole expression. Our direct sphere quadrature verifies

    P_GW=32 G μ²r⁴ Ω⁶/5,

for three binary parameter sets and seven orbital phases each, using actual TT projection rather than inserting the power as the output. Example m1=m2=1,r=10,G=.05: full flux 8.0e−10 in comparator units, omission 2.0e−10. This is an analytic test of reciprocal-gravitational-source completeness, not a new prediction of gravitational waves or a simulation of complete radiative backreaction. The leading orbit is prescribed Newtonian and does not include its own slow inspiral; appropriate flux balance would require orbital energy loss at the above rate.

## 4. Null bending distinguishes the prior scalar-equivalence model

The prior conformal scalar metric has equal multiplicative change of temporal and spatial flat metric, so null geodesic paths are unchanged and the gravitational angular deflection is zero. Even though its binding-energy equivalence could be exact, this fails to reproduce spin-two weak gravity.

For a supplied weak static Einstein metric
 
    ds²=−(1+2Φ)dt²+(1−2Φ)d x²,

both temporal slowing and spatial curvature contribute to the null deflection, with leading transverse deflection −2∫ grad_perp Φ dz along an undeflected path. The factor two relative to the temporal-only model follows from the common sign of the effective optical index perturbation. This is a physically discriminating constraint on any proposed information-geometric mass coupling.

We evaluate non-spherical light bending using the ellipsoid's exterior Newtonian potential gradient, whose confocal lower-limit λ satisfies Σ_i x_i²/(a_i²+λ)=1. Its x derivative is
 
    ∂x Φ=2pi G rho0 abc x ∫_λ^∞ du/[(a_x²+u)Δ(u)].

Integrating on z rays at impact parameter b exceeding all semiaxes gives nine deflection controls, including spheres and two triaxial shapes. Spherical values at b=3,6,12 with G=.015,M=1 exactly match 4GM/b=.02,.01,.005; the shape (2,.8,.7) at b=3 yields .02179781 and the shape (.7,1.5,2) .01927699, tending toward the same monopole limit as b increases. The conformal comparator gives zero for every orientation even if its nonrelativistic active/inertial mass ratio is one. These are leading weak-field integrations, not finite strong-field null geodesic calculations.

## 5. Research interpretation and replay

The earlier scalar geometry could meet a binding-equivalence identity while failing the physical null cone response. This spin-two comparator gives a stronger target for primitive exchanges:

1. Total source must include geometry's own reciprocal stress and binding contribution, not just matter phase.
2. Weak active mass of a supported gravitating object contains the whole proper energy, with supporting pressure entering precisely once in the virial.
3. The field's tensor response must give two radiative polarizations and the correct optical time/spatial metric combination. A scalar self-redshift is not sufficient.
4. Omitting self-stress is not merely a source definition ambiguity; the leading circular TT amplitude and flux then fail by exact factors.

The Einstein metric law, weak tensor coupling and G are all supplied here. The computation does not derive the nonlinear gravitational constraint algebra from microscopic quantum memory, quantify higher post-Newtonian corrections or physical matter stability, or claim that every potential information-system regulator has these properties. Rather, these tests make the required reciprocal source more precise and show a direct consequence of getting it wrong.

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. The JSON contains 16 ellipsoid weak-binding configurations with tensor virial controls, 15 extended cross-stress Fourier integrals, 21 circular-binary TT power calculations, nine exterior null-deflection controls, and 60 local smooth-source work/stress derivative controls. All analytic identities are accompanied by independent executed numerical checks. No full repo CI or physical hardware experiment was performed.
