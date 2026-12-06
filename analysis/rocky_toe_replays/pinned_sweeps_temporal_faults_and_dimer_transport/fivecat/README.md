# Five verified parities remove the readout-only limit, not the two-fault limit

This continues the [actual weight-eight quadric gate](https://github.com/wilcompute/W33-Theory/blob/ad1e1a5a091555846bfc52b2e4e6e9124899562e/analysis/rocky_toe_replays/dynamical_links_checked_gates_and_weak_comb/parity_full/README.md). Replace three correlated eight-rail cat blocks with five and place a checked weight-40 matching-star monitor after each of the first four sweeps. Keep the three actual terminal matching-star checks, which intersect exactly in the eight target carriers. Use their AND to decide whether to apply the four historical signs, then majority over five outcomes. The logical phase resource is the same Shor-style repetition construction extended to five blocks. This is for the X-polarized physical geometry; its Pauli-dual counterpart follows in the ideal Clifford model.

## Full replay counts

- The separate five-cat verified resource factory has 40 rails, 40 independent stabilizer checks and 1,096 modeled locations. Of 8,820 one-location fault assignments, 7,385 reject, 919 pass exactly clean modulo resource stabilizers, and 516 pass equivalent to one rail Pauli. All 120 possible input rail Paulis were checked in the online model separately.
- Online model: 2,292 gate, preparation and destructive readout locations with 19,358 nonidentity fault assignments. All 9,313 accepted one-location trials gave a right frame and at most one residual data-site Pauli. All 390 incoming single-site data Pauli trials with otherwise clean gates also passed.
- All 780 pairs of pure resource-cat X-basis readout bit flips were corrected. In contrast, of 187,235,128 distinct-location two-fault assignments, 143,864,917 reject and 43,370,211 pass verification; 1,190,400 passes choose a wrong logical frame, including 428,160 with residual of weight at most one modulo the monitored stabilizers. The pair census excludes the separate phase-resource factory and unmodeled idle/leakage faults, and does not weight by any hardware probabilities.
- One incoming error plus one circuit fault: 7,549,620 assignments, 3,917,550 reject, 3,632,070 accept, and 138,496 accepted cases choose the wrong frame. This is not a distance or threshold for a hardware architecture.

## A hidden temporal hook

A data-only Z immediately after its target rail is coupled to the first cat, followed by another Z on the same rail just after that rail couples to the fourth cat, cancels on the final data. The cat parity flips are exactly sweeps 2, 3 and 4; all terminal checks see the clean output and disable feed-forward. Thus majority of five fails with no data error and no flag. Increasing the number of blocks while reusing the same terminal condition does not fix this mechanism: a pair of data flips can enclose a majority of all sweeps.

## The complete existing raw record has a two-fault ambiguity

The replay checks two accepted histories at exact schedule locations (zero-based):
- **Target history:** Z on cat plus data immediately after CNOT 0, and Z on that same data rail after CNOT 1328. The first coupling fault flips the parity of its own cat; the data phase also flips the next four. At the second fault the data phase cancels. Relative parity mask is 11111.
- **Spectator history:** Z on monitor control plus spectator data immediately after CNOT 254, and Z on that same spectator after CNOT 1250. The spectator is supported in the intermediate monitor but outside the target. Four monitor signs again flip, but none of the target cat parities do. The second fault again cancels the phase. Relative parity mask is 00000.

Both have zero verifier flags, four negative intermediate monitor outcomes, a zero terminal sign pattern and zero output data Pauli. Taking opposite ideal cat branches gives the same actual parity record and demands opposite Pauli-frame corrections. This remains true for raw physical X readout strings. Each ideal cat Kraus amplitude depends only on the parity of its rail outcomes, so every string of any allowed parity has nonzero support. Conditional on the stabilizer sign being measured, every checked-meter X string of that parity is likewise allowed; verification flags are fixed in these two histories. Thus their full raw record supports coincide after choosing opposite ideal cat branches. A post-gadget stabilizer syndrome is also identical since both residuals are zero. No record-only decoder can guarantee correction of both histories with this schedule. Additional intermediate information distinguishing target from spectator faults can escape the obstruction.

## Reproduction

Run `node resource.js` and `node replay.js`. Symplectic Pauli propagation retains all individual verifier flags until combining both profiles, so equal flags can cancel (an early reject would incorrectly miss those cases). The exact pair census sums multiplicities by identical flag word and identical relative parity/data signature; it subtracts assignments from one physical location. Output errors counted above weight one are not necessarily logically uncorrectable in the distance-eight code, so the wrong-frame count is separate. The monitor schedules and classical decisions are supplied; arbitrary correlated readout, idle, leakage, noisy recovery outside the gate and hardware thresholds are not proven.

