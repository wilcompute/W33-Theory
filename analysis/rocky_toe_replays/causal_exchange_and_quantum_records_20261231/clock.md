# Autonomous quantum records and a collectively stabilized gravitational clock fluid

## Context and sources

Life v0.142 (61cf1f14083d11e496872f0b8b8cdb94dfebb933)
contains our preceding native coherent record band: 104-state
route exchange matrix C(P) with uniform eigenvalue cos P and
isolated positive clock branch 0<P<pi/8. An explicit virtual
two-level mediator supplies its ground-band mass; classical
Einstein coupling of material internal quantum states has
the ordinary nonlinear constraint algebra. A no-go theorem
showed that a positive rest mass with nontrivial thermal
dependence cannot keep both frozen-current scalar kinetic
and gradient coefficients positive for all unrestricted
densities and T in the mass-linear model. This packet
addresses autonomous writing versus coherent transport,
then constructs a collective finite-resource escape from
the instability. The latest parallel 230e052 (Pass 13168)
was a reservation on erased records and repair at initial
review; 74f4220 is replay robustness, not a new physical
claim.

Established comparators:
- [Feynman, Quantum Mechanical Computers](https://www.cs.princeton.edu/courses/archive/fall05/frs119/papers/feynman85_optics_letters.pdf), reversible history/tape Hamiltonians.
- [Englert, Fringe Visibility and Which-Way Information](https://doi.org/10.1103/PhysRevLett.77.2154), distinguishability versus visibility. Our new bound concerns population in a specific narrow record-momentum band.
- [Glück, Kolovsky and Korsch, Wannier–Stark resonances](https://doi.org/10.1016/S0370-1573(02)00142-0), tilted lattice and Bloch oscillation context.
- [Brown and Kuchar](https://arxiv.org/abs/gr-qc/9409001), material reference fields.
- [Andersson and Comer, Relativistic Fluid Dynamics](https://www.maths.tcd.ie/EMIS/journals/LRG/Articles/lrr-2007-1/), covariant variational multifluid context.

## 1. Autonomous reversible tape, rather than external monitoring

In the previous native model each forward record hop R→R+1
carries a weighted directed internal edge of F; reverse
hops use its adjoint. Add a finite tape with a blank qubit
per positive integer position. Define the prefix state

    |T_R> = |1>^(R) |0>^(L-R), 0<=R<=L.

Dress each forward hop with a flip of the tape qubit
crossed at R→R+1. Dress its Hermitian reverse with the
same flip. Thus turning back R+1→R undoes precisely the
last mark. Define V on clock+tape as the block-controlled
prefix flip V=sum_R |R><R| tensor U_R, where U_R is
the product of flips up to R. For any time-independent
clock Hamiltonian H whose hops are nearest-neighbor in R,

    H_dressed=V (H tensor I_tape) V^dagger.

The dressed Hamiltonian is local along the abstract
record register: each hop acts on just one tape bit.
On the invariant joint subspace span(|R> tensor |T_R>)
it is exactly isomorphic to the entire original clock
Hamiltonian (including internal quantum mediator). No
measurements, timers or external monitoring operations
are needed to write this tape. The model supplies an
initial blank/preloaded tape and the local interaction
rule; "local" here means record-register locality,
not yet a physical spatial architecture.

The tape states are pairwise orthogonal, hence the
prefix length is perfectly readable. An observer who has
not copied or measured the tape can still regard the
combined clock+tape as coherently evolving. The bare
clock reduced density matrix is instead diagonal in R;
it would be wrong to infer that the coherent dressed
momentum band has disappeared merely from tracing this
internal tape. Its phase information is in joint
superpositions. This is a crucial distinction between
relational record storage and irreversible independent
record export.

Exact reconstruction of the native 632 forward edges
and their reverse on seven tape transitions gives 8,848
prefix-write/erase tests with zero failures. The finite
open record simulation uses the exact uniform native
subspace and its two-level mediator. At time 100,
free degenerate tape advances the mean prefix from
127.999907 to 134.963063, conserving energy within
6.7e-13. A reversed hop erases a stored mark: this is
current-position memory, not an irreversible record
of each visit or an absolute historical arrow.

### Positive mark energy prevents unlimited autonomous writing

If each written tape bit costs epsilon>0, its tape
Hamiltonian restricted to the prefix subspace is exactly
epsilon R. In the undressed representation,

    H_effective=H_0+epsilon R.

For a closed system with conserved energy E and
H_0>=m_min, this yields the nonperturbative bound

    <R> <= (E-m_min)/epsilon.

For our full uniform native mediator m_min is
m0+Delta-sqrt(Delta^2+(g0+g1)^2); the bound also follows
from ||C||<=1 for the corresponding Hermitian record
hopping. No adiabatic assumption is needed for the bound.
In a narrow-band semiclassical approximation
dot P=−epsilon, so positive record velocity eventually
reverses, the familiar tilted-lattice mechanism.

On the actual finite two-level register with epsilon=.02
the mean prefix bound is 128.352501, and the packet
reaches 128.349520 at time 10 before reversing to
108.454056 at time 100. The bound is respected at every
sample and total energy conserved. Degenerate stored
marks avoid this particular energetic bound, but require
supplied degenerate memory, whose capacity remains
finite in any finite tape. A durable irreversible log
or repeated reading of old marks is an additional
operation and not supplied by coherent prefix transport.

## 2. Independent readable copies versus the clock momentum band

Now let an independently retained reader record R through
a translation-covariant position-marking isometry,

    |R>|blank> -> |R>|M_R>,
    <M_(R')|M_R> = f(R-R'), f(0)=1.

For pure reader states and equal binary priors, adjacent
positions can be distinguished with Helstrom error

    e = (1-sqrt(1-eta^2))/2, eta=|f(1)|.

This is a statement about an exported reader, not the
internal tape of section 1. On a periodic register f
is positive definite and has a nonnegative normalized
discrete Fourier distribution q(k). Tracing the reader
multiplies each original R,R' matrix element by f(R-R');
therefore its effect on the record momentum marginal
is exactly convolution with q(k), regardless of any
internal degrees of freedom. Independent reader copies
convolve q with itself, or equivalently multiply f.

The exact forward, nondegenerate native ground-band
interval is 0<P<pi/8. Let p be the mass of q in any
arc of length pi/8, and rotate that arc's midpoint to
zero. The real part of its contribution to f(1) is
at least p cos(pi/16). The entire complementary arc
can contribute no less than -(1-p). Consequently

    eta >= p cos(pi/16) - (1-p),
    p <= (1+eta)/(1+cos(pi/16)).

Convolution with an arbitrary incoming momentum
distribution is a mixture of shifted q, so the same
upper bound holds for the *total* probability of
remaining in the forward safe momentum interval after
one independent copy. This gives a nontrivial
operational readout criterion of the actual native
clock, beyond the ordinary two-path visibility rule.

If adjacent-position readout error is <=1%, then
eta<=2 sqrt(.01*.99); the maximum post-copy safe
momentum probability is .6053142152. Thus near-perfect
independent local readout necessarily removes a
substantial fraction of the state from the narrow
isolated positive band, irrespective of pointer shape.
It is not a claim that every form of clock information
requires this disturbance; the assumptions are a
translation-covariant independent position-copy
isometry and this particular band.

An exactly distinguishable copy of every position
has f(d)=delta_d0 and q uniform, so its post-copy
safe probability is exactly the grid fraction
tending to 1/16 as L→infinity. This does not imply
that the complement is destroyed or irrecoverable
by coherent erasure; it is an unconditional
band-population loss from tracing the reader.

Seven wrapped-Gaussian pointer widths and four
independent-copy counts are tested by direct cyclic
Fourier convolution on 2,048 sites, starting from a
narrow positive-momentum packet. Every one of 28
cases satisfies the universal bound. Both readable
precision and retained band population can be
computed explicitly; a perfect uniform kick
recovers the finite-grid safe fraction .06201171875.
This cleanly separates autonomous internal
coherent storage, separately extracted reading,
energetically costly permanent recording and
reversible restoration.

## 3. Healthy collective clock: exact finite-resource saturation

The prior mass-linear fluid L=X^2−n m(P,X) cannot
maintain K,G>0 for all unrestricted n,T with
positive m and nontrivial temperature dependence.
Instead replace independent clock energy by a
shared finite resource. The projected collective
energy density at number density n is

    U(n,P,T)=m0 n + f(n) delta(P,T),
    f(n)=n/(1+n/nc),
    delta=Delta−sqrt(Delta^2+B(P)^2)<0,
    Delta=Delta0+beta T^4,
    B(P)=g0+g1 cos P.

Here X=T^2/2; T is the kinetic temperature proxy of
the scalar fluid, not a proof of a thermodynamic bath.
delta is the exact native ground-band energy shift
derived in the previous packet, evaluated with the
new supplied gap coupling Delta(T). The clock rate
from the local collective action L=X^2−U will be
f(n) delta_P/n>0 for n>0 and 0<P<pi/8. Saturation
is due to a limited shared mediator, rather than
allowing every registered carrier to contribute an
independent unlimited thermal response.

### Microscopic shared-resource parent

Construct a finite address Hilbert space with N
carrier slots and one neutral capacity slot per
cell, normalized uniform state |u>. Use a
permutation-symmetric lock parent H_lock=Klock
(I-|u><u|) and apply the native quantum conditional
energy delta to the carrier subspace projector.
This is a supplied coherent collective locking
operator; its implementation locality is not
derived. Let a=N/(N+1). The complete ground
eigenvalue reduces to two normalized bright
states and is exactly

    E(a,delta)= [Klock+delta
          -sqrt((Klock+delta)^2−4 Klock delta a)]/2.

Dark states have energies Klock or Klock+delta
and remain excited for Klock>|delta|. In the
strong-lock limit the energy tends to a delta
with a uniform estimate

    |E−a delta| <= delta^2/(Klock−|delta|).

This follows by block elimination relative to
|u>; the off-diagonal perturbation norm is
<=|delta|, and the excited block stays separated.
Twenty-four direct finite-matrix diagonalizations
across N=1,2,4,8,16,64 and lock gaps 2,10,50,200
match the analytic ground eigenvalue within
6.4e-14 and satisfy the bound.

For a homogeneous cell volume 1/nc, n=N nc.
The energy shift density is nc E(a,delta) with
a=n/(n+nc); in the infinite-lock limit it is
f(n) delta. Multiple capacity channels and
homogeneous coarse blocks can implement a
continuum density approximation. The extension
of the rational occupancy formula to continuous
n is the supplied smooth constitutive interpolation,
not a theorem that arbitrary fluctuating cell
occupancies may be replaced by their mean.
Below, we show stability even at finite lock gap,
not merely in the projected limit.

## 4. Full local covariant constraints with a general collective U

Use the current-density material action

    integral sqrt(-g)[R_g/2−Lambda+L(n,X,P)]
             + integral J^mu(theta_mu+P R_mu),
    L=X^2−U(n,P,T), X=−g^mu nu phi_mu phi_nu/2,
    n=sqrt(−g_mu nu J^mu J^nu)/sqrt(-g).

Here R is record, R_g Ricci scalar, P advected
record momentum. Set mu=−L_n=U_n>0. In the ADM
description j=p_theta/sqrt(h), n=j/gamma,
gamma=(1−h_ij v^i v^j)^(-1/2), w_i=theta_i+P R_i.
The spatial-current equation gives

    w_i=−mu gamma v_i.

Eliminate v on a regular branch; scalar normal
derivative Y, X=(Y^2−h^ij phi_i phi_j)/2. Reduced
normal Lagrangian sqrt(h)[L+j v^i w_i].
The scalar momentum is p_phi=sqrt(h)L_X Y by
envelope differentiation; H_phi_i=sqrt(h)L_X phi^i.
With P=p_R/p_theta, the canonical combination
of matter Hamiltonian derivatives is

    H_p_theta+P H_p_R
       = −partial_j(L+j v·w) at fixed P,w,Y
       = mu/gamma−v·w=mu gamma,
    H_theta_i=−p_theta v^i,
    H_R_i=P H_theta_i.

Hence the matter bracket lapse-gradient flux is
the standard spatial momentum density:

    H_p_phi H_phi_i + H_p_theta H_theta_i + H_p_R H_R_i
       = p_phi phi^i + p_theta w^i
       = h^ij D_j^matter.

The normal matter bracket therefore closes exactly
with the ordinary Einstein structure functions.
Since the matter Hamiltonian is algebraic in h,
its normal cross-brackets with the metric
Hamiltonian cancel ultralocally as in the prior
packet. Spatial Lie derivatives yield the usual
mixed and tangential brackets. This is an
off-shell local classical HDA proof for general
collective U(n,X,P) on a jointly regular
velocity-elimination and scalar Legendre branch,
not merely a homogeneous conservation check.

The record equation is

    u^mu partial_mu R = −L_P/n = U_P/n.

So f(n) delta_P/n or nc E_delta delta_P/n
is a genuine proper-time material record rate in
the corresponding supplied continuum. Metric
variation at fixed current gives
T_mu nu=n mu u_mu u_nu +(L+n mu)g_mu nu
+L_X phi_mu phi_nu. All scalar-response and
collective-density stresses are included. In the
comoving homogeneous state energy density and
pressure are

    rho=3T^4/4+U−T U_T,
    p=T^4/4−U+n U_n.

The collective model avoids the mass-linear
no-go by changing the density scaling of the
thermal response, not by redefining the lapse.

## 5. Analytical health of both coupled longitudinal matter modes

The following is a local high-frequency principal
symbol proof about arbitrary comoving homogeneous
matter backgrounds with fixed record momentum P
in 0<P<pi/8 and n,T>0. It is not a theorem about
arbitrary large relative fluid velocities or full
nonlinear evolution. Let scalar perturbation chi
and longitudinal displacement xi obey
delta n=−n div xi, delta T=dot chi; for nonzero
frequency delta P=0 because P is advected. Define

    K=3T^2−U_TT, G=T^2−U_T/T,
    rho_v=n U_n, D=n^2 U_nn, C=n U_nT.

Number conservation and the linearized current
potential equation give
rho_v ddot xi−D grad div xi+C grad dot chi=0.
Linearized scalar flux
delta L_T=K dot chi+C div xi gives
K ddot chi−G laplacian chi+C div dot xi=0.
Hence the two longitudinal squared speeds z solve

    (K z−G)(rho_v z−D)−C^2 z=0.

If all four K,G,rho_v,D are positive and
K>G, rho_v>D with C^2<(K−G)(rho_v−D),
both roots are strictly positive and <=1.
Their product and sum are positive, their
discriminant is nonnegative, and at z=1 the
polynomial is positive above its vertex because
each uncoupled speed is <1 and coupling is
bounded as stated. Equivalently evaluate the
positive symmetric wave matrix at the light
cone; neither eigenvalue can cross it. The
transverse displacement has no elastic gradient
in this isotropic ideal-fluid control.

### Projected strong-lock model: global bounds in this domain

Put S=−delta=sqrt(Delta^2+B^2)−Delta>0,
r=Delta/sqrt(Delta^2+B^2) in [0,1].
For B<=Bmax=g0+g1,

    delta_T/T=4 beta T^2(1−r)<=4 beta T^2,
    delta_TT<=12 beta T^2,
    T^4(1−r)^2<=Bmax/beta.

The last follows from 1−r<=min(1,Bmax/Delta)
and Delta>=beta T^4. Also for x=n/nc
f'=1/(1+x)^2 and f''=−2/[nc(1+x)^3].
The maxima of 2x/(1+x)^3 and x/(1+x)^4 are
8/27 and 27/256 respectively. With f<=nc,

    G >= (1−4 beta nc)T^2,
    K >= (3−12 beta nc)T^2,
    K−G >= (2−8 beta nc)T^2,
    rho_v−D >= n[m0−Bmax(1+8/27)],
    C^2 <= n T^2 (27/16) beta nc Bmax.

Here U_nn=f'' delta>0, U_n>=m0−Bmax>0.
For beta nc=.05, m0=3.2, Bmax=1.1, the
analytic light-cone margin after dividing by nT^2
is 2.745706>0. Thus both longitudinal modes
are stable and subluminal for **all** n,T>0
in this specified comoving projected medium.
This escapes the previous independent-mass no-go
by collective density response.

The matter stress also satisfies the homogeneous
dominant energy condition for these parameters.
Since S(1+4r)<=sqrt(3) B (maximum at r=1/2)
and T delta_T<=4r S, the energy density is
positive, pressure nonnegative, and
rho−p >= T^4/2+n[m0−(1+sqrt(3))Bmax].
The margin per particle is .194744>0.

### Finite microscopic lock gap: global bounds survive

For the exact smooth finite-lock eigenenergy
U=m0 n+nc E(a,delta) with Klock>|delta|,
write W=sqrt((Klock+delta)^2−4 Klock delta a).
Its derivatives are

    E_a=Klock delta/W<0,
    E_aa=2 Klock^2 delta^2/W^3>0,
    E_delta=(1−(Klock+delta−2Klock a)/W)/2 in [0,1],
    E_deltadelta=−2 Klock^2 a(1−a)/W^3<=0,
    E_adelta=Klock^2[Klock+delta(1−2a)]/W^3>0.

As a(n)=x/(1+x) is increasing concave,
U_nn=nc(E_aa a'^2+E_a a'')>0. Also define
conservative global bounds

    A=Klock Bmax/(Klock−Bmax),  Q=2 Klock^2 Bmax^2/(Klock−Bmax)^3,
    M=Klock^2(Klock+Bmax)/(Klock−Bmax)^3.

Then |E_a|<=A, E_aa<=Q, E_adelta<=M. The
thermal K,G lower bounds are unchanged:
E_delta<=1 and E_deltadelta<=0 control them.
The remaining global bounds are

    rho_v−D >= n[m0−A(1+8/27)−(27/256)Q],
    C^2 <= n T^2 (27/16) beta nc Bmax M^2.

For finite Klock=100, the analytic cone margin
is 2.707547>0, so the positive subluminal
longitudinal result survives the actual finite
shared-lock correction, not just its
infinite-gap first-order projection.

Finally E(0,delta)=0 and E_delta(0,delta)=0
when Klock>|delta|. Integration in a gives
|E|<=a S Klock/(Klock−Bmax), E_delta<=a M.
Therefore rho−p >= T^4/2+n[m0−
max(Klock/(Klock−Bmax),M)(1+sqrt(3))Bmax].
The finite-gap analytic DEC margin per particle
is .059175>0. Pressure is nonnegative because
the interaction energy is convex in n and
vanishes at n=0 (U_n n−U>=0). All rates are
positive in the selected branch.

For both projected and finite-lock models,
24,543 independent numerical (P,T,n) cases each,
spanning T from .001 to 100 and n from .0001 to
10,000, evaluate both coupled roots, physical
clock rate and energy inequalities. Maximum
observed squared sound speed is 1/3 to roundoff;
the lower mode can become arbitrarily slow as
density decreases or increases. Polynomial
residuals stay below 3.4e-17. The rigorous
positive/sub-luminal theorem uses the analytical
bounds above, not the sampled extrema.

## Physical boundaries and reproducibility

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock.py.
Requires NumPy, SciPy and SymPy. Prefix and constraint
identities are exact; finite sparse quantum evolutions,
Fourier readout, lock diagonalizations and coupled-mode
samples are numerical. The continuum density interpolation,
shared lock, supplied scalar gap function, bare couplings
and positive-P clock preparation remain physical inputs.
The stability proof concerns the fixed-P ground-band
longitudinal principal symbol on comoving backgrounds;
arbitrary relative flows, nonlinear global well-posedness,
finite-rate nonadiabatic internal lock dynamics and
stochastic quantum gravity are not proven. No external
monitoring is needed for reversible prefix writing,
but independent reading or durable history export
has a separate quantum information cost. This is not
yet a self-contained derivation of an absolute time
unit or of observed gravitational physics from the
native exchange graph.
