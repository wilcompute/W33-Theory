# Faultable X-repetition interfaces for the guarded SUM

Run `python3 replay_rail_interfaces.py` (standard library; output matches
`results.json`). This extends the 483-SUM guarded Heawood transport and
its 1,449-gate three-rail replay in commit `92f881b`; the new verifier
enumerates interface truth tables, not the inherited geometry schedule.

## The bare interfaces fail

Encode an unknown bare qutrit with two ordinary SUMs,
`a→b` then `a→c`, with both targets zero. Inject both operands' X
shifts at each gate (eight patterns per gate) for every logical basis
value (three values). The first gate causes 18 wrong majority labels
and six *silent* logical failures out of 24 cases; the second causes
12 wrong labels and no silent failures. The silent witness is
`(X,X)` after the first SUM: it becomes `(X,X,X)` and leaves both
difference syndromes zero. This excludes that encoder as a protected
bare interface; it does not claim that an independently fault-tolerant
outer Heawood code cannot help.

There is a separate general obstruction to a *fault-free bare quantum
output* under the stipulated model. Put a single nontrivial X on the
output just after its final quantum contact. This commutes with every
later operation or flag read on the other registers, so conditioning on
their results cannot distinguish it. The output has changed for some
allowed inputs. This is not a no-go for encoded outputs, correction
after the chosen boundary, or destructive readout with redundancy.

## Two working boundaries

**Encoded in, destructive logical Z out.** Keep the quantum data encoded
at entry. The two reservoir coordinates and the scratch coordinate can
be known zero when that is the intended input, prepared independently
in each rail (18 nonidentity preparation-shift locations/patterns).
Do not fan them out from a common initialized target. Use the original
transversal schedule (11,592 post-SUM fault patterns, inherited
verifier), then measure each output rail separately in the computational
basis and take its trusted classical coordinatewise majority (144
nonidentity readout shifts). A single modeled X in any of these pools
affects only one rail, although transport can spread across coordinates
within that rail. For coherent superpositions and a reference, each
basis label still gives orthogonal physical measurement outcomes;
coarse graining by the correct majority implements the ideal logical Z
measurement on the transported register, with the same reference states
conditioned on the logical result. All three rails are consumed;
this is not a bare quantum decoder.

**Encoded in, encoded quantum out.** For a single coordinate, extract
the two differences `(b-a,c-a)` into fresh zero ancillas with two SUMs per
difference. Data are always controls, never targets. Repeat the full
pair three times, and, if a pair repeats and has a unique weight≤1
representative, apply that inverse shift *in the classical Pauli
frame*. Exhaustively check all 120 single faults in the gadget
(including parity-ancilla preparation, post-SUM two-operand X faults
and shifted measurements), for all three logical basis inputs. No check
record depends on the logical label; all 360 cases retain at most one
correctable rail X, so arbitrary superpositions stay coherent.
With no internal fault the gadget removes every single incoming rail X.
For 24 coordinates this adds 288 SUMs plus 144 ancilla preparations and
144 ancilla readouts; no faultable cross-rail correction gate is needed.

A one-round comparator with the equivalent single-syndrome frame update fails
18 of 120 basis–fault cases, showing that repeating full rounds matters.

Why the repetition rule works: with a clean input and one fault,
at most one rail is ever corrupted. At most one syndrome round is
contaminated, while other full rounds report the before- or after-fault
syndrome. Two equal rounds therefore specify one of those two states.
If there is no matching pair, leaving the estimated frame unchanged
still preserves the one-rail error bound. This recovers any coordinate
errors spread over a single rail by one transport fault, with a clean
endpoint gadget. It does **not** correct one incoming X and one internal X
simultaneously: the verifier exhibits a two-fault witness with reports
`(2,2),(0,2),(0,2)` and residual `(1,1,1)`.

These are single-fault X-only controls with reliable classical processing.
They do not establish full Pauli fault tolerance, hardware thresholds,
or individual Gauss invariance of the inherited SUMs or additional parity
checks. Any physical coherent correction, unverified arbitrary input
encoding, or later bare boundary requires its own fault audit.
