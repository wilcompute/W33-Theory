# Temporal syndrome closes the three-rail carrier's gauge-preserving ambiguity

Baseline: the 24-reversal guarded Heawood controlled-SUM certificate and its three-rail phase-carrier compiler (previous master 92f881b). Run:

```sh
node carrier_audit.js cert.json --temporal > temporal_replay.json
```

The baseline three-rail audit contains 128,648 unrestricted Pauli faults, including 30,296 gauge-preserving faults. Neither set has a silent harmful fault. The final stage syndromes alone have 52 ambiguous bins in the gauge-preserving subset (nine stages). One checkpoint at each of those stages, measuring 12 computational-basis Pauli checks in total, makes the gauge-preserving endpoint correction unique up to outgoing stabilizers. It does not claim such a decoder for unrestricted faults.

| Stage | Checkpoint (after gate) | Checks | Max weight |
|---:|---:|---:|---:|
|2|24|2|10|
|4|31|1|10|
|6|14|2|10|
|10|12|1|8|
|13|15|1|8|
|17|15|1|6|
|19|12|1|9|
|21|23|1|10|
|23|24|2|6|

## Why this works

Let S be an outgoing code stabilizer and F the ideal suffix mapping the chosen checkpoint to the end. At the checkpoint measure F⁻¹ S F. Before a fault has occurred this check always gives zero; after a fault, it gives that error's ultimate syndrome coordinate. These checks commute and do not read logical information in an ideal stabilizer measurement. All twelve selected operators are Z-type; the verifier propagates their coefficients backwards and checks commutation with the instantaneous Gauss generators.

For two faults with the same final syndrome but inequivalent outgoing quotients, a checkpoint is informative if and only if its position lies in the integer interval from the earlier location to one before the later. An interval with no allowable position would imply same-gate ambiguity; the enumeration finds none. All problematic intervals admit a point in each affected stage. Greedy earliest-right-end interval stabbing is exactly minimal in the class of transported checks, using one point per affected stage. At the chosen point exact coordinate hitting finds one or two existing outgoing syndrome coordinates that collectively distinguish all its relevant pairs. This coordinate claim does not assert minimality over arbitrary stabilizer products, adaptive observers or a different transport circuit.

The verifier builds the map of complete recorded syndromes to outgoing stabilizer cosets, asserts zero conflicts, and records the coefficient supports in the replay. It also exhausts the two wrong ternary values of each classical flag readout on a clean execution: with an otherwise ideal circuit the final syndrome is zero, so the decoder ignores these flags. A data fault plus a flag-readout error is two faults and is not covered.

## Limits

Final stabilizer extraction remains ideal. The weight-6–10 checkpoint measurements have not been implemented as bounded-support local extraction circuits. In particular, an extraction fault can corrupt data and readout together; the classical readout control does not cover correlated hooks or a faulty final readout. The next criterion is to compile the pulled-back checks as circuits and rerun the same coset decoder with extraction locations included. No new gravity or TOE dynamics is implied by this circuit result.

## Product flags: one ternary readout per affected stage

```sh
node carrier_audit.js cert.json --mixflags > mixed_replay.json
```

At each of the three two-check stages, the **sum of the two syndrome digits** is nonzero on every problematic error pair's common nonzero syndrome. Thus measuring the corresponding Pauli product replaces two checks by one (and still distinguishes pre- from post-checkpoint faults). Stages 2, 6 and 23 use products of outgoing syndrome coordinates (1,6), (0,5) and (2,6), respectively, zero-indexed. This is nine qutrit readouts in nine affected stages, each requiring at least one such readout under the transported-check model. The price is weight: those three operators have weights 14, 15 and 10, respectively, versus a maximum of 10 for the separate-coordinate plan. The mixed replay includes exact supports, all primitive fault replays and 18 explicit single classical corruption controls. The same extraction limitations apply.

The three checked-in JSON inputs/outputs use minimized whitespace; compare parsed JSON values to the replay.
