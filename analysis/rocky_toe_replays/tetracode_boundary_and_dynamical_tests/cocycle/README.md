# Actual tetracode condensation is distinct with fixed bulk labels

The [incoming report](https://github.com/wilcompute/W33-Theory/blob/1c057f9c54dfabc97054d6f918c3de14102e70ce/analysis/TOE_20261206_NATIVE_DUALITY_FRONTIERS.md) identifies the actual completion stabilizer H_c as a nonzero 1-cocycle complement in G=A⋊S4, A=F2^4/<1111>. The earlier [condensation](https://github.com/wilcompute/W33-Theory/blob/1e921369b413f49def57c14eac61f63038f254eb/analysis/rocky_toe_replays/photon_pole_and_twist_certificate/condense/README.md) treated the standard zero-section H_0. The two are not conjugate in G. They have the same abstract residual D(S4), but **different condensates and branches with the bulk labels held fixed**.

Identify G/H_c with A using representatives (a,1). The S4 action on coset coordinates is affine, k:x↦kx+c(k). On the character basis e_χ of Fun(G/H_c), its action is e_χ↦(−1)^<c(k),kχ> e_(kχ). The explicit prior Fourier functor sends this electric algebra to a normal-flux algebra on G'=A*⋊S4. Products still satisfy e_χ e_ψ=e_(χ+ψ); the A* action is trivial, flux grade is (χ,1), and the S4 action retains the displayed electric phase. In particular the all-ones normal flux, fixed by S4, is decorated by its sign character, because the actual c has odd binary parity on each adjacent transposition. The size-six weight-two flux orbit also carries a nontrivial stabilizer character. The identity flux remains undecorated. Unlike the zero-section condensate, only the vacuum remains a common constituent of the two parent condensates.

To characterize the relation, (a,k)↦(a+c(k),k) is a group automorphism mapping H_0 onto H_c. Its Fourier-dual change is the phase tensorator with normalized 2-cocycle
    α((χ,k),(ψ,l))=(−1)^<c(k),kψ>.
The 1-cocycle equation and equivariant pairing directly give the 2-cocycle identity. This tensorator decorates a flux centralizer action with the quotient of α on the two commuting orderings (inverse signs coincide here). For all-ones flux and a transposition the ratio is −1, which is impossible for a coboundary on commuting elements. This is a nontrivial electric decoration, **not** a change to the bulk 3-cocycle or evidence of inequivalent unlabeled bulk categories.

The replay reconstructs c from the nine actual tetracode words instead of inserting precomputed rows, checks exactly 192³ phase identities, computes both residual branching matrices by restriction of flux-centralizer characters, and tests the dual vacuum constituents. Each branching matrix has 62 nonzero entries and residual category D(S4). Nonetheless 72 of 146 parent rows change when each parent anyon label and each projected S4 label is kept fixed. Character diagonalization is numerical with dimension and integrality tests; the cocycle, character decoration and automorphism proofs are exact. Run `OPENBLAS_NUM_THREADS=1 python3 replay.py`.

## The same fixed holonomy can become confined

Use the classical flat-sector endpoint of the [companion microscopic gauge–Higgs model](../higgs/README.md). For each fixed commuting G-holonomy pair, compute the zero, one or two units of JL cost using fixed cosets for the chosen complement. The joint histogram (rows H₀, columns H_c) is
    [[5, 6, 10],
     [6, 26, 23],
     [10, 23, 37]].
Only five of the 21 zero-cost labels are shared, and 78 of the 146 fixed sectors change confinement energy. For example, a bare transposition and the identity cost zero for H₀ but JL for H_c: the transposition's c value has odd weight, whereas every (1−k)x has even parity. Both models have the same energy histogram after relabeling, as expected from the G automorphism. This gives a concrete discriminator in the same microscopic Hamiltonian family when the background holonomies are calibrated and held fixed.
