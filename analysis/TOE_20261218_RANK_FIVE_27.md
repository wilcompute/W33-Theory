# The minimum is five and there are precisely 27 optimal Gram matrices

This resolves the open dimension in TOE_20261218_MINIMUM_RANK.md for the specific shared-site problem. It classifies real solutions up to a global orthogonal change of frame, keeping the 40 site labels. There is one orbit under relabeling by the computed group.

## Short existence check

Use the first site_pairs row of toe_20261218_rank27.json. Each of the ten two-subsets of five symbols labels four sites. Every original line carries the four pairs through one symbol. The five stars occur eight times each. Write C for the adjacency of the Petersen graph on the pairs (disjointness). The ten-vector Gram is

    H_small = 12 I + 6 C - 3 J.

Diagonal 9, shared symbol -3, disjoint 3. Using C^2 = 2 I - C + J and C1=3*1 gives H_small^2=18 H_small, with trace 90. Repeating each label four times gives H^2=72 H, trace 360 and rank five. Divide H by nine to obtain unit vectors. This existence check needs neither optimization nor invariant theory. The earlier quintic certificate excludes rank four. The earlier six-dimensional theorem remains valid under its additional ovoid collapse condition.

## Why every minimum has this form

Use the integer scaling and notation of the earlier minimum rank proof. On the 21-dimensional linear space H=tP+Z put X=H/24 and

    x = tr(Z^2)/576,    s_i = tr(D_i Z)/576.

Here P/24 is the projector onto the 15-dimensional incidence kernel. On physical Gram matrices t=1. On coefficients c with H=sum c_i F_i we have t=sum c_i, x=c^T Y c, s=Yc, Y_ij=tr(D_i D_j)/576. The normalized frame obeys Y^2=54Y. These formulas are independent of the choice of coefficients.

### Certificate of three sextic identities

Let V_a be the sum of principal six-minors over orbit a. These vanish at rank at most five. The previously derived invariant dimension at homogeneous degree six including t is 45. Use the 42 orbits indexed in rank27.json and the three polynomials t^6, x t^4, x^3. The 53 by 45 integer evaluation matrix has rank 45 modulo 1009. These invariant polynomials therefore form a basis over the rationals. Exact evaluation at the same points determines any invariant sextic uniquely. This is why checking finitely many points here proves polynomial identities.

The three targets in coefficient row order are

    t^2 (x-30 t^2)(x-75 t^2)
    2 t^3 tr(H^3) - 9 * 24^3 x t^4
    t^2 sum_i (2 s_i^2 + 3 t s_i - 90 t^2)^2.

The last three coefficients for the first two targets are zero. For the third they are (-6167340,205578,0). All 42 other coefficients per target are included as exact rationals. Equality of the evaluation vectors is checked over the integers and rationals. The C++ kernel uses fraction-free determinants. A k-row minor has magnitude at most k^(k/2) 90^k by Hadamard. The script also checks the signed 64-bit orbit sum bound. Products before division use signed 128-bit integers.

### Positivity and discreteness

At t=1 and rank at most five the first two identities give x in {30,75} and tr(X^3)=9x/2. Also tr X=15 and tr(X^2)=15+x. At x=75, positivity requires tr(X^3) >= 90^2/15=540, contradicting 675/2. At x=30, equality in the rank versus trace bound forces five equal positive eigenvalues of X, each three. Hence H^2=72 H.

At x=30 the third identity is a vanishing sum of real squares. Each s_i equals 6 or -15/2. Their sum is zero, so precisely 16 have the lower value. With w their indicator and A the intersection-four ovoid adjacency, Y=27I+3J-9A. Thus

    (A+3I)w = 8*1,    H=P-(sum w_i D_i)/4.

The linear system has 20 free coordinates. Enumerating all 1,048,576 binary assignments and solving for the pivots exactly leaves 3699 binary vectors. Exactly 27 pass the tight-frame identity. All satisfy the prescribed entries. The script checks the ten-pair description separately for every survivor and independently recovers the full set from one group orbit. Stabilizer order is 51840/27=1920.

### A marked cubic surface

Two different masks intersect in 6 or 8 entries. Intersection 8 gives the graph with parameters (27,10,1,5). Its complement is the [Schlaefli graph](https://aeb.win.tue.nl/drg/graphs/Schlaefli.html). The script chooses six pairwise skew vertices and supplies integer divisor coordinates, checking every product in signature (1,6). They are the six exceptional classes, fifteen pair lines and six conics of the plane blown up in six general points. This identification concerns incidence and intersection numbers. It does not select a cubic surface modulus or imply an E6 gauge field.

## A natural model potential

On the same affine space choose U(H)=||H^2-72H||_F^2/2. Its zeros are exactly these 27 matrices. Indeed the symmetric polynomial equation forces positive semidefiniteness and trace fixes the rank. The coefficient 72 follows from the fixed trace and minimum rank. For the Frobenius kinetic metric the Hessian at each minimum has eigenvalues 1728 and 5184, both of multiplicity ten. The squared mass ratio three is conditional on this kinetic term and potential. The model leaves all minima degenerate.

## Reproduce

Run toe_20261218_rank27.py from analysis on Linux with NumPy, SciPy, SymPy and g++ supporting __int128. It builds toe_20261218_exact6.cpp in a temporary directory and reuses toe_20261217_cone20.py. Refer to toe_20261217_five.py for the independent lower bound. Run toe_20261218_schlafli_transport.py, toe_20261218_cartan.py and toe_20261218_metric.py for the transport, Hessian and gravity checks. The embedded incidence list is the one in toe_20261217_dark_tetra.json.
