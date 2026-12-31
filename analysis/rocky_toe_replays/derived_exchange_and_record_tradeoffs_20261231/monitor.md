# Readable records versus ballistic charged transport

This follows the genuine compact-Gauss charged-payload packet,
where loss into site-tagged mobile reservoirs preserves internal
information but exposes the carrier position. We study how even
partial repeated position recording affects mobility. The question
also bears on time-as-records and the single-photon information
hypothesis, but is an operational channel comparator, not a claim
that a universal photon memory exists. Prior repository searches
for temporal W33, persistent partial SWAP, temporal serialization,
and Ilya's question found the existing causal Choi tomography,
memory-rank and physical-discriminator work, including the record
energy and retained-clock studies. The present specific connection
is between actual Gauss position records and a calibrated transport
law. Ballistic-to-diffusive crossover of position-monitored quantum
walks is established (e.g. [Bressanini, Benedetti, Paris](https://arxiv.org/abs/2204.01836),
[Romanelli et al.](https://arxiv.org/abs/quant-ph/0403192)).
No priority claim is made about generic Haken-Strobl transport.

## 1. Exact mobility law with imperfect position records

On an open one-dimensional compact U(1) electric chain, put a
unit positive charge at x, static opposite charge at the center,
and zero boundary flux. Gauss fixes E uniquely as cumulative
charge to the left: each hop changes one electric link by one.
For sigma>0 the field energy is sigma|x|; with sigma=0 the
infinite-chain hop Hamiltonian is H=-J(S+S†).
A local density-record interaction commutes with Gauss:
it takes |x>|0_record>→|x>|r_x>.
After discarding the fresh record the channel multiplies
rho_xy by c(x−y)=<r_y|r_x>. Use the positive-definite
real profile c(r)=c_1^(r²), with c(0)=1 including c_1=0.
At a supplied independent Poisson exposure rate λ the
dephasing rate matrix is Γ(r)=λ[1−c(r)]. This arises from
the exact completely positive generator λ(channel−I).
No uncontrolled position readout is assumed without the
specified fresh-record channel.

On the infinite zero-string chain the velocity v=i[H,X] is
offdiagonal by one lattice step. The adjoint dephasing sends
v→−Γ(1)v. For a localized input the expectation of S² and
its adjoint stay zero (their Hamiltonian commutator is zero
and dephasing is diagonal by displacement). Thus <v²>=2J².
Let C=<Xv+vX>. Then Cdot=4J²−Γ(1)C,
d<X²>/dt=C. The exact result is

    <X²>(t)=4J²/γ [t−(1−e^(−γt))/γ],  γ=λ(1−c_1).

It reduces to 2J²t² as γ→0, and the late diffusion
coefficient D=2J²/γ at any fixed γ>0 (lattice spacing one).
Only the distinguishability of neighboring location records
enters this exact second moment. For equal-prior pure
adjacent marker states the optimal single-record reading
error is P_e=(1−sqrt(1−c_1²))/2, hence c_1=sqrt[4P_e(1−P_e)].
A readable path record with fixed nonzero event rate cannot
maintain indefinite ballistic coherent spatial transport in
this controlled Markov model. It does not imply absence
of relativistic propagation in a globally unmonitored
closed system or an arbitrary non-Markov environment.

Six independent actual Gauss chain controls on 101 positions
match the infinite-chain result to better than 1.4e−12
at t=10. The unrecorded value is 200; rate 1 with orthogonal
records gives 36.00018, overlap .9 gives 147.15178,
and four times that exposure rate gives 75.45789.
Boundary probabilities are negligible in these comparisons.

## 2. A record can also supply energy, not merely extract entropy

For the confining electric string H=H_hop+σ|x|, the same
dephasing leaves the diagonal string term untouched, but

    d<H>/dt = −γ <H_hop>.

This identity follows from the adjoint map, and is tested
directly on the full finite density matrix. The recorder
is an external work/noise resource, not an energy-conserving
closed universe. At σ=1.5 and t=8 the unmonitored MS displacement
is 1.062684 with zero total energy from the localized input.
At record rate1 and orthogonal records it becomes 9.563831,
with total energy3.371079 and power0.262696.
Weak records with overlap.9 give intermediate MSD2.25827
and energy.75998. Four 61-site confining controls and
all time samples verify the power identity.
Gauss remains exactly enforced throughout. This is a direct
counterexample to identifying monitoring with passive
energetic repair: monitoring can pump a confining mode.

## 3. Quantum erasure versus readable path protection

For a finite L-position carrier and pure record measurement
with rank-one outcome y, let a_yx be the marker amplitude
and p(y|x)=|a_yx|². Measurement on the record gives a
diagonal Kraus D_y on position. The optimal entanglement
fidelity after outcome-dependent system recovery is

    F_e = (1/L²) Σ_y [Σ_x sqrt(p(y|x))]^2
        = 1/L + (1/L²) Σ_(x≠x') B(p(.|x),p(.|x')).

Here B is classical Bhattacharyya overlap.
Proof: for the outcome recovery Kraus R_yk, maximize
Σ_k |tr(R_yk D_y)|². The vector of diagonal entries
(R_yk)_xx across k has Euclidean norm at most one by
trace preservation; triangle inequality bounds the square
by (Σ_x |a_yx|)². The polar phase recovery attains it.
This proves optimality even allowing general system-only
CPTP recovery conditioned on that outcome; it assumes
no other coherent environment access.

F_e equals one iff the classical record distributions
are identical for every pair of positions. With a readable
position record, this universal coherent reference task
cannot be perfectly protected. For two positions,
F_e=(1+B)/2. At the Helstrom basis with equal-prior pure
markers of overlap c, B=c and total variation D=sqrt(1-c²);
the exact saturated tradeoff is (2F_e−1)²+D²=1.
Measuring in the complementary erase basis instead gives
identical distributions, known conditional phase, and
perfect inverse recovery without learning position.

Twenty-four binary controls and nine cyclic d=3,7,9 phase
marker controls verify the formulas. In the cyclic model
all momentum-basis outcome probabilities are independent of
x, so the correcting phase always preserves arbitrary
position/reference entanglement. The conjugate readout
can disclose position but reduces the best recovered fidelity.
The incompatibility concerns records of quantum alternatives,
not independent classical timestamps that reveal no path data.

These results give a concrete condition for information
exchange to sustain an acoustic or matter pole: if exchanges
are interpreted as repeatedly readable *spatial* records,
the relevant which-path information must remain coherent,
be erased, or be separately encoded. A count of externally
readable events alone is not a reversible quantum motion.

## Independent Windows replay

The user authorized parallel work on their local computer.
The preceding v0.140 seven-verifier packet was fetched and
replayed in an isolated temporary directory, without changing
the dirty working checkout; all passed at numerical tolerance.
This new standalone monitor verifier was independently run
there as well and matched the cloud JSON recursively at
relative tolerance 1e-7 and absolute tolerance 1e-9.
An additional independent 201-position test at t=20,
J=1, λ=1, c1=.9 gave MSD454.1341132946441 against
analytic454.1341132946451; edge probability2.29e−63.
No user files or uncommitted repository work altered.
This is cross-platform numerical verification, not a device
experiment or hardware test of physical quantum coherence.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python monitor.py.
