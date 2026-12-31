# Renewal-generated clock intensities and backreacting matter clocks

## Scope and repository links

Life v0.135 and the immediately preceding clock packet use the
native three-qubit pentagram's six short histories of six ticks
and four long histories of eight ticks. Prefix probabilities are
1/8 and 1/16 respectively (parallel 0a887493). They assigned a
Poisson law to completed excursions. This gives one covariant
whole-constraint potential but leaves primitive event timing
unspecified. The present packet makes elementary exchanges,
rather than completed macro-events, the primitive stochastic
updates. This changes the measurable noise. It also gives a
positive curvature-sensitive clock using existing matter, with
no extra propagating gravitational scalar, and an obstruction
to the seemingly easy repair using topological curvature terms.
Latest parallel f0ddb25e17177e79fcd6a4f6a321e52a07375555
was a reservation ("local clocks versus the size clock ...
counting noise as vacuum energy"); its commit API returned no
diff/files, so no independent results from that yet. The
fully available parallel a135d4b62ce4cbe6ddc607e822ba4f56aa4e9961
was already reviewed in the preceding packet.

Primary references:
- [Henneaux and Teitelboim, cosmological constant and general covariance](https://doi.org/10.1016/0370-2693(89)91251-3), established covariant canonical four-volume control.
- [Abdelqader and Lake, invariant characterization of Kerr spacetime](https://arxiv.org/abs/1412.8757), established closed Kerr curvature invariants used below.
- [Lovelock, The Einstein Tensor and Its Generalizations](https://doi.org/10.1063/1.1665613), distinction between second-order metric dynamics and topological higher curvature terms.
- [Mariani and Zambotti, Large deviations for renewal processes](https://arxiv.org/abs/1009.0899), general renewal large-deviation context. The finite 8-state generator below is derived explicitly instead of relying on a limiting theorem about arbitrary renewals.

## 1. Microscopic primitive timing and exact pressure

Retain a finite residual integer j in {1,...,8}. Independently
at each primitive exchange, wait an exponential time of rate k
in a specified physical evolution parameter. At j>1 decrement
j. At j=1 complete the excursion and draw its next cost C=6
or 8 with probabilities 3/4 and 1/4; these are exactly the
aggregate prefix probabilities of the native ten choices.
Individual path labels can be retained as in the parallel
construction; the residual process needs only their costs.

For a worldline the physical parameter is proper time. For a
specified sequential laboratory stream it can instead be
accumulated metric four-volume. The latter is a global ordered
control; it does not itself define an ordering across spacelike
regions. The scale k and exponential primitive waiting law are
supplied, not derived from a Hamiltonian.

Let S count ordinary elementary ticks, B completed excursions.
Tilt path weights by exp(-p S-s B). The 8-by-8 row generator
has diagonal -k, entries k exp(-p) from residual j to j-1,
and entries k exp(-p-s) q_c from residual 1 to c, where
q_6=3/4,q_8=1/4. Its principal eigenvalue is exactly

    L(s,p)=k[exp(-p) r(s)-1],

where the positive r(s) solves

    exp(-s)[(3/4)r^(-6)+(1/4)r^(-8)]=1.

Proof: factor out k exp(-p) and solve the positive right
eigenvector recurrence h_j=h_(j-1)/r. The remaining row
equation is precisely the displayed root condition. Perron
theory gives the dominant real eigenvalue, since the finite
residual transition graph is irreducible (period two in number
of jumps does not obstruct continuous-time mixing).
Define the bulk pressure/negative cumulant density W=-L.

This is not the previous Poisson law of complete excursions:
there is no separate macro-event clock. The waiting time for
an excursion is Gamma(C,k), mixed over its cost. Thus the
completed-return process has refractoriness and sub-Poisson
shot noise despite elementary ticks having Poisson statistics.

### Actual driven microscopic dynamics behind the generating function

The normalized tilted process has the exact Doob-transformed
generator G^D=diag(h)^(-1) G diag(h)-L I. Its primitive rate
is k_eff=k exp(-p)r. Its selected mark probabilities are

    q_c(s)=q_c(0) exp(-s) r^(-c),

which sum to one. Let mu(s)=E_s C and sigma^2(s)=Var_s C.
Its stationary residual distribution is
pi_j=Pr_s(C>=j)/mu. Consequently both physical mean rates
are derivatives of the SAME vacuum potential:

    W_p = k_eff        (primitive ticks),
    W_s = k_eff/mu     (completed records).

The Hessian gives the negative long-time count covariance
per unit physical evolution parameter:

    -W_pp = k_eff,
    -W_ps = k_eff/mu,
    -W_ss = k_eff (mu+sigma^2)/mu^3.

Differentiating log E exp[-C log r]=s gives
(log r)'=-1/mu and (log r)''=sigma^2/mu^3, proving the
formula. Equivalently each renewal duration has variance
(mu+sigma^2)/k_eff^2. The joint determinant is
k_eff^2 sigma^2/mu^3, strictly positive when both marks
remain available; completion and primitive clocks have
correlated but intrinsically distinct fluctuations.

At unbiased s=p=0, mu=13/2, sigma^2=3/4. The exact rates and
covariance (per parameter unit) are

    mean(S)=k, mean(B)=2k/13,
    Cov(S,B)/k = [[1,2/13],[2/13,58/2197]],
    det(Cov)/k^2 = 6/2197,
    Corr(S,B)^2 = 26/29,
    Fano(B)=29/169 = 0.1715976331.

Even if an alternative physical clock law is arranged to
match both mean rates, the independent Poisson complete-event
law has Fano(B)=1 and is distinguished by this prediction.
Exact rate-model parameters cannot be inferred from geometry
alone. Fifteen tilted finite generator computations verify
the eigenvalue within 3.34e-15 and the Doob construction,
positive probabilities and stationary residual law. Exact
block-matrix moment propagation from the stationary residual
law gives Fano(B) at parameter values 1,5,20,100,500:

    0.8462966, 0.3917026, 0.2242402, 0.1821256, 0.1737032.

The mean is exactly k t/mu at stationarity and all variances
approach the predicted asymptotic slope.

### Covariance caveat

The continuous-time Markov parameter is physical proper time
along a worldline, not itself invented by the renewal process.
This is a constructive covariant *conditioned clock* with
physical noise. A global four-volume sequential stream needs a
supplied causal lineage or order; directly assigning one
residual state to a full spacetime volume could privilege a
slicing. An extensive scalar pressure can be used as a supplied
local effective action coefficient, but does not prove the
microscopic vacuum stream is generally covariant. The
primitive independent Poisson events by themselves can be
sampled as a metric sprinkling; completing a history requires
causal relations or local memory in addition.

## 2. A positive curvature-sensitive clock without an added scalaron

Use the bulk W(s,p) above per unit physical volume and also
per unit proper time on massive matter worldlines. Introduce
a global fugacity P, with either p=P,s=0 (count elementary
ticks) or s=P,p=0 (count completed records). Let
L(P)=Lambda_bare+W_v(P) and m(P)=m_bare+W_l(P), where
the respective intensities k_v and k_l have volume and
proper-time units. Identifying the statistical pressure
with the real Lorentzian energy potential is a modeling
choice, as in the previous packet. With 8piG=1 the action is

    S = integral (R/2 - L(P)) vol_g + integral P dA
        - sum_i integral m(P) d tau_i.

A is the HT 3-form. Its variation gives dP=0, and the metric
equation is exactly Einstein with cosmological parameter
L(P) and the ordinary stress tensor of positive-mass
particles. At fixed P their mass is constant, and the
worldline equation is the usual timelike geodesic equation.
P-variation gives the covariant positive record measure

    dA = L'(P) vol_g + m'(P) sum_i delta_i d tau_i.

The second term is a distribution supported on existing
particle worldlines. It is invariant under coordinate
transformations and worldline reparameterizations. Both
derivatives of the supplied renewal potential are positive,
so count intensity is nonnegative, regardless of the sign
of a local Ricci scalar. This has no new local gravity
degrees of freedom: A is a 3-form with only a global mode,
P constant, and massive particles or dust are existing
matter fields. This is not a theorem deriving particles or
the bare coupling parameters from the pentagram.

In the smooth dilute dust approximation, let n>=0 be the
rest-frame particle number density, T_mu nu=m n u_mu u_nu,
n u conserved. The positive rate and Einstein trace obey

    rho_clock=L'(P)+m'(P)n,
    R=4L(P)+m(P)n,
    rho_clock=L'(P)+(m'(P)/m(P))(R-4L(P)).

This is a genuine local curvature-rate relation on
Einstein-dust solutions, not the R^2 scalaron of the last
packet. Weyl curvature or trace-free radiation is not
detected by this matter count, and arbitrary non-dust
stress breaks the last relation. No universal
curvature-only intensity is established. The ratio m'/m
is determined within the supplied statistical mass law;
bare masses and intensity scales are still free.

### Backreacting cosmology and fluctuation certificate

Take flat homogeneous dust with unit coordinate spatial volume,
u=a^3, fixed comoving number N>0, so n=N/u. The Einstein and
clock equations in proper time t read

    dot u = sqrt(3 L u^2+3 m N u),
    dot V4=u, dot ell=N, dot A=L' u + m' N.

For L>0, b=mN/L, u(0)=u0, the expanding solution is

    u(t)=b sinh^2[asinh(sqrt(u0/b))+sqrt(3L)t/2].
    A(t)-A(0)=L' V4(t)+m' ell(t).

Here ell is total worldline proper-time measure; for a
smooth dust model N may be a noninteger comoving number
density times coordinate volume rather than an actual
finite integer count.

Twelve numerical integrations, using both primitive and
completion fugacity, three P values, two dust densities,
agree with analytic u to 2.58e-11 and with the exact
curvature-rate and clock-integral laws to roundoff.

At selected P in the primitive model, independent
primitive point processes conditional on the specified
metric and trajectories yield an exact Poisson total with
mean and variance L' V4+m' ell. In the completion model
the asymptotic variance is (-W_v'')V4+(-W_l'')ell for
independent stationary renewal streams; finite streams
have endpoint/residual corrections computed in section 1.
These are count variances conditional on a fixed classical
backreacting solution. Gravity itself is deterministic at
fixed P. They are NOT physical curvature fluctuations or
a solution of stochastic quantum gravity. Inferring P
from a count on a known volume would produce statistical
uncertainty in the inferred L(P), not by itself a fluctuation
of physical vacuum energy. A gravitational noise source
would require an additional stochastic or quantum stress
law that respects covariant conservation.

## 3. An obstruction to using topological curvature for a positive pure-GR clock

A natural idea after last round's scalaron result is to
couple the constant P to topological Euler (Gauss-Bonnet)
and Pontryagin densities. Indeed for

    S = integral [ R/2 - L(P) - a(P) E4 - b(P) P4 ] vol_g
          + integral P dA,

with P constant by A variation, the topological terms
do not change local metric dynamics in four dimensions
under boundary conditions removing their boundary
variations. The clock rate is

    rho=L'(P)+a'(P) E4+b'(P) P4.

This is an attractive curvature-sensitive clock requiring
no new local gravitational propagator, but it cannot be
positive on unrestricted Lorentzian vacuum geometries.
The following exact result is restricted to this linear
topological-density class; it says nothing about
nonlocal clock observables, extra matter, finite
curvature cutoffs, or actions with other fields.

On Ricci-flat Kerr, E4=C_abcd C^abcd and P4=C_abcd *C^abcd.
Their complex combination in one orientation convention is

    E4+i P4 = 48 M^2/(r+i a cos(theta))^6.

Use Schwarzschild r=3M, where E4>0 and P4=0, and exterior
subextremal Kerr a=9M/10, r=2M, cos(theta)=5/6.
This point is outside the outer horizon and away from the
axis. The exact rational values are

    E4= -42031841280 / 151334226289 M^(-4),
    P4= +/- 63899172864 / 151334226289 M^(-4)

where north/south reflection reverses the orientation
invariant. For a' negative choose Schwarzschild to get
a negative correction. For a'>0 choose either sign of
Kerr's P4 to add nonpositive b' contribution to its
negative E4. When a'=0 but b'!=0 either orientation
suffices. Opposite sign examples also exist. Scaling all
lengths by M leaves these exterior configurations admissible
and makes the magnitude of the negative correction
arbitrarily large, proportional to M^-4. Thus no finite
positive constant bare rate can repair a nonzero combination
universally on Ricci-flat GR vacua. The only nonnegative
law on that unrestricted domain within this family is the
constant rate, a'=b'=0. A finite physical curvature cutoff
could weaken this result. The proof uses Ricci-flat
solutions (L=0); it is not a theorem about every fixed
nonzero cosmological constant branch. A model which includes
an unrestricted Ricci-flat branch must pass this test there.

The verifier enumerates 80 nonzero integer coefficient
pairs in [-4,4]^2, each with an exact exterior sign witness
for both positive and negative combinations. No numerical
Kerr curvature derivatives or coordinate limits are needed.
A finite mass halving suffices in each tested case to make
the total rate negative with a unit constant bare term.
This eliminates a simple way to combine universal physical
monotonicity and curvature sensitivity without changing
pure-GR local dynamics.

## Reproduction and remaining goal

OPENBLAS_NUM_THREADS=1 python clock.py > replay.json.
Python 3.11+, NumPy and SciPy. The rational curvature sign
computations and renewal moments are exact; Perron,
Doob, finite-time moment and cosmological integrations are
numerical controls. The microscopic primitive-rate law, bulk
statistical-to-action identification, worldline matter,
bare mass/vacuum parameters and distinction of physical
events from refinement are supplied. We have not derived
Newton's constant, event intensity scale, nonlinear Einstein
dynamics from an autonomous quantum exchange, a stochastic
gravity source, or a TOE. No repository CI or physical
hardware tests were performed.

## Late parallel reconciliation: stochastic vacuum fit is not rescued by smaller shot noise

Incoming 7ea9958 (Pass 13165) was reviewed after the main calculations,
including the full `analysis/toe_pass13165_noise.py` and relevant
local-clock diff. It reports 112,000 histories of the supplied
everpresent-vacuum density ansatz rho=alpha S(V)/V with
Gaussian independent increments Var[dS]=dV and a self-reciprocal
Friedmann-volume integration. Best tested stochastic chi-squared
is about 104 versus about 15 for its constant-vacuum control using
the stated DESI DR2 and CMB distance comparator. This is a negative
result for that tested phenomenological stochastic model, not a
constraint on the HT deterministic action alone.

Its macro-event Poisson calibration used mean C=13/2 and
E[C^2]=43, with volume-estimation variance coefficient
43/[(13/2)^2 lambda] for event density lambda. If the elementary
process has matching mean tick rate k=(13/2)lambda, our primitive
Poisson estimator variance coefficient is 1/k. The ratio of
variance coefficients is exactly 13/86, i.e. standard deviation
ratio sqrt(13/86). Alternatively, at matching completion
density lambda, the renewal completion-volume estimator
has asymptotic variance reduced by the Fano factor 29/169
relative to Poisson completed events. These are different
counting mechanisms.

However, in the diffusion approximation actually used by
the parallel code, such a constant long-time noise-factor
change merely changes the mapping of microscopic event density
to its freely scanned alpha. It does not change the Gaussian
history model at a fixed alpha. It does not improve the
reported fit without a new physical stress/noise law or a
rerun with genuinely non-diffusive correlations and specified
microscopic scales. We have not rerun the 112,000 cosmological
histories, made new observational claims, or inferred protected
vacuum energy from count variance. The dust-plus-worldline
model above has deterministic constant cosmological energy
and positive conserved dust stress at fixed P; making its
conditioned record fluctuations gravitate would require
additional covariant dynamical equations.

The parallel local-clock analysis independently shows that
conditioning a square-root global-size generator on a
sufficiently resolved local clock reduces apparent remote
entanglement. Our distinction between primitive and completion
worldline clocks is complementary; neither their nontrivial
joint covariance nor the deterministic gravitational
backreaction implies that their counting noise transmits
nonlocal signals.
