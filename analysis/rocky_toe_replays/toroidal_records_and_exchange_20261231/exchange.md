# Exact finite-coupling affine collision and a local moving quantum clock

**Context and new direction.** Life v0.132's actual affine trion collision
(../klein_arithmetic_and_exchange_20261231/matter.md, L1687--1688) derived the
order-three partial SWAP in a second-order effective spin Hamiltonian,
and excluded its exact finite-coupling realization by a single square
pulse. Here the same six-particle gauge-coupled model is used, without the
perturbative projection, but with a constructive three-region control.
The control is not an externally encoded partial SWAP or an arbitrary
many-body operator: actual species-blind single-particle hops and the
prior occupancy energy terms implement it. A switched protocol, a robust
composite-pulse variant and a time-independent clock comparator are
distinguished. None uniquely selects the order-three phase or derives the
original binding/repulsion mechanism, local clock preparation, or a TOE.

Repo searches included "SK1 composite pulse", "partial SWAP order-three",
"pseudospin collision exchange", "fermion beam splitter parity", and
"quantum clock wavepacket". The previous
../bare_exchange_minimal_memory_20261229/composite.md developed robust
composite pulses for three *unequal bright carrier* sectors, and BT4065--4072
already used standard SK1. The earlier
../../relational_w33_dynamical_rotor_20261207/README.md used a moving
clock with momentum dispersion and finite contrast. Neither is the
present affine fermionic collision with positive flattening energies.
Standard pulse methods are established (Brown, Harrow, Chuang,
[Arbitrarily accurate composite pulses](https://arxiv.org/abs/quant-ph/0407022));
finite autonomous clocks and clock backreaction have extensive literature
(Woods, Silva, Oppenheim,
[Autonomous quantum machines and finite sized quasi-ideal clock](https://arxiv.org/abs/1607.04591)).
The calculations here instantiate a special physical comparator, not a
claim to invent these methods.

## 1. Exact three-pulse solution with only positive occupancy couplings

Let T=sum_i c^dagger_(B,i)c_(A,i), with the corresponding compact Z3 link shift.
After resolving Gauss with neutral background charge three per cell, m=(N_B-N_A)/2
fixes the electric flux E=m mod3. The six-particle model uses site pseudospin S:

    H = eps(m) - t(T+T^dagger),
    eps(m) = -J [choose(3+m,2)+choose(3-m,2)]
             + W [choose(3+m,4)+choose(3-m,4)]
             + e centered(m)^2/2 + 6J.

The +6J subtracts the m=0 vacuum energy; it is a global phase for externally
switched controls. In an autonomous clock with spatially varying J it is an
explicit common clock-potential compensation, not an ignorable global term.

In the prior exact affine-code analysis, total S=3 is absent. On the
(16-dimensional) double logical code, antisymmetric states occupy only S=1,
m=0; symmetric states have weights 2/3 in S=0 and 1/3 in S=2, m=0.
These are operator identities, not assumptions about a special basis input.

Use the following three pulses, in dimensionless units (hbar=1):
    
| Stage | t | J | W | e | Duration |
|---|---:|---:|---:|---:|---:|
| first splitter | 1 | 2 | 3/2 | 1 | pi/4 |
| diagonal hold | 0 | 3 | 7/2 | 1 | pi/3 |
| second splitter | 1 | 2 | 3/2 | 1 | pi/4 |

At each splitter eps(0),eps(1),eps(2),eps(3)=(0,0,0,9/2). Thus the
Hamiltonian is exactly -2t J_x on the entire reachable S<=2 sectors.
No negative interaction coefficient, zero electric energy, or inverse
beam splitter is needed. The 3+3 binding gap is deliberately closed during
these two regions. The hold has eps(0),eps(1),eps(2),eps(3)=(0,1,6,51/2).

Let R=exp(i pi J_x/2). Explicitly on the three reachable spin m=0 states:
    
    S=0: R|0> = |0>;
    S=1: R|0> = i(|-1>+|1>)/sqrt(2);
    S=2: R|0> = -(1/2)|0> - sqrt(3/8)(|-2>+|2>).

The hold D gives phase z=exp(-i pi/3) to odd m=+-1, and one to even
m=0,+-2. Therefore D R applied to m0 multiplies the rotated state by
z for S=1 and one for S=0,2. Since R^2|S,m=0>=(-1)^S|S,m=0>, both
forward splitter pulses give

    R D R |S,0> = |S,0> for S=0,2,
                  omega |S,0> for S=1,
    omega = exp(2 pi i/3).

Every code state returns exactly, with the required effective order-three
partial SWAP, i.e. P_sym+omega P_anti. This follows from exact spin
identities (symbolic projector interpolation verifies every matrix statement
in S=0,1,2). It bypasses, does not contradict, the previous static-pulse
determinant obstruction by changing the energies during the gate.

Full microscopic verification: enumerate *all* choose(18,6)=18564
six-fermion Fock states, use actual affine code basis vectors (the direction
sum of signed three-point lines), construct 39,312 oriented CAR hops,
78,624 entries including reverse hops, each with the compact-link flux
shift. The exact sparse commutation identity [T,T^dagger]=2m is verified.
All code columns have no spin-3 component (polynomial spectral projector
check). Apply both sparse matrix-exponential splitter propagators and the
diagonal hold to all 16 columns simultaneously. Max matrix entry residual
2.29e-16, operator norm residual 7.71e-16. Total ideal duration 5 pi/6.
The previous weak-coupling numerical comparator used duration 11728.6 to
reach 0.999902 fidelity; the present time is under a different controlled
Hamiltonian with much stronger hopping and a deliberately closed binding
gap, not an equal-coupling speed comparison.

The intermediate leakage is substantial, and the code is not protected
throughout. After the first splitter, a symmetric logical state has
physical occupancy probabilities (m=-2,0,+2)=(1/8,3/4,1/8), while an
antisymmetric one has (m=-1,+1)=(1/2,1/2). The intermediate logical-code
leakage is 3/4 and 1, respectively. The hold energies above the reference
vacuum are 3/2 and 1. Ideal switching raises then retrieves the corresponding
mean energy (the kinetic expectation is zero on these parity sectors);
net work in this ideal cycle is not the cost of a physical controller.
No passive fault tolerance during the gate is claimed.

## 2. The mechanism does not by itself select order three

The same two forward splitter pulses can implement any relative exchange
phase theta in (0,pi), without negative coefficients. Choose e=1,
delta1=3/5 and tau=(pi-theta)/delta1. Let r=2pi/(pi-theta) and use

    J=(r-5)delta1+2,
    W=J+delta1-1/2.

Then J>0,W>J (for 0<theta<pi), eps(1)=delta1 and eps(2)=r delta1.
The hold phases are exp[-i(pi-theta)] on m=+-1 and one on m=+-2.
The same parity argument gives exp(i theta) on the antisymmetric logical
sector, one on the symmetric sector. At theta=pi skip the hold and use
the site swap R^2. Seven phases including pi/13, pi/2, 2pi/3 and pi
were tested to residual below 4.2e-15.

Thus ordinary hopping and occupancy economics support the original
order-three tick exactly, but a further physical law would be needed to
explain why that tick, instead of another exchange angle, is selected.

## 3. Common-amplitude error and analytically robust composite splitters

Write both splitter angles theta=pi/2+epsilon, with hold z=-omega fixed.
Direct Wigner rotation gives the spin-one return amplitude

    a1=cos(theta)^2 - z sin(theta)^2

and the spin-two return amplitude

    a2=1 - 3(1+z) sin(theta)^2 cos(theta)^2.

The logical return amplitudes are a_s=(2+a2)/3, a_a=a1. If the pulse
ideal relative phase is omega, worst squared overlap over arbitrary
logical states, including a retained reference, is the minimum of
|p a_s +(1-p) a_a/omega|^2 for 0<=p<=1. The leading infidelity is
quadratic in the shared angle error.

Use standard SK1 on each splitter. In execution order: rotate x by
pi/2, rotate by 2pi about axis (cos phi,sin phi,0), rotate by 2pi about
axis (cos phi,-sin phi,0), where cos(phi)=-1/8. Both 2pi rotations are
identity on integer spins. Under a common fractional error eta the
first derivative of the left error is proportional to

    (pi/2) x + 2pi n_phi + 2pi n_-phi = 0.

The identity and derivative cancellation are SU(2) representation
identities for all these spin sectors. A hopping Peierls phase rotates
the transverse site-pseudospin axis; the gauge-linked hopping remains
gauge-invariant. Exact spin matrix products (not a perturbative error
model) give:

| Common fractional hopping error | Ordinary infidelity | SK1 infidelity |
|---:|---:|---:|
| .001 | 7.40218e-6 | 2.3936e-11 |
| .003 | 6.66179e-5 | 1.93268e-9 |
| .01 | 7.39977e-4 | 2.36110e-7 |
| .03 | .00664228 | 1.86240e-5 |
| .10 | .07161890 | .00221326 |

The total duration becomes 9pi/2 + pi/3 (15.1844) versus 5pi/6 (2.618).
The common amplitude cancellation is not arbitrary fault tolerance. A
1% separate hold-duration error leaves fidelity .9992600; 1% splitter
J or W detuning leaves .9992362 or .9993470. The composite table
assumes ideal calibrated occupancy energies and phase axes.

## 4. Time-independent local moving-clock comparator (sharp regions)

Place an auxiliary clock particle on a cyclic nearest-neighbor chain.
Use time-independent Hamiltonian

    H_total = H_clock tensor I + sum_x |x><x| tensor H_data(x),
    H_clock = -v/2 sum_x (|x+1><x| + h.c.).

H_data(x) is the actual microscopic splitter Hamiltonian in two intervals,
with an intervening diagonal hold interval, and stationary idle energy
outside. There is no time-dependent pulse switch: a moving packet initially
centred at k=pi/2 triggers the intervals by its position. The common
baseline 6J(x) is explicitly included to avoid an irrelevant-to-data but
relevant-to-clock force. Integer interval lengths are rounded, and hopping
t0 and the hold delta1 are calibrated to their exact ballistic areas.
The initial clock momentum bias, programmed spatial intervals, energy
profile, and test observation time are supplied resources.

This joint Hamiltonian commutes with pseudospin, so its exact dynamics
on each S<=2 sector can be evaluated by sparse expm_multiply of dimensions
n*(2S+1), not by manually applying the prescribed unitaries. Let psi_S be
the clock vector conditional on returning to m=0 in sector S, and let
psi_0 be the free reference clock. The symmetric logical clock vector
is (2 psi_0+psi_2)/3 and the antisymmetric one is psi_1. The minimum
logical fidelity after tracing the clock is the minimum over p of

    ||p (2 psi_0+psi_2)/3 + (1-p) psi_1/omega||²,

the exact squared norm of a segment in clock Hilbert space. Likewise
joint reference-clock fidelity is obtained by projecting each vector
onto psi_0 before taking the minimum. Leakage and backaction are
therefore counted, with no postselection on clock exit.

| v | Clock sites | Worst logical fidelity | Joint reference fidelity |
|---:|---:|---:|---:|
| 16 | 203 | .956071217 | .948239361 |
| 32 | 276 | .990405070 | .988790760 |
| 64 | 423 | .997739103 | .997424257 |
| 128 | 688 | .999380484 | .999307595 |
| 256 | 1182 | .999869016 | .999854191 |

At v256 the largest propagated joint spin sector has 5910 dimensions,
time 3.6172, clock energy expectation v above its own ground state,
bandwidth 2v, and worst exit probability .99975889. Unlike the previous
supplied temporal gate, this uses one time-independent conditional
Hamiltonian, but more clock energy and addresses for higher accuracy.
These sharp-region results alone are numerical.

## 5. Smooth autonomous clock with a rigorous convergence route

There is a constructive proof that the finite traveling clock can
approach the exact gate. First consider the ideal continuous chiral
clock on a circle coordinate s, generator -i d/ds, with local data
Hamiltonian H(s). The first-order transport equation

    i partial_t F = -i partial_s F + H(s) F

has exact characteristic solution F(s,t)=f(s-t) U(s,s-t) psi,
where U is the path-ordered unitary for the programmed spatial interval.
If compact initial and final clock packets lie entirely before and
after the support of H, every characteristic traverses the same pulse
areas. Thus the output factorizes exactly into the translated clock
times the logical gate. This formal continuum chiral generator is
unbounded below. It is not presumed to be a physical ideal clock.

For a finite bounded-energy approximation, choose clock length 16,
positions s_x=x/v, and carrier exp(i pi x/2). Use initial envelope
f(s)=sin^4[pi(s-1)/2] / sqrt(2*35/128) on [1,3], zero otherwise.
It is continuously differentiable through order three. Choose two
splitter regions [4,6.5] and [9.5,12], with hopping sin^4 profiles of
length L=2.5 and peak pi/(4 L (3/8))=.837758. Between them [6.5,9.5]
choose a diagonal delta1 sin^4 profile with peak pi/(3*3*(3/8))=.930842.
At every position e=1, J=2+delta1(s), W=1.5+2delta1(s), so in S<=2 the
instantaneous data matrix has eps(1)=delta1 and eps(2)=6delta1.
The pulse areas are exactly the three target rotation/hold parameters.
Peak data hopping is less than one. The initial and final exact
reference envelopes after time 12 are [1,3] and [13,15], no wrap.

A finite nearest-neighbor position clock with n=16v, shifted by its
ground energy +v, is positive with bandwidth 2v. Acting on the carrier
envelope, the unshifted hopping generator is exactly the central first
difference -i v/2(F(s+1/v)-F(s-1/v)). Compare the actual finite state
to the sampled ideal continuous solution with normalization constant
N_v^2=(1/v) sum_x |f(s_x)|². N_v=1 for the tested integer v by finite
Fourier orthogonality (or can simply use the computed normalization
factor). Let B,B1,B2 bound ||H||,||H'||,||H''||. At fixed t=12, or any
intermediate time, differentiating the two endpoints of U gives

    ||partial_s U|| <= 2B,
    ||partial_s^2 U|| <= 2B1 + 4B²,
    ||partial_s^3 U|| <= 2B2 + 12 B B1 + 8 B³.

If f_j bounds the j-th envelope derivative, then D3=f3+6B f2
+3 f1(2 B1+4 B²)+f0(2 B2+12 B B1+8 B³) bounds ||partial_s³ F||.
For g(s)=sin^4(pi s/L) on its compact interval, sup|g^(k)| is bounded
by [4(2pi/L)^k+(4pi/L)^k]/8 for k>=1, since
g=(3-4 cos(2pi s/L)+cos(4pi s/L))/8. These give explicit finite D3
uniform in clock resolution and all reachable logical/spin states.

The central-difference residual per sample is bounded by D3/(6v²)
times 1/(sqrt(v) N_v). Its support contains at most 2v+3 samples.
Duhamel's formula for self-adjoint finite H gives the rigorous bound

    ||psi_finite(T)-psi_reference(T)|| <=
        T sqrt(2+3/v) D3/(6v² N_v).

The proof uses no numerical convergence assumption, and applies to the
smooth programmed controls, not the sharp-region sequence above. The
right-hand side is conservative (0.19982 at v=256) but proves joint norm
convergence O(v^-2) and therefore worst infidelity O(v^-4). The finite
data dynamics was also explicitly simulated independently:

| v | Addresses | Worst reduced logical fidelity | Translated-clock joint fidelity |
|---:|---:|---:|---:|
| 16 | 256 | .983229091 | .864620727 |
| 32 | 512 | .999099229 | .989038529 |
| 64 | 1024 | .999945989 | .999303240 |
| 128 | 2048 | .999996659 | .999956440 |
| 256 | 4096 | .999999792 | .999997278 |

At v256 exact sparse dynamics in the largest 20,480 spin-clock sector
gives worst reduced infidelity 2.08239e-7 and joint reference
infidelity 2.72195e-6; all exit probabilities >.99999999999997.
The original clock Hilbert resource has 4096 positions and bandwidth512;
no claim of a constant-cost high-precision controller. It is a one-pass
coherent traversing clock, not a permanent absorbing halt site. The
directional packet and spatially programmed geometry are supplied.

## Conclusion

A finite-coupling exact affine exchange gate is now constructive,
with positive time-varying occupancy interactions and no inserted logical
SWAP. Complete fermionic gauge-coupled dynamics verifies it. The next
test is selecting the binding/control profile and clock area intrinsically
from exchange, rather than encoding their answer in a programmed spatial
region; the available continuous phase family is an explicit warning
against claiming uniqueness of the order-three law. Binding protection
closes temporarily, and leakage at intermediate times is large.

Replay:
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange.py > replay.json
The verifier imports only NumPy/SciPy/SymPy and uses no external files.
All symbolic finite-sector and sparse dynamics certificates are model
scoped; no hardware, complete gauge-field theory, causal spacetime or
physical time mechanism is derived.
