# Actual toroidal flat growth, physical stress capacity, and refoliation-compatible scalar clocks

## Scope and prior work

Parallel commit fa32c7a37c5e812289645b2037667f95a85a83cb
(analysis/rocky_toe_replays/exchange_volume_20261231) constructs the
Császár × three-edge-circle seed with (U,E,T)=(21,147,126), the
count N=Δ(E−3U), two/three-flip curvature scheduler, and independent
integer K5 stresses in an auxiliary generic framework. It already
distinguishes graph growth from geometry and tests two isolated
fixed-boundary Regge configurations whose volume changes can vanish.
Life v0.132 L1689–1691 supplies a moving-cover groupoid and exact
unreduced nonlinear T²-symmetric Einstein Hamiltonian. The present
packet uses those actual combinatorial and continuum comparators;
it does not claim to derive the general 3+1 gravitational constraints
from the graph.

External mathematical context: [Dittrich and Höhn, Canonical
simplicial gravity](https://arxiv.org/abs/1108.1974) establishes
canonical Pachner moves with varying phase spaces, including
pre/post constraints. [Höhn, Counting lattice gravitons with Pachner
moves](https://doi.org/10.1103/PhysRevD.91.124034) distinguishes
gauge directions and physical graviton directions. [Bahr and Dittrich,
Improved and perfect actions](https://arxiv.org/abs/0907.4323)
shows how discretization independence and exact continuum gauge
symmetry differ from naive fixed triangulation dynamics.
[Brown and Kuchař](https://arxiv.org/abs/gr-qc/9409001) supplies
the standard physical reference dust construction; the restricted
scalar linear-in-momentum clock law below is a classical dust-like
comparator, not a new derivation of reference dust or a uniquely
selected matter clock. The new calculations are the exact actual
torus flat-growth certificate, the periodic physical rigidity count,
the geometric feasibility census, and a derivative-normal invariant
rate classification and exact synchronized-clock embedding into
the prior nonlinear symmetry reduction.

## 1. The actual parallel torus admits indefinitely many flat forward exchanges

Reconstruct the exact 126 seed tetrahedra of fa32c7a. Work on the
Euclidean covering lattice with two planar coordinates of angle
120 degrees and the third orthogonal of unit length, using the
parallel signed edge displacements D(1)=(1,0), D(2)=(0,1),
D(3)=(1,1) and their negatives, and the vertical three-cycle.
All tetrahedra have determinant magnitude one. The period basis
is (7,0,0),(-2,1,0),(0,0,3), so lattice-coordinate volume is exactly
21 and physical volume 21 sqrt(3)/2. Fitting the nonregular actual
simplices into the common intrinsic flat tori, instead of resetting
all edge lengths to one after each move, is essential.

For one tetrahedron {A,B,C,D}, let x be an inserted interior vertex
with barycentric coordinates alpha_i>0. The opposite neighbor y_i
across the face without vertex i has barycentric vector l^(i),
with l_i<0. Replacing the two tetrahedra on that face by three
around the new edge (x,y_i) preserves the local Euclidean region
precisely when the segment x--y_i intersects the relative interior
of the shared face. This is the exact condition

    (-l_i) alpha_j + alpha_i l_j > 0 for every j != i.

It follows immediately by intersecting the segment with the hyperplane
of i-coordinate zero. Strict positivity forbids geometric
degeneracy; the original combinatorial rule alone does not enforce it.
On the actual seed all l_i=-1, and the remaining negative
coordinates, if any, equal -1. Feasibility is therefore the DAG test
for inequalities alpha_j>alpha_i. Among all 504 choices of marked
tetrahedron/omitted vertex, every three-flip choice is feasible;
all 1,512 possible two-face choices are feasible as well.
A fixed barycenter insertion would instead give degeneracies in
120 of the triple choices and 264 of the two-face choices.
The executable enumerates every neighbor and uses a positive
rational topological-order barycentric witness, not a tolerance test.

## 2. Indefinitely preserving geometric flatness under the actual two/three schedule

Choose the selected seed so that the opposite-neighbor l_A>=0 for
each of its three prospective flip faces, and choose a direction
c=(c_B,c_C,c_D)>0 summing to one for which each row y_i has

    l_i < 0,  l_A >= 0,  l_i/c_i < l_j/c_j (j in B,C,D, j != i).

The seed verifier finds such a marked tetrahedron with uniform c.
For any selected two or three of the three faces, insert X halfway
between A and c_B B+c_C C+c_D D. The strict inequalities ensure
every chosen pair is a convex bipyramid and therefore permits the
flat 2->3 local geometric move.

Retain the child XBCD. Replacing A by X transforms the barycentric
coordinates of each old y_i to

    l'_A=2 l_A,   l'_j=l_j-l_A c_j,   (j=B,C,D).

Thus l'_A>=0, l'_i<0 and the ratio inequalities for retained
neighbors are unchanged. If the face i is skipped, its new neighbor
is old A, whose transformed barycentrics are (2,-c_B,-c_C,-c_D);
all three ratios tie. Decrease c_i slightly and renormalize c.
This makes the skipped face's own ratio strictly smallest while
preserving all the other already-strict comparisons by continuity.
A positive rational perturbation always exists (the program halves
one trial perturbation until exact rational inequalities hold).
Since at most one face is skipped, the invariant is restored for
all three prospective faces after every block. The unflipped base
neighbor of the retained child is unmodified. This gives an
indefinite constructive **fixed-face** family for any 2/3 sequence,
including the parallel curvature-count scheduler; it does not claim
the same for every possible geometric scheduling policy.

For every physical 1->4 replacement, tetra determinant volumes
of the children sum exactly to that of the parent. For every
selected 2->3 replacement, the positive volumes of all three new
tetrahedra sum exactly to those of the removed two. Every new
winding edge is an actual displacement in the common cover,
all triangle winding identities are checked, and old period
cycles persist. Thus every move preserves the underlying flat
piecewise-Euclidean metric and volume, not merely its topology.
All true intrinsic interior Regge deficits are zero; the
equilateral *combinatorial* deficit of the parallel count scheduler
is unrelated to actual deficit when these lengths vary.

Executed exact local geometry through 64 complete curvature-count blocks
(64 insertions and 172 flips, 236 ticks). The checkpoints are:

| Blocks | Tetrahedra | Ticks N | Exact intrinsic coordinate volume | Periodic stress dimension |
|---:|---:|---:|---:|---:|
| 0 | 126 | 0 | 21 | 87 |
| 1 | 131 | 3 | 21 | 90 |
| 8 | 171 | 29 | 21 | 116 |
| 32 | 308 | 118 | 21 | 205 |
| 64 | 490 | 236 | 21 | 323 |

At the last block U=85, E=575, true physical volume remains 21 sqrt(3)/2,
and all triangle cocycle checks and original period cycles pass exactly.
The active determinant is 2^-64. The most difficult direction update
uses 106 rational perturbation trials (105 halvings of its initial
epsilon), and the largest winding-denominator bit length reaches 6167.
This explicitly exposes the arithmetic precision cost.

The active child determinant is halved on every block. This is
deliberately an increasingly fine triangulation of a fixed region,
not an assumption of shape regularity or a physical minimum
resolution. Under a minimum tetra volume v_min, the number of
positive-volume tetrahedra on a fixed geometry cannot exceed
V/v_min. Hence a genuine Planck-scale cutoff could disallow
arbitrary refinement, but is a further supplied physical law.

## 3. The actual periodic physical stress count changes too

The previous auxiliary framework used unconstrained generic positions
in R³, so its infinitesimal translations and rotations gave
rank 3U−6. Here the physical infinitesimal framework is periodic
with fixed three independent period vectors. An infinitesimal
length-preserving displacement restricts to a Euclidean rigid
motion on every nondegenerate tetra. Two adjacent tetrahedra
agree on three noncollinear points, forcing their rigid motions
to agree. On the connected universal cover this gives a single
velocity field a+Bx, with B skew. Periodic displacements require
B times every period vector to vanish, so B=0. Exactly three
translations remain. The fixed-period rigidity rank is therefore

    rank R = 3U−3,
    dim equilibrium stresses = E−3U+3.

The difference still increments by one at each forward move.
Exact matrix ranks modulo 1000003 on the rational metric
framework are lower bounds over the rationals; the three
translation nulls provide the matching upper bounds. Verified ranks at blocks 0,8,32,64 are 60,84,156,252 respectively (the block-one rank 63 follows from the proof). The
physical Gram of the oblique basis is an invertible common
column transformation and can be omitted from rank reduction.

This explains precisely what goes wrong with identifying every
stress created as physical proper time or geometrical evolution:
even the intrinsic period-constrained stress space grows without
bound on a single fixed flat metric. If two discretizations of
the same intrinsic metric are physically equivalent, their
exchange/stress tick is not invariant. If records are retained
as physical distinctions they must carry a physical clock model,
not be treated as pure gauge-equivalent refinements. This is
not a no-go for a discrete universe with a native metric-independent
record degree of freedom and specified UV law.

## 4. Refoliation restricts a continuous local clock rate

Use the previous Life v0.132 nonlinear Einstein T² symmetry
reduction with canonical (lambda,p),(T,Pi),(q,pi). Its supplied
Hamiltonian H_g and spatial constraint D_g close exactly, with
normal bracket D_g[e^{-2lambda}(NM'−MN')]. Introduce an actual
clock scalar tau(x) and positive momentum density P(x), and
make its spatial momentum term D_c[v]=∫v P tau'. Consider the
specific local normal energy linear in P,

    H_c[N]=∫N P F(tau,T,q,X,u,w),
    X=e^{-2lambda}tau'^2,
    u=e^{-lambda} p,    w=e^{-lambda}T'.

F is positive and scalar, even in the spatial clock derivative.
The clock has no other geometry momentum or derivative in this ansatz.
Its self-bracket contributes the required clock momentum
multiplied by 2F F_X. The mixed bracket with H_g has density
proportional to

    −P e^{-lambda} (w F_u + u F_w)(NM'−MN').

To see this directly, the derivative-lapse piece of
delta H_g[N]/delta lambda is +N'e^{-lambda}T';
delta H_g[N]/delta Pi=−N e^{-lambda}p; and the derivative-lapse
piece in delta H_c[M]/delta T comes from −∂x(M P F_{T'}).
The two mixed terms combine into
−P e^{-lambda}(T'F_p+pF_{T'})(NM'−MN'), giving the stated
formula. All other mixed terms cancel under antisymmetrization.
The clock self-bracket follows directly from the canonical
tau,P pair. Contributions from lambda,p are ultralocal and
cancel; the T,Pi bracket of H_c with itself vanishes.

Strong closure for arbitrary fields with both signs of tau'
forces the odd and even parts to vanish separately. Thus

    2F F_X=1,      w F_u+u F_w=0.

The second equation is the local boost-characteristic equation.
On each smooth branch it permits dependence on
Y=w²−u², not arbitrary individual spatial or normal derivatives.
The complete class within this ansatz is

    F = sqrt(X + a(tau,T,q,Y)^2).

Here Y is precisely the physical norm of the area gradient
with respect to the rescaled 2D metric, since H_c is independent
of Pi and the T equation is unchanged. The spatial constraint
closes because all arguments of F are scalars. For constant
positive a this is the familiar irrotational dust-type
linear momentum square-root Hamiltonian. For a depending on Y,
the rate responds reciprocally to the area field; it is not
a chosen function of coordinate spatial gradients alone.
No unique function a is selected by closure.

The verifier symbolically checks a nonconstant Y-dependent
function and the failed alternative a=1+nu w². For the latter
it supplies an explicit *on-shell* failure, not just an off-shell
coefficient test. Take lambda=0, tau'=0, W=0, q=pi=0,
T=2+(1/3)cos x, P=1/2 constant, nu=1. Let b=1/3,
Z=T−2 and A(T)=(1+nu b²)Z−nu Z³/3. Define

    p = −sqrt(4+T'^2+2P A(T)),
    Pi = (T''+P a)/p.

Since A'=aT', both H_total and D_total vanish pointwise.
But with positive lapses N=1 and M=2+cos x the normal bracket
has the nonzero mixed term −2 nu P p T' M', strictly positive
on an open set. The certificate evaluates this integral and
checks the full derivative-lapse cross contribution
independently: the normal bracket is 2.115554846797094; 32-,
64- and 128-point periodic samples agree within 4.45e-16. This is a sharp counterexample for a naive
spatial-only feedback clock even when its own dust square-root
factor is correct. It does not exclude covariant feedback from
other fields or new constraints outside the supplied ansatz.

## 5. An exact synchronized clock copy without geometric backreaction

There is an especially transparent case on the timelike area
branch Y<0, p<0. Choose a(Y)=sqrt(−Y) and use the canonical
change

    R=tau−T,    Pi_bar=Pi+P

with T and P retained. The total constraints become

    H_total[N]=H_g[N;Pi_bar]
      + ∫N P e^{-lambda} [p+sqrt(p²+2T'R'+R'^2)],
    D_total[v]=D_g[v;Pi_bar]+∫v P R'.

If R'=0, the added normal expression vanishes identically
on the chosen branch together with its T, p, lambda derivatives.
Rdot=0 and the old geometrical and matter equations are recovered;
the extra P sector can be transported without disturbing them.
The same statement applies to tau=f(T) with rate a=f'(T)sqrt(−Y)
for a prescribed positive f'. The clock does not represent an
independent counter: its local tick is a duplicate of an existing
geometric gauge clock. This algebraic construction is distinct
from a free external lapse, and does not produce an arbitrary
physical self-timed scheduler. In homogeneous areal gauge the
explicit reciprocal source terms in c_dot and lambda_dot both
cancel, verified symbolically.

Thus the two investigations reinforce one another. On a single
flat intrinsic torus an arbitrary forward stress count can be
created by a choice of subdivision, independent of actual metric
change. Refined clock records may be meaningful physical fields,
but strong refoliation closure restricts their normal dynamics.
The constructed synchronized area-copy is a valid zero-backreaction clock
limited to existing geometrical time, not a reason to equate
combinatorial refinement activity to time. A successful native
exchange-based gravity theory must specify which refinements
are physical, the metric/UV response, and how independent
record creation couples to the normal constraints.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gravity.py.
