# Pass 13145 (Claude track)

- frames: balls of radius 2 or 3 steps, classical scaling of step counts, Procrustes on common texts, handedness by the top eigenvector of the sign matrix, spin signs by trios. The electron needs no lengths beyond the maps. Energies times radius; radius = sqrt(3 / mean of the first four sound levels) with the same weights. A first version had the sound operator at half strength (everything off by sqrt 2); fixed by the rule sum w e e = 2, not by fitting; the A15 torus checks it independently (first level 1.755 periodic against 1.732, 1.518 antiperiodic against 1.5).
- choices made: map radius, Wilson strength 1, minimal correction of the pair vectors. Two steps: 1.5001, 2.4977; three steps: 1.4975, 2.4911; without correction 1.5246, 2.5366.
- untidy world: mirror clashes 686 (2 steps), 255 (3 steps) of 47000 pairs; sign clashes 1267, 320 of 80664 trios.
- turning per area: see data/toe_pass13145_turn.json; minus sign = order of composition (path a c b a), positive curvature.
- memory: seeds 840, 1388, 1936, 2932 = midpoint refinement of closed worlds 120, 194, 268, 406 (only the first is round). Growth by half, 250 rounds at .9. Pressing 5880 down to fewer texts did not work: no text could leave at this shaking.
- drop: positions of the gaps in a clump taken as the k closest places, not the true relaxed positions. k <= 9.
- left: M0 = .8, Wilson 1. Known (Kaplan). Hypercharge sums vanish (textbook).
- No parallel commits since 37ecda5b4.
