# Ternary protected Singer transport without decoding a port

The rank-six binary projective incidence CSS code (physical dimension 3)
has 1,395 coordinates indexed by 3-planes in F2^6, with 2- and 4-plane
incidence checks. These ranks are both 589, so it encodes 217 qutrits.
The [previous localized carrier circuit](../../pascal_port_scaling_and_control/switch/README.md)
temporarily exposed bare logical roots. This packet implements a different
task: global Singer transport with exactly unchanged code distance at every
discrete step, and determines a strict limitation on isolated swapping.

## Elementary switch and exact distance

Let S exchange two physical coordinates, P project on the old code,
and P' = SPS. Permuting physical coordinates preserves the weight of every
Pauli and therefore preserves the distance exactly. Starting distance is at
least three: the incidence columns in each check family are nonzero
binary vectors of weight seven, all different, hence any two columns
are linearly independent over F3. This argument works at every permuted
stage, whether or not the two exchanged planes are adjacent in the original
contact graph. The actual supplied gates below do use only contact edges.

For single-qutrit Weyls W(a,b)=X^a Z^b, swap is precisely
S = (1/3) sum_{a,b} W(a,b) on the first site times W(a,b)^dagger on
the second. The script checks the identity on all nine inputs using
exact integer coefficients in Z[omega]. Denote each product by E_j.
There are nine distinct old syndromes of E_j because each check family
has a row seeing one but not both swapped sites. The old and new check
spaces intersect in codimension two (one per family): coefficient
differences at the two coordinates vanish on the common checks, while
a two-site difference cannot be an old stabilizer since its syndrome
against the opposite family is nonzero. Thus ideal gauge fixing
requires measuring just two independent new generators with previously
known common checks. Directly, for old syndrome projector P_j,
the corresponding new projector is SP_jS and on an old code state
the branch (SP_jS)P equals (1/3) S E_j P. The two-site Weyl
S E_j^dagger S therefore corrects the branch to SP. All nine outcomes
have probability 1/9 independently of the encoded state. This is an
alternative ideal measurement protocol for each **individual** contact
SWAP. Combining all gauge measurements of a layer is not justified.

## Six unitary layers and nontrivial logical action

In the polynomial basis of F2[x]/(x^6+x+1), multiplication by x rotates
the six coordinates and then adds the first output bit to the second.
Five bit-coordinate exchanges and the final shear are each rank-one
transvections over F2. A 3-plane is fixed by such a transvection exactly
if it lies in the rank-one update's kernel hyperplane or contains its
image line. There are 155 of each, with intersection 35, for 275 fixed
3-planes. Every other plane is paired with a contact neighbor (only one
basis direction can change). This gives **six layers of 560 disjoint
contact SWAPs**, 3,360 total. Any factorization into binary rank-one
transvections needs at least six factors: the rank of G-I is six and
rank(UV-I) <= rank(U-I)+rank(V-I). This is not a lower bound for arbitrary
physical contact circuits. Explicit cyclic orbit routing alternatives
cost 4,266 (optimized powers) and 5,124 (plain cycles).

Every layer by itself is a linear-geometry automorphism, so its endpoint
check groups are unchanged. Nevertheless, it acts by minus one on 112
independent logical coordinates. It cannot be emulated merely by comparing
the parity checks at the beginning and end of that layer. The full physical
permutation has order 63. The signed 64-site normalizer from the previous
packet pairs with its own conjugate by 1 modulo 3 and with its first
Singer translate by 0. Its entire 63-term pairing record has minimal
period 63, certifying exact order 63 on encoded information.

## Obstruction to a spectator-preserving swap

For a physical GL(6,2) involution, the difference from identity has
square zero and rank k=1,2,3. There is one Jordan class per k, represented
by adding k low bits to distinct high bits. Over F3 the antisymmetric
coordinate space has one basis difference per transposition, and the
two projected check ranks are exactly the ranks of their restricted
incidence column differences. Subtracting both ranks from the number
of transpositions gives the odd logical dimensions:

| k | transpositions | check ranks | odd logical coordinates |
|---|---:|---:|---:|
| 1 | 560 | 224, 224 | 112 |
| 2 | 648 | 272, 272 | 104 |
| 3 | 676 | 280, 280 | 116 |

A swap of just two logical qutrits leaving all spectators fixed has a
one-dimensional antisymmetric subspace in its action on X-type
coordinates (and likewise on Z-type coordinates). No such logical
operation can come from *any* GL(6,2) action: a putative physical
representative must have even order m; its power m/2 is a physical
involution. If m/2 is even, that involution would act trivially, and
if m/2 is odd, it would have exactly one odd logical direction.
The table excludes both possibilities. This rules out the isolated swap
for these geometry automorphisms, not for general code deformation,
extra check ancillas, or arbitrary logical Clifford gates.

Run `python verify_switch.py` with Python 3 to reproduce the exact
certificates. Invariants here apply to the codes at discrete stages;
they do not certify fault tolerance of the parity-measurement circuits,
nor distance under a continuous finite-strength interpolation.
