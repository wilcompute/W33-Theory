# Bare mediated paired Clifford with common-amplitude robust control

Baseline 3520f23 Life v0.17: the starlike mediator implements the
desired nonlinear dressed-band gate at tuned g² and Delta², but
the blank auxiliary survived only 0.741374 at that dwell. This
pass avoids the preparation assumption with a common resonant
two-quadrature control.

Let A stack(I+X9,I+Z3) as before. Define the two actual star
Hamiltonians Hx=[[0,A†],[A,0]], Hy=[[0,-iA†],[iA,0]].
They differ only in the common coupling phase, not in the
relative coupling to the two elementary carrier directions.
In the selected rank-nine code the squared bright eigenvalues
are lambda=2,5,8. Each pair (bare ground carrier eigenvector,
normalized bright auxiliary image) is exactly a two-level
subsystem, with respective controls sqrt(lambda) sigma_x,
sqrt(lambda) sigma_y. Dark states never participate. Start
with the genuinely blank mediator, not any dressed ground state.

## Exact simultaneous control algebra

The commutator of the common x and y controls yields lambda Z
(up to the common nonzero constants). Further commutators yield
lambda sqrt(lambda) X and Y, then all successive powers on
the three branches. The three distinct positive lambdas make
the degree-zero, one and two Vandermonde matrix invertible.
Thus the real dynamical Lie algebra contains independent X,Y,Z
on all three bright subsystems: su(2) direct sum three times.
This is an exact ensemble controllability argument for a finite
compact connected group with reversible signed control pulses,
not a claim about a continuum of coupling errors. In particular
the required three diagonal SU(2) rotations are reachable without
any dressed-band initialization. The control quadratures and
pulse switching are still supplied.

## Explicit composite sequence and error cancellation

Choose the target ground-sector phase for weights 2,5,8 as
(1,omega,omega²), equal to the previous paired Clifford modulo
one common phase. The auxiliary's second diagonal phase is
the inverse, as required by SU(2).

I used real unit quaternions to optimize two alternating x/y
pulse sequences with signed durations (a negative duration
means reverse common phase). The 16-pulse comparator has sum
absolute duration 9.233458. A 32-pulse solution with sum
absolute duration 15.866827 simultaneously sets the derivative
of all three full SU(2) matrices to zero for a uniform coupling
or timing multiplier (1+epsilon). Optimization is numerical;
the exact controllability proof above is independent of it.
The explicit frozen durations are in composite_sequences.json;
the verifier reproduces every phase and first derivative.

For the actual 81-dimensional (27 carrier x 3 mediator) matrices:

              nominal 16        robust 32
zero error    1.64e-14          3.06e-14  worst operator deviation
0.1% error    .00910830          .000140397
1% error      .0914220           .0140945
1% leakage    .00678050          .0000919040

First-order robust nominal derivative residual 3.1e-15 in the
quaternion representation. This is a numerical robust sequence,
not an interval arithmetic certificate of exact machine-level
derivative zero. Common error causes O(epsilon²) gate amplitude
and O(epsilon^4) leakage in the cancellation limit, compared
with O(epsilon) and O(epsilon²) normally. This is not arbitrary
detuning/noise robustness.

## Rigorous ideal outer-recovery bound for the product fault

Use the previous nine-carrier concatenated ternary outer code
after gauge reduction and apply the same local pulse independently
on each full carrier plus local auxiliary. A common unknown
amplitude multiplier is modeled as a product of local coherent
errors, not a correlated multi-carrier interaction. Relative to
the ideal isometry, each local perturbation has operator norm
delta, so the sum of terms with two or more faulty factors is
bounded in norm by
  R(delta)=sum_{k=2}^9 binom(9,k) delta^k.
The span of no-error and all single-carrier error terms is
correctable by Knill-Laflamme including local leakage. Under a
fixed ideal coherent recovery these terms are in the correct
logical-output subspace with arbitrary environment; only the
higher-weight remainder can leave it. Its probability is at most
min(1,R(delta)^2). This holds for entangled inputs with reference.
Consequently the ideal recovered entanglement infidelity is at
most O(delta^4), yielding O(epsilon^8) with first-order robust
pulse cancellation, versus O(epsilon^4) nominally. A loose
explicit finite bound from the actual matrix norms:
  error      16-pulse          32-pulse
  0.1%       9.3083e-6         5.0388e-13
  1%         .140423           5.4639e-5
These are analytical norm bounds evaluated with numerical delta;
not a direct noisy-recovery experiment. They assume independent
physical carrier supports even for the common parameter, perfect
outer syndrome extraction/recovery and retention of leaked
degrees of freedom. They do not certify correlated hardware faults,
controller crosstalk, spontaneous switching, or thresholds.

## Prior work and sources

Project BT4065–4072 includes explicit QSP and SK1 protected H1
pulses; BT4025–4032 discusses analog composite/compiler routes.
Those are separate prior controls; the novel task here is the
three unequal bright sectors of the actual mixed carrier and
bare-bus reset with common-amplitude cancellation. Targeted repo
search only. Established background: Berry transitionless driving
https://doi.org/10.1088/1751-8113/42/36/365303 and finite ensemble
control overview https://doi.org/10.1140/epjqt/s40507-022-00138-x .
No claim of deriving pulse scheduling or the TOE.

Run python composite.py (NumPy/SciPy; frozen sequences loaded),
python physical_composite.py (NumPy/SciPy). Delete the sequences
file only to regenerate the numerical search; replay always
asserts the stored solution. No need for dressed initial state.
