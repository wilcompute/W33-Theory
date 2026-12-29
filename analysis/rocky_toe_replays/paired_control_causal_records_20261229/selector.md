# A controlled loophole to the shared-origin quiet-selector obstruction

The quiet.md finite-range positive FF obstruction holds when each
site's only context is its 27-dimensional mixed carrier, with a
common rank-three subspace and no additional context label. Add
one explicit four-state context at each site, with the local
positive energy Delta (I-P_l) conditioned on context l, and a
nearest-neighbor penalty K for unequal adjacent context labels.

This commuting FF parent has ground dimension exactly 4*9^N,
with uniform context across a connected ring and all full
rank-nine words in that chosen context. The gap is bounded below
by min(Delta,K) for a fixed positive penalty; independent integer
transfer traces through N=8 confirm the count excluding the
spectator qutrit factor. The state of the additional context
register has removed the shared-origin ambiguity; it is not
selected by the bare cubic Hamiltonian. This is the cost of the
loophole, not a refutation of the no-go.

For each context choose a character permutation W_l sending
the reference code to that context, including its common
grade. Dress the local context shift by W_{l+1} W_l^dagger.
The complete controlled gauge conjugation makes this model
a tensor product of the supplied context Potts Hamiltonian and
the fixed reference code parent (add the conjugate-dressed
transverse context terms if desired). Any time evolution of
the context Hamiltonian is then coherent without leakage
from the moving code; every logical data operation in the
reference code can be dressed in the same fashion. The physical
context can order or tunnel without destroying the encoded word,
but the law explicitly includes the extra independent context
and the gauge transport. The coupling and symmetry-breaking
mechanism have not been derived. No finite-temperature
long-range order, gap for arbitrary transverse field, or
fault-tolerance claim. The example gives a constructive
comparison targeted to the no-go, and explains how much
additional structure it asks of a local physical model.

Replay python selector.py, exact integer transfer trace and
character permutation checks (NumPy for object matrices).
