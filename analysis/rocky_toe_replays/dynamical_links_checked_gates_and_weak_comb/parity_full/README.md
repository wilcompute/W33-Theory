# Full noisy-check single-fault pulse on clean encoded input

This is an upgrade to the three-cat verified injection and two inter-sweep monitors in the accompanying parity packet (the first part of replay.js includes the same offline resource-preparation replay). It removes the ideal terminal data syndrome from the online circuit. There is **no ideal intermediate or final data correction inside this gadget**. The accepted output is the desired weight-eight logical quarter-turn up to at most one correctable physical Pauli. Single faults on clean encoded input only; not a two-fault or incoming-error guarantee and not yet a general extended-rectangle theorem.

## Terminal one-error relevance classifier

In the rank-one 2x2 quadric model in PG(3,3), label both factors with the same ordered four points of PG(1,3). For a permutation p of four labels let S_p be the product of the X point-star checks at the four matching points (u_i,v_{p(i)}). Every S_p includes the eight ruling lines. Exact replay constructs all 130 projective lines and verifies that the supports of the three weight-40 checks for p=[0,1,2,3], [0,1,3,2], [1,0,2,3] intersect **exactly** in the eight target carriers. The same construction transports along a projectivity; for pure-Z axes use the projective dual with the opposite Pauli polarization.

Use the diagonal matching check for the two inter-sweep monitors. After all three coupling sweeps, measure all three checks with fresh checked-cat circuits. If these terminal measurements are correct, their negative-sign bits have logical AND one precisely when the residual single data Pauli anticommutes with the desired Pauli P: it must have a Z component (for pure X) at a carrier in the intersection. Multiplying the error by any of the known monitor stabilizers does not change this anticommutation or the three readout values.

Set the relevance bit to that AND and, if it is one, XOR each inter-sweep sign bit into the next block's reported cat parity before the usual majority and Pauli-frame correction. If the sole fault occurs before the final checks, these checks read correctly and classify the one remaining data error. If the sole fault occurs during those final checks, both inter-sweep reports are zero because the prior encoded data and coupling gadget were fault free, so even a wrong AND cannot affect the majority. Any fault during one verified final check can leave at most one data Pauli modulo the known check stabilizers. The logical-frame update is classical tracking; it introduces no physical Pauli gate. All five meter cat verifications may physically be run offline before any coupling; their verification circuits commute with earlier data operations because the meter has not touched the data. Only the subsequent meter-data interaction and destructive outcome readout need the scheduled placement.

## Exact replay

- Offline three-cat resource: 5,046 faults as in parity packet; 4,215 reject and every accepted state differs from ideal by at most one rail Pauli up to the resource stabilizer.
- Following the resource preparation, the compiled schedule has 1,628 preparation/gate/readout locations, counting five checked measurement circuits and the three cat-data sweeps.
- 13,826 replay trials: 13,754 actual single-location Pauli/readout faults plus 72 allowed single-resource-rail representative errors. 7,175 flagged meter preparation failures (discarded offline), 6,651 accepted. Every accepted trial retains at most one data-qubit Pauli up to the three measured stabilizers and at most one adjusted cat parity error. There are 160 accepted trials for which omitting monitor feed-forward would give the incorrect majority.
- Includes physical X-basis and Z-basis outcome flips (not arbitrary correlated readout or leakage faults), no idles, fresh offline cats, and well-functioning ideal classical decoding; data starts in the code space. Not yet a threshold or fault-tolerant correction of arbitrary noisy input.

Run node replay.js. The exact JS body was executed successfully in V8. The first two subcensuses remain as controls. The final noisy-check schedule is the large monitorSchedule result.


