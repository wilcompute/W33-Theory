# Single-location Pauli faults in the charged-carrier Heawood readout

This replays the actual seven-hopping-layer schedules in [the preceding carrier construction](../../gauge_carriers_and_3d_membranes/README.md) at master `62b67a4fd3b949fb2879ca9368aaa4e621eb7151`. The two returning carriers have their own stationary reference qutrits; extraction is modeled as two separate root operations after the seven layers. Ancilla occupancy, geometry bit and schedule are fixed. A fault is an arbitrary nonidentity Pauli on all qutrits of **one** primitive after it acts: traversed link and moving carrier at a hop, or carrier, reference and neutral output at that lane's extraction. This includes correlated errors on that gate's support, not just single-register errors. It does not cover adversarial geometry or occupancy changes, the optional simultaneous two-lane root operation as one fault site, measurement faults, or a second fault.

## Exact propagation and checks

Use qutrit angle coordinates a, carrier frames m, reference frames r, and blank neutral output b. A signed hop adds ±a_e to m. An extraction acts by m′=r−b, r′=r, b′=b+m−r. Both are invertible linear permutations mod 3 and satisfy the staged gauge action by direct multiplication. For global coordinate map T, a Pauli X^x Z^z is propagated by T x and T^(-transpose) z. At injection, call the error gauge-preserving iff its Z exponent annihilates the vertex-wise angle-shift vectors including both mobile/reference charges at their current positions. This criterion applies to the represented Pauli subgroup; it is not a post-hoc test based on the output result.

Let W1,W2 be the two lost faces read by the tours and C the measured data face-check row span after the flip. Three terminal verification designs are compared:

1. **New faces and reset:** C, data vertex Gauss checks, carrier-reference Bell reset on each lane.
2. **Transcript consistency:** additionally check Z rows b_i−W_i(a), which do not measure the individual values. These stabilize the correct coherent readout of arbitrary enlarged-code input.
3. **Known-old birth:** assume both lost values were initially zero, as required for the old-code ground subspace. Check C, Gauss, both Bell resets, both b_i=0, and **one** extra data guard in span(W1,W2). Alternatively check all old faces and both known outputs. Here errors equivalent to old-face or known-output stabilizers are harmless, not falsely counted as logical failures.

A missed fault is counted as harmless only if its propagated Pauli is in the stabilizer of the **intended** output subspace, checked by exact mod-three row membership. In particular phases on b are not treated as harmless when b is a coherent unknown logical register.

## Exact results over all 224 births

Across 12 hops and two extractions per schedule, enumerate 541,184 nonidentity gate-position Paulis. Of these 129,920 are gauge-preserving and 411,264 violate the instantaneous gauge action. Every gauge-violating member is flagged already by the end Gauss/Bell tests. Among the gauge-preserving Paulis:

| Ideal checks | Hop faults missed, harmful | Extraction faults missed, harmful |
|---|---:|---:|
| New faces + reset | 10,752 | 32,256 |
| Plus transcript consistency | 1,344 | 8,064 |
| Known-old birth with one extra data guard | 0 | 0 |
| Known-old birth with all old faces | 0 | 0 |

There are 21,504 gauge-preserving hop faults and 108,416 gauge-preserving extraction faults. Under known-old verification, all nontrivial hop branches flag, and extraction has 96,768 flagged and 11,648 harmless. An unseen linear combination of Pauli branches at one fixed fault location in this tested model likewise acts as a scalar on the ideal postselected old-birth subspace, by linearity. This is not correction or a noise rate.

## Why the arbitrary-input misses are real

In the explicit mask-0, root-0 schedule, a shift of the first carrier after its first hop changes b1 alone while the carrier-reference reset remains perfect. Consistency catches it. But at precisely that gate, jointly shifting link 0 and the moving carrier by +1 gives the final data shift +1 on link 0 and transcript shifts (+1,−1), with every consistency/reset/new-face check satisfied. Link 0 is one of three edges where the individual lost-face incidences cancel in the merged face. Thus X_link0 is an allowed, nontrivial logical on the *new* data code: its lost-face values are nonzero. The outgoing error is exactly correct readout of a different, logically shifted input, which any verifier using only the final output code space must accept. Re-reading the final Wilson values cannot distinguish this from that valid input. The 1,344 silent hop branches have this type of undetected data shift.

A separate invisible extraction error is Z_b1. It commutes with computational-basis consistency yet acts on a superposition as the newly released logical phase Z_W1. Copying the transcript in the same basis does not verify its coherence. As a terminal-layer repair **after an ideal encode/write**, two neutral outputs can use the [[4,2,2]]_3 CSS block with X row (1,1,1,1) and Z row (1,−1,1,−1):
```
|b1,b2>_L = (1/sqrt(3)) sum_s |s, s+b1, s+b1+b2, s+b2>.
```
All 32 single-register nonidentity Paulis flag; a weight-two logical X gives distance exactly two. Output coding does not detect the earlier data-plus-transcript fault and does not ensure a fault-tolerant writer.

## Why one known-old guard is sufficient and its implementation cost

Exactly three edge columns are zero in *all* new face-check rows for every tested birth. On these edges the two lost Wilson values give three distinct projective nonzero signatures in F3². A nonzero linear functional has a one-dimensional kernel, so there is exactly one projective linear combination of W1,W2 whose kernel misses all three signatures. It detects an X shift on any of the erased columns. The new faces already detect a shift on every other column. Since a hop touches at most one link and this circuit never spreads X into another data edge, one ideal guard suffices in the tested single-location model. The known-zero outputs detect a false transcript; an output Z is harmless on a fixed zero. This does not work for unknown or arbitrary coherent new logical values, or for arbitrary multi-edge faults.

This unique guard has 11-edge support on every birth. The code verifies that its signed integer lift sums the two six-edge tours with the shared edge traversed twice in the same direction; signs of entire tours are chosen according to the combination. The concatenated closed traversal measures the guard with the same mobile carrier in 12 hops. Every single closed walk covering 11 nonzero coefficients on the bipartite Heawood graph needs at least 11 steps and has even length, hence 12 is minimal for this guard in that one-carrier walk model. The guard is not a local one-edge measurement or a seven-layer fault-tolerance theorem. Its own additional carrier circuit, final face-check instrumentation and state preparation were not fault-injected.

Replay:
```sh
OPENBLAS_NUM_THREADS=1 python fault_census.py ../../gauge_carriers_and_3d_membranes/heawood_carriers.py
```
`census.txt` records all subcounts and three explicit propagated witnesses.
