# Direct encoded T-Choi assembly, correlated four-word decoding, and optimized offline syndrome checks

## 1. A simpler resource preparation architecture

Prior Life packets established the isolated septit exponent-three phase kickback, independently twirled/distilled binary T magic states, a verified concatenated Steane [[49,1,9]] resource, and an offline strict T-injection route to a T-Choi resource. The latter prepares a known Bell state, applies the injection to one half, and discards on rejection before touching unknown data. But the resource can be constructed directly:

    |T_L>_B |0_L>_C --SUM_L--> (|0_L 0_L> + exp(i pi/4)|1_L 1_L>)/sqrt(2).

This is precisely the T-Choi resource (I tensor T_L)|Phi+_L>, with no encoded Bell input needed. One transversal 49-CNOT layer suffices. Then teleport arbitrary data A through its B half using a 49-CNOT Bell layer A→B, 49 H on A, and 98 destructive measurements on A,B. The decoded bits u,v determine the Clifford correction T P† T† with P=X^v Z^u. This can be tracked or executed by separately verified Clifford operations. The four logical outcomes and actual matrix transfer are checked with maximum residual 1.12e-16. This is a 245-location Choi preparation + online transmission, of which 196 touch unknown data, before the separately verified initial preparations and output recovery.

The elementary gate-teleportation principle is established [Gottesman–Chuang, quant-ph/9908010](https://arxiv.org/abs/quant-ph/9908010). The standard concatenated code and syndrome optimization context are [Poulin, quant-ph/0606126](https://arxiv.org/abs/quant-ph/0606126) and [Concatenated Steane single-flag syndrome checks, arXiv:2403.09978](https://arxiv.org/abs/2403.09978). The prior packet's rank-24 code, exact weight-five support geometry, and four-fault verified cat schedules are independently rechecked here. The specific direct-resource four-word fault count and joint offline syndrome-check schedule search are this packet's contributions. No cross-species Pauli algebra is identified; the binary magic input is supplied by the previous isolated transduction/distillation or another suitable source.

## 2. Verify the only additional logical state needed, |0_L>

The encoded zero state is a pure CSS stabilizer state with the 24 X-space generators G (21 weight-four inner rows, three weight-twelve outer rows), and Z-space G together with the weight-nine logical V. Measure these 49 independent pure-state stabilizers in four complete rounds using the prior fault-contained cat circuits. New weight-nine cat schedule for the logical-zero check uses only six parity checks vs 32 for four adjacent rounds:

    (0,3),(0,4),(0,6),(0,2),(0,3),(0,7).

The actual fanout order remains pivot 0→1,...,0→8; every parity check uses a fresh target, two CNOTs, destructive Z readout. The full weighted distinct-location four-fault census consists of 499,877,490 assignments, 23,372,596 accepted, zero accepted spread greater than four. Orders zero through four meet the reduced-X spread bound separately. The adversarial gap-idle reachability test from the prior packet also passes. Width-four and width-twelve previously optimized schedules pass their independent fault propagation/convolution replay again, with one and nine pair checks respectively.

If any initial |0_L> encoder fault occurs then at most three remain, and one of four complete accepted syndrome rounds is clean, resetting to the unique target syndrome. Otherwise the initial state ideal and each accepted cat/coupling fault contributes at most its count in residual support modulo the checked stabilizer. Thus accepted preparation has residual Pauli weight≤f for total modeled f≤4, with distance-nine correction. The resource check cost is:

| physical zero-state verification | quantity |
|---|---:|
| data qubits |49|
| full stabilizer rounds |4|
| stabilizer measurements |196|
| cat pair checks |408|
| cat preparation CNOTs |800|
| cat-data controlled Paulis |996|
| maximum cat width |12|

These counts exclude initial encoding and final recovery. This replaces a separately verified 98-qubit full Bell resource in the direct Choi assembly; it does not remove the need for verified/distilled encoded magic input. Ancilla |+_L> for later checks can be obtained from this zero state by a transversal H whose own faults must be charged.

## 3. Full noisy direct Choi preparation + transmission: four correlated words

Model actual faults after the 49 Choi-assembly CNOTs, the 49 online Bell CNOTs and 49 H, and bit flips at the 98 measurements. Initial encoded magic and zero state ideal for the exact weighted leading census; physical residuals from their accepted preparation are added compositionally below. The output C's final recovery is ideal; its physical Pauli errors are explicitly retained, not silently removed. Each local Pauli fault acts in one coordinate column throughout the transversal circuit. Four binary shift words are relevant: (u,v) the Bell outcome errors and (x_C,z_C) the output Pauli errors before ideal final recovery. The actual Clifford propagation circuit enumerates all 35 possible nonidentity local fault labels per column. Index the four-bit signature by u +2v +4x_C +8z_C. Multiplicities are

    c = (4,8,6,5,1,1,1,1,1,1,1,1,1,1,1,1).

The first Choi CNOT contributes exactly one fault to each of the 15 nonzero four-bit signatures, rather than assuming ideal resource preparation or independent output noise. The remaining locations yield the two Bell-word labels as previously analyzed.

Decode measurement and output-error syndromes by the prior exact ≤4 table. It contains 136,571 distinct syndromes and accounts for degeneracy of 231,526 small errors. Each error word occupying ≤4 sites is corrected. For a measured outcome beyond that table but at order five choose odd parity (minimum-weight fallback), which is correct for every newly encountered weight-five syndrome because distance nine excludes a conflicting parity at the same small weight. For the output quantum error use any minimum-weight Pauli representative of the chosen parity class. Higher orders are not optimized here.

For five distinct active columns, a wrong word must occupy all five columns and belong to one of the 78,204 exactly enumerated bad-five supports. Every such support sits inside one of the 2,401 Fano-recursive minimum logical words of weight nine. Therefore the residual four-bit logical signature is the bitwise AND of the five local signatures if their support is bad. If fewer active columns occur, the decoder corrects. This reduces the full count to a four-bit zeta transform inversion (independently replayed by all 16^5=1,048,576 possible local signature tuples).

### A correlated-error cancellation that an independent fault count misses

For logical outcome shifts du,dv and a remaining logical Pauli Q=X^x Z^z, the corrected output is

    T P'† T† Q T P |psi>,   P'=X^(v xor dv) Z^(u xor du).

The full matrix tests all 4 ideal branches ×16 incorrect/correct logical signature cases. Only signatures 0 and 9 are harmless: when du=1, dv=x=0,z=1, a logical Bell-u shift and a logical output Z cancel exactly because T is diagonal. A logical X/Y frame discrepancy is not a mere Pauli and cannot be repaired by an output Pauli alone. This result applies for arbitrary input state, not just a computational state.

At five faults, the entire noisy direct assembly + online transmission has:

* 114,407,981,184,287 distinct location/fault-type assignments.
* 306,851,459,124 nonzero residual logical signatures if one merely flags any nonzero component.
* **75,154,044** assignments of harmless correlated signature 9.
* **306,776,305,080** truly malignant assignments, no lower-order malignant events.

The cancellation is small in this uniform assignment ensemble (0.02449% of otherwise counted logical errors), but is exact and illustrates why a logical measurement error and output error must be combined as operators rather than added as independent error probabilities. One can deliberately exploit it when modeling correlated hardware noise.

The preceding shared-support heralding theorem also applies to the four words: if a leading wrong word and a common ≤4-site correction have equal syndrome, their union is a minimum logical support; no proper nonzero normalizer subset exists therein. All other words must be either empty or the whole corresponding support. Thus only identical nonzero local signatures survive the common-support test at leading order, excluding the harmless 9 class. This lowers leading malignant assignments to 3,415,950,720 (98.8865% reduction) but is a heralded strategy, not free rollback on unknown online data. Strict syndrome detection first admits a nontrivial logical at order nine; the analogous constant-signature count excluding 9 is 351,142,792,560.

The integer counts weight all distinct fault-type assignments uniformly. Under a different, explicit independent equal-location law (each location faulty with probability p, uniform nonidentity gate Pauli or bit flip), scale local signatures by denominator 15 and compute exact leading coefficients:

| mode | leading malignant probability |
|---|---:|
| deterministic direct prep+transmission |14,882,540.8130 p^5|
| joint shared-support heralding |2,832,401.9723 p^5|
| strict all-word syndrome detection |1,261,289.3482 p^9|

The exact cancellation subtracts 98.9683 p^5 from naively counting every nonzero signature. Note the direct prep+transmission p^5 coefficient is 4.23% lower than the preceding direct T-injection comparator (15,539,041.9593 p^5), but exceeds the *online-only* coefficient of the previous expensive offline-strict-Choi scheme (4,693,085.7103 p^5). The improvement is primarily lower resource overhead, not better leading probability in every regime.

## 4. Ideal offline code verification versus actual faulty checks

Because the direct Choi assembly is transversal, strict perfect syndrome checks on both halves after its 49 CNOTs would detect every logical-dangerous event below nine faults (accepted stabilizer cosets act trivially). At nine faults, a nonzero logical needs one of the 2,401 minimum supports; all other nonzero normalizer words must have that same support. A constant nonzero two-block Pauli signature has 15 possibilities, of which only Z_B Z_C stabilizes the T-Choi state. Perfect-check offline leading malignant count is therefore 14×2,401=33,614. Under the equal-location Pauli law it is (33,614/15^9)p^9 ≈8.74377e-7 p^9. This very favorable number assumes **perfect code checks**, not available from a noisy syndrome circuit. A logical magic phase error already present in |T_L> is invisible to these physical code checks. We now test the real overhead and added faults instead of identifying this ideal coefficient with hardware performance.

Use Steane-style nondestructive checks on known Choi resource halves B,C before unknown data enters. For an X-error code-syndrome check, use fresh encoded |+> target, CNOT from the selected Choi block(s) to it, and destructively measure target Z. Its logical |+> is unchanged by either control branch, so no logical information is measured. For a Z-error code-syndrome check, use fresh encoded |0> control, CNOT to selected Choi block(s), H on the ancilla and measure Z. Its logical |0> is unchanged, again preserving both logical branches. A shared check X(B,C) uses one common |+> target with two coordinate-matched CNOTs; Z(B,C) uses one common |0> control for two coordinate-matched CNOTs. They extract parity of the code syndromes of the two blocks, not the logical bit. Each measured word's ideal support is in the known classical code. Reject the entire known Choi resource if any verifier code syndrome is nonzero. The ideal ancilla preparations are supplied in this particular online/offline verification census; their residuals compose at ≤4 faults but their higher-order factory faults are not included.

Enumerate the exact fault types throughout the actual noisy code-check CNOT, H and measurement sequence as well as direct Choi assembly and online Bell transmission. Each fault map now contains additional verifier outcome shifts. At leading five-fault failure, any malignant outcome/output word has support F inside a minimum logical support. All verifier error words are supported on F too. Since no proper nonzero normalizer is supported inside that minimum logical, zero verifier syndrome implies every verifier shift is literally zero. Thus leading accepted malignant counts can be computed by filtering the *single-column* signature weights for zero verifier flags, then reusing the exact AND transform. This is not an assumption of a perfect verifier: faults within it can produce zero flag and residual data errors, and those are precisely what survives the count.

For one full independent X/Z check on both halves, test both orders on each block. The best order X then Z on the measured half gives 735 total modeled locations (539 offline and 196 online) and exact coefficient **9,253,802.5192 p^5**, versus 10,769,531.2066 p^5 when reversed. Every first Choi CNOT single Pauli fault is detected in a full-rank verification. A second full round yields 1,225 locations but **exactly the same fifth-order coefficient**: last-check fault types dominate and earlier accepted single faults only contribute zero signatures. Hence repeated checks alone cannot turn the actual preparation into the perfect p^9 comparator. These are total combined preparation+transmission coefficients with ideal initial and output recovery resources, accounting for the extra faults of the checks themselves.

## 5. Joint syndrome schedule Pareto search

The checks can be reordered and shared across halves. Independently enumerate all ordered sequences of zero through four distinct choices from X(B), X(C), X(B,C), Z(B), Z(C), Z(B,C): 517 sequences, 216 with independent full-rank X and Z block masks. Exact physical fault propagation and leading weighted counts give the following Pareto choices (cost = total prep/check/online gate+measurement locations, not offline ancilla preparation):

| sequence | total locations | first-order offline rejection / p | leading malignant coefficient / p^5 |
|---|---:|---:|---:|
| none |245|0.000000|14,882,540.813|
| X(C) |343|101.266667|8,621,750.042|
| X(C), Z(C) |490|235.200000|6,415,240.106|
| **full rank:** X(B), X(C), Z(B), Z(C) |735|441.000000|9,253,802.519|
| **full rank:** X(B), Z(C), Z(B,C), X(C) |784|499.800000|6,887,247.988|
| **full rank:** X(B,C), Z(C), Z(B,C), X(C) |833|552.066667|6,633,130.069|

All full-rank sequences detect every one of the 15 individual direct Choi-prep CNOT Pauli types. The partial two-check option detects 12 of 15 and leaves three undetected, but still retains the four-fault correction guarantee due to physical support confinement. It gives lowest leading coefficient among the 517 searched sequences, at 56.9% reduction versus no verifier. The full-rank shared-check option reduces the complete-syndrome comparator 28.3% despite two extra coordinatewise CNOT layers (833 vs 735 total locations). This is a useful design tradeoff: if wanting complete offline syndrome information, use joint checks; if optimizing the specified leading online-error model alone, checking only the output half may be better. The choice changes when noise and resource costs differ. No global optimum beyond the enumerated schedule family is claimed.

The freeze includes the exact first-order offline rejection coefficient from every single fault that flips any verifier word. Thus at small equal-location p the expected number of known-resource attempts is 1+ap+O(p²), with a from the table/JSON; no unknown data is discarded on this offline rejection. This retry expansion does not include rejection or retry of ancilla preparation itself, and cannot be extrapolated to high p. Conditional logical error on accepted resources has the same leading p^5 coefficients as above because acceptance tends to one.

## 6. Physical composition and what remains unresolved

For accepted verified |0> and |+> preparations, and an initially correct logical encoded magic state with bounded residual Pauli support, total physical fault budget ≤4 across preparation, direct Choi assembly, optional offline joint checks, and online Bell transmission gives ≤4 shifted coordinates in every measured word and ≤4 physical output-error coordinates. Each transversal CNOT can spread an error across blocks but not across columns. The perfect distance-nine decoder and ideal output recovery correct these residuals. The four-fault resource proof must be charged once across the total fault budget, not separately four times in each stage; accepted preparatory resource residuals consume the faults that generated them. If the offline checks reject, their known resource can be discarded before unknown data arrives. This is a compositional physical fault-tolerance guarantee under the listed local model, not a threshold or a complete factory p^5 coefficient with noisy resource preparation.

Raw logical magic-state phase errors still propagate through the direct Choi as a logical Z, and physical code-stabilizer verification cannot see that phase. The previous independent distillation architecture and its raw-state floor remain separate. Logical magic preparation, noisy full quantum recovery without ideal syndrome, correlated cross-column hardware faults, leakage/idle, and physical Clifford-frame implementation remain outstanding. The protected computer still does not derive the underlying TOE or hybrid optical interaction.

Replay: `OPENBLAS_NUM_THREADS=1 python control.py > control.json` (NumPy). All small-code and fault enumerations, Pauli signature convolutions, and leading-coefficient calculations are integer/rational exact; only tiny gate matrix residuals and displayed decimal ratios use floating point. The seeded weight-nine cat optimization and frozen previous width-four and width-twelve schedules are replayed, including the conservative gap-idle reachability checks.
