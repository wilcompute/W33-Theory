# Cut the temporal-guard overhead without reopening the phase alias

The prior 29-output factory schedule used two 13-star mid-sequence guards and two terminal 25-star separation rounds, for 988 added measured support. This replay certifies that one terminal 25-star round already suffices (51 guards, support 663), and then reduces the schedule to **33 added weight-13 point-star checks, support 429**. That is a 56.58% reduction in added support. The original 29 readouts remain unchanged.

The ordered star lists (same zero-based PG(3,3) point enumeration as the previous replay) are:

| After this many original checks | Point-star order |
| --- | --- |
| 13 | 39, 32, 4, 35 |
| 24 | 1, 26, 22, 37, 7, 16, 13, 25, 31, 28, 34, 19, 10 |
| 29 | 23, 5, 9, 16, 2, 20, 25, 4, 0, 34, 29, 38, 24, 8, 15, 33 |

The last round need not separate every possible pair of carriers in isolation: only harmful histories must be separated by the *whole* ordered schedule. We minimized by checking exact phase-history signatures after delete/shuffle/reinsert moves, using only native weight-13 stars. Removing any one of these 33 checks while preserving all other locations and order reopens a bad signature. That is deletion-minimal, not globally optimal.

## Independent replay

Run `python guard_replay.py REPO_ROOT`. The effect of each event is recorded as a baseline mask, added-guard mask, and residual carrier (or no carrier). Traverse backward for each carrier; an idle injects a phase from a cut, while a coupling permits phase insertion either with or without an immediate parity flip. Pure cat/readout events give one check bit. Two events can be accepted only if their added masks coincide. Iterate those bins, collect XORs of their baseline masks, and compare them with native odd single-burst masks and pairwise even/odd XORs. Weight classes 0/1/2 come from symmetric difference of the residual carrier labels. Including all algebraically possible pairs of effects is conservative for rejection; some overlaps might collapse to fewer physical locations. The six prior zero-residual native aliases are among the baseline failures; the optimized program has no matches for any tested inherited odd single or distinct pair in any residual class.

## Reset counterexample survives

If a measured-X outcome is used to reset the cat root, the same classical bit fault flips both this outcome and the root phase of the next readout. Inserting this correlated two-bit *single event* into the census reopens one single-burst and 285 distinct-pair candidates with zero residual. The explicit single witness is inherited quadric 3186, whose odd syndrome equals checks 2, 3 and 12 (zero-based): an X-readout fault at 2 propagates the wrong phase to 3, and a pure outcome flip at 12 erases the rest. The shortened checks still leave 2 and 3 adjacent.

An independent reinitialization uses Z measurement, conditional X, then H. Ideal Z projection erases the previous X sign even if its record was wrong. An isolated wrong Z reset bit changes only the next cat's X sign, so it is covered by a pure next-readout parity fault in this phase model. This is not a certificate for arbitrary reset circuits: a reset device fault that creates an X component can propagate through fanout, and leakage is not Pauli noise. For fresh cats and fixed CSS CNOT/X-measurement schedules, a mixed Pauli's Z component evolves independently and is subjected to the same phase screen; its X damage and any X-dependent verification/feedforward still need a circuit-level audit. The result certifies neither an arbitrary mixed-Pauli factory nor a threshold.

Literature comparator: [Chamberland and Beverland, *Flag fault-tolerant error correction with arbitrary distance codes*](https://quantum-journal.org/papers/q-2018-02-08-53/) distinguishes flags that certify error spread from the syndrome information needed for correction. Here the newly added native stars provide extra *temporal discrimination*, not full spread control.
