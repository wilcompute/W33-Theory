# Pass 13144 (Claude track)

- twin: Wilson-Dirac Hamiltonian on A15, r = 1, one weight for all pairs. First version had half the speed (each pair seen from both ends); fixed. Cell scan 12^3. Hollow 6^3 cells: 1.827 (2), 3.181 (4), 3.492 (2); smooth 1.839, 2.867, 3.422. Charge: 10 Gauss points, slope .0196 .0205 .0192 against .0169, constant drifts .012 to .018, so 11 and 33 are rough.
- round: places on the sphere from the four lowest waves (scatter of radius 1.1 per cent), Levi-Civita transport in the left invariant frame; the sense of the frame (mirror) was tried both ways at half weight, the wrong one gives levels .540 and .787 that are not Dirac's. Grown world of 6994 texts (scatter of radius 8 per cent): both senses fail, lowest .264, pairs only; probably because the weights are not balanced at each text (not checked).
- seed.cpp: ramp for 70 per cent of the rounds at T = .9, then cooled to .2. Rounds 400, 400, 250 (2 seeds), 160. Small seeds 160 to 6000 rounds. Free and purse modes 60 to 300 rounds.
- clump: beam 24, torus 5^3; Z clump data (free gaps) only counts free removals, not used in the paper.
- copies: split / level .0049 .0012 .00031 .000077 at k = .8 .4 .2 .1.
- Known: Wilson fermions on triangulations (Burda et al., Brower et al. type work), Kaehler-Dirac copies, cosmological constant problem.
- No parallel commits since 37ecda5b4.
