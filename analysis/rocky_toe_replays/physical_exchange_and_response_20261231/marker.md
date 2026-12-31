# Replace a 33-body autonomous marker by a 2-body verified discrete schedule

## Scope

Life's preceding `control` packet established a minimum weight of 33 for the exact, *single-block, syndrome-preserving autonomous* septit error-transparent generator of one midpoint marker. Here the tradeoff is to supply an additional encoded data register and an encoded Bell resource, and implement an online discrete circuit whose largest gate touches two physical septits. This is an alternative resource architecture, not a counterexample to the earlier Hamiltonian theorem. The use of transversal gates and teleportation for fault containment is established (Gottesman [A Theory of Fault-Tolerant Quantum Computation](https://arxiv.org/abs/quant-ph/9702029), [Teleportation-based Fault-tolerant Quantum Computation in Multi-qubit Large Block Codes](https://arxiv.org/abs/1504.03913)). The native code, midpoint, circuit and weighted fault census are this packet's contributions.

## 1. Code and schedule

Reconstruct the exact 49-address self-orthogonal row space G (rank 7) from the complementary quartics and the prior 14-coordinate completion. For the Heawood edge (3,9), the midpoint vector r has entries +1 on the two endpoints and -2 on the midpoint; z=-r modulo 7. Then G r=G z=0, z.r=1. The 35 logical septits include this canonical X(r),Z(z) pair. Let C(r) denote its logical computational labels, holding all other logical labels fixed. Use four [[49,35,3]]_7 blocks A (data), M (marker), B,C (preverified encoded Bell halves, maximally entangled across all 35 modes). M starts in the logical zero computational word. A can optionally use the logical ±1 levels of the chosen marker coordinate as a binary embedding; this does **not** identify fields F2 and F7 or provide an optical encoding isometry.

Define S by 49 pairwise site-matched physical SUMs A→M. SUM(a,b)=(a,a+b); because G is a linear space, the map on the pair of stabilizer words is a permutation, and S implements the full logical transversal SUM across the two codes. Perform

    S ; Z_M(z) ; S†.

Z_M(z) is the three onsite septit phases of the midpoint. On arbitrary joint logical basis states the exact operator is Z_A(z) Z_M(z), and the marker returns to zero. On A's embedded ±1 basis the phase is diag(exp(2πi/7),exp(-2πi/7)). It is a septit Pauli, non-Clifford only on the supplied binary embedding. In fact direct Z_A(z) suffices if a marker excursion is unnecessary; the explicit excursion is included to replace the previous read/phase/unread mechanism. No claim of binary universal control, protected basis change to arbitrary Pauli axes or a physical optical–septit conversion is made.

Every partial noiseless gate sequence, including a local continuous interpolation of any individual two-body gate, factors by physical address column. Both encoded blocks initially correct the erasure of any two columns. Since each erased region is whole-column, the gate conjugates its operator algebra into itself. Hence **the moving encoding retains correction of any two whole columns, at every intermediate stage**, with recovery adapted to the current schedule. All 1,226 sets of zero, one or two columns pass the exact KL rank test. No subset of ≤2 whole columns can learn the encoded ± branch during the marker excursion. This is unlike a shared unencoded binary control that writes into one marker share at a time.

## 2. Teleportation closes online single faults

Discard M only after uncompute. Teleport A into C with a transversal Bell measurement on A and B: inverse SUM (49 gates), inverse Fourier on A (49 gates), computational readout of both blocks (98 sites). The ideal measured words u,v belong to G-perp since their parity checks correspond to commuting products of the input stabilizers and Bell-pair stabilizers. The output Pauli frame is physically X(v) Z(-u) up to phase; on the 35 encoded coordinates choose decoded frame Z(u) X(-v). The verifier checks the ordinary septit Bell map at all 49 logical outcomes (residual 7.01e-17); the same calculation applies to 35 modes by the CSS factorization. Physical frame operations can be tracked classically, not executed as extra faulty gates.

Fault model: initial A,M and the encoded Bell resource are ideal or have independently verified preparation outside the model. At each of the supplied 98 read/unread SUM, 3 marker phase, 49 Bell SUM and 49 Fourier locations, a nonidentity one- or two-septit Pauli can occur immediately after the gate. Each of the 98 destructive measurement locations can report any nonzero additive outcome error. All faults are confined to the corresponding address column. No idle or output-storage errors, correlated errors across a nominal two-site gate's column, faulty offline resource preparation, or faulty classical postprocessing are included. An arbitrary error at a single gate location on that gate's support can be expanded in the same Paulis; this suffices for the one-fault correction claim. Arbitrary-time continuous errors across many interacting columns are not the model.

Propagate all fault Paulis through the remaining local Clifford blocks. They change the two Bell words by a pair (delta_u,delta_v) supported on one column. Each nonzero single-column scalar error has a unique 7-trit syndrome: all 294 nonzero scalars times columns distinct. Thus correct each word by its exact single-column syndrome, then apply the cleaned Pauli frame. Every one of **355,884** online single-fault assignments is corrected. Strict postselection instead rejects 348,516 of those assignments and accepts the others, all correct. Pauli errors on B before measurement have the same propagation treatment; output C storage is deliberately outside this census. This avoids pretending that ideal teleportation resources are costless.

## 3. Two and three circuit faults

For strict acceptance require G delta_u=G delta_v=0. Two distinct columns of G are always independent; at two different locations in one column, only exact net cancellation can be accepted. The single-location kernel is counted explicitly, not assumed empty. For all unordered pairs of distinct physical circuit locations and their assigned nonidentity fault types:

* 62,903,289,060 assignments;
* 44,325,438 accepted, **all correct**;
* of these, 17,735,730 accepted assignments are same-column cancellation/zero-outcome cases.

This does not say that deterministic minimum-distance correction handles two faults. Indeed, take two components of the midpoint r; their joint syndrome equals that of minus the third component. A decoder guessing a single error would introduce the third and yield a nontrivial logical Pauli. Strict postselection detects this syndrome instead.

For three distinct columns, the only nonzero accepted change is a linear dependence of their G columns. There are exactly **42** such triples; each has the 48 possible nonzero two-component Pauli coefficients multiplying its unique relation. Exhaustive enumeration of all 823,543 stabilizer words gives minimum nonzero stabilizer weight 26, so any accepted nonzero weight-three change is logically nontrivial somewhere. Weighted by exact gate fault multiplicities:

* distinct-column triple assignments: 7,058,639,570,130,432;
* accepted: 69,205,063,644;
* logically malignant across any of the 35 output coordinates: 6,566,462,028;
* malignant on the selected midpoint coordinate: 945,104,148.

A specific accepted witness is the midpoint's three nonzero components inserted as Z faults on A after the Bell inverse SUM and before inverse Fourier; the resulting shifted u word has zero syndrome, while the teleported state has a logical phase error. The selected-coordinate tally tests the pairing of each relation with r and z, not merely the full logical criterion. The pair and triple counts are compressed exact integer censuses, not a physical probability or an experimental threshold. Same-column triple patterns were not included in the stated distinct-column total.

## 4. Mathematical tradeoff

The four-block online construction uses 196 physical septits plus supplied offline verification; all gates at most two-body. It trades time, extra encoded capacity, classical syndrome information and teleportation for the exact single-block 33-body autonomous generator. The latter integrates an unknown fault at every instant without decoding; this schedule corrects faults at discrete final readout and has a moving protected encoding. The two claims are not interchangeable. The protected binary↔septit interface and verified Bell preparation under circuit faults remain necessary for a protected optical system. Also, direct physical Z phase on the data code removes the ancillary marker if no marker dynamics is desired. The truly new target for this architecture is a native controllable interaction implementing the hybrid encoder, rather than trying to optimize a 33-body pulse.

Replay: `python marker.py > marker.json` (NumPy only). All counts and rational finite-field identities are exact; the 49 logical teleportation residual is floating-point.
