# Autonomous activation histories detect bipartiteness exactly

Generalize the many-cell stage-label model to a connected simple graph G on n vertices. For each edge allow the same two elementary energy-conserving encoded transitions: on 00 or 11 flip both labels with identity on data, and on 01 or 10 flip both while swapping their attached data qutrits. Every history begins and ends at all blank if it is a closed activation history. All such permutations form a group by concatenation and reversal.

For a bipartite graph, parity of active sites in one color class changes at every transition. Births and deaths occur equally often in a closed history (the number of active sites changes by ±2), hence the number of hop swaps is even. Thus the holonomy is contained in A_n.

For any length-two path x-y-z, birth at x-y, hop y-z, hop x-y and annihilate y-z implements an adjacent three-cycle of data while restoring all blanks. The length-two path three-cycles of any connected graph generate A_n: choose a spanning tree, inductively delete a leaf, and use the three-cycle on leaf-neighbor-neighbor to extend A_(n−1) to A_n. Conjugation by A_(n−1), including inverse cycles, generates all cycles involving the leaf; the base n=3 is immediate. For n=2 no nontrivial closed swap occurs. Hence a connected bipartite G gives exactly A_n.

If G contains an odd cycle v0,v1,...,v_(2k), birth on v0-v1, keep v0 active and hop the second activation along v1,...,v_(2k), then annihilate across the closing edge. Exactly 2k−1 swaps implement an odd permutation. Together with A_n this generates S_n.

This is a topology-dependent permutation group of *reachable closed histories* under the specified activation rules. It does not claim the time-independent sum of those transitions deterministically chooses any given history; amplitudes can interfere. It remains permutation control, not arbitrary quantum control. The same elementary rules on the W(3,3) point graph yield S_40 and on its bipartite Levi graph yield A_80. The difference is operational graph bipartiteness, not simply a count.

Executable census checks all connected labeled graphs through five vertices and selected six-vertex graphs, plus W33 incidence reconstruction. The general theorem is the argument above. The extension is based on the stage encoding of manycell.md and the standard elementary generators of alternating groups.
