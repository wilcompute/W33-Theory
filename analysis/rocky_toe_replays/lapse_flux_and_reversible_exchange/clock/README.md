# Reversible flat clock: one winding applies the gate and resets the clock

The [preceding closed-path control](../../elementary_update_identifiability/clock/README.md)
gave exact conditioned output but did not return its clock. Its stationary
open-system latch eventually gives a done record, but is dissipative.
A closed finite alternative is to append neutral return edges to the
compensated route, forming a ring. All clock hop magnitudes are exactly J.
A compact chiral packet circulates once and approximately returns to its
initial state while the logical gate remains applied. It does not use a
sink, in-flight controls, reverse the gate sequence, or switch off the
logical interactions.

## Exact history flattening and uniform reset theorem

Let T be the dressed forward shift around a ring of N sites. On the
first pass it applies each of the L programmed data kicks V_j once,
in its supplied order; elsewhere V_j=I. Each kick commutes with the
fixed enlarged Gauss checks. As in the open history, change clock
frames by the partial products of kicks. Then all edges are identity
except the seam, which carries their total W, and in this frame

    T^N = I_clock tensor W .
    H = J(T + T^dagger) .

The initial packet is entirely in the neutral ready region before
the first kick, where the frame change is identity. W here denotes
the previous signed qutrit logical Z; its total dressed product resets
every check compensator. The theorem also applies to any unitary W on
a finite register, including noncommuting kicks in its factorization.

If N is a multiple of four, choose carrier k0=-pi/2, so for a T
eigenvalue exp(-ik) set q=k-k0 and H/J=2 sin q. At JT=N/2,

    U = exp(-i N sin q),
    T^N = exp(-i N q) .

The latter equality uses N divisible by four. Pointwise, the difference
is bounded by N |q|^3/6 for q in [-pi,pi]. The elementary estimate
|q| <= (pi/2)|1-exp(-iq)| and spectral theorem thus give, in vector norm,

    || U (f x psi) - f x W psi ||
       <= (N/6) (pi/2)^3 || D^3 f ||_2 .

Here f is the normalized compact envelope after removing the carrier.
Require its forward shifts by up to three sites not to cross the
twisted seam. Then the third difference is exactly the ordinary
finite difference of the zero-extended envelope and independent of
W and psi. The same bound holds for arbitrary reference entanglement.
The fourth convolution power of a width-w box has support 4w-3
and normalized third-difference norm at most sqrt(20w(4w-3))/w^4,
as proved for the preceding open path. This gives, for any fixed
target error, O(L^(1/3)) auxiliary clock sites and JT=L/2+O(L^(1/3)).
Changing the carrier direction gives the corresponding W^dagger
control rather than choosing a microscopic arrow of time.

The theorem is dynamical with initialized, time-localized wave packets,
not a stationary-state constraint. The [parallel closed-clock result
at afe2cad](https://github.com/wilcompute/W33-Theory/blob/afe2cadf0/analysis/TOE_20261204_DEEP_NATIVE_UPDATE_CONSTRAINTS.md)
still holds: T|Psi>=|Psi> would force Fix(W), or require an extra compensating
reference. This packet uses multiple clock momenta in all charge sectors;
it neither belongs to nor repairs that stationary sector.

## Interval-certified ready window and reset

For L=64 the code replay finds a finite envelope on a 144-site ring
with a 48-site initial packet and 16-site margins on each side. Choose
JT=72. Independent interval sine calculations with the saved
integer-amplitude envelope and normalized qutrit sector eigenphases
0, +/-2pi/3 give the following worst-case bounds for **all logical inputs**:

| At one winding | Interval-certified bound |
|---|---:|
| Clock in the whole 80-site ready strip | probability > .99996 |
| Clock returned to exactly its initial prepared state | probability > .99907 |
| Joint squared error vs. initial packet and gate W | < .000926 |
| Initial clock energy second moment in J^2 | < .01927 |

The third line controls the full joint pure state and references;
it yields trace distance (half trace norm) <= sqrt(.000926), also after
discarding the clock. Being in the ready strip is a different observable
from exact packet reset: readiness can be higher than return overlap.
A postselection on the ready strip or exact initial state does **not**
make the logical channel exactly W in this closed ring; direction
and winding errors can leave small sector-dependent interference.

For each integer JT=64,...,80, the outside probability is interval
certified < .00019. For any real time between them, the norm of
the outside component increases by at most delta(JT)*sqrt(.01927),
by the energy second moment and unitary evolution. The closest
sample is within .5, so the clock is ready with probability > .993079
throughout the **continuous 16/J timing window**. Only the center
bound certifies reset to the original packet with the stated accuracy.
In general a uniform hopping perturbation bounded by eta J per edge
changes the state by at most 2 eta JT in norm by Duhamel's formula,
not a claim of disorder immunity. Repeating r windings multiplies
the vector error by at most r by telescoping the one-winding comparison
on the reset subspace. Reversible here refers to unitary evolution
and approximate reuse, not a self-triggered stationary controller.

The packet search at fixed width uses the maximum of the squared
errors for the three W charge sectors. Restrict each error form to
the input support. A mixture of the zero-charge form and the average
of the +/- forms gives a numerical minimum-eigenvalue lower bound;
the opposite forms have equal expectation on real envelopes. A
selected real eigenvector balances the active quadratic forms,
including a rotation within a degenerate minimum eigenspace when
necessary. The replay logs matching lower and upper estimates to
1e-7 across all 14 width/margin cases. This is numerical evidence
for fixed-time/support optimality, not an interval-certified optimization.
The exported interval certificates depend only on the concrete
integer amplitudes, not on any optimization claim.

## Why there is no indefinitely stable passive latch

For a closed finite unitary, if a ready subspace is invariant for
all later times, unitary evolution maps it onto itself (injectivity
and equal finite dimension). Its orthogonal complement is also
invariant, so a state initially in that complement cannot arrive
in ready. Even requiring irreversible capture from a particular
state in the limit does not evade recurrence: a finite discrete
energy spectrum has evolution arbitrarily close to its initial
unitary at arbitrarily large times, by simultaneous approximation
of its eigenphases. This construction therefore provides a finite
high-probability ready window and near reset, not a passive absorbing
receiver. A supplied physical clock path, prepared packet and timed
readout remain; no intrinsic metric, autonomous time, or TOE limit
is derived.

Run in this directory:
`python reversible_ring.py` (NumPy/SciPy), then
`python certify_ring.py` and `python certify_window.py` (mpmath
interval evaluations using the frozen `results.json`).
