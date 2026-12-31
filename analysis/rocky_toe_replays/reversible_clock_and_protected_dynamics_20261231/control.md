# Noisy Golay-encoded non-Clifford injection: exact fourth- and seventh-order failure laws

## 1. From isolated optical magic to an actual noisy data-path gadget

Prior packets established (i) exponent-three septit phase kickback and Clifford twirling as a source of near-T binary magic, (ii) independent Reed–Muller raw-state distillation with a nine-raw-error two-level distance, and (iii) optimized verified cats preparing accepted Golay Bell resources with at most three physical errors under the specified fault model. These are not a data-path gate by themselves. This packet constructs a complete noisy **online Golay T injection** with a teleportation endpoint and explicitly counts its leading nonlinear faults. Standard gate teleportation is established [Gottesman–Chuang](https://arxiv.org/abs/quant-ph/9908010), as is quantum Golay fault-tolerance [Paetznick–Reichardt](https://arxiv.org/abs/1106.2190). Correlated decoding through transversal gates is an established avenue ([Bluvstein et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10830422/), [Correlated Decoding of Logical Algorithms with Transversal Gates](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.133.240602)). The new calculations are exact leading-fault and geometric ambiguity certificates for this particular T gadget.

Use four [[23,1,7]]_2 blocks: A data, M encoded |T> magic state, B,C encoded Bell halves. Reconstruct the binary Golay [23,12,7] space C_class and its even subspace G from the cyclic polynomial in the prior report. A logical computational state is the uniform coset G+av, where v is an odd weight-seven word. A transversal physical CNOT permutes stabilizer words and performs the encoded CNOT; transverse H is logical H since the X and Z spaces coincide.

The online circuit consists of:

1. 23 coordinate-matched CNOTs A→M.
2. 23 destructive Z measurements of M, producing word b.
3. 23 coordinate-matched Bell CNOTs A→B.
4. 23 H gates on A.
5. 46 destructive Z measurements of A,B, producing words u,v.
6. On output C, apply the decoded Clifford frame S^b Z^u X^v, with bits obtained from the logical cosets. This frame is tracked or implemented by a supplied ideal Clifford operation, not silently treated as a new noisy gate.

There are 138 online locations: 46 CNOT, 23 H, 69 measurements. Ideal M readout b=0 applies T; b=1 applies T† up to a global phase, corrected by S. The Bell frame then transports the encoded result to C. The actual four-logical-qubit 16-dimensional calculation verifies all eight ideal outcomes with equal probability and residual 3.93e-17. All 56 nonzero corrupted frame signatures produce a genuinely different gate, minimum normalized trace-overlap deficit 1−1/sqrt(2). A wrong b gives a Clifford-frame error that a mere Pauli-frame correction cannot remove.

In the ideal code-space circuit all three measured words lie in C_class=G-perp; their parity is the logical readout bit. The initial distillation can be carried out on independent Golay blocks via the prior raw-to-Golay resource. A logical phase error in an input magic state is not cured by the physical code: Z on the magic input propagates through injection as a logical Z on data. The raw-state distillation probabilities remain a separate error floor.

## 2. The perfect decoder's exact fourth-order obstruction

Fault model for the complete online gadget: clean encoded input, magic and Bell states, any nonidentity one-qubit Pauli after a H, any nonidentity two-qubit Pauli after a CNOT, and an additive report bit flip at each destructive measurement. Distinct fault locations only. No output-storage/idle faults, faulty frame execution, or corrupted initial resources included in the count. The previous verified-resource theorem can be composed with this online circuit for ≤3 total faults, as discussed below; its higher-order faults are not included in this census.

Since the online schedule is coordinate matched, every fault contributes only within one physical coordinate column. Exact Clifford propagation turns it into three classical outcome bit shifts (delta_u,delta_v,delta_b). The verifier enumerates all 36 nontrivial fault types in one column; their multiplicities indexed by the three-bit shift interpreted as integer 0 to 7 are

    c = (5,9,7,6,3,2,2,2).

The 5 zero-signature cases are genuine Pauli faults with no logical effect for this model, not omitted locations. This converts a four-block quantum fault enumeration into a weighted binary-column problem without discarding phase effects: phase errors on A or B are transformed into measurement shifts by the actual Bell circuit, and phase error on a measured M contributes at most an outcome-dependent global phase after the injection CNOT.

The Golay classical decoder exhaustively verifies uniqueness of all weight≤3 syndrome representatives. Thus every online fault assignment through three faults is corrected. At four distinct active columns, a given classical outcome word fails iff it has errors in all four columns. In fact every weight-four error is decoded to a disjoint weight-three complement, and the residual is a weight-seven logical Golay word; the verifier explicitly checks all 8,855 weight-four choices. For reference, weight-five residuals split 5,313 logical weight-seven versus 28,336 stabilizer weight-eight, so deterministic decoding does not simply fail iff weight exceeds three.

For four faults, the exact baseline malignant count reduces to inclusion-exclusion over the three output words:

    M_4 = C(23,4) sum_{empty != J subset {u,v,b}}
             (-1)^(|J|+1) (sum_{delta containing J} c_delta)^4.

The independent 8^4 column-signature enumeration agrees. The total distinct-location fault assignments at order four are **17,819,709,402**; deterministic independent decoding fails on **1,911,006,405** (10.7241%). All lower orders are clean. The counts include multiple faults in one physical column; these occupy at most three active columns and remain correctable at order four. Nontrivial frame bits are separated in the frozen certificate, not collapsed into a single Pauli failure.

## 3. Geometry-assisted joint decoding: exact optimal leading census

The minimum weight-seven words are the 253 heptads of the Steiner system S(4,7,23). We independently verify all 8,855 four-subsets belong to exactly one heptad. Each of the 1,771 triples lies in five heptads whose complementary four-subsets partition the remaining 20 coordinates. This gives a very precise decoding ambiguity.

If four active columns have identical nonzero shift signatures, the three-word syndrome is exactly that of the complementary three columns of their heptad, with the same signature. The two possible logical corrections differ, so **any decoder which accepts and corrects every ≤3-fault pattern cannot correct these four-fault patterns**. There are 91,976,885 such weighted assignments in the uniform fault-type census.

For a mixed-signature four-column failure, at least one word contains all four errors, hence its ordinary decoder returns the heptad's complementary triple. Other nonzero words can expose a proper subset of the four sites. The union of decoded supports has ≥4 sites and lies inside the original heptad, so the syndrome group determines that heptad uniquely. However, it does not always determine the original error: a three-site word plus a singleton in another can be syndrome-equivalent to an alternative four-site explanation. Counting that ambiguity explicitly is essential.

Here is an implementable leading-order joint decoder:

* Decode the three individual Golay syndromes to weight≤3 masks.
* If their union has ≤3 sites, use them directly, preserving every valid ≤3-fault event.
* Otherwise, for each syndrome choose either the weight≤3 mask itself or, if its weight is exactly three, one of five heptad complements of size four. Retain candidate triples whose union has ≤4 sites. This is at most 6^3 candidates; no full 2^23 search.
* Group candidates by the actual three logical-frame discrepancies relative to independent decoding. Weight each candidate by the product of the corresponding per-column single-fault signature multiplicities. Choose the maximum-likelihood logical-frame class (not necessarily the single most likely Pauli pattern). If no candidate exists, default to independent decoding or reject.

The four-fault score is exact for the supplied uniform assignment model. Syndrome groups involving a mixed bad explanation can be enumerated on one canonical seven-point heptad and multiplied by 253, because the heptad is uniquely identified. That calculation yields 23,730 distinct mixed groups per heptad, 20,790 having unique candidate logical signature and 2,940 ambiguous groups with two logical signatures; 1,680 groups also contain an independently correct all-low-weight candidate. These are actual finite-code groups, not assumptions about decoder success.

| decoding strategy | malignant 4-fault assignments | reduction vs separate decoder |
|---|---:|---:|
| independent Golay |1,911,006,405|baseline|
| joint maximum likelihood, all ≤3 faults preserved |567,525,805|70.3023%|
| heralded decoded-union ≤3 |91,976,885|95.1870%|

The last strategy accepts only if the union of three ordinary decoded masks has ≤3 sites. All ≤3-fault events are accepted and corrected; it rejects every mixed-signature leading failure, but cannot reject the identical-signature ambiguity without discarding some genuine three-fault correctable patterns. It accepts 9,733,907,832/17,819,709,402 of the order-four assignments (54.6244%). The full joint ML instead maintains deterministic operation, trading some ambiguous cases for better leading probability. These strategy comparisons use the stated weighting; a different calibrated noise model can change their relative gains.

## 4. Strict syndrome postselection raises online fault distance to seven

Require all three **raw** Golay syndromes to vanish, before any correction. Then all three error words belong to C_class. With fewer than seven faulty locations they each have weight below seven, so must be zero. Every accepted assignment through six faults has the correct frame. This is a detection strategy, not a deterministic correction strategy: most nonzero correctable errors are rejected.

At exactly seven faults, any nonzero accepted word is a heptad. All nonzero words must share the same seven-coordinate support; otherwise more than seven active columns would be necessary. Their common nonzero three-bit column signature delta is constant throughout that heptad. Every such signature is logically malignant. The exact leading count is therefore

    M_7^strict = 253 sum_{delta=1,...,7} c_delta^7
               = 1,489,921,807.

All total and accepted counts through order seven are frozen by an exact local fault-polynomial convolution. At order seven the total is 37,898,260,265,194,032; strict accepted 377,717,830,809; of these 1,489,921,807 wrong. At lower orders, only zero-net-shift cases pass. Strict acceptance of an online data-path gate can destroy/consume unknown encoded input on rejection, since the Bell outputs have been measured; therefore this is useful as a *heralded offline gate/resource branch* or a computation allowed to abort/retry globally, not a claim of free rollback/retry on arbitrary quantum data. Deterministic joint decoding is the preferred online comparison.

## 5. Actual leading probability coefficients under one simple independent noise law

The huge integer counts above weight every distinct physical-location/fault-type assignment uniformly. That is **not** equivalent to uniform probability per location: two-qubit gates have 15 possible Paulis, single-qubit H only three, measurement flip one. For an explicit independent location model, each of the 138 locations fails with probability p; conditional on failure a gate chooses a uniform nonidentity Pauli and a measurement flips. Rescale per-column signature probabilities by common denominator 15. The exact integer weights become

    15 w = (9,31,21,6,17,2,2,2),   sum = 90.

Re-evaluate the same joint ML groups with these probabilities, preserving all ≤3 events. The leading unconditional failure coefficients (also conditional given acceptance at leading order since acceptance tends to one at p→0) are:

| decoder | leading malignant probability |
|---|---:|
| independent | (7127444401/10125) p^4 + O(p^5) = 703945.126 p^4 + O(p^5) |
| joint ML, calibrated for this law | (5146743833/10125) p^4 + O(p^5) = 508320.379 p^4 + O(p^5) |
| heralded decoded-union ≤3 | (2130277457/10125) p^4 + O(p^5) = 210397.774 p^4 + O(p^5) |
| strict syndrome detection | (167116741693/3796875) p^7 + O(p^8) = 44014.286 p^7 + O(p^8) |

In this more physically interpretable equal-location model, joint ML gives a **27.79%** leading-coefficient reduction rather than 70.30%. Distinguishing these two weightings is important; no empirical fault distribution is inferred. The high-order coefficients are exact asymptotic terms for a fixed 138-location online circuit, not hardware thresholds or uniform estimates at arbitrary p.

## 6. Composition with verified Bell preparation, and remaining scope

The preceding packet provides an accepted Bell preparation whose Pauli residual is equivalent to at most f_p physical sites if at most f_p≤3 preparation faults occurred. For the current gadget, similarly allow an uncorrupted logical encoded magic state with a known bound on residual physical error locations, and an encoded input with such a bound. If the total of those residual support bounds and the number of online location faults is ≤3, the three measurement words each incur errors on ≤3 sites and decode correctly. Any remaining errors on C's half of the Bell reside on ≤3 sites and are correctable by ideal Golay recovery (or tracked separately). The tracked Clifford frame can be applied after recovery; if physically applied, its implementation must separately preserve the error bound. This is a compositional ≤3-fault theorem with fault counts from verified accepted resources when available, not an exact p^4 coefficient for the whole off-line resource factory. The bare transduction, full logical magic distillation circuit and noisy output recovery still contribute additional failure modes, including a raw logical magic error floor. We deliberately do not merge their ideal asymptotics into the online coefficient.

Replay: `OPENBLAS_NUM_THREADS=1 python control.py > control.json` (NumPy only). All Golay code, fault multiplicity, geometric group and leading coefficient assertions are exact integer/rational computations. Only the logical gate matrices and displayed floating ratios are numerical. The underlying TOE and physical hybrid coupling remain unestablished.
