# Protected orientation qubits support exact transversal ternary phases

Builds on the two-particle three-family orientation subcode in
causal_exchange_closure_20270101/familycode.md. The three-qutrit
secret-sharing code is established; the nonzero-label subspace is
our earlier fixed two-particle subcode. Previous repo H27 and generalized Reed-Muller work used
transversal qutrit SUM, quadratic/quartic phases and magic injection
(analysis/TOE_20261214_CURVATURE_EXCHANGE_EXCEPTIONAL.md,
analysis/rocky_toe_replays/compact_binding_local_factor_20261229/control.md),
rather than a qubit
encoded in the two orientation classes. Eastin-Knill is established
(https://arxiv.org/abs/0811.4262); the classification below is for
this particular fixed-occupation code.

## One block: exact non-Clifford logical phase

The diagonal onsite physical gate applying phase omega^(i a) to
symbol a at site i=0,1,2 gives phase omega^(2j) on |j_L>, j=1,2.
Its relative phase is a primitive cube root, of order three on the
logical qubit, hence non-Clifford. It is assembled from physical
qutrit Clifford Z powers, conserves occupancy and preserves the
two-particle code. Simultaneously interchange occupied labels 1,2
on every site to get logical X, also occupation preserving.

All arbitrary number-conserving product unitaries preserving this
code induce only the projective dihedral group D3 of order six:
for each possible vacuum site, the two occupied sites jointly
span |12>,|21>. Each product leaves that span invariant, so each
occupied 2x2 local unitary is monomial and all three have the
same swap parity. For a diagonal product, the sum of the three
even-permutation phases equals the sum of the three odd-permutation
phases mod 2pi (each site uses every symbol once on each side).
Therefore the two logical phases differ by a cube root of unity.
Exact enumeration of all 3^9 physical ternary diagonal phases
confirms 729 preserving gates, 243 per relative phase (global
phases counted).

## Two blocks: an entangling transversal controlled phase

Act between corresponding physical shares of two code blocks
with ordinary diagonal phase omega^(a b). Since
sum_i (a+ij)(b+ik)=2jk mod3, the logical gate is exactly

    diag(omega^2,omega,omega,omega^2).

It is entangling (its cross ratio is omega^2). It preserves
each block occupation and is transversal: a single faulty gate
can hurt at most one share per block. The 243 combined two-share
erasure KL conditions (one full column, two qutrits) are verified
on the actual 729 by 4 encoded gate. This is ideal flagged
recovery, not a claim of arbitrary unflagged error correction
or hardware threshold.

## All-block classification of diagonal logical phase interactions

For n blocks, denote the adjustable phases on column i by a
U(1)-valued function u_i of the n physical symbols. A retained
logical word j in {1,2}^n requires product_i u_i(a+i j) = g(j)
independent of a in F3^n.

For any bit flip j_b, multiply this identity over the three
possibilities for a_b, keeping other a fixed. Each factor u_i
then traverses the same three symbols for either j_b. Thus
(g(j')/g(j))^3=1, and every relative logical phase is a cube root,
even if physical phases were arbitrary continuous values.

For any three distinct logical coordinates, choose a_b=-i_b j_b
with a different i_b in {0,1,2} for each coordinate. This is
allowed because output g is independent of offsets a. Column
i_b now lacks dependence on j_b. The third mixed multiplicative
difference of the resulting product vanishes: each column
factor is missing at least one of the three varied signs.
Hence all third mixed logical phase differences vanish.
After extracting global phase and interpreting phase exponents
mod3, g is an arbitrary polynomial of degree at most two on the
logical binary cube. Conversely the one- and two-block primitives
above generate exactly every such polynomial. This is an all-n
classification, not merely a search through ternary phase gates.
The logical diagonal group modulo global phase is (Z3)^(n+C(n,2)).
Exact mod3 linear ranks independently confirm image dimensions
2,4,7,11,16 including global phase at n=1..5. No intrinsic
three-block diagonal phase survives this transversal architecture.

Physical Fourier measurements on all three sites also supply
a logical equatorial trine POVM (only outcomes with sum symbols
zero; group them by k1+2k2 mod3). Together with computational
orientation measurement this is informationally complete on
the logical qubit. Such readout may exchange particles with the
measurement apparatus. A protected complementary nonmonomial
unitary is still missing. A supplied Hadamard together with
these phases and entanglement would give universal control;
we do not claim to have derived that protected gate.
