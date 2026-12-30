# From comparison-count Green weights to a coherent scalar wave

Baseline 49544efa (Life 0.73) and the parallel record_polar_20261230
packet, especially records.py, passage.py, excess.py. The parallel
result reconstructs polar weights and a **static** scalar Green
field by counting failures under a supplied partner law. Here the
same calibrated transition matrix is lifted to an actual local
reversible quantum walk. This uses the established Szegedy/Grover
spectral mapping construction (https://arxiv.org/abs/quant-ph/0401053,
https://arxiv.org/abs/1506.06457); the contribution is its precise
application to the reconstructed polar graph, its static-response
identity, actual spherical spectra and an ambiguity test.

## 1. One supplied comparison graph, two different physical processes

Let M be the symmetric positive polar edge matrix, s=M1,
V_i=2 sum_j M_ij R_ij/3, L=diag(s)-M, P_ij=M_ij/s_i,
h_i=sum_j P_ij R_ij. The latest parallel packet proves
B=diag(1/h)(I-P)=(2/3)D_V^{-1} L. Its first positive
eigenvalue is 2 with multiplicity four. Define
P0=I-eta B with 0<eta<min h_i. Its rows sum to one, with
positive holds. Detailed balance holds with stationary pi=V/sum V.
Let T=diag(sqrt(pi)) P0 diag(1/sqrt(pi)), real symmetric.

A Markov walk with P0 has exponentially decaying modes with
multipliers 1-eta b, so a small-eigenvalue classical mode is diffusive.
Its static Poisson operator alone says nothing about a propagating wave.

Introduce one orthogonal arc state |i,j> for each nonzero P0_ij,
including hold arcs. The isometry V|i>=sum_j sqrt(P0_ij)|i,j>
and arc flip S|i,j>=|j,i> give T=V† S V. The local coin
C=2VV†-I is a separate reflection at each vertex and
U=SC is a strictly unitary nearest-edge update. This is a **supplied
coherent amplitude preparation/reflection** on the same probability
data, not something implied by repeated classical measurements.
The cyclic subspace spanned by V and SV is invariant. For a
T eigenvalue lambda in (-1,1), U eigenvalues are exp(±i arccos lambda).
Thus at b near zero,

    theta = arccos(1-eta b) = sqrt(2 eta b) + O((eta b)^(3/2)).

For the polar graph and scaled step tau=sqrt(4 eta/3),
(theta/tau)^2 tends to the eigenvalue of D_V^{-1} L in
the small-step limit. The scalar wave thus uses the same
spatial Laplacian as the comparison-count Green statistic,
but the classical process and the coherent lift differ dynamically.
The physical units of tau, overall rate eta and preparations
are not derived. There are no Maxwell Gauss constraints or two
transverse photon polarizations in this scalar lift.

## 2. Exact coherent return and static Green relation

Since U V=S V, U S V=2 S V T - V, one obtains

    V† U^n V = T_n(T),

the Chebyshev polynomial of the first kind. For 0<z<1 the
compressed return resolvent is

    R(z)=V†(I-z U)^(-1)V=(I-z T)(I-2zT+z²I)^(-1).

Consequently

    [2 R(z)-I]/(1-z²) = (I-2zT+z²I)^(-1).

At z→1 on the subspace orthogonal to sqrt(pi), this tends to
(2 eta B_sym)^+, where B_sym=(2/3)D_V^{-1/2} L D_V^{-1/2}.
This is exactly the compact compensated scalar Poisson
inverse with the known weights. The unprocessed amplitude sum
itself tends to one-half the identity and is **not** the spatial
Green function: the subtraction and division are essential.
Equivalently the symmetric positive Abel sum of the two-sided
returns has the Poisson kernel factor (1-z²). A driven discrete
wave with recurrence u_(n+1)-2T u_n+u_(n-1)=f_n has the
same retarded inverse; direct forcing/measurement of its velocity
channel is an additional control rather than intrinsic dynamics.

A finite connected n-vertex graph with m true undirected edges
and n hold arcs, positive holds, has one symmetric stationary
mode and no eigenvalue -1 of T. The injected subspace has
dimension 2n-1. Outside it, U=-S, with eigenvalue +1 of
multiplicity m-n+1 and eigenvalue -1 of multiplicity m:
cycle/coin modes invisible to vertex injection. These are not
physical photons or extra gravity modes. A preparation that
leaks into these sectors changes the response. The statement
follows by counting ± eigenspaces of S and their dimensions
in the span of V,SV. It is verified on the actual polar graph.

## 3. Scalar comparisons miss magnetic orientation

Replace arc flip by S_A|i,j>=exp(i A_ij)|j,i>, with
A_ji=-A_ij and hold phase zero. S_A is still a unitary Hermitian
involution, and P0 is unchanged: only the discriminant phases
change, to sqrt(P0_ij P0_ji) exp(i A_ji) in the stated convention.
The covariant Dirichlet form of I-T_A is half the sum of weighted
|f_i-exp(i A_ji)f_j|² after rescaling by pi. Its zero mode
exists iff the connection is pure gauge on the connected graph;
a nontrivial holonomy removes the zero mode. In the supplied
walk this lifts the lowest injected phase at finite graph size.
There is no claim of a thermodynamic photon mass. Two walks
with identical scalar comparison logs can therefore have
different wave spectra; the oriented reference information
is necessary. A single non-tree edge phase modifies triangle
terms of Tr(T_A^3) while the first and second traces agree.

## 4. Actual polar refinement tests

wave.py independently reconstructs polar ridge areas by Euclidean
support hyperplane intersections for the same supplied sphere
growth convention (60 smoothing iterations), with seed 1.
Checks the exact polar identity L X=3D_V X on 24,60,100,200,400,800
sites, then constructs actual arc unitaries on 24 and 60.
The 24-site unitary has 284 states; the 60-site has 810.
Direct compressed Chebyshev return comparison through 25 ticks
gives max entry residual 2.08e-15. At 24 sites full direct
unitary spectral mismatch 6.28e-15; invisible flat multiplicities
107 at +1 and 130 at -1 plus stationary injected mode.
The Abel Green comparison after normalization has error 9.99e-4
at z=.999, tending to zero (relative identity residual below
4.65e-9, from cancellation near the endpoint). A supplied .8
single-edge twist produces injected phase gap .02521 and .02908
on the two graphs, despite identical scalar probabilities;
trace moment differences first appear at order three.

At 800 sites the exact first coordinate quartet has normalized
wave frequency 1.733486 versus smooth sqrt(3)=1.732051;
the next nine frequencies average 2.791216 vs sqrt(8)=2.828427.
At 24 sites the corresponding averages were 1.756047 and
2.540693. This is promising finite refinement, not a proof
of spectral convergence of random polar meshes or a derivation
of time units. The ratio of first two frequencies differs
from the classical relaxation-rate ratio. The key point is
an exact operator lift from the comparison law and its
missing orientation. No optical hardware or full CI tested.

For reversed phase orientation A -> -A, U_A becomes its complex
conjugate. Every history of real vertex-position projectors on an
initial real arc encoding therefore has identical outcome probabilities,
including sequential conditional histories. The added test checks
48 random four-slot histories and exact conjugate matrices. This
does not nullify Wilson orientation in coherently phase-tagged measurements;
it shows why scalar timing and intensity alone cannot recover it.
