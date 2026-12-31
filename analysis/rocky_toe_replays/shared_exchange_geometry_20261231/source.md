# Conformal scalar material geometry: binding energy as source, a universal-coupling selection test and a positive-energy stability gate

The previous scalar-lapse comparator had exact local bare mass response but geometry binding energy did not automatically share it; naively redshifting its own positive stiffness let the vacuum collapse to zero energy as lapse→0. Here we test a different, fully variational covariant scalar-metric comparator with no supplied exponential self-redshift of the geometric stiffness. An established theory already embodies part of the desired property: Nordström's massless scalar gravity. We use it as a controlled **falsification and construction benchmark**, not as a candidate completed TOE. It is observationally excluded (notably conformal null rays show no gravitational light bending). Its advantage is a transparent local mechanism whereby all binding energy enters the active scalar source after equilibrium and geometry are treated reciprocally. We solve actual finite-radius hydrostatic material stars, test the physical boundary response, derive a coupling-law condition, and check a restricted static stability Hessian.

Primary context: [Deruelle, Nordström's scalar theory of gravity and the equivalence principle](https://arxiv.org/abs/1104.4608) establishes the binding-equivalence property beyond post-Newtonian order; [metric scalar theories action](https://arxiv.org/abs/gr-qc/0611021); [geometric scalar alternatives and light-deflection obstruction](https://arxiv.org/abs/1605.09778). The theory's equivalence result is established, not claimed new. Our contribution is the particular reciprocal polytropic equilibrium and fixed-number boundary response, explicit affine versus nonlinear conformal law comparison, and energy/stability gates addressing our earlier self-redshift failure. Repo search Nordström + polytrope + equivalence returned no matching indexed file.

## 1. Local covariant geometry and number-conserving material

In 3+1, c=1, signature −+++, choose canonically normalized scalar geometry phi with flat-background kinetic action and material coupled to the conformal metric g=A(phi)^2 eta:

    S = −1/(8 pi G) ∫ (∂phi)^2 d⁴x + S_m[g,material].

This is a different modeling assumption from a positive lapse coordinate that multiplies its own kinetic stiffness. Its field equation is hyperbolic, local Minkowski wave operator, and physical null cones are conformal to that metric. The matter action is minimally coupled to g, including both rest and pressure energy. Use a perfect fluid with conserved baryon number and supplied equation of state

    rho(n)=m n+κ n²/2,    p=κ n²/2,
    μ=rho_n=m+κ n,       c_s²=κ n/(m+κ n)<1.

The action variation in a static coordinate density ν=A³ n yields the physical energy functional

    E[phi,ν]=∫ [|grad phi|²/(8pi G)+A(phi)^4 rho(ν/A(phi)^3)] d³x,
    N=∫ν d³x.

The fixed-N Euler–Lagrange equations are
 
    Δphi=4pi G σ,
    σ=A³ A'(rho−3p),
    A μ=constant where ν>0.

Outside matter, phi is harmonic. At the free surface μ=m, matching the constant to the surface A_s gives the hydrostatic profile n=(m/κ)(A_s/A−1) on its positive support. These are reciprocal material/geometry equations, not just an externally applied lapse. The trace source incorporates pressure and the physical metric determinant. At a candidate static solution absent matter outside must satisfy the chemical-potential inequality A m≥μ∞, which follows for increasing exterior phi and A'>0.

## 2. A common variational trace identity explains binding-energy response

For any smooth monotone positive A(phi), the flat-coordinate conserved total stress is the minimally coupled material flat stress plus scalar kinetic stress. In a localized static solution the Laue identity ∫T^(ii) d³x=0 follows by integrating x_i ∂_j T^(ji)=0 with the decaying exterior field; the surface term vanishes. For the material part, its flat trace equals A⁴(-rho+3p)=−(A/A')σ. The scalar trace for static field is −|grad phi|²/(4pi G). Therefore

    E = −∫ T^mu_mu = ∫ (A/A')σ + ∫ |grad phi|²/(4pi G).
 
For phi→phi∞ with Δphi=4pi G σ, integration by parts gives

    ∫ |grad phi|²/(4pi G)=∫ (phi∞−phi) σ.

Equivalently, for spherical or localized positive source Q=∫σ, the asymptotic phi=phi∞−GQ/r+... defines its active scalar charge. Combining,

    E=∫ [A/A'+phi∞−phi] σ.

A weak isolated test mass at the external background has mass coupling d log A/dphi=A'/A, so normalized active mass should be compared as (A∞/A'∞)Q, not Q alone for arbitrary A. A sufficient pointwise law for exact binding-independent equivalence is

    A/A'−phi=constant,
    hence A(phi) is affine in the canonically normalized scalar.

This is also necessary if the bracketed integrand is required to equal the asymptotic calibration for arbitrary compact source profiles (not a proof of uniqueness among all gravitational theories or special self-consistent solution sets). For affine A=phi, the exact result E=phi∞ Q includes the scalar geometry energy, no artificial universal external multiplier of field stiffness needed. This is the established Nordström equivalence mechanism in a direct variational trace form. A nonlinear A generally preserves the covariant material coupling and local source, but need not preserve binding-independent calibration.

For the explicit test family A=phi^gamma (phi∞=1), the discrepancy is the exact integral
 
    E−Q/gamma=(1−1/gamma)∫(1−phi)σ.

With sigma≥0, gamma<1 gives relative ratio below one, gamma>1 above one. This is a falsifiable constitutive distinction: a common lapse relation for material alone is inadequate, and an affine conformal coupling can be distinguished from a nonlinear coupling by bound extended bodies.

## 3. Actual self-consistent stars and external boundary response

Use m=κ=1, 4pi G=1 for controls. Choose central n_c<1 so rho−3p=n−n² positive. The hydrostatic equation can be solved through a simple dimensionless transformation. Set y=phi/phi_s, x=r sqrt(4pi G gamma m²/κ) phi_s^(2gamma−1). Then

    n=(m/κ)(y^(−gamma)−1),
    y_xx+2 y_x/x = y^(4gamma−1) [(y^(−gamma)−1)−(y^(−gamma)−1)²],
    y(0)=(1+κ n_c/m)^(-1/gamma), y'(0)=0.

Integrate to y(x_s)=1. Exterior matching to phi=phi∞−GQ/r yields phi_s=phi∞/[1+x_s y'(x_s)] and the physical coordinate R=x_s/scale. We compute energy, baryon number and charge by independent radial quadrature including the exact exterior field energy GQ²/(2R). The material EOS and conformal coupling remain supplied; no observed particle or astrophysical mass prediction is involved.

Across 15 tests gamma=.5,1,2 and n_c=.01,.05,.15,.3,.6, all trace, hydrostatic flux and Laue virial identities pass. In the affine case at n_c=.6:

    E=Q=43.9545250138,
    N=60.4287421222,
    binding E−mN=−16.4742171084,
    central phi=.377668529.

The binding is substantial, not a perturbative correction discarded by identifying the sum of bare masses with active charge. All five affine ratios E/Q agree with one to relative error <=1.63e−13. For nonlinear gamma=.5 and n_c=.6, E/(Q/gamma)=.6846153964, while gamma=2 gives 1.3595933379; the predicted trace-integral difference agrees. Thus changing the conformal law produces large quantitatively distinguishable binding responses in this supplied local model.

For the actual equilibrium with fixed baryon number, variation of the asymptotic boundary value phi∞ gives dE/dphi∞=Q by the boundary term of scalar gradient energy (space integral of internal Euler terms vanishes and fixed N cancels chemical potential work). In the affine comparator this means d log E/d log phi∞=1 **including binding**, not just bare matter. Indeed the scaled solution at fixed n_c has R∝1/phi∞, n profile unchanged in scaled coordinate, N∝phi∞³ R³ constant, and E∝phi∞. Three boundary finite difference controls agree with Q to about 8.1e−11, without imposing a uniform multiplier on the geometry energy. The external response now arises from a variational boundary condition of the same field whose gradient stores binding energy.

## 4. Why the prior self-redshift collapse does not carry over

In the affine comparator the actual geometry stress is a positive unredshifted canonical gradient term coupled to material through the covariant action. For fixed conserved N>0, phi∞=1, phi>0, the static energy is

    E=∫ [|grad phi|²/(8pi G)+m phi ν+κν²/(2phi²)] d³x.

Unlike the previous naive scalar self-lapse prescription, sending phi→0 wherever material lies increases the pressure contribution at fixed coordinate density, while creating a large depressed region has a scalar gradient cost not multiplied by phi. One can prove a strictly positive lower bound, even allowing redistribution of material:

Let D={phi<=1/2}. On its complement, N_out<=2E/m. On D, pressure term gives ∫_D ν²<=E/(2κ). The standard 3D Sobolev bound ||1−phi||_6<=C_S ||grad phi||_2 (for decaying finite-energy fields) implies volume(D)<=64 C_S^6 (8pi G E)^3. By Cauchy-Schwarz,

    N_in <= sqrt(volume(D) E/(2κ)) <= C E²,
    N <= 2E/m + C E²,

where C=[64 C_S^6 (8pi G)^3/(2κ)]^(1/2). Thus fixed nonzero N gives a strictly positive lower energy bound independent of the support size or depressed-region shape. This rules out the exact zero-energy collapse direction of the earlier self-redshifted unconstrained scalar field for this number-conserving positive-pressure comparator. It does not establish global uniqueness/existence of minimizing stars against arbitrary non-spherical variations, nor rule out singular behavior in other EOS.

### Restricted variational stability gate

We also test the second variation of actual static energy at fixed N for the affine stars. At each material point the local matter Hessian has entries

    e_νν=κ/phi²,
    e_φν=m−2κ n,
    e_φφ=3κν²/phi⁴.

Add the positive spherical scalar stiffness and eliminate δν with Σ w_j δν_j=0. For volume-normalized variables, the exact algebraic Schur complement of the discretized Hessian is
 
    K_norm+diag(e_φφ−e_φν²/e_νν)+v v^T/(Σ w_j/e_νν),
    v_j=e_φν sqrt(w_j)/e_νν.

The radial finite-volume gradient matrix uses face area weights and includes the harmonic exterior energy at its last radius. At 40,80,160 radial cells for all five affine stars, the smallest eigenvalue of this fixed-support fixed-number Hessian complement is positive, minimum .049663 at n_c=.6; for the weak n_c=.01 branch it approaches .21782. These are reproducible **numerical checks of restricted static radial variation** about continuum sampled solutions, not interval-certified positivity for all modes, free-boundary motion or nonlinear dynamical stability. The matter pressure barrier and positive scalar gradient give a real stable-energy candidate in this restricted sense rather than merely introducing a formal lapse multiplier.

## 5. Boundaries and implications

This is a covariant scalar model on a supplied Minkowski background with a physical conformal metric and number-conserving fluid. It supplies an actual local variational coupling and reciprocal scalar field, not merely a restatement of canonical GR. It nevertheless does not produce independent tensor degrees of freedom, light bending, experimental gravity, a native derivation of G, or a fundamental quantum time schedule. It should not replace the required spin-two/gravitational constraint programme.

What survives as a design principle for the TOE is narrower: a trace-coupled material action plus a physical geometry variation can make active charge equal total dressed energy, including binding; merely imposing sitewise bare lapse scaling is insufficient. This comparator shows concretely that a common coupling law can be selected by binding response (affine in the canonical scalar for the pointwise identity), and that a positive self-redshift collapse is not inevitable when geometry and matter transform according to a genuine shared variational action.

## Replay

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. The JSON contains 15 hydrostatic stars, 15 fixed-support radial Hessian checks, and three external-response variations at fixed conserved number. Numerical ODE, quadrature and eigenvalues control the analytic variational identities; no full repo CI or experimental gravity result is claimed.
