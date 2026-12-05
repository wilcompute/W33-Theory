# Physical outgoing syndrome jointly fault-tested with timing checks

Extend the prior 12-check timing-cat circuit by adding three successive rounds of physical outgoing X/Z parity checks. The fresh ancillas are verified off data, couple once transversally, and are read individually and summed. If all outgoing rounds report the same syndrome and its timing record matches a prior decoder entry, use that correction coset; otherwise leave the frame unchanged. For an allowed early single fault the terminal rounds are noiseless and the old decoder is recovered. For a terminal fault compare the residue after the same policy to the set of zero- or one-edge Pauli errors modulo the whole outgoing stabilizer/carrier check space.

Across the 24 protected reversal points, the replay counts 2,239,140 outgoing prep, verification, weighted contact, and readout fault assignments. Of them, 1,209,012 ancillas are rejected before touching data and 1,030,128 are accepted events. All tested earlier faults are corrected as before; each accepted terminal event leaves at most a correctable singleton, with zero harmful conflicts in the enumerated model. Exactly 31,392 late terminal failures are invisible in every recorded digit and leave a singleton. Thus exact clean physical output is a strictly stronger goal that fails even here.

Scope: stagewise clean input, one listed circuit fault (no idle fault sites), and the prior gauge-preserving transport subset. This is not a composable two-fault threshold, full noisy execution across arbitrary preexisting input faults, or a layout of gauge-native nearest-neighbor extraction. The X readout is represented by the equivalent Fourier-basis circuit; separate wrapper locations are not counted.

From this folder, run:

    node replay.cjs ../../rank_four_pascal_and_coherent_probes/timing/timing_extract.js ../../rank_four_pascal_and_coherent_probes/timing/cert.json | cmp - results.json

The base files are from commit 20a60882a80f5c1a63e752d07543846073f9f4e3. The patch is scoped to adding the outgoing replay to the prior decoder audit.

Set `ROUND=1` or `ROUND=2` before the same command to replay the controls saved in `round1.json` and `round2.json`. For one round, 7,140 accepted terminal fault assignments collide with prior cases such that their prescribed exact early correction leaves a residue beyond the singleton class. Two rounds suffice for this circuit and case model: in projecting the three-round analysis to the first and last rounds, the discarded fault-free round necessarily agrees with a retained round; no new two-copy unanimous decision can therefore match a different prior coset. The two-round replay checks this explicitly over 1,492,760 listed assignments.
