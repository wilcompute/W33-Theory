# Fault-tested timing-check extraction for guarded Heawood SUM

The previous timing decoder resolved 52 ambiguity bins, assuming ideal checkpoint measurements. Here each checkpoint Z parity is extracted by a verified qutrit Fourier cat. The stage-end syndrome remains ideal. The 24-reversal guarded SUM carrier transport still uses the 30,296 gauge-preserving carrier-fault locations established by the earlier certificate. Checkpoint extraction itself can tolerate even unrestricted two-register Pauli faults in this model.

| Plan | Checkpoints | Z reads | Max support | Accepted gauge-preserving extraction faults | Accepted unrestricted extraction faults | Joint decoder conflicts |
|---|---:|---:|---:|---:|---:|---:|
| Coordinate flags | 9 | 12 | 10 | 5,408 | 12,392 | 0 |
| Product flags | 9 | 9 | 15 | 5,022 | 11,502 | 0 |

In the 12-read plan there were 7,576 prep faults, 14,450 verification faults, 7,760 transversal contact faults and 194 readout corruptions. Of these, 6,414 prep and 11,174 verification faults reject offline and never touch the logical register. Thus 12,392 passed faults were replayed with the same syndrome+timing decoder used for the 30,296 transport cases. These are fault locations and Pauli assignments, not probabilities or unique physical error profiles.

## Exact extraction circuit

For a weighted Z parity on n registers, prepare n-1 qutrits in |+> and the root in |0>; use the first n-1 as controls for negative SUMs into the root. The resulting uniform cat superposes all n-tuples whose sum is zero. Verify n-1 commuting X checks X_i X_root^-1 using independent |+> control ancillas and X measurements. Verify offline and discard on any nonzero digit. Then apply each weighted SUM from its data qutrit to its corresponding cat target. Measure the cat members individually in Z and retain only their sum. Conditional on a fixed data-basis tuple, the raw outcomes are uniform on the fiber labeled by the desired parity. They distinguish neither the individual input digits nor logical superpositions within the same fiber. The circuit measures exactly one Z stabilizer.

Preparation root Z hooks would propagate to many targets without verification. A root Z after the middle prep gate produces a hook of weight floor(n/2) even after allowing multiplication by powers of the measured stabilizer. The verifier explicitly constructs that control. In the verified circuit any preparation Z pattern that passes must be constant across the cat. Its back-propagated data action is a power of the measured stabilizer, harmless here. A fault in one verification gate, including a Pauli on both root and control, can introduce Z on at most one cat member, since verification ancillas are controls and their Z cannot fan out to cat targets. Such a fault can also corrupt the timing digit through X propagation, and the verifier keeps this correlation. Every post-contact two-qutrit Pauli on the data-cat pair is tested. Cat Z after its only data contact cannot spread. Single corrupted final cat digit is tested on every cat register.

Under the single-fault assumption rejection is safe: the discarded cat never touches the data, and the retry uses a fresh cat, with the sole fault already spent. For an accepted event the complete checkpoint record is combined with ideal outgoing X and Z syndrome and exhaustively mapped to the outgoing stabilizer coset. The record includes pre- and post-fault observational ordering; no perfect intermediate data recovery is assumed.

## Scope

This is a serial Clifford/Pauli fault-location certificate with two-qudit SUMs, not a threshold. It does not include idle faults, leakage, preparation rejection likelihoods at finite error rate, faulty stage-end extraction, or unrestricted carrier transport faults. Ancilla layout and nearest-neighbor routing remain uncompiled: the off-data verification star uses links that would have to be routed or supplied by hardware. The complete timing measurement commutes with the checkpoint Gauss checks; its individual gates need not commute with the bare data Gauss operators, as the ancillas temporarily share that action. A strictly native gauge-preserving local layout remains open.

## Replay

```sh
node timing_extract.js cert.json --extract
node timing_extract.js cert.json --extract --mixflags
ALL_EXTRACT=1 node timing_extract.js cert.json --extract
ALL_EXTRACT=1 node timing_extract.js cert.json --extract --mixflags
sha256sum -c SHA256SUMS
```
