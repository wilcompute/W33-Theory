# The rank-four gluing law needs three-site information, not a picked order

Use the previous rank-four binary Singer hyperplane D={0,1,2,4,5,8,10} in Z/15. A circular order is good when all seven undirected consecutive differences and all seven consecutive sums are distinct. These are the orders with simple primal and dual graphs and the prior exact CSS distances (3,4).

The Frobenius multiplier j→2j is an actual symmetry of the trace hyperplane, including its additive labels. Its square fixes exactly three points and swaps the other four in pairs. On a 7-cycle, a nontrivial dihedral involution fixes exactly one point. Therefore no cyclic order, even up to reversal, is invariant under the Frobenius subgroup. An equivariant deterministic rule selecting one order from the symmetry-preserving input is impossible. The four good orders form one orbit of length four.

## A finite local selection rule, with certified minimal scope

Classify each word by its orbit under entrywise Frobenius and reversal, and add the same function of consecutive words around the heptagon. Eight bad orders have exactly the same pair-orbit histogram as each good order. No additive pair energy of this kind can separate the good orbit, even with arbitrary real coefficients.

For consecutive triples an unweighted local exclusion rule suffices. Give energy one to each occurrence of any of the following seven orbit representatives and zero otherwise:

    (0,5,1), (0,5,10), (1,2,5), (1,2,10), (1,4,10), (1,5,10), (5,1,10).

The rule does not name or choose a ground order, and it preserves the Frobenius and reversal symmetry. The exact set-cover census checks every good-free blacklist of fewer classes and finds no solution; at seven classes there are three. This minimum is for **unweighted local exclusions** in the given orbit alphabet, not a lower bound on a broader energy family. The motif table comes from search, not from a first-principles Hamiltonian. Local means three consecutive sites of the face register, not bounded distance under an unrelated physical embedding.

## Extra: selecting geometry coherently instead of breaking the last symmetry

Use the number of duplicate difference and sum pairs as a diagonal penalty H0, and propose a reversible move between circular orders by swapping adjacent entries. The swap graph is connected and 7-regular. Let H=H0−tA, t>0, with A the adjacency of that graph. Perron–Frobenius gives a unique positive symmetric ground vector for this finite register. Its projection onto the four good orders is proportional to their uniform superposition. In units of the penalty, for t<1/7 its probability outside the good orbit is bounded above by (7t/(1−7t))²: project the eigenvalue equation onto the excited-cost subspace, use ground E≤0 and QHQ≥(1−7t)Q.

Counting shortest paths and their positive-cost energy denominators gives the leading off-diagonal Feshbach entries at E=0: −t⁴/2 between Frobenius neighbors, and −19t⁵/8 across opposite orders. None of those paths visits an intervening zero-penalty order. These are leading virtual mixing coefficients of this finite supplied swap model, not a universal geometry selection dynamical law.

Replay: `python -B order_selection.py | cmp - replay.txt` (Python standard library).
