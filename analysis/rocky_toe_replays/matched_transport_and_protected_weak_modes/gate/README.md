# Incoming errors and double faults in the noisy-checked weight-eight pulse

This is an exact fault census on the prior verified-cat, five-monitor native weight-eight Clifford gate (at master ad1e1a5). It extends the prior guarantee for clean data and one modeled fault. Use the same Pauli/readout fault model, operated schedule, finite PG(3,3) geometry, classical majority and monitor feed-forward. We count equally weighted Pauli assignments, not calibrated physical fault probabilities. Faults in the separate three-cat resource factory, circuit idles, leakage, and arbitrary errors in classical processing are not included in the new two-location ensemble. The 1,628-location comparator does include preparation and verification of all five measurement meters.

## Incoming error and a hidden logical failure

Every one of the 390 single-site incoming Paulis alone (three choices, 130 data carriers) leaves the correct logical frame and a data Pauli of weight at most one modulo the three measured stabilizers. But among all 5,364,060 combinations of one incoming Pauli and one of the 13,754 single-location schedule faults, 2,798,250 are rejected and 2,565,810 accepted. Among the accepted records, 124,160 select the wrong logical frame. 47,872 of those still leave output residual weight at most one before the wrong frame is applied: output-error correctability alone misses these.

Explicit witness: incoming data Z on target line 0; X after reset of the root rail of the first inter-sweep monitor cat (schedule location 16, wire 154 in the replay). Relative cat bits are (1,1,1), first-monitor bit changes from one to zero, second-monitor and all three terminal bits equal one. The adjusted majority takes the wrong branch while the data residual is only the original Z. The wrong logical Pauli cannot be repaired by ordinary stabilizer syndrome on the output.

## Clean-input double-fault obstruction

Two readout bit flips on different resource cat blocks, with no data Pauli at all, can choose the wrong logical frame. All monitor flags and signs are unchanged in this witness, because a classical outcome flip does not act on data or other ancillas. Changing the decoder cannot guarantee both one and two arbitrary such readout faults in this specific three-cat protocol: an equal-three-bit ideal parity has both outcomes possible; reported (1,1,0) is compatible with ideal (0,0,0) plus two flips or ideal (1,1,1) plus one flip. Each raw within-cat bit pattern has support at fixed parity, so the same full bit string can occur in both alternatives. A larger or differently verified resource may escape this observation.

## Exact replay

The replay propagates each elementary Pauli through the complete Clifford schedule. For each one it stores the full verification-flag bit vector, all parity flips, and data Pauli. It does not early-stop on single-fault rejection, since two faults can cancel a verification flag. A two-event profile is bitwise XOR before applying nonlinear acceptance, terminal AND and majority. Output Pauli weight is tested modulo the three known monitor stabilizers only; an output counted above weight one is *not* necessarily logically uncorrectable in this distance-eight code. A wrong majority is reported separately. Run node replay.js; no third-party dependencies.

