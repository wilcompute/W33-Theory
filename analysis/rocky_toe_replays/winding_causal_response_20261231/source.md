# From microscopic Gaussian vacuum to calibrated modular source — and a native nonlocality obstruction

The preceding modular_mass report derived all ten stress components and invariant energy from coherent-state wedge relative entropy *assuming* the Lorentzian vacuum modular identity. This pass avoids supplying that identity at the starting lattice: it computes a local harmonic-exchange ground state's covariances, derives its affine half-line flow, and uses the exact known corner-transfer-matrix (CTM) solution for the normalization of its modular generator. It then extends this comparator to the actual seven binary spatial edge directions from previous native geometry work. The central result is both constructive and restrictive: smooth-mode BW source behavior emerges in a supplied microscopic quadratic vacuum, but the exact finite-spacing native modular generator contains transverse nonlocality, even algebraic tails and pure-factor singularities. A bare local gravitational source law is therefore not automatic.

Primary literature: Eisler, Di Giulio, Tonni and Peschel, [Entanglement Hamiltonians for non-critical quantum chains](https://arxiv.org/abs/2007.01804), equations 26--30 and Appendix B, provide the known exact massive oscillator half-chain CTM expression. We use it explicitly rather than presenting the standard oscillator formula or continuum BW limit as new. Repo searches found prior modular comparators, cone/constraint work and harmonic models, notably `analysis/PASS11770_11777_VACUUM_CONE_CONSTRAINTS_FERMIONS_MODULAR.md` and the immediately preceding `modular_mass.md`. This pass adds the microscopic covariance boundary identity and higher-range defect, explicit normal-mode native binary edge modular coefficient, algebraic transverse tail and source calibration counterexample. It does not derive the full interacting vacuum of the information geometry.

## 1. Derive the affine half-line flow directly from vacuum correlations

Let H=1/2[p^T p + q^T V q] for a translation-invariant real nearest-neighbor harmonic chain on integers, stiffness V=m^2 I+2I-T-T^*, m>0. Its vacuum covariance matrices are X=V^(-1/2)/2 and P=V^(1/2)/2, with vanishing symmetrized q-p covariance. This follows by diagonalizing the quadratic Hamiltonian. Let x_i=i+1/2, cut between -1 and 0; A_ii=x_i on the full line and B=(AV+VA)/2. The candidate half-line generator is K_B=1/2(p^T A_+p+q^T B_+q), i>=0, with restricted matrices. It is exactly the nearest-neighbor physical energy with onsite/kinetic site weights x_i and spring bond weight i+1; positivity follows from the sum of squares. It is not a separately inserted continuum Lorentz boost.

For the translation-invariant Fourier coefficients X_r,P_r, omega(k)=sqrt(m^2+2-2cos k), integral by parts gives

    r P_r = i Fourier_r[d(omega/2)/dk]
          = (X_(r+1)-X_(r-1))/2.

Together with P=XV this proves AP=XB on the full line. On restriction to the half-line

    A_+ P_+ - X_+ B_+ = X_(+,-) B_(-,+).

The only crossing nearest-neighbor bond (-1,0) has weight (x_-1+x_0)/2=0, so B_(-,+)=0 and the right-hand side vanishes **exactly**. The Gaussian dynamical generator [0,A_+;-B_+,0] consequently preserves the restricted symmetrized covariance (derivative cross block AP-XB), hence the actual Gaussian vacuum marginal. This proves a microscopic geometric weighted-flow condition independent of assuming BW.

Caveat: preserving a state does not determine its modular Hamiltonian uniquely; many quadratic generators can commute with the same covariance. For this particular integrable chain, established CTM fixes the actual Gibbs normalization and demonstrates all modes have consistent temperature with K_B.

### Range obstruction

For real finite-range springs with couplings c_r>0 and V(k)=m^2+2 sum_r c_r(1-cos rk), the same full-line argument gives r P_r=(sum_s s c_s [X_(r+s)-X_(r-s)])/2. The restricted identity retains the crossing term X_(+,-)B_(-,+). With longest range R>=2, its column j=R-1 has exactly one crossing contributor k=-1, with weight (R-1)/2 and coefficient -c_R. For positive springs, X_{i+1}>0 (e.g. inverse square root Laplace transform of the positivity-preserving connected matrix semigroup). Thus the affine weighted *restricted local energy* cannot preserve this vacuum exactly. In particular adding second-neighbor coupling gamma gives mismatched column j=0 equal gamma X_(i+2)/2 and j=1 equal -gamma X_(i+1)/2. This is a precise boundary obstruction; it does not rule out corrected nonlocal modular generators or low-momentum convergence.

## 2. Calibrate the actual entanglement Hamiltonian from the microscopic vacuum

For the specified infinite nearest-neighbor chain the CTM identity is

    K=-log rho_+ = beta(m^2) K_B + const,
    beta(m^2)=4 sqrt(kappa) K_ell(1-kappa^2)=4 K_ell(-m^2/4),
    kappa=((sqrt(m^2+4)-m)/2)^2.

Here K_ell(s)=integral_0^(pi/2) [1-s sin^2 theta]^(-1/2) dtheta is the complete elliptic integral with parameter s, not modulus; the second equality follows descending/imaginary-modulus Landen transformation, or direct integral change of variables. The sign and normalization use weights i+1/2, not 2i+1. Numerically computed lowest symplectic entanglement energies of long finite intervals converge to the CTM pair and agree to high precision (five masses, length160). This verifies normalization independently of simply asserting a continuum identity.

The integral representation shows beta strictly decreases with positive m^2 and completely monotone derivatives. In particular

    0 <= 1-beta(m^2)/(2pi) <= m^2/16,

using (1+x)^(-1/2)>=1-x/2 and averaging sin^2(theta)=1/2; beta(0)=2pi. This supplies an actual microscopic small-mass/modular-normalization error bound. At physical refinement m=a M (unit physical propagation speed), beta tends to 2pi at O(a^2), not a postulated microscopic constant.

## 3. Native seven-direction binary-edge wave geometry

Take the specified scalar lattice comparator on R^3 with all seven nonzero binary edge vectors e in {0,1}^3, each with positive unit spring strength (same local binary direction set as prior native torus geometry). The physical spectral symbol is

    V(q)=m^2+2 sum_e [1-cos(q.e)].

Cut perpendicular to the first coordinate. Fourier-transform the other two coordinates, ky,kz. The normal operator has nearest-neighbor complex hopping c=(1+exp(i ky))(1+exp(i kz)), diagonal
    A0=m^2+14-2[cos ky+cos kz+cos(ky+kz)].
Let J=|c|, gap^2=A0-2J. A normal coordinate-dependent phase gauges away arg(c); real cosine/sine transverse pairs give the same scalar Gaussian decomposition. For J>0 a canonical rescaling converts this to the unit-spring chain with normalized mass^2=gap^2/J. The physical weighted generator is sqrt(J) times the normalized one. Hence the true reduced modular kinetic weight in each transverse mode is

    beta_native(ky,kz)=beta(gap^2/J)/sqrt(J).

At ky=kz=0, J=4, so beta_native=beta(m^2/4)/2, tending to pi (normal continuum speed 2 in these coordinates). At arbitrary finite lattice momentum this coefficient is not a single local universal conversion factor. More dramatically, at ky=pi or kz=pi the normal springs cancel exactly, J=0, even if every microscopic bond has positive strength. Each normal plane is then independent in that transverse sector; its restricted vacuum is pure, with no faithful reduced density matrix for generic perturbed states. A nontrivial coherent displacement in that pure sector has infinite relative entropy with respect to the unperturbed pure factor. This is not a vanishing physical energy mode (gap^2=m^2+16 here); it is a missing normal entanglement channel. No finite exact BW-like source can identify its coherent excitation energy with relative entropy across the cut. The divergence is visible even before exactly reaching those momenta.

At m=.2 the computed beta_native grows from 3.1396319 at (0,0) to 5.42226 at (3,0), and 14.96247 at (pi-1e-5,0), while the true microscopic matter spectrum remains gapped. The Gaussian model, actual binary edge choice and cut remain supplied: this does not infer a physically selected vacuum or scalar field from W33 alone.

### Exact algebraic tail of the native modular kinetic coefficient

Fix kz=0. J=4|cos(ky/2)| ~2|pi-ky| near pi and gap^2 tends to m^2+16. The standard large-negative-parameter elliptic asymptotic follows from K_ell(-s)=K_ell(s/(1+s))/sqrt(1+s) and K_ell(1-epsilon)~log(4/sqrt(epsilon)). Thus

    beta_native(ky,0)= -4/sqrt(m^2+16) log|pi-ky| + O(1).

After subtracting -4/sqrt(m^2+16) log|2 cos(ky/2)| the remainder is continuous periodically with integrable derivative (the expansion's correction is O(|pi-ky| log|pi-ky|)). Its Fourier coefficients are o(1/r) by integration by parts and the Riemann--Lebesgue lemma. The exact log-cos Fourier series then yields

    Fourier_r beta_native(.,0)
        = 2(-1)^r/[sqrt(m^2+16) r] + o(1/r).

There is an algebraic, alternating transverse modular coupling even though the microscopic scalar Hamiltonian is finite-range and gapped. This is a result about the fixed transverse kz=0 sector; no claim about an identical exponent for arbitrary full 2D point-space directions. Numerical quadrature after analytic singular subtraction verifies both signs and asymptotic magnitudes at distances 4--256, ratio actual/leading .99110 at r=4 and .99999774 at r=256. Thus one cannot derive an exactly local gravitational source simply by identifying a vacuum modular energy with the bare local density at native finite spacing.

## 4. Even the simpler cubic nearest-neighbor lattice exhibits source nonlocality

For the conventional cubic comparison lattice (axis edges only), each transverse Fourier mode has effective mass squared m_perp^2=m^2+4 sum sin^2(k_t/2) and normal hopping 1. Its beta(m_perp^2) is strictly nonconstant. For one transverse axis, the integral representation is a positive weighted integral of functions (a-b cos k)^(-1/2), with a>b>=0, b>0 off endpoints. A Laplace representation gives positive multiples of modified Bessel functions I_r(bt) in every Fourier coefficient. Thus every transverse distance has a strictly positive modular kinetic coupling — finite-range truncation is not exact. In several transverse dimensions the product of these Bessel functions similarly gives positive coefficients. The native binary edge case above gives the stronger algebraic tail, because conditional normal hopping can vanish.

For an explicit momentum-only coherent displacement, the reduced covariance is unchanged and the reduced Gaussian state is related to the vacuum by a local Weyl displacement on the region. Entropy difference is zero and relative entropy equals modular energy difference. At an integer halfspace cut a, for one transverse momentum sector with longitudinal momentum-displacement profile p_x,

    R_a = sum_(x>=a) (x-a+1/2) M_x,
    M_x= beta(m_perp^2) |p_x|^2/2.

In multiple sectors M_x is the sum of the transverse-dressed energies, not generally the physical local energy density. Finite differences give

    R_a-2 R_(a+1)+R_(a+2)=(M_a+M_(a+1))/2.

For compact profiles the boundary condition M_x=0 sufficiently far right reconstructs M exactly by backward recursion; total far-cut slope gives its total. Two momentum-only states can have identical physical energy .895 and longitudinal profile yet different modular source merely by changing their transverse mode. In the m=.2 cubic test, taking k=0 yields energy inferred using naive 2pi normalization .892775, whereas k=pi yields .745980. This is a hidden transverse-momentum dependence of that inference, not a physical violation of gravitational equivalence; it is caused by using the wrong finite-spacing source calibrator. One can undo the supplied momentum-dependent beta if the full sector-resolved data and geometry are available; scalar planar wedge records alone do not resolve arbitrary transverse spatial distributions.

Under physical refinement a->0, m=a M and k_t=a p_t with bounded physical momenta, the exact inequality

    0<=1-beta(m_perp^2)/(2pi)<= a^2(M^2+|p_perp|^2)/16

follows from sin bound and the previous integral inequality. Thus the simple cubic Gaussian comparator has controlled continuum recovery of the BW source for smooth band-limited coherent displacements. This is a real microscopic-to-modular-to-energy calibration route, not yet a continuum Einstein field equation.

## 5. What remains for curvature and gravitational mass

The recovered low-momentum boost response can be inserted into the preceding modular_mass wedge stress reconstruction, and the required continuum source therefore follows if the physical metric law and universal coupling are separately derived. Entanglement equilibrium or local horizon focusing requires additional geometric dynamics: e.g. an area-entropy coefficient, the Raychaudhuri evolution and identification of stress flux with a universally coupled energy source. None of those follows from a Gaussian covariance identity or the CTM kernel alone. In particular requiring a strict local source in the actual finite geometry contradicts the algebraic transverse tail unless one restricts to smooth low modes, adds nonlocal corrections, or changes the vacuum/causal algebra. This makes the missing derivation a sharply testable model requirement instead of silently assuming local Minkowski BW at every lattice scale.

## 6. Verification

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. Twelve covariance flow tests (nearest and longer-range) independently confirm the exact restricted-boundary mismatch to ~1e-12, five direct finite Gaussian interval CTM checks give lowest-pair errors <=2.30e-11 and affine generator frequency times beta <=1.78e-14. Three transverse cubic Fourier-tail controls, five coherent source cut reconstructions (max 1.38e-14), eight binary symbol/modular-mode controls and eleven algebraic-tail distances pass; five refinements satisfy the analytic source-bias bound. Matrix/FFT/quadrature calculations are numerical controls of the analytic identities, not interval-certified infinite-volume computation. The CTM exact normalization is established for the supplied integrable scalar comparator. Full native interacting gravity, cosmological coupling, the normalized Einstein action and observed astrophysical mass remain unresolved.
