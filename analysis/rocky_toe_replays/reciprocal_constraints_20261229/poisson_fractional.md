# Count-only interior waves: exact boundary bias, impossibility of fractional unbiasedness, and a randomized-record repair

Baseline a07202120621dfad9011dc99e2489bbb93ac9e15, Pass 13138. In particular analysis/toe_pass13138_electron4.py and Life v0.50 section 08zj_five.tex L530. The supplied 3+1 spin-wave test uses the correct Bessel interior response and the Poisson gamma ratio N!/Gamma(N+1-s) for fractional powers of mean count V. Its docstring says that this ratio is unbiased. This is true for nonnegative integer s, but not for noninteger s. We quantify the correction rather than dismiss the observed large-count convergence. Basic special functions: NIST [Mittag-Leffler definition](https://dlmf.nist.gov/10.46), [incomplete gamma definitions](https://dlmf.nist.gov/8.2). No claim that the established Poisson or gamma functions are new. The specific boundary-layer application and discrete-record repair are new project results.

## 1. Exact expectation and no-go

For N ~ Poisson(V) and real noninteger s>0 the exact expectation is

    E[N!/Γ(N+1-s)] = exp(-V) E_(1,1-s)(V)
                   = V^s [1-Γ(-s,V)/Γ(-s)].

The equality follows by the Mittag-Leffler series or the incomplete gamma recurrence, with analytic continuation in s. In particular at s=1/2 the correction is positive; at V=0 the estimator is 1/√π rather than zero. For general s>0, the bias satisfies

    |bias| ≤ exp(-V) / (V |Γ(-s)|),   V>0.

Directly integrate t^(-s-1) exp(-t) from V to infinity and bound by V^(-s-1) exp(-V). For integer s the 1/Γ(-s) factor vanishes and the usual falling-factorial identity is recovered.

A deeper impossibility: let G(N) be any count-only estimator of V^s with finite absolute expectation at every V>0. Then exp(V) E G(N) = Σ G(n) V^n/n! has infinite radius of absolute convergence and is entire in complex V; but exp(V) V^s is not analytic at zero for noninteger s. Equality on any nonempty positive interval gives equality on all positive V by analyticity there, contradicting the fractional branch. The same impossibility holds for finitely many independent Poisson exposures with fixed rates, or for independent randomness whose conditional expectation defines G, under the same absolute-integrability assumptions: the total count is sufficient and the split conditional law is parameter independent. This is why an exact fractional count-only law at *all* V cannot be obtained by a clever table. It also applies directly to the Bessel interior response as a function of V: leading term is proportional to sqrt(V).

## 2. Parallel electron control and distributional boundary correction

In the parallel m=5 and rho=3000*24/pi setup, put c=sqrt(24/(pi rho)), sigma=c sqrt(V), tau=sqrt(sigma). The interior response is h=-m J1(m tau)/(4 pi tau)+m²/(8 pi) = Σ_(p≥1) a_p sigma^p with a_1=m^4/(64 pi). Correct the separate half-integer terms by their exact incomplete-gamma biases. At V=.1 the exact h is .0178393 while the mean Gamma-table value is .0350592 (96.53% fractional bias); at V=1 the bias is 5.12%; at V=5 it is .01405%; at V=10 ~3.78e-7 fractional. This does not falsify the parallel large-count binned wave convergence. It rules out exact finite-count unbiasedness, and highlights a near-null layer. The omitted light-cone-supported terms are still missing in both.

For s>0 noninteger and alpha>0, Fubini gives the exact moment of the bias:

    ∫_0^∞ V^(alpha-1) bias_s(V)dV = -Γ(alpha)/[(s+alpha) Γ(-s)].

Since sigma=c sqrt(V), the leading h bias integrated against a smooth supported test f(sigma) at the causal boundary is

    ∫_0^∞ [E h_table - h] f(sigma) d sigma
       = (a_1 c²/4) f(0) + O(c³)

for the finite polynomial truncation used in the parallel test (the higher powers contribute at higher orders). In this precise scalar test measure the small finite-density bias looks like a vanishing contact correction of order 1/rho. It is not the missing leading light-cone distribution, nor a derivation of the spinor propagator. The test function and scalar measure here are supplied; physical spacetime integration requires the appropriate Jacobian. Exact asymptotic identity, numerical smooth exponential tests and moment comparisons in the replay.

## 3. Exact randomized exposure repair using only externally supplied counts and thinning lots

One can escape the entire-function obstruction by permitting a random, unbounded, but finite-mean number of independent record exposures. For each supplied t>0, obtain two independent Poisson(t V) counts and let Y(t)=1 if both are nonzero, otherwise zero. Then E Y(t)=(1-exp(-t V))². For s=1/2,

    ∫_0^∞ t^(-3/2) (1-exp(-t V))² dt = I sqrt(V),
    I=2 sqrt(pi)(2-sqrt(2)).

Integration by parts or the ordinary fractional-power Laplace identity proves this. Sample two independent exposure multipliers T0,T1 with densities p0(t)=1/(2 sqrt(t)), 0<t<1, and p1(t)=2/t³, t≥1. Construct the scalar (possibly signed) amplitude estimator

    S = [2 + 2Y(T0)/T0 + (1/2) T1^(3/2)(Y(T1)-1)]/I.

The split subtracts the constant tail integral 2 analytically. The mean is exactly sqrt(V), for all V>0. The variance is finite for every fixed positive V: small-t integrability follows from Y expectation O(V²t²), and large-t variance is controlled by the exponential probability that Y differs from 1. It is not uniformly bounded at V→0; the tail contribution grows ~1/V with the specific sampling density. At the zero endpoint the expectation is zero but the variance is infinite. This is a genuine resource tradeoff, not a physical clock from nothing.

Total mean Poisson exposure is 2(E T0+E T1)=14/3. Each t can be realized using independent unit-intensity record copies and a thinning lot on the last partial copy, because Poisson superposition and thinning are exact. The mean number of unit-copy opportunities is 2(2+ζ(2))=7.289868; a fixed finite maximum remains impossible. Continuous probability marks for thinning are supplied as in the previous lot model, and event count alone at a fixed exposure is insufficient. The sampled amplitude can be negative and is not a probability or a direct unitary evolution gate.

## 4. Exact interior Bessel amplitude from independent extra counts

Decompose the supplied interior response into entire functions

    h(V)=A(V)+sqrt(V) B(V)
    A(V)=Σ_(k≥1) a_(2k)c^(2k)V^k
    B(V)=Σ_(k≥0) a_(2k+1)c^(2k+1)V^k.

Draw one further independent Poisson(V) count N. Replace powers V^k with integer falling factorials (N)_k to obtain Ahat(N), Bhat(N). Both sums terminate naturally at k=N. The factorial-decaying Bessel coefficients permit exchange of expectation and sum (and finite second moments by Poisson exponential moments). Then Hhat=Ahat(N)+S Bhat(N) is exactly unbiased at all positive V, with finite variance there. Mean total independent unit-copy opportunities =8.289868 including N; no unbounded deterministic number of copies or additional geometric coordinates required. At V=.01 the estimate .0058583 ±.0003271 compares with exact .00566453; at V=.1 .01783455 ±.00008855 vs .01783929; at V=25 .2581331 ±.0007372 vs .2580290. Five million shared amplitude trials, all expectation checks, and full Bessel mean reconstruction. This fixes the interior *mean* only; it does not solve path composition, gauge, spinor light-cone constraints or a variance-uniform continuum field. A random record budget and extra independent observations are actual modeling resources.

Replay: python poisson_fractional.py (NumPy, SciPy, mpmath). Finite-density gamma bias is a mathematical correction to the Pass 13138 documentation and interpretation, not a repudiation of the saved numerical results.
