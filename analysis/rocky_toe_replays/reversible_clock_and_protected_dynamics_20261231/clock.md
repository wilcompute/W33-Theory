# A native driven local clock, finite-reservoir fatigue and gravitational calibration

This packet follows Life v0.137 and the preceding renewal and
HT clock comparators. The original pentagram costs and six/four
mark weights are from parallel 0a887493; the prior renewal
packet proved that microscopic exponential primitive ticks
produce macro-record Fano factor 29/169 rather than 1. Our
next aim is the energy source required for directed counting,
its stress and whether its count can determine local
gravitational proper time. Parallel 7ea9958 already found that
conditioning a global-size clock on a local resolved watch
suppresses apparent remote entanglement, and its everpresent
count-noise vacuum comparator failed its DESI/CMB test; neither
result is contradicted here. Latest c433e70d (Pass 13166) is
a reservation including "energy of a record, a watch that
bends space", no complete report at initial review.

Established sources:
- [Brown and Kuchar, dust as a standard of space and time](https://arxiv.org/abs/gr-qc/9409001): local material reference clocks and gravitational constraints.
- [Seifert, stochastic thermodynamics](https://arxiv.org/abs/1205.4176): local detailed balance and trajectory-level entropy.
- [Barato and Seifert, thermodynamic uncertainty relation](https://arxiv.org/abs/1502.05944): dissipation-precision relations in Markov currents.
- [Erker et al., autonomous quantum clocks](https://arxiv.org/abs/1609.06704): thermal resources and timing accuracy in an explicit model.
- [Karlin and McGregor, Ehrenfest urn models](https://doi.org/10.2307/3212199): established finite reservoir birth-death process.
- [Tolman and Ehrenfest, equilibrium in a static gravitational field](https://doi.org/10.1103/PhysRev.36.1791): T_local times lapse is constant at thermal equilibrium.

We use ordinary Markov clocks, not a general theorem about
all reversible, quantum, externally controlled or coherent
clocks. Proper time is the evolution parameter of the
microscopic model; its absolute microscopic rate is not
derived merely by choosing a graph.

## 1. Exact native mark weights from degenerate thermal channels

The six short histories of length six each have probability
1/8; four long histories length eight each have probability
1/16 in the unbiased forward prefix source.
Construct a cyclic residual clock with a hub and ten distinct
loops. The hub has sixteen degenerate internal microstates.
Each short loop has five intermediate layers of two
microstates each; each long loop has seven intermediate layers
of one microstate. Thus there are

    16 + 6*5*2 + 4*7 = 104

microstates. For each oriented forward edge between neighboring
layers choose the equal rate k/d where d is the internal layer
degeneracy; for edges adjacent to the hub use k/16. The
corresponding reverse edge has rate b times this, b=exp(-A)
and A the supplied dimensionless affinity. All microstates
have total forward rate k and total reverse rate kb, and all
forward incoming weighted degrees equal k as well.

At the hub the departure rate on each short route is
2k/16 and on each long route k/16. Thus the exact original
native mark ratio follows from a degeneracy-based mechanism,
rather than assigning different primitive energies to the
routes. The degeneracies and adjacency are modeling choices;
the capacity calculation motivates but does not uniquely
derive them. Branch tags can be physically retained if
additional record storage is implemented.

The 632 oriented forward microedges and their reverses have
a uniform invariant distribution on 104 states. Aggregating
by hub, length and layer exactly gives a 13-state generator
(2704 rational lumpability comparisons). The hub probability
is 2/13. Local detailed balance holds on every microedge:
forward/backward ratio exp(A), independently of the route.
For an isothermal driven implementation, supply work
epsilon=T A per forward edge and return it on a reverse
edge. With equal internal energies, that work is heat
dissipated into the bath in the forward direction. The
microscopic driving reservoir is an essential assumption.

## 2. Signed records, noise and thermodynamic cost

Let S count signed primitive advances and B signed completed
loops (count crossing into the hub forward, crossing out
along the reverse of that boundary edge negative). Because
the forward and reverse rates summed over destinations are
state independent, S is a difference of independent
Poisson processes at rates k and kb. At stationarity,

    j_S=k(1-b),    variance rate v_S=k(1+b),
    j_B=(2/13)k(1-b).

The stationary edge currents yield entropy production rate

    sigma=A k(1-b).

The exact primitive current cumulant generator obeys
lambda(theta)=lambda(-A-theta), the signed current
fluctuation symmetry. The stationary thermodynamic
uncertainty product is

    Var(S) * total entropy / E(S)^2
      = A(1+b)/(1-b) = A coth(A/2) >= 2.

At equilibrium b=1 the signed drift vanishes, while gross
activity is 2k. Gross activity can still be detected,
but no persistent forward signed clock follows unless one
stores additional irreversible direction information.
The purely forward limit b=0 is an ideal infinite-affinity
isothermal model, not a free physical clock.

For finite bias, derive the exact two-current covariance
from a finite-state perturbation of the tilted generator.
With stationary row pi, G generator, derivative matrices
D_i and D_ij, solve

    G h_i = j_i 1 - D_i 1, pi h_i=0,
    Sigma_ij=pi[D_ij 1 + D_i h_j + D_j h_i].

Seven rational b values from zero to one were solved exactly.
At b=0 the prior renewal covariance is recovered:

    Sigma/k=[[1,2/13],[2/13,58/2197]],
    Fano(B)=29/169.

At b=1 the directed rates vanish but both noise modes
remain nonzero:

    Sigma/k=[[2,4/13],[4/13,5/104]].

For b=1/2 primitive Fano is 3, while completion Fano is
144659/301665 = 0.47954. At b=99/100 primitive Fano is
199 and the thermodynamic product is 2.0000168: approaching
the formal low-dissipation saturation loses clock precision
unless resources or elapsed time increase. These covariance
tests concern stationary Markov currents; no unitary
threshold or quantum gravity assertion follows.

## 3. Actual finite battery and bath: exact clock saturation

The stationary driven model implicitly assumes maintained
sources of free energy. To remove that assumption, couple
the complete 104-state native clock to a finite reservoir of
L initially unexcited bits and a battery with L units of fuel.
For every allowed forward microedge, pick an unexcited bath
bit and flip it from 0 to 1, consuming one unit epsilon
from the battery; the reverse microedge de-excites that same
bit and recharges the battery. Each pair of clock/bath states
is connected by symmetric rate k/L times the native edge
weight. Battery energy is epsilon(L-n), bath energy epsilon n
where n is bath occupation. Thus every microscopic transition
conserves energy; no maintenance of a thermal bias is assumed.
This is a finite stochastic Hamiltonian-energy-conserving
comparator, not a claimed unitary system-reservoir
realization. The Markov randomization is supplied.

Because the native forward/backward weighted degrees are
both one, the total bath jump rates are exactly

    q_+(n)=k(L-n)/L, q_-(n)=kn/L.

The marginal n is the classical continuous-time Ehrenfest
process, irrespective of internal clock coherences (here
the process is classical). Every forward tick increments n
and every reverse tick decrements it, so the signed count
S=n-n(0) is literally the energy-transfer record in units
epsilon. Starting from n=0, at physical proper time tau:

    p(tau)=(1-exp(-2k tau/L))/2,
    n(tau) ~ Binomial(L,p(tau)),
    E S = L p, Var S = L p(1-p),
    I_tau = 4 k^2 exp(-4k tau/L) /
                [L(1-exp(-4k tau/L))].

I_tau is the exact classical Fisher information for estimating
tau from one final count. The mean signed count saturates
at L/2, its variance approaches L/4, and Fisher information
decays exponentially to zero. Gross activity remains k,
even after direction is lost. In particular, an observed
count cannot measure arbitrarily late elapsed proper time
with fixed precision using this finite closed reservoir.
The count bound is not a theorem against a reversible
clock retaining an independent unbounded history.

Full sparse matrix exponentiation confirms the analytic
marginal, using the actual native clock graph with L=2,4,6,
total state counts 416,1664,6656 and up to 242688 oriented
symmetric microtransitions. Fifteen direct tests at tau
=.2,1,3,10,30 agree with the binomial law to 7.8e-16.
At L=6, tau=30 and k=1, mean signed records 2.999864,
variance 1.5 and Fisher information 1.37e-9. This is an
exact energy-budget/finite-memory counterexample to
identifying persistent pure exchange activity with a
reliable directed physical clock.

## 4. Energy-conserving gravitational backreaction of a working clock

A continuously driven clock heats its environment. It
cannot consistently couple only the decreasing fuel mass
to Einstein constraints while ignoring where the energy goes.
Use a dilute comoving clock dust with matter number density
n and fuel-carrying mass m, and a comoving radiation bath
rho_r with pressure rho_r/3. Let its local proper temperature
T be supplied by local equilibrium rho_r proportional to T^4.
An Arrhenius attempt rate k(T)=k0 exp(-E_b/T) and fixed
energy cost epsilon give local backward ratio b=exp(-epsilon/T).
Then the proper-time signed tick rate is
j(T)=k(T)(1-b) and power per clock is epsilon j(T).

Assuming common fluid velocity u and isotropic local heat
deposition, the exchange source is Q=n epsilon j. The
covariant effective mean stress equations are

    nabla_mu T_clock^{mu nu} = -Q u^nu,
    nabla_mu T_rad^{mu nu} = +Q u^nu.

The sum is conserved and compatible with Einstein's contracted
Bianchi identity; an uncancelled one-sided source is not.
Because rates are local scalar functions along material
worldlines, their expected accumulated count uses proper
time, not external coordinate time or the number of Pachner
moves in a slicing. This covariant fluid control does not
derive canonical refoliation generators for the underlying
stochastic microscopic theory. For inhomogeneous matter the
common-velocity ansatz may require additional interactions;
we demonstrate actual reciprocal dynamics only in the
homogeneous comparator.

In flat FLRW, set 8piG=1, n=N/a^3. The equations are

    H^2=(Lambda+n m+rho_r)/3,
    dot m=-epsilon j(T),
    dot rho_r+4H rho_r=n epsilon j(T).

The mean clock count x, variance v and entropy production S
satisfy dot x=j, dot v=k(1+b), dot S=(epsilon/T)j using
the deterministic mean-field temperature schedule until a
prescribed fuel floor. The primitive current law with
deterministic time-varying rates is an inhomogeneous
Skellam law. The physical covariance is conditional on
this mean-field thermal geometry, not a pathwise stochastic
Einstein simulation or a model of quantum stress fluctuations.

Integrate six cases with three initial temperatures
.35,.7,1.2, two activation barriers .15,1, positive clock
mass and cosmological term. All three low-barrier cases
reach the supplied fuel floor after proper times 6.129,
6.352,6.818 respectively, at expected count 3.5.
All three high-barrier cases cool and stall over proper time
15 rather than exhausting fuel (no claim of asymptotic
stall from a finite-time test). Times to first expected
record in the low-barrier cases differ: 1.821,2.020,2.379.
Thus even a perfectly specified microscopic clock needs
local thermal calibration before record count can estimate
proper time.

All runs preserve mass loss equal to emitted heat to
roundoff, and evaluate the total conservation residual
below 1.8e-15; the uncancelled one-sided source is explicitly
nonzero. The thermodynamic precision bound continues to
hold for deterministic temperature schedules: apply
Cauchy-Schwarz to v'=k(1+b), S'=A j, using
v' S'>=2j^2. Then v S>=2x^2. If temperature stays above
T_min and a working clock has emitted energy E, then

    relative count variance >= 2 T_min/E.

This is a scoped classical bound under the local Markov
and deterministic bath assumptions, not a universal
quantum-clock lower bound on gravitational mass.
These models do have a physical resource and consequent
matter/radiation stress in addition to the old static
mass/HT potential, but neither k0, E_b nor epsilon is
derived from the geometry.

## 5. A direct gravitational redshift ambiguity for uncalibrated counts

Consider a stationary clock in an exterior static
Schwarzschild geometry, at lapse N=sqrt(1-2M/r).
For a test bath at Tolman-Ehrenfest equilibrium,
T_local=T_infinity/N, and d tau=N dt. The observed
coordinate-time rate of the same Arrhenius primitive clock
is therefore

    J(N)=N k0 exp(-E_b N/T_infinity)
                [1-exp(-epsilon N/T_infinity)].

The physical lapse factor alone does not determine its
record rate: the local reservoir changes the clock's
proper-time rate as well. The logarithmic derivative is

    d log J/dN = 1/N - E_b/T_infinity
          + (epsilon/T_infinity)/[exp(epsilon N/T_infinity)-1].

It decreases strictly with N. If the barrier is large
enough, it is negative near N=1 but positive near N=0.
Two different lapses can then give exactly the same mean
coordinate count rate. For T_infinity=epsilon=k0=1 and
E_b=5, J has maximum at N=.365658. At N=.2 and
N=.604935 it has the same value .01333705 (numerical
residual 5.3e-15), despite a factor 3.02468 difference in
proper-time rates. Both positions are outside the Schwarzschild
horizon, at radii 2.08333M and 3.15431M. This assumes
test clocks and maintained static thermal bath with
negligible backreaction, so is separate from the gravitating
cosmological fluid model. It does not modify gravitational
redshift of calibrated ideal clocks: if T is measured and
j(T) independently calibrated, the lapse can be recovered
from J/j(T). It is a physical ambiguity in reconstructing
geometry from raw records alone.

## Reproduction and scope

Run OPENBLAS_NUM_THREADS=1 python clock.py > replay.json
(Python, NumPy, SciPy, SymPy). All rational graph identities,
lumpability and bias-current covariance tests are exact.
Reservoir matrix exponentials, redshift root and cosmology
integrations are numerical. The recorded fluctuations are
conditional on supplied dynamics, not everpresent vacuum
energy. No existing code replaced or hardware/CI test run.
The new results expose energy, direction, calibration and
memory as separate requirements of local gravitational
time. Autonomous microscopic gravity and an absolute
physical exchange frequency remain unresolved.

## Late parallel reconciliation

Incoming 6e29d574 (Pass 13166) was reviewed at completion, including
the full `analysis/toe_pass13166_watch.py` and `analysis/toe_pass13166_record.py`.
The former conditions a quadratic global-size generator on a
gravitationally responding local watch, obtaining the Schur
complement J_AB-J_AC J_BC/J_CC and vanishing residual at a
co-located matching watch. That is a calculation of relational
phase conditioning in its supplied scalar world model. Our
thermal clock is a separate local mechanism: its finite energy
resources and temperature-dependent rate describe conditions
under which a material readout can fail to approximate an ideal
proper-time watch. We have not inserted its noisy finite readout
into the parallel Schur-complement model or inferred an extra
long-range interaction.

The parallel record calculation uses displaced thermal oscillator
states and their fidelity to bound energy of a distinguishable
readout, E >= (kT/2) ln[1/(4P_error(1-P_error))]. Our uncertainty
bound instead concerns sustained signed-current accuracy and
dissipated work. The two quantities need not coincide: the
current mechanism can exist without durable separate readable
histories, and storing/reading those histories is a further
physical operation. Neither bound may simply be added to the
other without specifying how the same microscopic interaction
implements the readout. The finite bath result specifically
accounts for energy-transfer memory only, and its saturation
is compatible with the cost of a further readable record.
