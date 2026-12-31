# Quantum native record band and a covariant internal-state fluid

## Scope and prior work

Life v0.140 (10da6748a74b7dc4c3259d8ae5ce4d50064ca90b)
constructs a local covariant record fluid with a supplied mass
function and explicitly proves the nonlinear Einstein
hypersurface-deformation bracket, including local material
clock proper-time dynamics. Its nonzero-P tests found that
omitting the clock's kinetic-scalar interaction stress fails
conservation. Life v0.139 supplied the native thermal
104-state degenerate-path clock and finite reservoir fatigue.
Those two works are combined here through a coherent native
exchange Hamiltonian, with a mass function now calculated as
an internal quantum eigenenergy rather than fitted or copied
from a stochastic free-energy ansatz. We also prove the
all-density stability limit of the entire restricted
derivative-coupled mass class and extend the local constraint
closure to general internal quantum-state canonical fields.
Latest 90aca0f (Pass 13167) was still a reservation at
initial review; no results inferred from its title.

Established context:
- [Farhi and Gutmann, Quantum computation and decision trees](https://arxiv.org/abs/quant-ph/9706062): continuous-time Hamiltonian quantum walks.
- [Jansen, Ruskai, and Seiler](https://arxiv.org/abs/quant-ph/0603175): gap-dependent adiabatic bounds. The two-level estimate below is independently derived by integration by parts.
- [Mülken and Blumen, Spacetime structures of continuous-time quantum walks](https://arxiv.org/abs/quant-ph/0502004): periodic quantum-walk dispersion.
- [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176): scalar-fluid kinetic/gradient diagnostics.
- [Brown and Kuchar](https://arxiv.org/abs/gr-qc/9409001): material reference coordinates and Einstein constraints.

## 1. Exact isolated native band of the record-register Hamiltonian

The 104 internal states constructed in Life v0.139 comprise
16 degenerate hub sublevels, six length-six routes with five
intermediate layers of two sublevels each, and four
length-eight routes with seven intermediate layers of one
sublevel each. The oriented weight matrix F has equal
weights 1/16 adjacent to the hub and inverse layer
degeneracy elsewhere. Every row and every column sums
exactly to one. All 632 directed forward microedges are
reconstructed from these rules, not imported from a
frozen numerical matrix.

Introduce an integer record register R on Z (a large
finite periodic ring is used in the numerical control).
A forward hop raises R one unit, a reverse hop lowers
it one. After Fourier transform in R, the Hermitian
exchange matrix is (up to the sign convention for P)

    C(P)=(e^(iP)F+e^(-iP)F^dagger)/2.

Both F and F^dagger fix the normalized uniform internal
vector, hence it is an exact invariant eigenmode of
C(P) with eigenvalue cos P for every record momentum P.
Doubly stochastic F has operator norm at most one, so
||C(P)||<=1. This is a coherent reversible quantum
comparator; unlike a thermal directed jump process,
neither measurement nor permanent record copying is
required by its definition.

### Exact isolation interval

The full 104-dimensional Hermitian matrix has an exact
orthogonal sector decomposition:

- 45 zero modes: differences within degenerate sublevels,
  killed by both F and F^dagger.
- 25 short-route difference modes, five copies of a
  length-five open path. Their eigenvalues are
  cos(j pi/6), j=1,...,5, independent of P since phases
  gauge away on open paths.
- 21 long-route difference modes, three copies of a
  length-seven open path, eigenvalues cos(j pi/8),
  j=1,...,7.
- 13 remaining dimensions of one hub and one normalized
  short and long chain. Internal chain hoppings have
  modulus 1/2; each short boundary coupling has modulus
  sqrt(3/4)/2, each long sqrt(1/4)/2.

Delete the hub row/column of the 13-dimensional quotient.
The largest remaining eigenvalue equals cos(pi/8), the
top of the long open path. Cauchy interlacing implies
at most one quotient eigenvalue is larger. Since the
uniform mode has cos P and the long route-difference
sector attains cos(pi/8), the exact two leading full
eigenvalues for |P|<pi/8 are

    lambda_1=cos P, lambda_2=cos(pi/8).

Consequently the gap is exactly cos P - cos(pi/8).
It closes at the interval boundary. This is a rigorous
band-isolation interval, not a grid test or an assertion
that the same ground branch continues outside it.

Alternatively, writing U_j,T_j for Chebyshev
polynomials, the hub Schur complement at spectral x
above the open-chain spectra is

    x - sum_{c=6,8} q_c [U_(c-2)(x)+cos(cP)]/U_(c-1)(x),

where q_6=3/4 and q_8=1/4. The identity
U_(c-2)(cos P)+cos(cP)=cos P U_(c-1)(cos P)
gives its root exactly.

Thirty-three full 104-dimensional spectra independently
agree with the reconstructed block spectrum to 3.11e-15.
The isolation proof itself uses exact finite graph
structure and interlacing.

## 2. Virtual-exchange mass from an explicit quantum mediator

Add a two-level internal mediator with excited onsite
energy 2 Delta(X)>0 and a fixed mixing g0 plus one
native exchange coupling g1. Define

    H(P,X)=m0 I + Delta(X)(I+sigma_z)
                     - [g0 I+g1 C(P)] sigma_x.

Here sigma acts on the mediator, C on the 104-state
native clock. g0>g1>0 and m0>g0+g1. The interaction
term can be read as local onsite ancilla mixing and
a nearest-neighbor record hop which flips the ancilla.
The supplied local gap, coupling and baseline mass
are still physical modeling parameters. For any
internal C-eigenvalue c its two energies are

    E_±(c,X)=m0+Delta ± sqrt(Delta^2+(g0+g1 c)^2).

The lower energy is strictly decreasing in c since
g0+g1 c>0. Thus the exact unique ground branch in
|P|<pi/8 is the native uniform sector with mass-energy

    m(P,X)=m0+Delta(X)
              -sqrt(Delta(X)^2+(g0+g1 cos P)^2).

This is calculated by diagonalizing an actual local
Hamiltonian. For large Delta it has the virtual
exchange expansion m=m0-(g0+g1 cos P)^2/(2 Delta)+...
Its exact full internal gap is

    sqrt(Delta^2+(g0+g1 cos P)^2)
    -sqrt(Delta^2+(g0+g1 cos(pi/8))^2),

because the second lowest energy belongs to the
c=cos(pi/8) lower mediator branch; the upper
mediator energies lie above all lower energies.
Five independent full 208-dimensional matrix
diagonalizations confirm the predicted eigenvalues.

For an illustrative scalar coupling use
T=sqrt(2X), Delta=1/2+T^2/2, m0=1.5,g0=.7,g1=.4.
On the isolated ground band the record velocity is

    m_P = g1 sin(P)(g0+g1 cos P) /
              sqrt(Delta^2+(g0+g1 cos P)^2).

It is strictly positive for 0<P<pi/8. It slows with
increasing local gap, without inserting a Poisson
intensity in the mass. This is a genuine operator
derived rate law. Absolute proper-time units and the
gap coupling to the scalar environment remain
supplied. P is an angular record momentum, and a
periodic band cannot provide strictly positive
global velocity around the entire circle. The
choice of positive-momentum initial packet is a
clock orientation input.

### Direct coherent record motion

On a 2048-site record ring, prepare a smooth Fourier
packet supported between P=.131922 and .269981,
entirely in the isolated branch. The exact lower
eigenvector of the real mediator is used at each P.
The mean group velocity is .06962288. After proper
evolution parameter 600, the mean register has moved
41.773722 sites, in agreement with the group
velocity law within 3.92e-6. Edge probability is
about 1.51e-9. The packet width is approximately
25 record sites, already large because the selected
momentum branch is narrow. This is coherent
propagation, not a sharp succession of permanently
measured events. Measuring/copying records can
alter the dynamics and requires an extra apparatus.

### Adiabatic control and its exact limits

The uniform native subspace is invariant for any
time dependence of Delta, because the internal
eigenvector does not depend on Delta. Only the
two-level mediator can leave its instantaneous
ground band at fixed P. Put B=g0+g1 cos P and
Omega=sqrt(Delta^2+B^2). Real eigenvectors can be
chosen smoothly in the isolated interval, so
their diagonal Berry one-form vanishes there.
The magnitude of the derivative coupling between
real lower and upper eigenvectors is

    c=B dot Delta/(2 Omega^2)

up to a sign. Let f=c/(2 Omega). In the moving
eigenbasis, integrate the excited amplitude's
oscillatory equation by parts. With initially
zero excited amplitude,

    |a_+(t)| <= |f(0)|+|f(t)|+integral |dot f|
                         +integral |f c|.

This uses unitarity to bound both instantaneous
amplitude magnitudes by one; it is a finite-time
control, not an asymptotic formal expansion.

For the smoothstep ramp
Delta(t)=D0+delta[3(t/tf)^2-2(t/tf)^3],
0<=t<=tf, derivative endpoints vanish,
integral |ddot Delta|=3 delta/tf,
and integral dot Delta^2=6 delta^2/(5 tf).
Using Omega>=B and Delta<=D1 gives the explicit
amplitude upper bound

    [3 delta/(4 B^2)
      +(3 D1/(4 B^4)+1/(8 B^3))*6 delta^2/5]/tf.

Six actual two-level ramp integrations D0=.5,
D1=1, P=.2 at tf=2,5,10,20,50,100 satisfy the
squared bound. At tf=100, excitation probability
1.66e-10 versus bound 2.51e-5. The mathematical
projection is thus controlled for slow supplied
background changes. In strongly fluctuating
backgrounds, the full internal dynamics must be
retained. Quantized spacetime and microscopic
propagation through arbitrary dynamical geometry
have not been addressed by this ramp test.

## 3. Exact local internal-state fluid, even without ground projection

There is a stronger covariant matter construction
which does not drop internal excitations. On each
classical material worldline carry a normalized
finite Hilbert vector Psi of the record and
internal mediator. Its projective-state variational
action is

    S_w = integral [ (i/2)(Psi^dagger dPsi-dPsi^dagger Psi)
                       - <Psi|H_hat(X)|Psi> d tau ].

A phase constraint enforces normalization and
removes the overall phase. Variation gives the
actual Schrödinger equation along proper time
modulo an unobservable phase. Record velocity is
i<[H_hat,R_hat]> on a localized record ring or on
the infinite register with appropriate domain.
This is a classical worldline carrying quantum
internal dynamics, not a quantization of its
spatial trajectory or gravitational field.

For a continuum of such worldlines, choose a
local Darboux chart (q_a,pi_a) for the projective
Berry symplectic form. Include a Clebsch number
potential theta and conserved current density
J^mu, n=sqrt(-g JJ)/sqrt(-g). The covariant matter
action is

    S_m=integral sqrt(-g)[X^2-n m(q,pi,X)]
           + integral J^mu (theta_mu+sum_a pi_a q_a_mu),

where m=<Psi|H_hat(X)|Psi> is the internal
energy expectation in the chart. This is exactly
the form of the previous record fluid with
multiple internal canonical pairs. For a narrow
positive record-momentum packet in an adiabatic
ground branch, the wavepacket action reduces to
P dR - m(P,X)d tau to leading semiclassical
order (the real internal eigenvectors have zero
Berry connection along that branch). The earlier
single record-fluid action thus has a concrete
quantum-energy realization, not merely a
stochastic choice of mass.

### Exact off-shell refoliation closure with internal excitations

The multiple-pair version of the prior ADM
derivation is straightforward and exact. In ADM
variables let

    j=p_theta/sqrt(h),
    pi_a=p_a/p_theta,
    w_i=theta_i+sum_a pi_a q_a_i,
    D=sqrt(m^2+h^ij w_i w_j),
    X=(Y^2-h^ij phi_i phi_j)/2.

Eliminating spatial current gives v^i=-w^i/D and
normal reduced Lagrangian sqrt(h)(X^2-jD).
Legendre transform in Y gives p_phi Y-sqrt(h)X^2
+p_theta D. The scalar momentum is
sqrt(h)(2X-j m m_X/D)Y. In any regular canonical
chart (invertible scalar Legendre transform), the
matter normal bracket lapse-gradient flux is

    H_p_phi H_phi_i + H_p_theta H_theta_i
                             + sum_a H_p_a H_q_a_i.

The scalar product gives p_phi phi^i as before.
All internal gradient derivatives are
H_q_a_i=pi_a H_theta_i. Homogeneity in current
momenta gives
H_p_theta+sum_a pi_a H_p_a=D,
and H_theta_i=p_theta w^i/D. Hence the full flux
is exactly

    p_phi phi^i + p_theta theta^i + sum_a p_a q_a^i,

the standard spatial momentum constraint. Matter
has no gravitational momentum or metric-gradient
dependence, so mixed normal brackets cancel
ultralocally as in the previous proof. Einstein
gravity plus this matter has the exact usual
nonlinear hypersurface-deformation algebra.
The tangential generator is ordinary diffeomorphism
on canonical fields. This is a local continuum
result for supplied finite internal states, regular
field charts and mean-field matter; it does not
derive the spacetime structure or quantized
gravity from native record geometry.

The verifier independently checks all three
components of this flux with three internal pairs
and independent gradients and momenta. The argument
holds for any finite number of pairs. The actual
finite quantum Hilbert internal clock is represented
by enough projective canonical pairs, not asserted
to have only the three used in this symbolic control.

Variation of the covariant matter action yields

    T_mu nu=n m u_mu u_nu +
          (2X - n <partial_X H_hat>) phi_mu phi_nu + X^2 g_mu nu.

Here partial_X is at fixed state; any internal state
evolves according to its worldline variational
equation. The quantum expectation of the
derivative is the compulsory interaction stress.
For the instantaneous ground eigenstate it is
exactly m_X by Hellmann-Feynman. Away from the
ground band, using an eigenvalue derivative instead
is generally incorrect.

### Genuine unprojected coupled dynamics test

In a spatially flat FLRW comoving worldline fluid,
retain the full two-level spinor in the exact
uniform native sector at fixed P (a single
Fourier component). The internal Bloch vector
s has length one and

    dot s=2(-B,0,Delta) cross s,
    m=m0+Delta(1+s_z)-B s_x.

The scalar shift charge J=u T^3-N T(1+s_z) is
conserved, u=a^3,n=N/u. Total rho=3T^4/4+
n[m-T^2(1+s_z)], pressure=T^4/4. The scalar
equation for T is

    [3T^2-n(1+s_z)] dot T
      = -3H T^3+n T dot s_z.

Record velocity is g1 sin(P) s_x, the expectation
of the exact current operator (a physical narrow
wavepacket would have finite momentum width).
The spin precession gives Delta dot s_z-B dot s_x=0,
so the full interaction stress conserves total
energy, not just its instantaneous-ground
approximation.

Four coupled integrations with P=.1,.25 and
T_initial=.7,1.2 retain actual off-ground-band
populations up to .00277 at final proper time 2.
They verify total conservation residual at most
1.78e-15, scalar shift charge residual 4.60e-12,
spin norm residual 1.39e-12, with positive
expected record velocity throughout. This is an
actual backreacting dynamical internal quantum
mediator in a supplied Einstein-fluid model,
rather than an imposed static mass or instantaneous
ground projection. No stochastic collapse, thermal
dissipation or quantum metric fluctuations follow
from this conservative construction.

## 4. Exact universal stability obstruction for temperature-sensitive mass

The earlier clock action exhibited unhealthy
scalar kinetic or gradient sectors at finite high
density. There is a general no-go theorem for
the restricted mass class, independent of whether
m was supplied or quantum-derived.

Assume at fixed P that m(P,T)>0 is smooth on all
T>0 and that the frozen-current scalar gradient
and kinetic diagnostic remains strictly healthy
for every arbitrary number density n>=0. Its
coefficients are

    K=3T^2 - n m_TT,
    G=T^2 - n m_T/T.

Because n is unrestricted, positivity implies
m_TT<=0 and m_T<=0 at every T. Thus m is concave
and nonincreasing. If its derivative were negative
at one T0, concavity would keep it at most that
negative value for every larger T, and m would
become negative at a finite larger T. Therefore
m_T=0 everywhere: a positive-mass all-density
stable member of this restricted class cannot
have any kinetic-temperature-sensitive mass or
clock derivative. If required for every P, the
rate m_P is also independent of T.

This is an exact elementary theorem under its
unbounded-T, unbounded-density and fixed-current
health assumptions. It does not establish a
complete coupled-mode stability analysis, and
does not rule out finite physical density cutoffs,
additional propagating fields, density-dependent
interactions, nonlocal dynamics or a fundamentally
different bath action. It also does not imply
that every T-independent clock is fully healthy.
It identifies a specific universal-domain
obstruction that must explicitly be repaired.

For our computed quantum ground energy,
m_T=T(1-Delta/sqrt(Delta^2+B^2))>0 with the
supplied Delta(T)=.5+.5T^2. Consequently
G changes sign at n=T^3/m_T. Numerical fixtures
P=.1,.2,.3 and T=.2,.7,1.4 at 1.2 times their
respective threshold have positive energy and
record rate but negative frozen-current gradient
coefficient. A covariant action plus the correct
quantum operator therefore still does not
automatically provide a stable relativistic
material sector.

## Reproduction and physical boundary

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock.py.
Python 3, NumPy, SciPy, SymPy. Graph weights, decomposition
dimension checks, Chebyshev and bracket identities are exact;
spectral, wavepacket, ramp and gravitational integrations
are numerical controls with explicit analytic targets.
The native graph, two-level mediator, scalar coupling,
physical rate units and classical continuum action remain
supplied. The work bridges an actual native quantum
exchange spectrum to a covariant interacting material
record model and a scoped no-go theorem, but does not
derive Einstein spacetime or an absolute universal
clock from a self-contained quantum gravity theory.

## Late parallel reconciliation

Incoming 2458d2e6 (Pass 13167) was reviewed, including its report
and the full `analysis/toe_pass13167_repair.py`. It proposes an
interpolation between distinguishable-neighbor classical odds
and coherent indistinguishable amplitudes, with weight
(1-g)n+g n^2 for agreeing neighbors. This is a supplied
stochastic repair rule, tested on the law-inheritance lattice;
its report also notes selection's dependence on supplied
fitness tests. Our uniform quantum record band is a distinct
amplitude-level construction on the native weighted route
graph. It is isolated by Hermitian interference and explicit
degeneracy, not by the parallel majority fitness dynamics.
Keeping separate records of which route was taken would
generally spoil this coherent propagation; no claim is made
that the previous classical mark probabilities and the
present coherent band are simultaneously observable without
disturbance. No new atom/family/cluster results are inferred
from this clock construction.
