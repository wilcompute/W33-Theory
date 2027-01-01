# Lorentz-compatible vacuum noise: count positivity, compensated spectra, and conserved stress

Builds on Life 0.165, `recordvariance.py` (no nonzero absolutely integrable ordinary Lorentz-invariant pair correction), and parallel Pass 13179 (Poisson closed-record fluctuation comparator 140 times too large). References: [Torquato and Stillinger, local number fluctuations and hyperuniformity](https://arxiv.org/abs/cond-mat/0311532); [Bombelli, Henson and Sorkin, discreteness without symmetry breaking](https://arxiv.org/abs/gr-qc/0605006); [Ahmed, Dodelson, Greene and Sorkin, Everpresent Lambda](https://perimeterinstitute.ca/personal/rsorkin/some.papers/109.lambda.pdf); [Greenberg, generalized free fields](https://doi.org/10.1016/0003-4916(61)90032-X). This investigation is at flat-spacetime covariance level, not a claim about a measured cosmological constant.

## 1. A stronger obstruction for positive count processes

Let N be a stationary simple point process in Minkowski R^4 of finite intensity rho>0, with a stationary covariance that admits a positive tempered spectral measure mu. We use inverse spectral normalization (2pi)^-4; the Poisson measure is rho d^4k. For a real nonnegative test function f, the point-process diagonal and off-diagonal contributions give

    Var N(f) = rho integral f² + integral f(x)f(y) alpha^(2)(dx,dy) − rho² (integral f)²
             >= rho integral f² − rho² (integral f)².

Here alpha^(2) is the nonnegative distinct-point factorial moment measure. This inequality also holds when the pair measure is singular, and needs no ordinary integrable correlation function.

Suppose the full spectral covariance is everywhere sub-Poisson as a measure: 0 <= mu <= rho d^4k. The positive spectral deficit D=rho d^4k−mu is Lorentz invariant if the process is invariant, and is dominated by Lebesgue measure. Normalize f_R(x)=(2pi R²)^-2 exp[-|x|_E²/(2R²)]. Its Euclidean norm in the selected observer's coordinates is a specification of the measuring test, not a preferred frame of the state. Then |fhat_R|²=exp[-R² |k|_E²], and

    integral exp[-R²|k|_E²] D(dk)/(2pi)^4 <= rho².

Let R decrease to zero. Monotone convergence forces D to be a finite positive invariant measure. Its density is invariant a.e.; in null coordinates u,v, rapidity y=(1/2)log|u/v| ranges over the entire real line, with measure proportional to d(uv) dy d²k_perp. Any such invariant integrable density is zero almost everywhere. Hence D=0.

**Theorem:** an exactly Lorentz-invariant positive simple record process cannot have a nontrivial covariance spectrum everywhere below Poisson. It must have compensating super-Poisson spectral weight, or evade the hypotheses. Zero deficit only says covariance is Poisson, not that all higher factorial moments or the full process law are Poisson. Spectra that exceed Poisson somewhere, or non-stationarity, are not ruled out.

This is stronger than the previous absolutely-integrable-real-space-correlation obstruction: no regularity or absolute integrability of the real-space correction was assumed.

## 2. An apparently good generalized field is not a record process

q=k²=−k0²+|k_spatial|². A positive, bounded Lorentz-invariant spectrum S_0(k)=1−exp(−q²) defines a legitimate stationary centered generalized Gaussian field covariance, since rho S_0 d^4k is a positive tempered measure. It suppresses the infrared without choosing a frame. It is not a positive counting measure, as the theorem already predicts.

Explicitly, for normalized Gaussian f_R and unit microscopic scale, let U and V be independent Gamma(3/2,1) and Gamma(1/2,1), with Q=U−V the invariant of the dimensionless Gaussian-weighted momentum. The smoothed variance is

    Var phi(f_R) = rho/(16pi² R^4) E[1−exp(−Q²/R^4)].

E Q²=3, so the variance decays as 3rho/(16pi² R^8) for large R. The deficit from Poisson is rho/(16pi² R^4) E exp(−Q²/R^4). The continuous Q density at zero is 1/pi, hence E exp(−Q²/R^4) ~ R²/sqrt(pi) for small R; the deficit diverges as rho/(16pi^(5/2) R²). At rho=1 and R=.01 it is 35.72772, far above the factorial-positivity bound 1; at .005 it is 142.91089. The executable checks all 14 radius scales and exact Gamma moments.

## 3. Constructive escape at the level of *both* two-point conditions

Take instead

    d(q)=(1−2q²) exp(−q²),      S_1(k)=1−d(k²).

This spectrum is positive (d<=1), has the required compensating excess S_1>1 on |q|>1/sqrt(2), and has suppressed IR S_1~3q². Its maximum is 1+2exp(−3/2). The exact one-dimensional Fourier transform of d is

    dhat(t)=sqrt(pi)/2 t² exp(−t²/4).

This is the key cancellation: the t² factor cancels the singular |t|^-2 of the four-dimensional Lorentz Fresnel kernel. Inverse-transforming d(k²) in four coordinates gives the ordinary bounded Lorentz-invariant function

    dcheck(x)=1/(32 pi^(5/2)) integral_0^infty exp(−t²/4) sin(x²/(4t)) dt.

Derivation: insert d(q)=(2pi)^-1 integral dhat(t)e^(itq) dt and first evaluate the four-coordinate Fourier transform with Gaussian regulator exp(−epsilon|k|_E²). The unregulated Fresnel integral divided by (2pi)^4 is i sgn(t)/(16pi² t²) exp(−i x²/(4t)). Pairing positive and negative t yields the sine expression. The t² in dhat gives a uniformly integrable envelope during the regulator limit, proving the formula as an ordinary distributional inverse without interchanging unregulated divergent integrals.

In particular

    |dcheck(x)| <= 1/(32pi²).

For covariance rho S_1(k) d^4k the distinct-point pair-density candidate is rho² g2(x), g2=1−dcheck(x)/rho. Thus for rho >= 1/(32pi²) both S_1>=0 and g2>=0, which are necessary second-order realizability conditions. Unlike the everywhere-sub-Poisson S_0, this is admissible at two-point level. This does **not** establish a positive counting process: correlations of order three and higher, local dynamics, and a native intensity/scale law remain open. It does give a genuine nonintegrable Lorentz-invariant target rather than requiring an ordinary short-range Euclidean covariance. It is also directly realizable as a generalized Gaussian noise, which is not a positive count field.

Numerical controls:
* Five independent regulated four-dimensional Fresnel calculations at three regulator scales approach the bounded formula; Lorentz-related x²=±1 controls agree with ±.0009927212230894.
* Sample absolute inverse values obey 1/(32pi²)=.00316628699. Unit intensity has ample two-point positivity.
* With Q as above, even density (f_Q(q)+f_Q(−q))/2 = |q|K_1(|q|)/pi; this follows from the even part of its characteristic function (1+t²)^(-3/2). Integration by parts gives the compensated Gaussian deficit ratio exactly (R^6/pi) integral z² exp(−z²)K_0(R²|z|) dz.
* Since xK_0(x) <= pi/(2e), from K_0(x)=integral exp(−x cosh t)dt and x exp(−x cosh t)<=sech(t)/e, the absolute Gaussian deficit is at most rho/(32e pi²), and tends to zero at both R→0 and R→infinity. At R=1, rho=1, the actual deficit is .000811778. This checks the bound for all R, rather than only a numerical scan.
* In the IR the variance is 9rho/(16pi² R^8), so the smoothly averaged fluctuation density rms scales R^-4, not the proposed vacuum R^-2. Scale and amplitude are supplied; it would over-suppress a pure fluctuation comparator at sufficiently large regions. Sharp count windows are not asserted to have the same scaling.

The spectrum S_1 has spacelike as well as timelike support; we are not claiming the Wightman positive-energy spectral condition. Which actual local quantum or counting mechanism realizes the compensating bands and the required macroscopic scaling is the next target.

## 4. Conservation changes the cosmology question

A fluctuating local source exactly of vacuum form T_mu,nu=−Lambda(x) eta_mu,nu cannot be separately conserved unless partial_mu Lambda=0 as a distribution. Thus only a global random constant zero mode of Lambda is allowed if no other stress is present. This is separate from the vacuum mean: nonzero constant mean stress is not excluded. In curved spacetime metric compatibility gives the same statement. Any variable vacuum-like component needs stress exchange or compensating components.

A simple actual conserved generalized stress can be constructed from an invariant scalar field,

    T_mu,nu = (partial_mu partial_nu − eta_mu,nu Box) phi.

Its divergence vanishes identically in Minkowski. Its Fourier tensor is −k_mu k_nu+eta_mu,nu k², and positive scalar covariance induces positive tensor covariance. For a symmetrized massless shell field it obeys the conservation Ward identity and P=T00/3 (not P=−T00). In curved spacetime the simple formula requires curvature corrections; it is not alone a covariant action or a gravitational stress definition.

There is a stronger result for *any* Lorentz-covariant symmetric conserved fluctuation with positive two-point spectral covariance on the strictly timelike nonzero momentum cone. At every spectral mass use the momentum rest frame. Conservation forces T0mu=0 there; spatial rotation invariance decomposes the covariance into scalar trace and traceless spin-two parts. Write T_ij = zeta delta_ij+S_ij, with independent/uncorrelated trace and traceless S, scalar variance a>=0 and Frobenius-normalized spin-two weight b>=0. For any unit timelike observer u, let v²=|u_spatial|² in that rest frame. Then the actual observer energy rho_u=T_mu,nu u^mu u^nu has variance (a+2b/3)v^4 and the trace Theta=eta^mu,nu T_mu,nu=3zeta satisfies Cov(Theta,rho_u)=3a v². The isotropic pressure P_u=(Theta+rho_u)/3 therefore satisfies

    Cov(P_u,rho_u) >= Var(rho_u)/3.

The equations mean covariance spectral weights, or their real symmetrized form for quantum fields; integrating with any common real smearing multiplies by |fhat|²>=0 and preserves the inequality. The derivation applies at every mass and extends to positive spectral measures by integrating the two irreducible polarization weights. No assumption of Gaussian stress is required. It assumes genuine symmetric conserved stress and positive covariance on timelike support, not generic nonequilibrium/spacelike spectral noise. Zero momentum constant sources and general null tensor representations are not included; the scalar-improvement null shell is separately calculated.

A fluctuating vacuum equation P=−rho would instead have Cov(P,rho)=−Var(rho), impossible in the tested class unless the variance vanishes. The result concerns linear stress fluctuations, not the background equation of state of an interacting cosmology or nonlinear metric backreaction. This undercuts equating the rms of any positive local count process to a cosmological term without specifying the full conserved tensor and dynamical gravity.

The script computes 120 actual Lorentz boosts of scalar and traceless symmetric tensor basis, 60 null scalar-improvement Ward checks; max Ward residual 1.74e−14, covariance residual 1.71e−13. For exact boost sinh(y)=3/4, a=2,b=3, Var rho=81/64 and Cov(P,rho)=99/64, regression slope 11/9. No timelike covariance slope was below 1/3.

## Limits and replay

Run OPENBLAS_NUM_THREADS=1 python causalvac.py > causalvac.json. All numerical comparisons are double-precision quadrature or linear algebra with explicit assertions and analytic controls. Exact inequalities use factorial measure positivity, the Lorentz boost action, Fourier positivity and elementary rest-frame representation decomposition. No all-order record process, physical vacuum scale, observed dark energy, causal local parent Hamiltonian, or complete gravitational dynamics has been derived. The compensated spectrum is a constructive pair-level alternative, and the conserved-tensor inequality identifies a distinct physical obstruction that pair admissibility alone cannot repair.

A useful bridge to the specific parallel normalization is the partially screened spectrum S_eps=eps+(1−eps)S_1, 0<eps<1. Its pair correction is multiplied by (1−eps), so pair admissibility is maintained, and its long-wavelength Gaussian rms is sqrt(eps) times Poisson (R^-2). Matching the supplied factor 140 would require eps=1/19600, rather than a rigidly hyperuniform pure model. In contrast to a Euclidean independent-cell correction the above spectrum has no invariant preferred rest frame at the covariance level. But eps would be a new chosen parameter, higher moments are unresolved, and the stress inequality remains. This is a target to derive, not a parameter-free solution.
