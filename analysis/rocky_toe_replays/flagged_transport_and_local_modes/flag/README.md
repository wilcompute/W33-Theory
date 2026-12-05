# Buffered prewrite flags for the 24-reversal Heawood guarded SUM

## Reproduce

From the repository root, run:

    node analysis/rocky_toe_replays/<this-packet>/flag/check_flags.js data/toe_20261204_heawood_guarded_SUM_exact.json

Set the script path below to this packet’s repository folder. The certificate is pinned to commit `d0eb252478ecc79d588fd8f7771b8927eb35e405`. The previous post-gate qutrit X-shift audit is in commit `5145cd04e371971f1fd80e35fa953fc854ffccd1`, under `analysis/rocky_toe_replays/guarded_sum_and_dart_oscillators/guarded_sum_fault_audit.md`. This replay reconstructs the Heawood circuit from that exact certificate and checks the active basis through every original stage.

## Flag circuit and result

A same-genus transvection computes a linear form (l(x)) into neutral scratch (s), applies one or two writes jointly realizing (xmapsto x+u l(x)) with (l(u)=0), then uncomputes (s). On only the nine collision-bearing stages, the new circuit is:
1. Compute (l(x)) into (s), then independently into an extra scratch (b).
2. Add (s) and subtract (b) into fresh flag (f), then perform the original writes.
3. Uncompute (s) and then (b) with the same reversed coefficient signs as their respective computations.

The flag is ideally zero and the buffers disentangle: (l(x+u l(x))=l(x)). Verified on all 23 computational coordinate vectors (21 data and two reservoirs) of the augmented clean input. By linearity this gives the same ideal unitary action on the supported clean subspace, not a measurement of the logical state.

| Fault pool | Nonidentity X faults | Ambiguous ideal checkpoint bins | Silent harmful |
|---|---:|---:|---:|
| Original physical circuit | 3,864 | 52 | 0 |
| Augmented circuit, fault locations restricted to original gates | 3,864 | 0 | 0 |
| Augmented circuit, all original and added gates faultable | 5,384 | 30 | 0 |

Each single post-gate X-pair on a qutrit SUM's two operands was independently injected and propagated to that stage's ideal checkpoint. An ambiguous bin consists of one measured syndrome with multiple distinct residual X classes modulo the original vertex shifts (and with ancillary shifts appended). A single noiseless stage decoder is therefore possible for the original-gate-only fault pool, but not for all gates in the augmented circuit. The nine remaining counts in stage order 2, 4, 6, 10, 13, 17, 19, 21, 23 are 6, 2, 4, 2, 2, 2, 4, 2, 6. Checking 60 paired-prefix timing/order schedules per stage did not lower that per-stage floor; this is not a universal flag no-go.

At stage 2 the remaining syndrome `0102000000000000` is shared by a unit link-16 shift on an added (16	o b) uncompute and a correlated $(1,2)$ X-shift on an original (14	o s) compute. Their endpoint gauge quotients are `00001000000000000` and `11201022000000000`. A flag design can resolve the old ambiguity and still introduce a new one from its own data contacts. This is a separate issue from stage-boundary code distance.

No claim is made about phase faults, preparation, destructive measurement, syndrome extraction, individual Gauss invariance of the inherited SUM decomposition, or threshold fault tolerance.

## Endpoint-only alternative for X faults

A larger constructive control avoids all intermediate checkpoints. Repeat each of the 24 computational labels in three physical rails (72 qutrits), and execute the original 483 SUMs separately on each rail. A single two-register X fault then stays in one rail through all 24 topology stages. The endpoint applies the reversible qutrit-label permutation
$$
D(a,b,c)=(\operatorname{maj}_*(a,b,c),b-a,c-a),
\quad \operatorname{maj}_*(a,b,c)=b\text{ if }b=c\text{ and }a\text{ otherwise}.
$$
The differences determine which input the chosen value came from, so this is a coherent permutation, not a measurement of the data. All 27 input triples, including all-distinct choices, have unique outputs. Its syndrome is independent of the clean data, and it is equivariant under simultaneous shifts of all three rails. The checker enumerates 11,592 X faults at all 1,449 physical SUM locations, with zero logical mismatches and all faults leaving a nontrivial endpoint syndrome. Faults reached up to 14 registers despite staying in one rail. Only the preparation/decoding interfaces are ideal here. A phase on one repetition rail directly phases the encoded data, and the construction does not repair the inherited per-SUM gauge issue. It is an X-only overhead upper bound for this transport, not a protected arbitrary-Pauli processor.
