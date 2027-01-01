# Update after parallel Pass 13180

[Pass 13180](../../PASS13180_LADDER.md) makes the six-carrier branch nondegenerate in family weights through its height price. This is a real obstruction to using the old code as a passive ground memory. Its Gauss-plus-height model also leaves no local logical trits when all heights are enforced. That agrees with the warning about imposing flatness. The new star result applies to a different, explicitly specified channel.

## Exact protection against the common ladder

Take two addressable six-carrier cells in the old fixed two-row branch. Write |n> for normalized singlet minor products from [the earlier construction](../action_response_20261231/singlet.md). For each permutation n of (0,1,2), pair it with m=(2,2,2)-n. Encode even and odd permutations separately with amplitudes 1/sqrt(3) on |n>|m>.

The actual family counts of the two cells are 3-n_i and 3-m_i. Each total is four in every term. Thus any common diagonal field, even time-dependent, acts by a scalar. The height sum for weights (0,1,2) is 12. This cancellation holds before compression. In contrast the two bare single-cell orbit sums have respective height multisets {4,7,7} and {5,5,8}. They agree through the second moment but have opposite centered third moments. The individual cells dephase.

Erase the two modes of the same known family in both cells. The retained counts specify n and m, killing off-diagonal environment terms. Each lost family at fixed count is a maximally mixed symmetric spin, and the ordered pair of counts runs uniformly through (1,3),(2,2),(3,1) in either logical state. The complementary channel is constant. ladder.py traces the actual twelve-mode Fock vectors and checks all nine choices. Different erased families in the two cells leak the bit. The largest element of the complementary-channel discrepancy there is 1/12.

## A gapped parent in the two-cell branch

Let s_i=n_i+m_i-2. Penalize sum s_i^2 with coefficient J>0, add I-Q tensor Q with Q the 210 orbit projector, and I minus the projector averaging the simultaneous cyclic permutations. The three positive terms commute. In the seven-dimensional fixed-total sector only the paired orbits and the central 111,111 state occur. The spectrum is 0 twice and 1 five times. The extra ladder, after subtracting a constant, is epsilon(s_0-s_2). It preserves this sector. On the complement, integer counts and sum s_i=0 imply

    J sum s_i^2 + epsilon(s_0-s_2) >= (J-|epsilon|) sum s_i^2 >= 2(J-|epsilon|)

for J>|epsilon|. Thus the two-dimensional minimum survives with gap at least min(1,2(J-|epsilon|)). The numerical tests include both signs of the tilt. An average per-carrier ladder must be converted to the corresponding total coefficient.

The locking term and simultaneous orbit selector are supplied interactions. This is a two-cell model, not twelve indistinguishable carriers in one symmetric cell. Other shapes, intercell swaps, unequal local ladder prices and simultaneous independent family losses are outside the theorem. There is no claim that the cosmological vacuum selects these counts or that the mediator of selector.md realizes this two-cell Hamiltonian.
