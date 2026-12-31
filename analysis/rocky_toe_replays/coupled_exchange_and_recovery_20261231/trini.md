# The ten pentagram exchanges: memory-dependent trinification recovery

The late parallel pass 13165 (7ea9958263e8a26b433363fda5e4ad6ff013fd4b)
found that the six short K4 edges generate A2+A2+A2, dividing the
actual E6 27 weights into three blocks of nine. Four long edges
generate four commuting involutions and mix the blocks. Its averaged
one-step block matrix has diagonal 8/9 and off-diagonal 1/18.
The new investigation uses the same root embedding (record_gluing
incidence.py pentagram function) and E7 coset weight construction
(entropy_constraint clock.py labels function); these functions are
transplanted into the standalone script, not rewritten as invented
permutations. All new results refer to the selected short/long
assignment; other assignments remain possible.

## 1. The averaged three-block Markov model is not closed

Let S be the sum of the six short 27×27 reflection permutation
matrices, L the sum of the four long ones, x>0 a supplied relative
long-mark fugacity. The exact one-return population step is
Q_x=(2S+xL)/(12+4x). Let T have the three indicator columns of the
actual nine-element blocks, U=T/3, U^T U=I. Then M_1=U^T Q_x U
is the averaged 3×3 block step (as in the parallel report).
But it is not strongly lumpable! Direct integer calculations give

    T^T L T = [[20,8,8],[8,20,8],[8,8,20]],
    9 T^T L² T − (T^T L T)² =
    [[120,-60,-60],[-60,120,-60],[-60,-60,120]].

The second is nonzero. Thus the true two-return block transition
U^T Q_x² U is greater than M_1² in PSD order, with difference
x²/(81(12+4x)²) times the displayed second matrix (exact).
At x=1 the two nontrivial eigenvalues of M1 are 5/6 but the full
27-state update's next two eigenvalues are .85480866. Even if the
input was uniform within each block, its internal distribution
stores additional memory, and the projected evolution does not
compose from the blocks alone.

A complete stronger analytic certificate is the exact Krylov
identity on a block contrast v=T_0−T_1. Write A=2S+xL (unnormalized).
Then

    [A³−(18+6x)A²+(72+84x+8x²)A−(240x+72x²)I]v=0.

The 3-column Krylov Gram determinant is 41472 x^4(x−2)^2,
so generically the compressed block contrast has precisely three
spectral branches rather than the single eigenvalue of the reset
model. The normalized autocorrelation of this contrast obeys
the displayed cubic recurrence after appropriate normalization.
The script records the full 27×27 characteristic polynomial.
This gives an exact example of a physical symmetry sector that
cannot be described by its populations alone: aggregation loses
information relevant to later dynamics.

## 2. Correlated exchange histories restore endpoint trinification

All sixteen products of the four commuting long reflections were
checked: only identity preserves the ordered blocks, and only
identity preserves even the unordered block partition. Thus one
cannot choose a nontrivial product of distinct long gates to fix
the symmetry just from their commuting property.

However, the full ten-gate action on the *ordered partitions*
has an exact transitive orbit of 240 states. Every generator is an
involution, and the starting partition has six short self-loops.
With independent weights 2/16 for each short gate and 1/16 for
each long gate this produces a symmetric irreducible aperiodic
Markov chain; the stationary measure is uniform. The return
probability tends to 1/240.

Consider a correlated block of n completed excursions conditioned
on returning to the initial ordered partition. All resulting
permutation products preserve the three nine-dimensional blocks
at the endpoint. A finite bridge can be selected without
discarding attempts via the exact finite-horizon Doob rule
p(g|b,r)=w_g h_(r−1)(g b)/h_r(b), where h_r is the probability
of reaching the starting partition after r further gates.
One can compute h_r exactly in integer weights, normalizing by
16^r. This is a supplied conditional schedule with retained
partition state and horizon, not autonomously realized primitive
dynamics or nonperturbative matter stability.

The original mark probability of a path is 2^(-cost/2).
Conditional Shannon entropy therefore satisfies

    H(path|return) = (1/2) E[cost|return] + log2 P(return).

The asymptotic penalty is just log2(240)=7.90689 bits per whole
block, not a fixed penalty per exchange. In the exact 240-state
integer-weight recurrence through 200 completed excursions:

| excursions | return probability | bits per tick conditioned |
|---:|---:|---:|
|1|.75|.430827|
|8|.143597|.443280|
|32|.005489|.463583|
|64|.004174|.480998|
|128|.004166667|.490497|
|200|.004166667|.493918|

The rate tends to the original 1/2 bit per primitive tick.
This is a direct cross-connection between symmetry and the
exchange information budget. But intermediate leakage is not
small: at the midpoint of the 200-step block, probability that
the ordered partition differs is .99583328. Thus eventual
block restoration is NOT a proton stability mechanism. A local
continuous symmetry constraint or sufficiently short protected
echo remains necessary. No measured proton decay rate follows
from this supplied permutation model.

Replay OPENBLAS_NUM_THREADS=1 python trini.py. No prior result is
overwritten; the parallel block matrix is correct for one step
from block-uniform data, and this report adds its limitations and
correlated return construction.
