# Pass 13147 (Claude track)

- lengths: all lengths and clocks solved together (A15, boxes 4 and 6). light: gamma = 1 with nothing left over, which led to the proof. clock: reduced equation, complex step derivatives (the finite differences used first gave false violations on random floors with very flat families).
- Known before: Regge 1961; Hamber and Williams (Newton in Regge gravity); Glickenstein 2011 (conformal variation of curvature). New here: use on our floors.
- sea: exp(-phi/2) H exp(-phi/2), A15, k grid 2 x 2 x 2, Wilson 1 and .5. Conformal waves only.
- keep: 5880 to 9000, 1000 rounds, second wish 0, .1, .5, two seeds each. A first launch never ran (a text patch failed) and was repeated.
- sphere: start from the four lowest waves, then unfold.cpp (45 s per world). First solver shrank the world to a point; a loosening schedule left more folds. The strong wish worlds do not start as a cover of degree one.
- molecule: first version (point nucleus) had the single atom at -.70 instead of -.50 and was discarded; cloud width .27 and .22 a0 set by the single atom. Boxes 10 and 9.2 a0. H2 from all pairs of 23 orbitals: upper bound on the grid.
- twist: flipped spin signs of pairs through a disc, A15 torus 4^3.
- Parallel commit da71677f6 (Life 0.63, L678 to L708) appeared during this pass: L689 and L690 have the weights and Newton's law on the Freudenthal cubic floor, exactly and first. Here: any flat floor, the exact length-clock relation, numbers. Own claims renumbered to L709 to L716, Life 0.64.
