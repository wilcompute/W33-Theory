# Exact probability for multiple identical inputs

Use the ensemble and task in [Marked Peres](MARKED_PERES.md). Take n copies of the **same unknown** code state and request a single exact ray on heralded success. The optimal uniform average and worst-case probabilities agree:

* n=1 gives 8/27 as proved in the companion note.
* Every n>=2 gives (1-3^(-n))^2.

For example n=2 gives 64/81, above the independent retry probability 1-(19/27)^2=368/729. The advantage is over that particular retry policy. This is an unrestricted collective instrument, with no implementation-cost bound.

## Upper bound

Put x=3^(-n). Input Gram entries are x^d by tensor multiplication. Write S for the same-side indicator, X=J-S, A for adjacency and F for the frame matrix including the diagonal. The success Gram H vanishes on orthogonal pairs and G-H is positive semidefinite. Use

    W = 2I + F - A.

It has diagonal 3 and its only off-diagonal support is orthogonal pairs. For clarity use the following mutually orthogonal projectors, checked in [peres_copies.py](peres_copies.py) directly from the code intersections:

    L = (4I-F+X-2A)/8
    U = I-F/4-L
    Q = F/4-S/12
    D = (S-X)/24
    B = (S+X)/24.

They sum to identity and W=4L+6Q+12D is positive. Thus

    3 tr H = tr(WH) <= tr(WG) = 72(1-2x+x^2).

This bound includes unequal success probabilities.

## Construction attaining equality for x<=1/9

Let p=(1-x)^2, a=(x^2-x)/2 and b=x^3-x^2. Choose the success Gram

    H = p I + a(S-F) + b(X-A).

The eigenvalues of G-H in projector order L,U,Q,D,B are 0, 4x(1-x), 0, 0, 12x(1+x). The script checks this coefficient by coefficient.

To realize H one must still factor out the desired rays. Let R be the signed Gram of the normalized real rays. On either diagonal block choose environment Gram (p-4a)I+4aR_side. Across sides choose 2b R_cross. The entrywise product with R gives H because nonzero squared overlaps between frames on the same side are 1/4 and across sides are 1/2. Each side is three orthonormal bases. Its synthesis matrix divided by sqrt(3) is a coisometry. Thus on the two kernels the environment eigenvalue is p-4a=1-x^2, and on the paired four-dimensional images the eigenvalues are p+8a±6b. The smaller is (1-6x)(1-x^2), nonnegative throughout the required range. Taking any Gram factor gives the success vectors. A contraction taking the input columns to those vectors exists by G-H >= 0. No assumptions on measurement hardware enter.

At one copy the proposed environment has a negative eigenvalue. The stronger one-copy bound uses the exact linear dependence lost after tensoring.
