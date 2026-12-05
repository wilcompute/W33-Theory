# Flat-coupling gauge clock: fast clock packet and autonomous local latch

The [static compensated clock](../../pascal_erasures_and_protected_control/clock/README.md)
encoded the 64-update gauge-invariant logical route in a weighted clock path.
The same route can run with **one common hopping magnitude J**. Two different
ways of delivering a completed output avoid confusing state preparation,
operational timing and autonomous irreversibility:

| 64 logical updates | Clock sites | Input / readout | Result |
|---|---:|---|---|
| Uniform, closed | 79 | prepared 8-site packet / 8-site output window | capture 0.9965844586 at JT=42.75 |
| Uniform, closed | 87 | prepared 12-site packet / 12-site output window | capture 0.99998516025 at JT=45.08 |
| Uniform, local open-system latch | 65 + one sink | bare boundary site / absorbing done flag | eventual capture 1; mean JT=64.49806199 |
| Prior weighted, closed comparator | 65 | bare boundary site / opposite boundary site | perfect transfer at JT=51.04483874 |

Both finite closed probabilities are interval-enclosed in
`certified.json`, using exact integer-amplitude packets up to their common
normalization and rational dimensionless times. At any accepted output position
or sink state, **the completed logical unitary and reset compensators
are exact**. Output capture probability is independent of the input logical
state, including states entangled with a reference.

## Closed path and the compact-wavefront bound

Let F_j be the product of dressed check-preserving logical kicks completed
by clock position j. Extend the previous unitary history conjugation to
input/output leads by setting F_j=I on the entire input lead and F_j=W
on the entire output lead. It maps the clock in the joint enlarged Gauss
sector exactly to a free uniform path. All intermediate history slices
remain in the enlarged sector. Position in the output lead certifies
that W has been completed; nothing externally pulses the individual gates.

A uniform path with n sites embeds isometrically in the odd sector of
a periodic ring of 2(n+1) sites by mirror extension divided by sqrt(2).
Take n odd so the carrier k0=-pi/2 is an allowed ring momentum. Its
rightward dispersion is E(k0+q)=2 J sin q. At the time JT=m/2 and
integer shift m, compare actual evolution of the right-moving packet
with translating its envelope by m cells without changing the carrier.
The Fourier-multiplier difference is at most
m |q|^3/6, since |sin(q)-q|<=|q|^3/6. Also
|q| <= (pi/2)|1-exp(iq)| for q in [-pi,pi]. With the odd-image packet
included by triangle inequality and the isometric normalization, the
state-vector error is bounded by

    sqrt(2) (m/6) (pi/2)^3 ||D^3 f||_2

for normalized envelope f and D the first forward difference. If the
ideal translate lies completely on the output, the capture failure is
bounded by the square of this error. This does not assume infinite lead
length, absence of boundary reflection, or a continuum approximation.

For explicit compact packets use f proportional to the fourth convolution
power of a unit box of w sites. Its support is s=4w-3. Its third difference
before normalization is a disjoint sum of four shifted boxes with relative
coefficients 1,-3,3,-1, so its squared norm is 20w. The unnormalized
envelope has sum w^4, giving ||D^3 f||_2 <= sqrt(20w (4w-3))/w^4.
Choose two output/input leads of size s with n=2s+L-1 for even update
count L and shift m=s+L-1. An odd L can be made even by appending an
identity step. The lead widths therefore grow only as O(L^(1/3)) for a
fixed target loss upper bound, and JT=L/2+O(L^(1/3)). Explicitly at
L=262,144 and w=384, the rigorous loss upper bound is .00075503;
the independently replayed FFT loss is about 3.685e-8. The latter is
floating point, not an interval result. Time-window tests with a longer
output lead also distinguish hitting the lead from capturing and holding
indefinitely. The closed clock has no absorbing state.

The small-lead packets in the table were selected by singular-vector
optimization of the input-to-output submatrix of the exact sine-mode
propagator viewed numerically. The interval certificate verifies the
selected packets and times, not global optimality. Related use of
wave-packet transport in uniform graphs appears in
[Childs, Universal computation by quantum walk](https://arxiv.org/abs/0806.1972).
The absence of perfect end-to-end transfer on uniform paths of at least
four sites does not rule out these packets or this output observable;
see [Godsil, State transfer on graphs](https://doi.org/10.1016/J.DISC.2011.06.032).

## Local sink and exact mean absorption time

Suppose a supplied reservoir couples to just the final site through
the Lindblad jump sqrt(kappa)|done><n| with identity on the rest of
the physical register. There is no outgoing clock hopping from done.
This jump commutes with the static enlarged gauge checks. Extend the
history conjugation by the completed value W on done; the jump is
unchanged in the free clock frame. In one-excitation language this
is a local capture channel with a pointer, not a unitary sink on
an isolated finite clock. There is no amplitude dark state: an
undamped eigenvector must be zero at n, and the last row of the
path eigenvalue equation then forces n-1 zero, recursively all
sites. The finite transient generator is strictly stable; capture
eventually has probability one from any initial clock state.

In units J=1 let T be the adjacency matrix of a uniform path and P
the projector on its final site. The no-jump generator is
K=-iT-kappa P/2 and the mean detection time starting in psi is
<psi|X|psi>, where K^dag X+XK=-I. For i,j=1,...,n put
a=min(i,j), b=max(i,j). Define integer matrices

    A_ij = a (n+1-b) when i,j have equal parity, 0 otherwise
    B_ij = a (n-b)   when i,j have equal parity, 0 otherwise
    C_ij = a sgn(i-j) when they have unequal parity, 0 otherwise.

Then X=A/kappa + kappa B/4 + i C/2. Direct substitution, taking missing
boundary indices to be zero, gives [T,A]=0, [T,B]={P,C}, {P,B}=0,
and [T,C]+{P,A}=2I. The replay checks all four integer identities
independently, including for the 65-, 129-, and 257-site examples.
Restoring J, the endpoint |1> mean is

    tau = n/kappa + kappa (n-1)/(4 J^2),
    min J tau = sqrt(n(n-1)) at kappa/J=2 sqrt(n/(n-1)).

This linear mean does not imply immediate high-confidence completion.
At n=65 and mean-minimizing kappa, 90% completion first occurs in the
sampled numerical time grid at JT=97.5, 99% at 471.25. Late weakly
absorbed amplitudes are why the closed pre-shaped packet can be faster.
The two tests expose a genuine trade: buy time and precision with
state preparation and a timed measurement, or use a stationary local
latch and tolerate a tail. Neither derives the path, update order,
reservoir, or preferred geometry from the untouched incidence graph.
No continuum gravity or fault-tolerant hardware is inferred.

Replays:
`python uniform_clock.py` (NumPy/SciPy), `python certify_capture.py`
(mpmath interval arithmetic), `python sink_clock.py` (exact integer
identities and NumPy/SciPy survival controls).
