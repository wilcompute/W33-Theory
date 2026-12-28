# Curvature, the nine flexes and the third family

Research note, 28 December 2026. Baseline 885dd27ba. Run
`python jet.py > results.json` with Python and NumPy. The script includes assertions.
This tests an effective coupling, not the microscopic E7 vertex.

## What changes relative to Pass 13113

The plane estimate misses a curvature term. The reported torus RMS in
[the oscillator scan](../../toe_pass13113_oscillator.py) includes a logarithm
of a numerical zero. In that frame p=(1+tau)/6 is exactly on its 24 by 24
grid. The single squared log value (-36.855)^2 contributes about 2.36 to
the old mean square of 2.71. The actual singularity is locally integrable
in two dimensions. Even midpoint grids on a magnetic cell give these
flat-coordinate RMS estimates for log R.

| tau | old | 96 | 192 | 384 |
|---|---:|---:|---:|---:|
| i | 1.6454 | .61085 | .61109 | .61116 |
| exp(i pi/3) | 1.6237 | .53410 | .53428 | .53433 |
| 2i | 2.1676 | 1.49425 | 1.49443 | 1.49448 |

Independent Windows control ran the original ratio function at the 96
midpoints per axis and agreed to 14 decimal places. The new script
uses a different theta cutoff and batched QR. These are convergence
checks, not certified quadrature error bounds. The result concerns one
factor R. For coincident left and right sectors the log correction doubles.

## Why curvature measures the failure of equal steps

Take an orthonormal basis of three sections of a degree-three line bundle
on an elliptic curve. Write f for their holomorphic evaluation vector and
a,b,c for successive orthogonal residual lengths of f, f', f''. Triangular
frame changes drop out. Pass 13113 normalizes derivative n by
sqrt(n! B^n), so R=ac/(sqrt(2) b^2). Use the induced Fubini-Study metric
g |dz|^2 with g=partial partialbar log ||f||^2=b^2/a^2.
Differentiating log of the squared area of (f,f') gives c^2/b^2
since its derivative replaces f' by f'' and the component parallel to
the original area drops out. Thus

    partial partialbar log g = c^2/b^2 - 2g
    K = -2/g partial partialbar log g = 4(1-R^2).

This is the local Plucker identity in the oscillator normalization.
The metric is the one seen by the family states in projective space,
not a spacetime metric. The code checks K independently by a fourth-order
Cartesian Laplacian at four points per shape, including a flex.
Gauss-Bonnet gives mean_FS(R^2)=1 and Jensen gives mean_FS(log R)<0
since R varies. The surface has area 3 pi. In particular both signs of
curvature are forced, hence an equal-step locus K=0 exists. This does
not select a location. For two different ordinary centres the leading
condition is (1-K_L/4)(1-K_R/4)=1.

For precision take the positive kernel M=sum alpha^n H_n^* H_n with
H_n the normalized jet rows in jet.py, 0<alpha=exp(-t)<<1.
The executable keeps n through 8. For any fixed truncation >=3, the
first independent rows determine the eigenvalue powers. Indeed each
elementary symmetric polynomial is a sum of squared minors weighted
by alpha to the sum of their row indices (Cauchy-Binet). Its first
nonzero coefficient is the product of squared residual lengths of
the greedy independent rows. Taking successive ratios yields the
leading eigenvalues s1>=s2>=s3. Thus at ordinary points

    log(s1/s2) - log(s2/s3) = 2 log R + O(alpha).

For two ordinary frames in H_L^* diag(alpha^n) H_R the same result with
log R_L + log R_R follows by taking exterior powers, whose unique leading
term has the two corresponding volume factors. A general squeezed kernel
or an extra independent vertex requires a fresh calculation.

## The qutrit exception and its crossover

Riemann-Roch gives h^0(L(-np))=3,2,1 at n=0,1,2. At n=3 it is one
exactly when L=O(3p), and otherwise zero. At n=4 it is zero. Multiplication
by three on the complex torus gives nine such points. In this theta
convention the sum of the three zeros of the j=0 section is
(1+tau)/2 modulo periods, hence the nine points are p+E[3] for the p above.
Their independent rows are 0,1,3. Consequently the flex spectrum scales
as 1, alpha, alpha^3 and its two log gaps grow as t and 2t. A rank-two
truncation through n=2 would miss the last state.

Let d be the residual norm of H3 at the flex after removing H0,H1.
Displace by delta in the torus chart. The normal part of H2 against the
moving first two rows grows as sqrt(3B) delta times the normal H3,
up to frame phase and quadratic errors. Differentiating the lower rows
only gives their span at a flex. The minors 012 and 013 therefore give,
uniformly at bounded u with delta=u sqrt(alpha/(3B)),

    s3 = alpha^3 d^2 (1+|u|^2+O(sqrt(alpha))).

This predicts a crossover width, not a discontinuity. The JSON records
the observed/predicted ratio at u=0,1,2,i and t=4,6,8.

## Hesse invariant and mixing veto

Magnetic translations act by cyclic shift and clock in this basis. The
cubic is in Hesse form F=x^3+y^3+z^3-3 lambda xyz (the invariant cubic
relation follows by translating the sections, or the Hesse pencil).
Indeed a unique cubic relation is an eigenvector under both translations.
Nontrivial characters would force it through a translation eigenpoint
of a nonidentity translation, impossible for the free action on the curve.
Determine lambda by substitution of f(0). The flex orbit is generated
from (0,1,-1)/sqrt(2). Every distinct pair has squared overlap 1/4 by
direct shift and clock action. This is the known Hesse SIC. If both
heavy left singular vectors are selected by single flexes in the SAME
theta basis, their limiting overlap modulus is either 1 or 1/2.
A model requiring nearly aligned heavy states cannot use distinct
flexes under those assumptions. Independent basis twists evade the test.
The order-three flat bundle in [Pass 13112](../../PASS13112_ROUND.md)
is not by itself a localization point satisfying L=O(3p).

There is a second invariant. Put D=sqrt(2+|lambda|^2). At the displayed
unit flex take unit tangent T=(-sqrt(2),lambda/sqrt(2),lambda/sqrt(2))/D.
Then |F(T)|=2 sqrt(2)|lambda^3-1|/D^3 and the unit normal derivative
has modulus 3D/2. Solving F=0 to cubic order in this affine chart gives
normal coefficient |F(T)|/(3D/2). Converting Taylor coefficients to
factorial-normalized rows multiplies this by sqrt(6). Thus for normalized
first two residuals A,B1,

    C = d A^2/B1^3 = 8 |lambda^3-1|/(sqrt(3) D^4)
    gap2 - 2 gap1 -> -2 log C.

Direct QR and the cubic agree within 1e-12. C is numerically 1 on the
square, 1.15470054 on the hexagon and .20837509 at 2i. At t=2 pi
the square flex gaps are 6.67053 and 13.34106. This fails the proposed
near-equal 6.27 steps. No value of t is derived here.

## Background and scope

- [Holomorphic curves and Toda systems](https://arxiv.org/abs/solv-int/9506004)
- [Artebani and Dolgachev, The Hesse pencil](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/hesse09.pdf)
- [Linear dependencies in Weyl-Heisenberg orbits](https://arxiv.org/abs/1211.0215)
- [Yukawa couplings in F-theory and non-commutative geometry](https://arxiv.org/abs/0910.0477)

The geometric ingredients are established. This applies them to the
specific oscillator proposal. No microscopic derivation, empirical fit,
claim of literature priority or gravitational dynamics is implied.
