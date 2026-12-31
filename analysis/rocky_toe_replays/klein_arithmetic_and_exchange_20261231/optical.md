# Protected contextual optical processor: where the magic actually resides

## Context and scope

Previous Life investigations identified the 28 native Heawood three-path probes with perfect matchings of eight toroidal face systems; their 21 distinct quartic parity labels are the rank-seven winding (edge) partitions. All 105 perfect matchings organize as native antiflags (28), vertices (14), edges (21), and directed edges (42). The native matching signs admit 128 deterministic assignments; any one of the remaining 77 contexts creates a state-independent parity contradiction. The earlier packet (tetrahedral_winding_and_exchange_20261231 and majorana.py in the following optical packet) verifies these facts. This pass independently reconstructs all tori and native matching labels, constructs a fixed-angle gate/injection protocol, and identifies a serious moving-code protection obstruction.

State-independent contextuality is not magic for the binary stabilizer model, consistent with [Contextuality as a Resource for Models of Quantum Computation with Qubits, PRL 119, 120505](https://doi.org/10.1103/PhysRevLett.119.120505) and [Efficient Contextual Ontological Model of n-Qubit Stabilizer Quantum Mechanics, PRL 129, 130401](https://doi.org/10.1103/PhysRevLett.129.130401). Majorana contextual witnesses are established in [Irfan et al., PRA 101, 032106](https://doi.org/10.1103/PhysRevA.101.032106). Algebraic splitting of coprime dimension factors in finite Pauli/Clifford systems also has precedent; see [Structure of Clifford groups of composite finite quantum systems](https://doi.org/10.1088/1751-8121/aec0e2). Prior project Life L1620 provides the 28-bilinear-plus-quartic continuous Lie closure; the new results below are fixed-angle controllability and protected-marker fault analysis, not a claim of newly discovering spinor Clifford algebra or magic-state injection.

## 1. Contextuality cannot by itself supply non-Clifford control

On the fixed parity sector, all Majorana pair and quartic directions are binary Pauli operators. All joint perfect-matching projectors are stabilizer measurements. Ideal Pauli eigenstate preparation, Clifford operations, such measurements, feedforward and postselection therefore preserve the convex hull of stabilizer states on the encoded binary register. Even the 77 additional contextual measurements cannot generate magic from stabilizer inputs. The earlier state-independent contradiction witnesses noncontextuality, not non-stabilizerness.

There is another precise distinction: measuring two commuting bilinear parities and forgetting their individual outcomes does not equal measuring their quartic product alone. The former deletes inter-sector coherences. On this eight-dimensional sector, the channel entanglement fidelity to the identity is 1/4 for the four rank-two joint projectors, versus 1/2 for the two rank-four product projectors. Coherent read/unread is essential for a parity product phase gate, rather than irreversible joint parity measurement.

## 2. A genuine fixed-angle binary magic gate from ternary optical phase control

For Hermitian binary Pauli B, let P±=(I±B)/2. Use the previous coherent three-arm optical readout, equivalently controlled ternary shift

S_B=P+ tensor X_3 + P- tensor X_3^{-1}.

It sends |b>|0> to |b>|b mod 3>, where b=±1. Applying the ordinary **qutrit Pauli phase** Z_3 to the marker and uncomputing gives

S_B^dagger (I tensor Z_3) S_B = exp(2 pi i B/3) tensor Z_3.

For a marker initially |0> this is a deterministic return to |0>. The same construction on two commuting parity markers, with the ordinary qutrit Clifford controlled phase CZ_3, gives exp(2 pi i B C/3). Thus a binary quartic Majorana operation can arise from a ternary *Clifford* phase acting on coherent parity records.

This does not create magic for free. Consider the projective Pauli group of the binary and ternary systems, a product of a 2-primary and 3-primary elementary abelian group. Any automorphism preserves the order of elements, so a normalizing Clifford preserves each primary subgroup. The two generated full matrix algebras are consequently invariant, implying that the unitary Clifford factors into a binary and ternary Clifford, up to global phase. In particular it cannot entangle the species. S_B does. Its normalized Choi vector has two equal Schmidt coefficients 1/sqrt(2) across the species, so any product state (and any hybrid stabilizer state) has squared overlap at most 1/2. This bound is attained by either normalized branch of the Choi state: a computational-basis qubit pair and a Pauli-translated qutrit Bell pair. Therefore the exact stabilizer fidelity of this hybrid gate's Choi state is 1/2. The cross-dimensional parity-readout gate is itself a non-Clifford resource, supplied by the previous interaction model. The optical phase merely extracts useful binary control from it.

The output on binary |+> for B=Z has Bloch vector (-1/2,+sqrt(3)/2,0), stabilizer fidelity (2+sqrt(3))/4=0.933012701892, and violates the stabilizer octahedron |x|+|y|+|z|<=1. The resource remains outside the octahedron under depolarization rho -> (1-p)rho+p I/2 precisely when p<2-sqrt(3)=0.267949192431. This is a magic witness threshold, not a hardware distillation threshold.

## 3. The native 49 fixed order-three axes already give dense SU(8)

Native optical geometry supplies all 28 bilinears and 21 quartics. Let U_P=exp(2 pi i P/3) for each supplied axis. These gates have U_P^3=I. For any two anticommuting axes P,Q, restriction to their common Pauli SU(2) factors gives

tr_2(U_P U_Q)=2 cos^2(2 pi/3)=1/2.

An SU(2) finite-order element has eigenvalues roots of unity, whose sum is an algebraic integer. The rational noninteger 1/2 is not. Therefore their product has infinite order. A proper closed infinite subgroup of SU(2) is contained in a maximal torus normalizer: neither pair of nonparallel order-three rotations can lie in a common one (the torus-normalizer elements outside the torus have order four). Consequently the two rotations densely generate the corresponding Pauli SU(2), giving the continuous generator iP in the group closure. Every one of the 49 native axes has a native anticommuting partner. The verified binary label Lie closure of the bilateral set alone has dimension 28 (spin(8)); the full native set yields all 63 directions of su(8). Thus the actual fixed discrete rotations already densely generate SU(8), conditional on their supplied coherent marker interaction. They are not merely a continuous controllability suggestion or a magic claim based on numerical coincidences.

For any fixed matching, three independent readout labels b1,b2,b3∈{±1} specify the eight rank-one eigenspaces. Optical Clifford diagonal phases from linear and pair terms give 3^6=729 projectively distinct diagonal gates. Supplying a fourth marker for the central parity b0=s b1 b2 b3 adds a cubic term in the independent binary variables as a **linear** optical phase on this redundant marker, increasing to 3^7=2187 projective diagonal gates. The counts are verified over all polynomial coefficients and all eight assignments. This is an arithmetic transduction from ternary phase to binary Pauli operations; no fourth independent bit is created.

## 4. Remove the hybrid gate from the online data path by offline resource injection

Let U=diag(omega,omega^{-1}), omega=e^{2 pi i/3}. Prepare either |A_m>=U^m|+> for m=1,2 using the optical read/phase/unread gadget on an offline resource. The conjugate resource is obtained by X|A_1> (Clifford). To inject, use a binary CNOT from data to resource, then measure the resource computationally. Both outcomes occur with probability 1/2 independently of the data. Outcome 0 applies U^m; outcome 1 U^{-m}. Verified actual matrices for both m and both outcomes.

If target accumulated exponent is e and desired exponent 1 mod3, choose m=1-e mod3. The successful branch finishes; the unsuccessful branch toggles accumulated exponent between 0 and 2. After n attempts the probability of not completing is exactly 2^{-n}; mean consumed resources is two. This avoids a recursive correction-angle explosion. For example after eight attempts failure to complete is 1/256. A Clifford conjugation maps Z to any desired nonidentity binary Pauli axis (including the quartic directions). Thus a single offline species-transduction primitive and protected binary Cliffords suffice for the ideal online implementation of all the discrete native gates. It is not a scalable fault-tolerant implementation until offline resource noise and online Clifford faults are controlled.

## 5. A serious hidden leakage obstruction in the concatenated qutrit marker

Use the established recursive [[9,1,4]]_3 code with outer and inner encodings |j_L>=(1/sqrt(3)) sum_a |a,a+j,a+2j>. The 81 words of |0_L> are generated by four independent ternary X stabilizers: the three inner-block uniform vectors and the outer vector repeating (0,1,2) across every inner block. A logical X representative is (0,1,2) tensor (0,1,2), and logical Z is (2,1,0) tensor (2,1,0). Their inner product is one mod3.

Implement the logical coherent readout by conditional single-site X pulses according to any representative x in the 81-member X logical coset. At a partial prefix v of these pulses, an eigenvalue b of B is associated with X(v)^b|0_L>. For a known erased set E, its conditional marginal is the stabilizer expansion on E. It is independent of b exactly when z·v=0 mod3 for every Z stabilizer (including the logical Z fixing the initial state) supported on E. If such a check has z·v nonzero, the two b signs lie in disjoint eigenvalue sectors: the erased environment can distinguish the binary data parity perfectly. This is an exact Knill-Laflamme failure of the data-to-marker joint isometry. It occurs despite both endpoint codes having distance four.

Enumerate all 81 logical-X representatives and all their partial pulse masks. For each, a subset dynamic program minimizes (a) the union of unsafe three-erasure patterns over all pulse orders and (b) the peak simultaneous unsafe count. Superset dominated union states are safely removed because future order cost depends only on the mask, not on history. The exact census:

| X coset representatives | X weight | Minimum unsafe triples over whole order | Minimum peak |
|---:|---:|---:|---:|
| 27 | 4 | 2 | 1 |
| 54 | 7 | 3 | 1 |

No erased set of size one or two reveals the parity at any prefix; the failing triples are complete inner blocks. The best circuit completes the nontrivial controlled changes within one inner block before touching another. A lower bound follows geometrically: every nontrivial outer logical shift involves at least two inner blocks, and the first nonzero site shift in any active block changes its Z⊗Z⊗Z stabilizer sign. Thus no sequential physical-site order can eliminate the two vulnerable triples. At larger concatenation depth this mechanism still permits an inner three-site erasure during a partial shift, regardless of the endpoint code distance 2^ell.

If full inner-block logical shifts are treated as atomic operations, all nominal three-site erasure protection is restored at their discrete boundaries. But merely synchronizing the physical pulses continuously does NOT guarantee the entire history. For a supplied constant-strength principal-generator interpolation of the two nontrivial X pulses in an inner block, diagonalizing the actual 27-dimensional inner-block conditional marginals gives trace distance between b=±1:

| Fraction of full shift | E marginal trace distance |
|---:|---:|
| 0 | 0 |
| 1/8 | 0.444444444444 |
| 1/4 | 0.628539361055 |
| 3/8 | 0.444444444444 |
| 1/2 | 0 |
| 3/4 | 0.628539361055 |
| 1 | 0 |

Thus even a synchronized, nominally transversal implementation can transiently leak parity. The discrete full-block observation alone is insufficient. This is a finite-code example, not a claim that every continuous control path must have this specific leakage profile.

## 6. Exact marker-only fault census, transported-check requirement, and a third-order witness

The optimized four-site readout, four physical marker Z phase pulses, and inverse four-site readout give 12 elementary pulses. At each of the 13 gaps (including initial and final) each of the nine marker sites can suffer one of eight nonidentity qutrit Pauli errors X^a Z^z. For marker faults only, the net marker Pauli is propagated normally; conjugating past the controlled shifts induces an extra binary phase omega^{b delta}, with delta=z·v at the insertion prefix v (sum over faults). A faulty marker phase during readout cannot be inferred solely from its final optical syndrome.

Exact cases:

| Ensemble | Count | Accepted | Accepted with wrong binary phase |
|---|---:|---:|---:|
| single marker Pauli, final ideal check | 936 | 0 | 0 |
| distinct gap/site two faults, final ideal check | 434304 | 5616 | 840 |
| same two-fault ensemble, full-readout + pre-uncompute + final checks | 434304 | 1584 | 180 |
| all eight required prefix checks + final ideal check | 434304 | not asserted in table | 0 |

Among 936 single marker faults, 192 introduce a binary phase prior to rejection; there are 72 distinct site/Pauli optical syndromes (the minimum distance corrects single errors), of which 24 admit different binary phase errors depending on fault time. Recovery of the marker without timing information is not recovery of the data. An exact two-fault witness starts with Z at one site before readout and inserts inverse Z after readout. The final marker returns perfectly to |0_L> while data receives an extra nontrivial order-three phase, verified directly on all 81 codewords of both branches.

No weight-one or weight-two nonidentity marker Pauli has zero code syndrome. Thus accepted distinct-location two faults must be inverse Pauli errors on the same physical site at different gaps. Malignancy is exactly the nonzero difference of the prefix exponents at those gaps times the phase error. The count above follows by enumerating all candidate gap pairs and all eight inverse errors, proving every distinct-site event is rejected. Eight ideal checkpoints, immediately before each individual controlled pulse, are necessary and sufficient to reject all malignant two-gap cases within this model. Omission of any one produces a pair of inverse errors straddling that pulse. With independent low-probability p marker faults per gap/site, uniform over eight nonidentity Paulis, the leading accepted wrong-phase terms for final-only and midpoint-checked gadget are 840/64 p² and 180/64 p², respectively. These coefficients are fault-model statements; the table's conditional counts are not measured probabilities or threshold estimates.

**Critical qualification:** checks during partial readout must be **joint transported stabilizers**, not bare optical code checks. In fact a bare inner Z⊗Z⊗Z check at the first partial pulse has branch eigenvalues omega^{±alpha}, alpha nonzero mod3. Measuring it reveals the data parity even without any fault. The correct co-moving check U_prefix S U_prefix^dagger is a coupled marker-data operator containing the binary phase exp(−2pi i alpha B/3), whose supplied ideal measurement is a separate hybrid control resource. The complete-readout and pre-uncompute checks are at full logical shifts, where bare optical stabilizer measurement is valid. This distinction is essential.

Even ideal transported checks at every partial stage cannot eliminate every three-fault case in this circuit. Put three Z errors on all sites of the active inner block during the first partial-pulse gap. Their product is a marker code stabilizer Z⊗Z⊗Z, so every ideal transported syndrome is zero; however the prefix has nonzero overlap with that stabilizer, inducing a binary phase omega^{±alpha}. The script verifies the zero syndrome and codeword-level wrong phase. Therefore the same local stabilizer that exposes a three-erasure pattern also supplies an undetected three-fault phase witness despite nominal endpoint distance four. This illustrates why genuinely error-transparent hybrid control, or a different offline preparation architecture, is needed rather than merely increasing memory distance.

For illustration only, conditioning on the uniform accepted two-fault ensemble gives symmetric ± phase rotations and equatorial Bloch contraction 1−3 epsilon/2, where epsilon is the malignant fraction. Reported JSON includes the resource magic octahedron witness and leading p² coefficient. These are controlled noise comparators, not physical depolarization estimates.

## Replay

Run OPENBLAS_NUM_THREADS=1 python optical.py > replay.json (NumPy, SciPy). Geometry is rebuilt, no frozen prior result loaded. All finite-field, support, fault and phase-polynomial checks are exact; floating Choi, quantum gate, and continuous leakage checks are separately labeled. The resource, hybrid phase-dependent coupling, exact optical memory initialization, transported syndrome measurements, and protected online binary Clifford circuitry are supplied. No noisy syndrome extraction, faulty shared control, experimental photonics, physical fermion propagation, or universal hardware threshold claimed. The exact fixed-angle gate and transient protection obstructions provide a substantially sharper processor target than a contextuality witness alone.
