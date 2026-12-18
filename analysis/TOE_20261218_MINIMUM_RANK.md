# Minimum dimension of the shared-site tetrahedral order

This extends TOE_20261217_SHARED_ORDER.md. The unconditional minimum is now **five or six**. Five remains open. No ovoid collapse is assumed for the lower bound.

## Proof by invariant polynomials

Scale the Gram matrix by nine. Every line is a regular tetrahedron, so its sum vanishes. Write B for line by site incidence, and impose B G = 0, diagonal 9 and adjacent entries -3. For vector coloring background see [Godsil et al.](https://arxiv.org/abs/1512.04972).

1. The earlier projector numerator P has rank 15 and B has rank 25. Symmetric matrices on this kernel have dimension 120. The diagonal and adjacency map has rank at least 100 by a minor modulo 1009. The 36 earlier solutions F_o give differences D_o = F_o - P with sum zero. Their Frobenius Gram Y after division by 576 satisfies Y^2=54Y with trace 1080. Hence their span has dimension 20 and fills the whole translation space V. The floating null spaces only propose integer F_o. All needed identities are checked on integers.

2. Homogenize to G=tP+D, D in V. Each element of this 21-space is a linear combination of F_o with t the sum of the coefficients. The finite permutation group on ovoids generated in cone20 has 51840 elements. It lifts through the distinct site incidence masks. The code checks adjacency and the action on F_o. Thus the induced representation on V has character tr(pi Y)/54, where pi is the ovoid permutation matrix. Taking inverses does not change the trace.

3. Compute the trace c_j on Sym^j V by j c_j = sum from i=1 to j of chi(g^i) c_(j-i), starting at c_0=1. Group averaging gives invariant dimensions 1,0,1,2,5,10 for j=0 through 5. Since t is fixed, invariant homogeneous quintics on the full 21-space have dimension exactly **19**.

4. Sum the principal five-row determinants over each orbit of unordered five-site subsets. These are homogeneous invariant quintics. The 658008 subsets give 48 orbits. Evaluation at 24 integer combinations of the F_o yields a matrix of rank 19 modulo 1009. A nonzero minor modulo a prime certifies at least that rank in characteristic zero. This saturates the upper bound, so the orbit polynomials span the entire invariant quintic space. The points need not be PSD. Deterministic sampling only locates a witness, with no probability assumption in the conclusion.

5. In particular t^5 is a linear combination of these orbit sums. A matrix of rank at most four would make every five-row determinant zero. This contradicts t=1. The earlier explicit rank-six solution supplies the upper bound.

## Why the next dimension is harder

The following ranks are over F_1009. Augmentation appends the evaluations of t^d. Only the saturated degree-five test proves the desired identity. A failed span test over a finite field cannot prove that a rank-five solution exists.

| degree | invariant dimension | tested rank | augmented | family |
|---|---:|---:|---:|---|
|5|19|19|19|all principal five-minors by orbit|
|6|45|42|43|165 principal six-minor orbits plus 18 mixed sums|
|7|99|95|96|70 orbits weighted by linear forms in entries using induced vertex degrees|
|7|99|95|96|also nine mixed orbits weighted by 120 entries each|
|8|236|179|180|21 small orbits with quadratic weights|

An invariant certificate from larger weighted families or the positivity constraints on G could still exclude rank five. No equality of modular and rational ranks is presumed in the unsaturated tests.

## Reproduction

Use Python 3, NumPy, SciPy and g++ on Linux. All code stems in this note carry prefix toe_20261217_. Run five.py for the theorem. It uses cone20.py and compiles five.cpp in a temporary directory. Run minor_rank.py, seven.py, extra7run.py and eight.py for the higher-degree experiments. Each loads its adjacent C++ kernel (minor_rank uses minors.cpp, extra7run uses extra7.cpp). The combined experiment recomputes the principal block. The additional 18 mixed sums in minor_rank count as separate blocks in its JSON. The label orbits in extra7run counts the added blocks only. Reference results are adjacent JSON files.
