# Which binary carrier admits an exchange root lift?

16 December 2026. Companion to [optimal memory](TOE_20261216_OPTIMAL_CUBIC.md). This is a conditional selection result. It assumes neither E8 nor a site count. It does assume a specific link between commutator signs and real inner products.

## Carrier theorem

Let V be a proper subset of a binary symplectic space of size v=2^m. Write n for its size, with 1<n<v-1. Impose the following three tests.

1. Each nonzero displacement occurs equally often among ordered differences of sites.
2. The sum on V of the product of any three affine binary functions, repetitions allowed, vanishes modulo two. This is the even overlap condition on the full affine evaluation code.
3. For H indexed by V with entries (-1)^B(x,y) from the nondegenerate alternating form B, require 4I-H positive semidefinite. This says the signed exchanges fit in Euclidean space with diagonal 3 and off-diagonal minus the commutation character. Equivalently, with a marked vector a of norm squared 2, one can use vectors b_i of norm squared 2 with (a,b_i)=1 and twice the Gram of their projections perpendicular to a equal to 4I-H. Switching individual projected signs is immaterial.

**Conclusion.** Necessarily m=6, n=28. The sites are affinely equivalent to the odd quadratic labels of three qubits. The projected rank is seven. The root lift generates E8.

### Proof

Write lambda for the common difference count. Every nonconstant character sum on V has squared modulus n-lambda, by expanding its square. These sums are integers, so their absolute value w is integral. Fourier inversion at an excluded point gives w dividing n, and subtraction at an included point gives w dividing v. Thus w is a power of two. Put u=n/w and u'=(v-n)/w. From n(n-1)=lambda(v-1),

\[
 uu'=v-1,\qquad u+u'=v/w=2^h.
\]

Both are odd and u² is 1 modulo 2^h. For h at least three the possible residues are ±1 and 2^(h-1)±1, since one of u±1 has exactly one factor of two. The first pair gives a singleton or its complement. Smaller h gives only trivial cases. Hence v=2^(2h-2), and n=(v±sqrt(v))/2.

The indicator polynomial of V has degree at most m-4. Indeed, the coefficient on a variable subset S is the sum of the indicator over inputs supported in S. If |S| is at least m-3, this is a sum on V of the product of at most three affine factors (1+x_j) outside S, hence zero. This is the Reed-Muller perspective of [Nezami and Haah](https://arxiv.org/abs/2107.09684). Thus m is at least six since m is even and a proper nonempty subset cannot have constant indicator.

The full character matrix squares to vI. Its principal submatrix H therefore has eigenvalues at least -sqrt(v). The lift bounds them above by 4. Average (4-t)(t+sqrt(v)) over these eigenvalues. The mean of t is 1 and that of t² is n. Consequently

\[
 (v-\sqrt v)/2\ \le n\le 4+3\sqrt v .
\]

This forces sqrt(v) at most eight. Equality holds throughout, so n=28 and H has eigenvalues 4 and -8, the latter with multiplicity seven. At m=6 the indicator is quadratic. Its polarization has no radical since a radical direction makes the first difference constant, giving an overlap of zero or n instead of 12. A symplectic basis and translation remove the linear part, and weight 28 selects the odd support of q=x1 x2+x3 x4+x5 x6.

Even the pairing is constrained. Translate V into these coordinates, which only switches H by a diagonal sign matrix. Write B0 for the polar form of q. From H²=32I-4H, for each nonzero displacement d the value B(x,d) is constant on V intersect (V+d), since (H²)_(x,x+d) depends only on d. This intersection spans the affine hyperplane B0(x,d)=q(d). To see this, a second independent affine equation would put all 12 odd points inside an affine codimension-two flat. Such a flat has at most 10 odd points by the character sum bound (28+3 times 4)/4. Hence B=B0.

For existence, [the independent carrier calculation](toe_20261216_exchange_carrier.py) starts with binary labels alone. Orient projections positively against the first, append a, and reflect the seed vectors repeatedly. Pairings against the seeds suffice as coordinates since the Euclidean span has no radical. The resulting connected simply laced system has rank eight and 240 roots. [Results](toe_20261216_exchange_carrier.json) include larger counterexamples satisfying the first two requirements. For m=8 and 10 the projected Gram has minimum eigenvalue -4 and -12 respectively. The root normalization and sign rule in test 3 are substantive. Without them the conclusion does not follow.

## What the two counts of 1,120 mean

[Prior global geometry](PASS7401_7408_E8_A2_GLOBAL_GEOMETRY.md) and [frame stabilizers](PASS7409_7416_E8_4A2_FANO_FIBRE.md) give the ambient census. Compare also [Douglass, Pfeiffer and Röhrle](https://publications.mfo.de/bitstream/handle/mfo/1180/OWP2011_06.pdf). The new object to match is the optimal logical plane from the memory calculation.

Fix the line of a. The 1,120 A2 triangles in E8 split by how many of their three root lines are perpendicular to a. The counts are 28 with zero, 756 with one and 336 with three. Each stratum is invariant under the E7 reflections. On the memory the same reflections act through the symplectic transvections. The 1,120 optimal planes form one orbit. Therefore an equivariant bijection with the unmarked triangles is impossible.

**Replacement bijection.** Take an A2 triangle inside E7. Its three reflections on the 28 sites collectively move 18 sites. Each reflection fixes six of those 18. These three weight-six supports represent the same binary coset modulo the affine code. They give exactly the 336 maximizing nonzero classes. The [root action verifier](toe_20261216_marked_frames.py) checks all 21,168 generator-class pairs, including preservation of the code. For a logical plane take its three nonzero classes. Their triangles are mutually orthogonal. Exactly one site is outside all three moved sets. Its triangle through a completes an orthogonal A2^4 frame. The inverse keeps the three factors perpendicular to a.

There are 3,360 orthogonal pairs inside E7. The 1,120 planes use three pairs each, with no repeats since two classes determine the third. Count marked frames by the 11,200 ambient frames, each on 12 root lines, divided by 120 possible marked lines by Weyl transitivity. This gives 1,120, exactly the image size. [Certificate](toe_20261216_marked_frames.json).

The construction identifies three distinct logical directions with three perpendicular A2 factors. It does not equate them to fermion generations.
