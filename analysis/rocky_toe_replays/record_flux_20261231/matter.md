# Does orientation act like charge?

## Which symmetry would forbid mixing?

On the paired orientation basis |+,->, |-,+>, the diagonal cycle charge is zero on both states. Its conjugation average leaves the flip untouched. The difference charge has eigenvalues 2 and -2 modulo three. Its conjugation average kills the flip. A separately conserved difference charge would therefore exclude a bare mixing term. It can still be compensated by charged degrees of freedom. The simultaneous exchange symmetry by itself does not impose that extra conservation law. The logic is consistent with [the previous mixing test](../orientation_index_20261231/orientation.md).

## A conditional family arithmetic test

Assume an ordinary independent Spin x Z3 symmetry of four-dimensional left-handed Weyl fermions, no inflow and no additional compensating sector. As in the [earlier spurion analysis](../all_rank_polar_20261222/matter.md), use the untwisted [Dai-Freed test, Hsieh Eq. 2.32](https://arxiv.org/abs/1808.02881). For signed representatives 0,+1,-1 the cubic sum must vanish mod 9 and the linear sum mod 3. The latter follows from the former. Also impose the standard unit SU(5) instanton test with 2T(10)=3, 2T(5)=1. These are selected consistency tests, without a claim of sufficiency for the combined gauge group.

For a nonsupersymmetric SU(5) generation with charges a,b,c on the 10, conjugate 5 and singlet, take a and b nonzero and c=0 to include an absent or neutral singlet. For g identical generations test

    g (10a + 5b + c) = 0 mod 9,     g (3a+b) = 0 mod 3.

At g=3 only (1,1,0), (1,-1,1) and their negatives pass. For the universal charged 15, the smallest g is three. Even allowing the overall sign to vary across three such generations, all three signs must agree because 15 times their sum vanishes mod 9. Both aligned choices work. With the same nonzero charge on every component the pure cyclic minimum becomes nine for a 16, and one for a 27. Complete exceptional multiplets can erase the inference. An E6 center element acts uniformly within an irreducible 27 and does not supply independently adjustable cycle charges. This is not a prediction of the number of generations.

In the table the last four columns are required scalar charges h_u, h_d in 5 and conjugate 5, the four-fermion 10^3 conjugate-5 charge and the charge of conjugate-5 times singlet times the up Higgs. The first two come from the up and down Yukawa terms. A single conjugate Higgs pair would require h_u+h_d=0, impossible here since b is nonzero. All g=3 cases also forbid the direct singlet neutrino Yukawa with those assignments. Allowing extra scalars or breaking the symmetry changes the conclusion and can reopen mixing. We have not derived these charge assignments from the previous Wilson slab.

## Antimatter test

Use a three-dimensional Wilson-Dirac test Hamiltonian with Pauli matrices tau for the two orbital levels and sigma for spin,

    H_e = lapse [sum tau_x sigma_i sin(p_i-e A_i)
                     + tau_z (m+sum(1-cos(p_i-e A_i)))] + e Phi I.

The electric coupling e, the uniform positive lapse and external potentials are inputs. With K complex conjugation use C=tau_y sigma_y K, P=tau_z and T=i sigma_y K. charge.py verifies C maps H_e(p,A) to -H_(-e)(-p,A), while P and T separately map it to H_e(-p,-A) in this matrix convention. The combined matrix product is also checked. The common lapse multiplies both charged kinetic spectra. These are one-particle covariance identities at constant background, not a proof of an interacting CPT theorem or a physical prediction for free fall.

On a three-link ring at momentum 2 pi/3 and flux 2 pi/3, reversing the signed clock changes the sign of the generator. Reversing charge changes the Peierls shift inside the cosine. One maps -0.3473 to +0.3473, the other to +1.8794 at fixed momentum. Thus the two operations are experimentally distinguishable in principle with a momentum and flux reference. Clock reversal alone does not implement charge conjugation.
