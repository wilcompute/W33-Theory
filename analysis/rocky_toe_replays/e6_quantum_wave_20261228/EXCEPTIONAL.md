# Clock, hierarchy, Hesse intertwiner and a corrected E7 selection rule

## Modular exchange on the same 27 states

The time column of the projected weights in gravity.py is 3n/2,
where n=-1,0,1 with multiplicities 6,15,6. Choose a faithful reference
density proportional to exp(-beta(n+1)). Its modular Hamiltonian is beta n
up to a constant. Acting on a separate uniform probe for parameter
2 pi/(L beta) advances it by U=exp(-2 pi i n/L), precisely the time phase
of the gravity state at a coordinate displacement -4 pi/(3L), with
populations held fixed. This does not evolve the wave amplitudes.
The reference density itself is stationary.

On a ring of L record states the sum of squared link residuals
||psi_{j+1}-U psi_j||^2 is a positive static constraint with a zero-energy
history. Conditional evolution advances by one exchange per link. clock.py
checks L=9. The probe overlap at separation m is (15+12 cos(2 pi m/L))/27,
never zero. The external record is essential to distinguish all steps.
This construction neither chooses the orientation nor generates new records
or a monotonic arrow. It does not replace the [live exchange selector](../dynamic_modular_eligibility_20261223/README.md).

If the three levels are used as a transfer operator, the per-state ratio
is exp(-beta). A cycle determines the product of beta and the modular step,
leaving beta free. The three different ratios in clock.json have identical
exchange unitaries. Even at beta=2 pi the total level populations also
include degeneracies. This is a counterexample to inferring the hierarchy
from periodicity alone. See [Connes and Rovelli](https://arxiv.org/abs/gr-qc/9406019).

## Two different H27 actions

Use the complex Albert cubic in trinification coordinates
N=det A+det B+det C-tr(ABC). For qutrit Heisenberg matrices U generated
by cyclic shift and clock, the three SU(3) matrices (U,conj U,I) act as

    (A,B,C) -> (U A U^T, conj(U) B, C U^dagger).

This preserves N by determinants and cyclic trace. Put
T[-i-j,i-j]=A[i,j] modulo three. Both shift and clock transform the
first index by conj(U) and leave the second fixed. Thus [T | B | C^T]
is an explicit intertwiner to nine conjugate qutrits. The centre acts
by omega squared. All 27 group elements are tested.

Separately the nine Hesse vectors from (0,1,-1)/sqrt(2) yield projectors
P_i. Their Gram matrix has diagonal 1 and off-diagonal 1/4, so they span
the complex matrix block. The coefficient of xyz in det(xP_i+yP_j+zP_k)
equals the squared column determinant of the three vectors. Among the
84 triples, 12 vanish and 72 give 3/8. Thus the Albert cubic restricted
to one block distinguishes the Hesse lines. Projector conjugation kills
the centre, so this encoding alone cannot intertwine with the charged
27. The two computations must be kept distinct. Compare the native
[charge cubature](../../2026-11-14_E6_180charge_cubic_cubature.md)
and [Weyl-Heisenberg dependencies](https://arxiv.org/abs/1211.0215).

## E7 field labels change the needed singlet power

Compare [Pass 13112](../../PASS13112_ROUND.md), its
[spectrum](../../toe_pass13112_higgs.py), and the paragraph after
the light Higgs proposition in [the paper](../../../papers/toe/toe.tex).
The paper's one-singlet statement needs a field label. Write n_0=n,
n_1=n', N=n-n'. The respective classes are

    q=n, qc=n-alpha, L_i=n_i-2 alpha, R_j=n_j+alpha.
    q+qc-L_i-R_j=(i+j) N.

This equality retains the flat twist. With both Higgs conjugates from
the primed 16, the monomial needs TWO Nbar insertions. One leaves fibre
degree +3. If the extra unprimed conjugate L_0 is light, then
q qc bar(L_0) bar(R_1) Nbar is exactly neutral. This explains how the
one-singlet channel can survive in the special branch. The matrix below
is an algebraic test, not a claim all four pairs are light.

| left | right | Nbar count |
|---|---|---:|
| unprimed | unprimed | 0 |
| unprimed | primed | 1 |
| primed | unprimed | 1 |
| primed | primed | 2 |

exceptional.py builds the 126 roots as D6 + A1 plus a chiral spinor
doublet and verifies reflection closure. Nbar lowers the doublet label.
For each primed leg first bracket its corresponding family with Nbar.
Then bracket each resulting quark with its conjugate Higgs. The two
outputs are opposite D5 roots, so their Killing pairing is nonzero.
This constructs a nonzero Lie-algebra tensor on the chosen components
for all three colors and four weak-sign choices per row. It does not
compute a superpotential coefficient. The internal wavefunctions,
mediators, summed diagrams, mode types and singlet vacuum are still
needed. No numerical Yukawa matrix or proof of a nonzero integrated
vertex follows. This note leaves the other track's manuscript unchanged.
