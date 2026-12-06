# Joint maximum-likelihood decoder for the native gauge macro

Reuses the 41-gate, eight-block `[[9,1,4]]_3` Clifford macro, each gate transversal over nine columns, from `analysis/native_unification/exact_faults.js` at f15426aec56cb20662a8764a04ab7487185fc169. The ensemble has two distinct uniformly chosen columns, with independent uniform propagated nonidentity location–Pauli assignments per chosen column. Gate types with more Pauli choices therefore carry higher weight. These are conditional exact ensemble frequencies, not a hardware noise threshold.

For a fixed column pair, reconstruct the 1,056 propagated eight-block column patterns and their multiplicities from all 1,912 location–Paulis. Their Cartesian product is weighted by the product of the counts. Each resulting error has eight stabilizer syndromes, sixteen logical Pauli coordinates, and four logical Gauss displacements. Sum integer weights over all pairs of columns yielding the same syndrome and logical Pauli coset; this folds both stabilizer degeneracy and correlations into the Bayesian decision. For syndrome-only access, each row contributes its maximum weight. Given an independent ideal Gauss readout, split each row by the measured four-charge vector and sum the within-charge maxima. These are optimal for the respective information models: conditional exact-correction success cannot exceed the largest compatible posterior coset mass. A Pauli representative of that coset is a recovery.

- 131,606,784 weighted configurations; 39,429,552 different joint syndromes.
- Independent minimum-weight baseline: 55,518,000 errors, 42.1848%.
- Joint syndrome-only ML: 207,480 errors, 0.1576514475%.
- Joint ML with exact logical Gauss readout: 87,192 errors, 0.0662519039%.
- Joint ML with independent 2% symmetric error on each of four Gauss readout trits, but exact stabilizer syndromes: 90685.65542 expected errors (0.06890652%). The replay explicitly multiplies by the trit channel numerators (98 on a matching trit and 1 on each of the other two outcomes), then takes the best posterior separately for each observed Gauss value.
- Ambiguous syndromes: 20,064; at least one collision at equal Gauss charge in 3,306 of them.
- Exact flags for the two columns would be sufficient for zero failures in this ensemble. All 81 two-carrier error patterns give distinct syndromes on each specified pair in the actual code; alternatively distance four ensures identical-syndrome errors on that pair differ at most by a stabilizer.

The Gauss information here is an additional nondemolition measurement of known logical Gauss generators on the physical sector, not a rule that all inferred corrections must have zero Gauss charge. A nonzero measured charge requires a corresponding compensating correction. A clear residual ambiguity occurs on block 0 alone: the propagated errors consisting of Z on columns (0,4) and Z on (1,3) have the same syndrome `01010001` and zero logical Gauss displacement, but different logical Z phases (1 and 0). Each error is supported by the circuit's actual propagated column patterns.

No claim for same-column faults, an unknown number of faults, imperfect ordinary stabilizer syndromes, or the quantum circuits for measuring Gauss readout. The benchmark does establish that correlation across blocks is more informative here than independently decoding blocks then checking charge.

Replay: `node --max-old-space-size=1200 replay.js`; optionally shard with `replay.js 0 4`, `replay.js 1 4`, etc. Sum the disjoint partition counters. All packed integer counts are below the exact-integer limit and partitions group by syndrome alone, so no competing posterior is split.

