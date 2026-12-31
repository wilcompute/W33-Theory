# Local clock calibration and a nonlinear refoliation-compatible record fluid

## Context and sources

The preceding clock packet (Life v0.139, 84f93d8299b1af85b4cd5683274d91188ec69625)
established a 104-state native thermal clock with symmetric
degenerate mark channels, local detailed balance, finite battery
fatigue, and a dust/radiation homogeneous stress transfer.
It also found a Schwarzschild/Tolman alias: two distinct
physical proper-time rates can appear as the same uncalibrated
signed count rate. Parallel 6e29d574 (Pass 13166) computed a
gravitationally responding watch's conditioned Schur complement
and separate thermal readable-record energy bounds. Its c39ae243
correction concerns the law-inheritance fading eigenvalue;
it changes no clock argument. The last renewal models used
global covariant HT clock potentials and/or a supplied dissipative
fluid source. The present constructive extension is a *local*
material record fluid with an explicit derivative-coupled
matter action and classical off-shell nonlinear refoliation
algebra in the regular Legendre domain. It is not dissipative:
the previous thermal open-system model is an independent
comparator. It also tests self-calibration of a material watch
and the physical interaction stress required by its rate law.

Established context:
- [Brown and Kuchar, dust as a standard of space and time](https://arxiv.org/abs/gr-qc/9409001): material reference fields and constraints.
- [Garriga and Mukhanov, perturbations in k-inflation](https://arxiv.org/abs/hep-th/9904176): noncanonical scalar fluids, energy density and sound-speed diagnostics.
- [Arroja and Sasaki, thermodynamic equivalence of perfect fluid and scalar field](https://arxiv.org/abs/1002.1376): scalar-fluid correspondence; a thermal interpretation needs appropriate physical assumptions.
- [Tolman and Ehrenfest, static thermal equilibrium](https://doi.org/10.1103/PhysRev.36.1791): lapse–temperature relation.
- [Seifert, stochastic thermodynamics](https://arxiv.org/abs/1205.4176): local detailed balance and stochastic energy/current interpretation.
- [Mukohyama and Noui](https://arxiv.org/abs/1905.02000): whole-constraint changes and matter-coupling issue, motivating a real covariant local matter action instead of simply rescaling clocks.

## 1. A local covariant action: put the count law into the particle mass

Use signature (-,+,+,+), 8piG=1, and a timelike scalar-gradient
sector X=-g^{mu nu}phi_mu phi_nu/2>0. Choose scalar Lagrangian
X^2; in a homogeneous comoving configuration its pressure
equals one third the uncoupled energy density. Denote T=sqrt(2X)
as a local kinetic/temperature proxy. Identifying it with a real
thermodynamic bath temperature would require a supplied local
equilibrium equation of state; the scalar action itself does
not generate a dissipative heat bath.

For a continuum of record-carrying particles, use a future
timelike particle number-current density J^mu, with rest
number density n=sqrt(-g_mu nu J^mu J^nu)/sqrt(-g). Let theta
be a Clebsch potential, R a local record variable (not the
Ricci scalar), P its dimensionless conjugate per particle.
Take the following manifestly covariant action:

    S = integral sqrt(-g)[R_g/2 - Lambda + X^2 - n m(P,X)]
        + integral J^mu [partial_mu theta+P partial_mu R].

The second term is a scalar density, independent of the metric.
With m>0 this is a pressureless current coupled to the scalar
because its rest energy depends on X and P. The action is a
supplied conservative effective model. It contains no
higher-curvature gravitational terms or gravitational scalaron;
the clock and scalar are actual material degrees of freedom.

Variation gives

    partial_mu J^mu=0,
    partial_mu(P J^mu)=0,
    u^mu partial_mu P=0,
    u^mu partial_mu R=m_P,
    m u_mu+partial_mu theta+P partial_mu R=0,

where u=J/(sqrt(-g)n). The last identity follows from
varying J (sign conventions use the displayed plus current
term). The proper-time local rate is exactly m_P, without
a global size clock or coordinate-time count. Scalar equation

    nabla_mu [(2X-n m_X) nabla^mu phi]=0.

The density-dependent factor is compulsory when the
clock's mass/rate depends on the scalar kinetic energy.

Variation with respect to the metric, at fixed current
density J, P and fields, gives the total non-gravitational
stress tensor

    T_mu nu = n m u_mu u_nu
               + (2X-n m_X) phi_mu phi_nu + X^2 g_mu nu.

The interaction stress -n m_X phi_mu phi_nu is *additional*
to dust rest mass plus the radiation scalar. It cannot be
omitted without changing the variational theory. Conservation
of the total tensor follows from local diffeomorphism
invariance using the matter equations; individual tensors
generally exchange momentum and energy.

Use the effective mass shift from the signed-current
cumulant generator of the prior native thermal clock:

    k(T)=k0 exp(-E_b/T), b(T)=exp(-epsilon/T),
    m(P,X)=m0+k(T)[1-exp(-P)]+k(T)b(T)[1-exp(P)].

The aggregate primitive forward/backward rates of the
native 104-state graph remain k and kb, with exact
branch weights from its degeneracies. Consequently

    m_P = k(T)[exp(-P)-b(T)exp(P)],
    -m_PP = k(T)[exp(-P)+b(T)exp(P)].

At P=0 these reproduce the signed proper-time count rate
and its conditional variance density. At nonzero P they
are the tilted ensemble's local rates. In this covariant
model P is a real advected momentum, not a compact phase.
Using a negative cumulant pressure as a real conservative
rest energy is a modeling assumption; the action supplies
only the mean Hamiltonian dynamics and does not realize
a Lindblad thermal source or stochastic metric. The
variance law is a conditional counting comparator.

## 2. Exact full local nonlinear refoliation closure

This is stronger than the previous homogeneous conservation
check. Use ADM spatial metric h_ij, lapse N, shift N^i,
sqrt(h), and scalar normal derivative
Y=(dot phi-N^i phi_i)/N. Then
X=(Y^2-h^ij phi_i phi_j)/2. Introduce

    j = p_theta/sqrt(h)>0,
    P = p_R/p_theta,
    w_i = theta_i+P R_i,
    D = sqrt(m(P,X)^2+h^ij w_i w_j).

Relative to the ADM normal, the dust velocity v^i
is eliminated algebraically by its equation
m v_i/sqrt(1-v^2)+w_i=0, hence v^i=-w^i/D.
The reduced first-order matter Lagrangian in the lapse
part is sqrt(h)(X^2-j D). Its scalar momentum obeys

    p_phi/sqrt(h) = (2X-j m m_X/D)Y.

Work on a regular branch where this equation can be locally
inverted for Y. Solving the spatial-current variables
leaves canonical pairs (theta,p_theta), (R,p_R), (phi,p_phi);
the current potential equations make P advected, not a new
external phase. The matter Hamiltonian density is

    H_m = p_phi Y - sqrt(h) X^2 + p_theta D,

with Y determined by its Legendre equation. Spatial
momentum is D_i^m=p_phi phi_i+p_theta theta_i+p_R R_i.

For any first-derivative scalar Hamiltonian with algebraic
momentum dependence, the antisymmetrized normal bracket
has lapse-gradient coefficient

    B^i=sum_{q=phi,theta,R} H_{p_q} H_{q_i}.

Here envelope differentiation of the Legendre transform
gives exactly

    H_{p_phi}=Y,
    H_{phi_i}=sqrt(h)(2X-j m m_X/D) phi^i,
    H_{p_theta}+P H_{p_R}=D,
    H_{theta_i}=p_theta w^i/D,
    H_{R_i}=P H_{theta_i}.

The first pair multiplies to p_phi phi^i using the scalar
Legendre equation. The last three identities give

    H_{p_theta} H_{theta_i}+H_{p_R} H_{R_i}
      =p_theta w^i.

Thus

    B^i=h^ij D_j^m

identically for arbitrary spatial gradients, scalar momenta
and regular clock states. This proves the full off-shell
normal matter bracket

    {H_m[N],H_m[M]} =
       D_m[h^ij(N partial_j M-M partial_j N)].

It is not restricted to the homogeneous subspace or on-shell
vanishing of the constraints. Because H_m has no spatial
metric derivatives and no gravitational momenta, its metric
cross-bracket with Einstein gravity's normal generator is
ultralocal in the lapse and cancels upon antisymmetrization.
Adding ordinary Einstein gravity therefore gives the exact
usual full nonlinear hypersurface-deformation normal bracket
with D_total. The matter Hamiltonian is a spatial density
and D_m generates spatial Lie derivatives of the fields, so
the mixed and tangential brackets are the ordinary
diffeomorphism brackets. This is a constructive local
classical refoliation-compatible Einstein-matter-clock
completion, not a derivation of GR from a graph.

The record's own normal Hamiltonian equation is
H_{p_R}=(m m_P+w^i R_i)/D. Its proper-time derivative
uses the Lorentz factor D/m and v=-w/D, giving

    u^mu partial_mu R=(D/m)(H_{p_R}+v^i R_i)=m_P

exactly, independent of arbitrary shift or normal lapse.
The fluid worldline formulation and canonical local clock
are demonstrably the same rate law.

The standalone symbolic verifier checks all three spatial
flux components with independent gradient and momentum
symbols, the proper-time identity, and independent
derivatives of the eliminated action with a test mass
m(P,X)=2+P^2+X/5. The displayed analytic identities do not
assume this particular test polynomial.

## 3. Nonzero-P backreaction, exact homogeneous conservation and its limit

For flat FLRW with unit coordinate spatial volume u=a^3,
number N fixed, positive homogeneous T=dot phi, and
P advected (constant in the homogeneous case), the
scalar shift charge is

    J=u T^3-N m_T.

With n=N/u,
the total energy density and pressure are

    rho=3 T^4/4+n(m-T m_T), p=T^4/4.

The Einstein and matter equations reduce to

    H^2=(Lambda+rho)/3, dot u=3Hu,
    K dot T=-3H T^3, K=3T^2-n m_TT,
    dot R=m_P.

Differentiate rho directly:

    rho_T=T(3T^2-n m_TT)=T K,
    rho_n=m-T m_T, dot n=-3Hn.

This gives exact dot rho+3H(rho+p)=0. In contrast,
the commonly tempting rho_wrong=3T^4/4+n m, keeping
the correct coupled scalar dynamics, leaves

    dot rho_wrong+3H(rho_wrong+p)
      = (3T^3+n m_T)dot T+3H T^4,

which is generically nonzero. Thus the thermal response of
the clock mass contributes gravitational stress regardless of
whether the rest mass and rate are known. This is a specific
physical coupling ambiguity beyond the previous HT constant
mass comparator. The same m_P does not uniquely determine
m_T: a P-independent addition to m(T) preserves all
record rates while changing the stress, so counting still
does not identify absolute gravitational energy.

Eight nonzero-P integrations (P=.08,.2, T_initial=.7,1.4,
N=.5,1) for the supplied Arrhenius mass, with m0=1.2,
k0=.05, barrier=.4, tick energy=.6, Lambda=.03, conserve
scalar shift charge within 7.89e-11 and energy balance within
5.33e-15. An independently integrated smooth positive lapse
reparameterization, with tau=t+.15 sin(t), reproduces the
same final relational trajectories within 1.58e-11. The
incorrect omitted-interaction expression has measured
residuals between 9.78e-5 and 1.970e-3.

### Regularity and stability are additional requirements

Closure applies on a regular Legendre branch, not globally.
At fixed comoving current in the homogeneous scalar
diagnostic, temporal kinetic coefficient is K and gradient
coefficient G=T^2-n m_T/T. The frozen-current scalar
wave-speed comparator is G/K. It does not establish the
full coupled dust-scalar perturbation spectrum; dust
density/velocity must also be perturbed for that test.

The same microscopic mass formula has explicit failure
fixtures even with positive m, rho and clock rate.
At P=.2,T=.05,n=.2, the scalar temporal coefficient
K=-.00417468 and G=.00055415. A Legendre fold occurs at
n=.128483. At P=.2,T=.1,n=.2, K=.00424364 but
G=-.00317973; the frozen-current gradient coefficient
changes sign at n=.151748. Thus merely generating positive
record rates and a covariant action does not ensure
stable or globally invertible physical clocks. An ultraviolet
completion or density-dependent control is still needed.

## 4. Two-sign readout repairs the prior gravitational alias

The previous Schwarzschild/Tolman demonstration used
a single signed rate. A physically accessible repair is to
retain the number of forward and reverse primitive events
separately. On a fixed-temperature interval of proper duration
tau, the exact means of the native biased Markov clock are

    mu_plus = k0 tau exp(-E_b/T),
    mu_minus = k0 tau exp[-(E_b+epsilon)/T].

They are independent Poisson counts under constant rates,
because both summed directional hazards are independent
of the clock's internal state. For known k0,E_b,epsilon>0,
the pair uniquely identifies positive temperature and proper
duration at the ensemble-mean level:

    T=epsilon/log(mu_plus/mu_minus),
    tau=mu_plus exp(E_b/T)/k0.

This is stronger than a signed count. An absolute calibration
of k0 is essential: only the product k0 tau appears. The
rate is still a supplied physical parameter, not derived
from geometry. Varying temperature histories cannot generally
be reconstructed from only two integrated counts, so local
rate tracking or more resolved records are required.

For parameters l=log tau and v=1/T, the exact Fisher matrix is

    I_ll=mu_plus+mu_minus,
    I_lv=-E_b mu_plus-(E_b+epsilon)mu_minus,
    I_vv=E_b^2 mu_plus+(E_b+epsilon)^2 mu_minus,

with determinant mu_plus mu_minus epsilon^2. Eliminating
the unknown temperature via the Fisher Schur complement
gives Cramer-Rao lower bound for locally unbiased log-time
estimation

    Var(l_hat) >= [(E_b+epsilon)^2/mu_plus
                        + E_b^2/mu_minus]/epsilon^2.

This bound explicitly worsens when the reverse channel
becomes too rare, despite the directional clock approaching
a forward-only Poisson process. Temperature calibration
needs reverse activity. Estimating a nuisance temperature
is therefore a distinct resource issue from the earlier
signed-current entropy-precision theorem. No generic
dissipation lower bound for all unsigned readouts follows.

The preceding Tolman alias at lapses .2 and .604935,
coordinate interval 1000, E_b=5,epsilon=T_infty=k0=1,
has equal signed means 13.33704585. The new two-sign pairs
are (73.57589,60.23884) and (29.38386,16.04682).
The joint reconstruction gives proper durations 200 and
604.935101726, with respective local temperatures 5 and
1.65306988658. Thus the alias was an observational
information deficit, not an inconsistency of calibrated
gravitational redshift.

400,000 seeded Poisson realizations at four duration scales
test the naive inversion. At scale 1 only 86.622% satisfy
both counts positive and forward greater than reverse; among
these the relative RMS time error is 2.18964 (local unbiased
Fisher scale .95095). At scale 1000 all tested observations
are regular and relative RMS .030131 approaches the
local Fisher bound .030072. These are conditional sample
RMS results, not exact unbiased-estimator guarantees at
small counts. Both sign channels must be physically read
and retained, and actual storage energy is not included
in this formula.

## Status and replay

Run OPENBLAS_NUM_THREADS=1 python clock.py > replay.json
with Python, NumPy, SciPy and SymPy. Symbolic bracket and
energy conservation identities are exact. Cosmological
integrations, stability fixtures, and independent Poisson
calibration experiments are numerical. The supplied fluid
action yields actual nonlinear Einstein constraint closure
with interacting record matter in a regular canonical
sector, not emergent Einstein gravity from a microscopic
exchange law. The thermodynamic rates, scalar temperature
proxy, masses, graph and their pressure-to-energy mapping
are modeling assumptions; no derived physical constants
or universal microscopic clock calibration are claimed.
