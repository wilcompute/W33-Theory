# Four-fault verified distance-nine resources and offline T-Choi transmission

## 1. Extend the protected processor rather than silently protecting the wrong interface

Previous packets derived isolated septit exponent-three magic kickback, independent raw resource distillation, verified three-fault Golay Bell resources, then an actual 138-location online Golay T gadget with exact fourth-order joint-decoder failures and seventh-order strict detection. The strict detector could not be freely retried on unknown data because its Bell readout destroys the input. This packet makes two complementary advances: upgrade the binary resource/detection distance to nine, and move the strict T-injection operation entirely off the unknown data path by preparing a T-Choi resource. The former generalizes the verified-cat architecture to four total faults; the latter separates expensive rejection-prone non-Clifford preparation from deterministic transmission.

Concatenated Steane [[49,1,9]] is established; see [Concatenated Steane code with single-flag syndrome checks, arXiv:2403.09978](https://arxiv.org/abs/2403.09978) for a different distance-preserving syndrome implementation, and [Poulin, optimal decoding of concatenated quantum block codes](https://arxiv.org/abs/quant-ph/0606126) for advantages of non-naive recursive decoding. Gate teleportation is established [Gottesman–Chuang](https://arxiv.org/abs/quant-ph/9908010). Our contributions are the specific four-fault cat schedules, complete weight-five bounded-distance parity census, geometry-conditioned shared-support heralding theorem, and exact leading online/offline fault coefficients. These are binary operations; neither the code nor the Choi construction identifies F2 and F7.

## 2. Exact concatenated code and five-error geometry

Let H be the three binary simplex generator rows on seven nonzero vectors of F2^3. Their span is the Steane X/Z space. Choose a weight-three odd logical word v (a Fano line). The logical odd coset contains seven weight-three words and one weight-seven word. In seven inner blocks construct G from seven independent copies of H (21 rows) and the three outer H rows lifted by replacing each 1 with v. Rank G=24, G self-orthogonal, and the logical V is v lifted by v, weight nine. Standard concatenation proves distance ≥3²=9, attained by V.

The decoder is **not** a hard-decision inner-then-outer decoder, which can fail at four faults. Instead enumerate all errors of weight≤4 and map their syndrome to parity. There are 231,526 such patterns, 136,571 distinct syndromes, 94,955 degenerate patterns; all degeneracies agree in parity because two weight≤4 errors cannot differ by a nontrivial logical. The data-path parity rule uses this table, and for a previously unseen syndrome uses odd parity when evaluating the leading order five. At higher unknown weights this is merely a specified fallback; no claim of globally optimal maximum likelihood is made. For a measured logical computational word, parity after correction is the logical bit, independent of which representative of the same parity is chosen.

All 1,906,884 weight-five errors were explicitly enumerated:

* 179,193 syndromes already in the table with odd parity (correct at order five).
* 1,649,487 new syndromes (odd fallback correct at order five).
* **78,204** known even-parity syndromes (unavoidably wrong if preserving all ≤4 correctness).

The last count is not arbitrary. The minimum weight-nine logical supports are exactly 7^4=2,401: choose an outer Fano line and one of seven inner lines in each of its three shares. Independently enumerate their weight-five subsets. The union matches the 78,204 malignant supports exactly. Any wrong weight-five correction must have even weight≤4, so their difference is an odd logical of weight≥9; it must be a disjoint four-site complement in a minimum logical support. The support distribution is:

| inner-block occupancy | distinct bad supports | minimum-logical cover multiplicity |
|---|---:|---:|
|3+2|6,174|7|
|3+1+1|7,203|9|
|2+2+1|64,827|3|

Thus recursive projective geometry gives an exact leading error census, with no double counting of overlapping logical supports.

## 3. Shared-support heralding: general minimum-logical theorem

Each coordinate-matched gate fault in the previous T injection or the Choi transmission below changes a small collection of classical measurement words at the same column. Suppose a CSS code has odd logical distance d=2t+1 and parity labels its logical coset. At leading order t+1, a nontrivial mistaken word must be supported on the whole t+1 active columns F. If a common correction support Q of size≤t exists and yields a different logical parity for that word, then F and Q are disjoint and L=F union Q is a minimum logical support of weight d.

**Lemma:** No proper nonzero subset of a minimum logical support can itself be a normalizer word. If the subset is logical it contradicts minimum distance; if it is a stabilizer, subtracting it gives a smaller nontrivial logical. Thus the binary normalizer restricted to L has dimension one. In particular any other measured word's true error E⊆F and its putative correction R⊆Q, with equal syndrome, must satisfy E xor R either zero or L. Because F,Q are disjoint, E,R must both be empty or E=F,R=Q.

Therefore any leading malignant event that also passes a common ≤t-column support test must have **identical nonzero column signatures** on all t+1 active columns. This statement applies to degenerate CSS codes; one need not choose arbitrary independent minimum-weight representatives and compare their union. The test searches for any shared support: enumerate supports of up to t, then check each word syndrome against the span of the columns of that support (at most 2^t submasks per candidate). A candidate correction exists for every ≤t-fault event. The ambiguity cannot be resolved while accepting all these events, because the complementary t-column pattern is an actual allowed fault pattern with the same syndromes. For the code above, every one of the 2,401 minimum logical support restrictions has exact column rank eight. The verifier also checks all candidate complements for representative five-subsets in each of the three occupancy orbits; their allowed subwords are precisely empty and whole. Inner Fano automorphisms are independently transitive on a line, pair or singleton; outer automorphisms are transitive on distinct pairs and lines, including permutations of their labels, so these occupancy classes cover the full support census.

This gives an exact leading heralded failure count, not a deterministic joint ML optimum. On unknown input rejection is not free; use heralding offline or when global abort is acceptable.

## 4. Four-fault cat verification and resource preparation

The previous cat schedules at widths 8,13,14,16 were optimized through three faults. Here the concatenated resources' relevant widths are 4,10,12,18. Use the same fanout circuit: prepare pivot 0 in |+>, other cat wires in |0>, CNOT from pivot to every other wire in index order. Verify selected cat parity pairs via fresh target |0>, two CNOTs and destructive Z measurement. Reject odd parity. Each cat qubit subsequently controls one data Pauli, then X-basis cat parity gives the stabilizer result. Global cat X propagates only the measured stabilizer (which acts as a scalar in any syndrome sector), so dangerous X spread is min(w,n−w). Cat Z changes the recorded syndrome, not the data spread.

The exact bitset reachability search extends the previous one to four faults and includes arbitrary additional cat X idle flips in gaps before, between or after completed checks, charged one fault each. This overapproximates repeated same-site changes in a gap. It is not a complete physical timed idle census. Explicit weighted counts are independently obtained by propagating full Pauli exponents through the concrete CNOT circuits and XOR-convolving per-location signatures. For the aggregate signature multiset A and per-location multiset L_i, let B=Σ L_i², C=Σ L_i³, D=Σ L_i⁴. The ordered distinct-location four-fault expansion is A⁴−6A²B+3B²+8AC−6D, with XOR convolution. Restrict to zero verifier syndrome and divide by 24. All counted events use nonidentity preparation/gate Paulis and measurement flips; storage/leakage and correlated cross-location faults are excluded from multiplicity counts.

| cat width | four adjacent rounds | optimized | all exact four-fault assignments | accepted | accepted excessive spread |
|---:|---:|---:|---:|---:|---:|
|4|12|1|1,057,050|528,578|0|
|10|36|7|896,172,029|34,329,738|0|
|12|44|9|2,342,976,678|67,824,134|0|
|18|68|13|11,897,112,703|266,111,678|0|

All orders zero through four satisfy spread≤fault count; in the width-four case maximal reduced spread is two automatically. The frozen schedules also pass the conservative adversarial gap-idle reachability checks. They are obtained by seeded deletion search from repeated star/path schedules, not asserted globally minimum. The actual ordered pair lists are frozen in the JSON; `--search` replays the search itself. The default replay independently verifies the frozen schedules and all weighted counts.

Use the pure CSS raw-to-encoded Bell on 50 qubits with X space span{(0,G),(1,V)} and the full encoded Bell on 98 qubits with span{(G,0),(0,G),(V,V)}. Both spaces are self-dual, giving the same independent Z-space checks and a unique target state. The raw Bell has 42 weight-four, six weight-twelve and two weight-ten generators; the full Bell has 84 weight-four, twelve weight-twelve and two weight-eighteen generators. These cross logical supports cannot be reduced below d+1 and 2d respectively.

Prepare either target CSS Bell by any supplied ideal encoding circuit with local Pauli faults allowed to spread. Measure all target stabilizers by the verified cats in four complete rounds; accept only every check and stabilizer outcome positive. If any fault occurs during preparation, ≤3 remain and at least one whole round is clean, forcing the accepted state into the unique target syndrome sector. Subsequent accepted cat faults contribute no more residual data weight than their count, and data coupling faults each touch one site. If no preparation fault occurred, the state was ideal initially and the same spread sum directly applies. Thus an accepted resource with f≤4 total faults differs by a Pauli coset of minimum weight at most f. The argument is a compositional proof, not a global enumeration of the entire preparation circuit. Cat idle reachability strengthens one ingredient; full timed hardware faults remain outside the model.

| quantity | raw Bell | full Bell |
|---|---:|---:|
| physical data qubits |50|98|
| full-state stabilizer measurements |200|392|
| cat parity checks (optimized)|440|872|
| cat preparation CNOTs|840|1,672|
| cat-data controlled Paulis|1,040|2,064|
| maximum cat width |12|18|

Each cat-pair check adds two CNOTs, a target prep and a measurement. Initial Bell encoding and final recovery not included in overhead. The distance-nine encoded halves can correct residual ≤4 Pauli errors. The raw half of the 50-qubit Bell is still unprotected and can introduce a raw logical error; independent distillation remains necessary. This resolves the prior sufficient-resource-bound failure at four faults by increasing actual code distance and verifying to that order, not pretending the Golay/Steane distance stayed sufficient.

## 5. Offline strict T-Choi preparation and deterministic online transmission

Let R=(I⊗T)|Phi+> be an encoded T-Choi resource. Prepare a known verified encoded Bell, then apply the previous encoded T gadget to one half, with *strict raw-syndrome postselection*. The operation is correct on arbitrary reference-entangled inputs by its transfer matrix. If any check fails, discard the known resource and restart offline; no unknown data has yet interacted. When accepted, carry forward the surviving halves and the tracked Clifford frame. This is the direct resolution of the previous strict detector's lack of data rollback. The other resources are a supplied encoded magic state and a second verified Bell for the injection endpoint. Thus resource cost is increased offline, not eliminated.

At runtime teleport the unknown data through R using only a transversal Bell CNOT, H on the measured data half and destructive Z measurement of both halves. The two decoded logical bits u,v specify the Pauli P=X^v Z^u; the output before correction is T P |psi>/2. Apply or track the Clifford correction T P† T†. The verifier evaluates the exact full 8-dimensional three-qubit gate map for all four outcomes, maximum residual 1.12e-16, and checks that all four corrections normalize the qubit Pauli group. A Clifford frame may require adapting future gate choices; a physically executed correction is not an extra noise-free operation unless supplied/verified. The online transmission thus needs 196 locations (49 CNOT, 49 H, 98 measurements), versus 294 for direct T injection on this same code.

Fault model for the exact online/offline injection counts: ideal input and initial resource states, nonidentity gate Pauli after each gate (15 for CNOT or three for H) and measurement bit flip, distinct locations, no output storage, no noisy executed correction. Each fault maps to a classical signature per active coordinate, exactly propagated through the actual schedule. The offline T injection has three measurement words and signature multiplicities (5,9,7,6,3,2,2,2) as in the prior packet. The online Choi transmission uses two words and multiplicities (4,7,5,4). With at most four faults all measurement words correct under the bounded-distance parity decoder. At order five, a wrong word must have all five active columns in one of the 78,204 bad supports. Inclusion-exclusion over all-one word events gives exact deterministic counts. Strict syndrome detection cannot yield a nontrivial logical word until weight nine; accepted even stabilizer words at smaller weight cause no logical error. At nine the minimum-logical-support restriction proved in section 3 forces all nonzero words to share that support with constant signature. Thus 2,401 times the sum of ninth powers of nonzero per-column signature counts is exactly the strict leading malignant count. We do not claim all lower accepted measurement words zero, unlike the nondegenerate Golay classical case.

| strategy | offline direct T, 294 locations | online T-Choi, 196 locations |
|---|---:|---:|
| all five-fault assignments |132,261,793,892,676|6,667,835,099,072|
| deterministic malignant order five |306,576,963,084|17,132,619,504|
| shared-support ≤4 heralded malignant order five |6,566,868,084|1,638,843,024|
| strict first malignant order nine |1,051,333,099,411|102,207,871,276|

Shared-support heralding reduces leading failures by 97.8580% and 90.4344% respectively in the uniform distinct-fault-assignment census. The surviving cases are exactly the unavoidable identical-column signatures if accepting all ≤4 errors. This is a correlated-syndrome test, not an independent per-word decoder comparison. The online preferred deterministic mode does not reject unknown data.

For an independent equal-location probability p, each gate chooses a uniform nonidentity Pauli conditional on failure, and each faulty readout flips. Rescale local signatures by 15 per fault and use exact rational weighted counts. Leading coefficients in this specific model:

| estimator | coefficient |
|---|---:|
| direct T deterministic |15,539,041.9593 p^5|
| direct T shared-support heralded |3,515,998.3909 p^5|
| direct T strict offline |1,708,314.6208 p^9|
| Choi transmission deterministic |4,693,085.7103 p^5|
| Choi transmission shared-support heralded |2,367,440.0968 p^5|
| Choi transmission strict |926,204.9899 p^9|

Under the ideal-initial-resource comparator, the offline-strict + online-deterministic composition keeps the online p^5 order but lowers its leading coefficient by approximately 69.8% versus direct T, while the offline injected logical-frame term begins at p^9. These are asymptotic terms for fixed finite circuits and do not imply low hardware thresholds/costs. Off-line resource preparation and raw magic error can dominate these coefficients.

## 6. What the composition genuinely guarantees

If the initial verified encoded halves carry physical residuals whose support bounds plus all subsequent online fault counts total ≤4, then each measured word is shifted on ≤4 coordinates and is correctly decoded (or accepted with correct logical frame in strict offline mode). Untouched encoded output halves retain ≤4 physical errors, correctable by ideal distance-nine recovery. This follows from coordinatewise propagation and the verified-resource theorem; combine the fault budgets across both offline and online stages, not separately. Known input physical residuals can also be included in the same bound. Thus the combined selected resource+transmission architecture has a compositional four-fault physical guarantee, conditional on the absence of an independent logical error in the magic input, on accepted resources, and on ideal final recovery/frame tracking. It does not give the whole-factory fifth-order coefficient, since ≥5 preparation faults may evade the certification and the raw magic state itself can be logically wrong.

A raw logical Z error on |T> leads to a logical Z error on the Choi output; neither code stabilizer syndromes nor the ordinary Bell Z parity detect that error. In the final T-Choi teleport the Clifford correction conjugates this Z only to ±Z. Thus the prior independent distillation error floor persists, and no claim is made that moving injection offline purifies unknown magic. Full circuit-level distillation noise, verified hybrid transduction, placement/idle correlations, and noisy output recovery still require separate work. This is a precise improvement in protected computation, not a derivation of the TOE.

Replay: `OPENBLAS_NUM_THREADS=1 python control.py > control.json` (NumPy). Run `--search` to repeat the cat optimization, rather than verify the frozen schedules. All code syndrome, support, Pauli fault count and coefficient assertions are exact; only the tiny gate matrices and displayed decimal ratios are floating point.
