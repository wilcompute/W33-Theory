# Genus births release locally writable, usually non-independent syndrome digits

The [parallel single-flip result](https://github.com/wilcompute/W33-Theory/commit/5494515621a927e2074d1cd6ae64fab9cd4aab4c) says a Heawood genus increment merges three faces and removes two independent face stabilizers. This replay extends its rotation-system generator to check both the local logical operator and the interaction of two candidate increments.

## One step: a weight-one logical appears

Choose the CSS convention with face Z checks and vertex X checks (exchange X/Z for the dual convention). All three edges incident to the reversed vertex have zero coefficient in every new face vector. The restriction of the three removed face vectors to these incident edges has rank exactly two, on **all 47,264 upward flips**. Hence any independent pair of columns supplies two single-edge X shifts commuting with the new stabilizers and detecting linearly independent lost Z syndromes. Each newly available syndrome digit is writable by a one-edge Pauli (possibly rescaled and paired with a dual linear combination of the old checks). In particular the relaxed code has distance one, not newly protected storage. This does not depend on distances of the other logical qutrits. Moreover, the same physical single-edge X remains logical after any further nested face relaxation with the same vertex X-check space: it commutes with the smaller Z-check space, and it cannot become an X stabilizer because the X-check space did not change. Purely monotone genus growth cannot protect these births later without a non-nested code deformation, growing the register, or new checks.

Writing the two X shifts as A and B, the outgoing ground space identifies with the incoming ground space tensor two qutrits via the isometry `|psi> |j,k> -> A^j B^k |psi>`. Different sectors are orthogonal by the old check eigenvalues, and the dimension ratio is 9. The reverse operation must retain or measure those two syndrome digits. One coherent reset construction is to extract the two lost check values into ancillas and then apply controlled inverse shifts. This does not assume the *extraction* is edge-local or physically free, and does not construct a Hamiltonian implementing a genus change.

## Two steps: shared entropy depends on the actual faces

Let T be the original face rowspace and U,V the two relaxed rowspaces from distinct upward flips. The shared syndrome digits form the intersection of the annihilators of U,V in T*, of dimension `dim(T)-dim(U+V)`. In face coordinates T is the quotient by the single all-faces-sum relation. Each merge releases the annihilator consisting precisely of zero-sum functionals supported on the three merged faces. The common dimension is therefore max(0, size of intersection of the two triples minus 1). The replay independently verifies the rank and face-triple computations.

| Shared digits | Pairs | Final after both flips |
|---:|---:|---|
| 0 | 15,904 | +2 genus; final rowspace is exactly U intersect V |
| 1 | 38,640 | Not a nested relaxation of both branches |
| 2 | 60,032 | 20,272 yield +1 genus with U=V=final; 39,760 are not nested |

There are 114,576 unordered pairs of distinct upward flips from a specified starting rotation. Thus only 13.88% compose into two independent releases. The two coordinate flips always commute as operations on orientation bits; their *interpretation* as monotone injections of protected codes does not usually compose. In a genuine +2 square the independent commuting X shifts can carry four coherent syndrome digits with a compatible common basis. This says nothing about dynamical branch selection, continuum constraints, or topological protection of those digits.

Replay: `node genus_diamonds.js`. The pinned source supplied graph and face conventions; the incident-edge ranks, pair census, overlap law and coherent/weight-one interpretation are new relative to that source.
