# Conformal averaging, massive propagation and a dynamical scale-compensator comparator

Baseline f32b92d incorporates the prior common-cone covariance criterion (stratified static metrics), endpoint gravity kinetics, orientation and compact photon work. The incoming 13156 reservation concerns moving matter, endings and partner making. This investigation asks whether the earlier exact conformal massless repair survives massive matter, and then searches for a genuinely dynamical (rather than prescribed profile) repair of the mass term. It addresses a supplied periodic conformal spacetime, not native geometry selection or gravitational backreaction.

## 1. Exact full-dimensional massive coarse-cone criterion

In four spacetime dimensions take ds²=a(x)²(−dt²+d x²), a smooth positive nonconstant periodic function of any subset of the three spatial coordinates. The source-free Maxwell equations are conformally invariant. A real Klein–Gordon scalar of bare mass m and curvature coupling xi obeys (Box_g−xi R−m²)phi=0. Since R=−6 Delta a/a³, its conformally rescaled field psi=a phi has equation
    psi_tt + H psi=0,
    H=−Delta+V, V=m²a²+(1−6xi) Delta a/a.
This reduces the comparison to a periodic Schrödinger operator, with its eigenvalues here interpreted as squared frequencies, not nonrelativistic energies. The standard effective mass theorem is developed by Allaire and Piatnitski (https://www.cmap.polytechnique.fr/~allaire/schrod.rev.pdf) and by Ó Náraigh and O’Kiely (https://doi.org/10.1088/0143-0807/34/1/19); the scalar conformal equation is standard.

For any real bounded smooth V, let lambda0 and u>0 be the lowest periodic eigenpair, u unique up to normalization. For Bloch momentum k the exact ground-state transform gives
    lambda(k)−lambda0 = inf_f <u² |grad f+i k f|²>/<u² |f|²>,
where the infimum is over periodic complex f and angle brackets denote cell average. To second order in k the minimizer f=1+i chi+O(k²), so the lowest-band squared-speed tensor C is characterized by
    e^T C e = min_chi <u² |e+grad chi|²>/<u²>.
It is strictly positive and C<=I by choosing chi=0. The equality criterion along a given e is exact: equality holds iff chi=0 minimizes the strictly convex gradient problem, equivalently derivative_e(u²)=0. Because u>0 and V=lambda0+Delta u/u, this is equivalent to derivative_e V=0; conversely, uniqueness forces u invariant under any translation preserving V. Consequently,

    The lowest massive scalar band has the Maxwell quadratic dispersion coefficient in every direction iff V is constant.

If the constant is positive this gives an exact relativistic mass shell at *all* wavelengths for the unwrapped plane-wave bands, not just leading k. A negative constant would be tachyonic. The criterion concerns lowest-band rest-to-momentum coefficient rather than front velocity, which is still the causal cone of the microscopic PDE.

For xi=1/6 and a nonconstant a, every positive fixed bare mass fails the full-direction common-cone test. More strongly, no one fixed xi and nonconstant a can repair two unequal positive masses: subtract their constant-potential equations, obtaining (m1²−m2²)a²=constant. If xi may differ by species, an exact repair for two distinct positive masses requires (1−6xi_i)/m_i² identical and the same affine relation Delta a/a vs a². This is a geometrical tuning of dimensionful matter parameters, not a universal equivalence principle.

For xi>=1/6 and m>0 there can be no nonconstant periodic compensating a: set t=1−6xi<=0. If V=C, at the maximum of a, C>=m² a_max², while at minimum C<=m² a_min², contradiction for nonconstant a. The massless theorem from coarse.py generalizes immediately to arbitrary periodic spatial dimensions by ground-state factorization H_t=(1−t)(−Delta)+t[(grad−grad log a)^*(grad−grad log a)] and the same variational endpoint proofs. The unique common-cone massless endpoint is conformal coupling.

At xi=1/6, very small bare m, standard nondegenerate perturbation of the plane wave gives
    lambda0=m² <a²>−m⁴ sum_{G!=0}|(a²)_G|²/|G|² + O(m⁶),
    C=I−4m⁴ sum_{G!=0}|(a²)_G|² G G^T/|G|^6 + O(m⁶).
The reduction of the inertia coefficient begins at fourth order in bare mass; geometric anisotropy of Fourier modes fixes the tensor. This complement to the exact inequality provides a measurable comparison of light, nearly massless and heavy modes.

### Computation
Use nonseparable two-dimensional profile log a=0.22 cos x+0.17 cos y+0.12 cos(x+y). Fourier Galerkin eigenvalues and ground-state resolvent check the exact perturbative Hessian, with independent finite-k second differences. At m=1, xi=1/6 the two nontrivial squared speeds are 0.762842603, 0.868070015; at m=2 they are 0.275307420, 0.568016595. At m=0 both are exactly one. The third invariant direction remains one. Increasing spectral cutoff N=7 to 10 changes the m=1 tensor by less than 6.6e−15. At m=.05, (I−C)/m⁴ agrees with the leading Fourier tensor within .0011 absolute. In a separate one-axis profile the invariant transverse direction is exactly one while the varying direction is slower, as required. These are numerical finite cutoff controls, not interval proofs.

## 2. An exact curved compensation family that works for one mass

For t=1−6xi>0, the constant-potential equation is t a''+m² a³=C a. Nonconstant positive periodic solutions exist. Take the Jacobi elliptic dn function with parameter s in (0,1), known identity dn''=(2−s)dn−2dn³, and a(x)=A dn(kappa x;s), where kappa=K(s)/pi makes its period 2pi. Choose A²=2t kappa²/m². Then
    V=C=t kappa²(2−s)
identically. Despite the nonzero scalar curvature, the repaired positive-mass scalar obeys exact plane-wave dispersion omega²=C+k². The conformal metric supplies Maxwell's identical coefficient. Nine explicit parameter sets (t=.25,1,2; s=.2,.55,.85) yield potential residual below 2e−8 by FFT differentiation and lowest-band spectral residual below 1e−9 across three momenta. A second particle of twice its bare mass in the same xi coupling necessarily has a varying potential. This is a mathematically constructive but species-tuned repair.

## 3. A local dynamical mass selector on arbitrary conformal geometry

Instead of tuning xi to each fixed mass, generate mass from a field with the correct conformal transformation law.

Take a conformally coupled complex compensator chi with positive quartic interaction lambda |chi|^4 (lambda>0), global U(1) symmetry, and no fixed bare scale. In four spacetime dimensions the rescaling sigma=a chi exactly converts its action, up to boundary terms, into the standard flat quartic complex scalar action on a supplied static conformal metric. Introduce a conformally coupled real probe phi with interaction density g_c² |chi|² phi²/2. Its rescaled equation contains mass squared g_c²|sigma|² instead of m²a². This is standard scale covariance; the selection of a constant rescaled modulus need not itself be prescribed.

Consider a finite periodic conformal-coordinate volume Vol and total conserved charge Q=2 Im integral sigma*dot sigma. At fixed nonzero Q let S=integral |sigma|². The conserved conformal energy is
    E=integral (|dot sigma|²+|grad sigma|²+lambda|sigma|⁴)
     >= Q²/(4S)+lambda S²/Vol.
Cauchy-Schwarz bounds kinetic energy, Jensen bounds the quartic term and gradients are nonnegative. The lower bound has its unique positive minimum S³=Q² Vol/(8 lambda). Both inequalities AND the gradient condition saturate simultaneously at
    sigma=R exp(i omega t+i theta), R²=(Q²/(8 lambda Vol²))^(1/3),
    omega=Q/(2 Vol R²), omega²=2 lambda R².
The solution satisfies the nonlinear classical field equation exactly. The metric-dependent physical modulus chi=R/a is therefore selected by minimization, not assigned independently at each point. The probe scalar has exact omega_probe²=|k|²+g_c² R², with Maxwell's shared coefficient at all k, on every supplied a(x)>0. Several probe masses g_i R can share this mechanism without species-dependent curvature tuning. The couplings g_i, lambda and charge density remain supplied, and no physical mass ratios are predicted. At fixed total Q and growing volume R falls as Vol^(-1/3); a finite scale needs a finite charge density.

This mechanism works with a strictly local graph Hamiltonian as well: for any connected finite weighted graph use E=sum_i |pi_i|² + sum_edges w_ij|sigma_i−sigma_j|² + lambda sum_i|sigma_i|⁴ with Q=2 Im sum sigma_i* pi_i. All weights positive. The same inequalities show a unique fixed-Q minimizing modulus, with global phase degeneracy only; pi_i=i omega sigma_i. Thus a weighted nearest-neighbor exchange rule with conserved charge selects the conformal amplitude on any such graph. Writing sigma_i=a_i chi_i is a supplied local invertible field redefinition in fixed geometry; canonical momenta transform correspondingly. A probe graph Laplacian receives exactly uniform rescaled mass. For a native lattice with previous matching massless acoustic scalar and Hodge-Maxwell cones, this preserves the scalar acoustic coefficient. It is not a derivation of that massless lattice identity nor a physical compact gauge model. Four graph sizes 5,9,23,60 (cycle first- and second-neighbor edges with random positive weights) and 1600 random fixed-charge states all respect the lower bound; uniform saturation residual <=2.85e-14.

Large fixed-charge condensates and their Goldstone excitations are established in QFT (e.g. Hellerman et al., https://arxiv.org/abs/1505.01537 and Orlando/Reffert/Sannino, https://doi.org/10.1007/JHEP08(2019)164); the graph proof and comparison to conformal homogenization are specific to this packet. This is a classical energy minimizer, not a statement about quantum ground states at finite charge.

## 4. The important remaining obstruction: the selector itself is not Lorentz invariant

The rotating condensate contains a preferred time direction. Linearizing sigma=e^{i omega t}(R+u+iv) yields
    u_tt-Delta u−2omega v_t+2omega² u=0,
    v_tt-Delta v+2omega u_t=0,
with branches
    Omega_±²=k²+3omega² ± sqrt(9omega⁴+4omega² k²).
Thus the phonon has limiting squared speed 1/3 and the radial mode squared rest gap 6omega². The graph analogue replaces k² by graph-Laplacian eigenvalue. A probe's restored Maxwell dispersion does not make the selector's own collective modes relativistic. At k=.005 the numerical squared phonon speed is .333335305; independent eigenvalues of the first-order evolution matrix reproduce both dispersions.

At Q=0 a positive single quartic selects R=0 only, so the mass scale vanishes. A homogeneous positive quartic of several real scalars with a nonzero zero-energy minimum necessarily vanishes along that entire radial ray by scale homogeneity, leaving an unfixed modulus. That alternative can avoid a charged rotating background and keep a Lorentz-invariant classical vacuum, but does not determine a nonzero scale. This exposes a concrete tension between deriving mass via a Weyl compensator, selecting its value and retaining universal propagation of all its collective excitations. The supplied fixed-charge model cannot solve all three simultaneously. Quantum anomalies, gauge constraints, stress backreaction, true vacuum selection from local records and a physical interacting matter theory remain open.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python universality.py. NumPy/SciPy spectral and fixed-charge controls; exact identities proved analytically. No external repo changes or physical measurements.

## 5. Backreaction test: no static conformal floor from its own scale selector, but an exact expanding radiation solution

The improved stress tensor of the classical Weyl-invariant compensator is traceless on shell; in the conformally flat coordinates its covariant components transform as T_mu,nu=a^-2 T_flat,mu,nu. For the homogeneous rescaled rotating condensate, |sigma|² is constant, so the improvement derivative terms vanish in flat coordinates. The flat energy and isotropic pressure are rho_flat=omega²R²+lambda R⁴=3lambda R⁴, p_flat=omega²R²−lambda R⁴=lambda R⁴. In the physical frame rho=3lambda R⁴/a⁴, p=rho/3. This is radiation-like stress, not dark energy.

If the supplied static conformal geometry a(x)² eta were sourced only by such classically conformal fields plus a cosmological constant Lambda in Einstein gravity, the trace equation would require R=4 Lambda. With periodic positive a, this gives Delta a=−(2/3)Lambda a³. Integrating over the torus forces Lambda=0; then harmonicity forces constant a. The resulting flat static metric cannot be sourced by the strictly positive charge condensate, since the Einstein tensor is zero. Thus the successful fixed-geometry scale repair is *not* a self-consistent nonzero-charge static Einstein vacuum.

A controlled different geometry works: spatially flat radiation FLRW ds²=a(eta)²(−d eta²+d x²). The same fixed-Q rescaled scalar solves its Minkowski conformal-coordinate equation exactly. For Lambda=0 and only its stress, Friedmann implies
    (a')² = 8 pi G lambda R⁴,
    a(eta)=a0+sqrt(8 pi G lambda R⁴) eta (expanding branch).
The conformally coupled probe and Maxwell equations remain constant-coefficient in conformal coordinates, now in an exactly backreacting homogeneous cosmological comparator. But its physical particle mass g_c R/a varies inversely with expansion, and the condensate has radiation stress and the slower phonon. It cannot reproduce ordinary constant particle masses or dark energy without more physics. This distinction between coordinate mass compensation and observed physical mass is independent of the static homogenization theorem. Einstein dynamics and G are supplied in this backreaction test, not derived.
