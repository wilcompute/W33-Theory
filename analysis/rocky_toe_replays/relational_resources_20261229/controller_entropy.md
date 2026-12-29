# A correction alphabet is not its entropy: exact 15-versus-21 tradeoff

This extends the uniform $\mathbb F_3^2\rtimes Q_8$ single-copied-translation-trit experiment in the preceding packet, not the nonuniform finite-genus case. All original controller registers remain accessible coherently; only an inaccessible classical copy of $c\in\mathbb F_3$ exists. The recovery model is a controller measurement followed by a known inverse unitary on the unknown carrier. No data-side joint recovery or physical fault tolerance is claimed.

Primary background: Hughston–Jozsa–Wootters ensemble measurement theorem ([Phys. Lett. A 183, 14–18](https://doi.org/10.1016/0375-9601(93)90880-9)); Gregoratti and Werner, [Quantum Lost and Found](https://arxiv.org/abs/quant-ph/0209025). The particular conditional channel, weights and packing theorem below are project-specific.

## Exact minimum conditional Shannon entropy

Use the ordered input basis (parity odd, two parity even). After copying the first translation coordinate $c=0$, the normalized Choi matrix is diagonal in output-row/input-column coordinates, with diagonal entries
```
0      1/6    1/6
1/6    1/12   1/12
1/6    1/12   1/12
```
For other $c$ cyclically translate the output. This is obtained by averaging the 24 Weyl times quaternion unitaries with the fixed first coordinate. All exact correcting branches must be proportional to unitaries with forbidden element $U_{c,o}=0$. A normalized Choi vector is $|U\rangle/\sqrt3$. Since a unitary has total squared magnitude 1 on its odd input column, 1 on the two even entries in row $c$, and 1 on the remaining even entries, its squared whitened Choi norm is exactly $6/3+6/3+12/3=8$. Positivity of (
ho_c-p|U\rangle\langle U|/3) implies $p\le1/8$. Consequently $H(V|c)\ge3$ bits, with equality iff all eight probabilities are $1/8$. At equality their whitened vectors must be an orthonormal basis of the eight-dimensional Choi support.

One explicit basis includes the two permutations P and Q in the script and six unitary matrices using angles in integer multiples of $\pi/24$. They were found by numerical least squares, recognized as exact angles, and subsequently certified without floating-point assumptions in $\mathbb Q[z]/(z^{16}-z^8+1)$, $z=e^{i\pi/24}$. The script checks all 72 unitarity identities and 64 whitened orthogonality identities exactly. Thus the entropy lower bound is attained. The HJW theorem implements the decompositions by controller measurements, since all original registers are retained. Shared correcting labels can be merged without keeping the inaccessible witness.

## Packing exact eight-outcome ensembles across three leak classes

A correction label shared between two distinct classes must send the odd input entirely to the third row $r$. It cannot serve all three classes. Suppose two labels $U,V$ are shared between the same pair of classes. Let $a$ be their odd-column overlap, $|a|=1$, and $b,d$ their two corresponding even-row overlaps. Orthogonality in both whitened metrics gives
```
a+b+2d=0;   a+2b+d=0
=> b=d=-a/3.
```
Thus the even row vectors of these two labels span dimension two in each of the two remaining rows. In either class, all shared labels belonging to a different odd-output row would have to be orthogonal in the common $c$-even row, because their other whitened supports are disjoint. That is impossible. Therefore the shared-label graph on the three classes either has at most one label per edge (at most three total), or has all shared labels on one edge. At most four labels on a single edge could occur since the odd row probability is 1/2. Four would force the remaining four equally weighted labels of each class to the other definite odd row. But for an ensemble with only definite odd rows the contribution of each row requires rank five: odd branch cross terms vanish, the two even-row one-body blocks are independently proportional to identity by 2x2 unitarity, and their cross entries vanish since no other group can contribute to those entries. Hence at least ten unitaries, a contradiction. There are at most three shared labels overall.

We need 24 class/label incidences. Hence the minimum global alphabet at conditional entropy equality is at least **21**. The cyclic translates of the exact eight-element bank achieve 21: the permutations share one label per edge of the triangle, and the six mixed-row unitaries per class cannot be shared. There are 3 labels with unconditional probability 1/12 and 18 with probability 1/24. The exact optimum among conditional-entropy-minimizing protocols is therefore
```
H(V|c) = 3 bits,
# distinct inverse operations = 21,
H(V) = log2(24)-1/4 = 4.3349625007 bits.
```
In contrast, the earlier minimum-cardinality protocol uses 15 corrections (five quaternion simplex rotations per definite row), conditional entropy log2(10) and unconditional entropy log2(15). The result gives distinct control objectives; it does NOT claim that log2(15) is the global minimum unconditional correction entropy among all possible protocols. Conditional entropy treats the leak label as side information; it is not the entropy of the original controller or its thermodynamic erasure cost without specifying side information and a bath.

Replay `python controller_entropy.py` (NumPy for independent floating-point group/Choi comparisons; the angle certificate is exact Python Fraction arithmetic). 136 exact identities, three direct uniform-group Choi comparisons and 500 random supported unitaries verifying the norm formula.
