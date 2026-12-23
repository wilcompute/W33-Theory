# Native causal cones, lifted SWAP propagation, and quadratic clock excitations

Continuation of [ternary clock vacuum](../ternary_clock_vacuum_20261223/TERNARY_CLOCK_VACUUM.md).
Previous work proved a connected finite valid configuration graph and unique
identity-data Laplacian vacuum. Here we investigate **actual spatial transport
under refinement**, rather than a seven-site gate alone.

## 1. Native covering geometry and dependency graph

Use triangular lattice Z², with basis angle 120 degrees and unit basis
norm. Map (x,y) -> x+2y mod7. The actual Csaszar vertex-link displacements
for residues +1,+2,+3,+4,+5,+6 are
(1,0),(0,1),(1,1),(-1,-1),(0,-1),(-1,0).
Their cyclic order is +1,+3,+2,+6,+4,+5. Period lattice
Lambda=span{(7,0),(-2,1)}. k Lambda yields a 7k²-vertex,
21k²-edge native toroidal cover. The two active native orientation
representatives are mask7 (missing triangle) and mask11 (real face);
the flat mask0 jams (prior exact census).

An event is an unordered edge. Each of 21 edge types has exactly two
immediate causal successors: the next edge in the cyclic port order
at either endpoint. On the lift a successor through vertex v displaces
edge midpoint by (d_next-d_previous)/2. This has norm exactly 1/2,
as the link turns by 60 degrees. The dependency graph is directed with
21 nodes and 42 arcs. For each simple directed cycle, the sum of midpoint
displacements lies in Lambda, as verified exactly (double midpoints
are integer and total numerator even).

For a path of L dependency steps, decompose its base projection
into directed simple cycles and a simple path of length <=20. Hence
the displacement divided by L lies within O(1/L) of the convex hull
of the cycle displacements divided by cycle length. Conversely each
cycle can be repeated on the cover; in a strongly connected dependency
graph finite connector paths allow any convex mixture asymptotically.
The reported polytope is the exact kinematic causal *path* envelope.
This is not an assumption of a Lorentz cone or a quantum wave velocity.
Actual data dependence can be strictly narrower for specific gates.

## 2. Orientation changes causal cone shape

Exact enumeration of all simple cycles:

| mask | simple cycles | nonzero spatial winding | hull vertices |
| 0 (flat, jammed) | 258 |216|6|
| 7 (missing triple, live) |1146|804|8|
| 11 (real face, live) |2761|762|12|

Flat hull is a regular hexagon of circumradius 1/3, but the original
pointer system jams, so it is not an executable infinite causal flow.
Missing-triple hull is centrally symmetric, face-triple hull is not
(the complement orientation reverses direction). Both active classes
have maximal squared speed 7/36 per dependency event step in the
specified triangular metric. Their inradius squared is 21/172
and 7/52 respectively. Ratio of outer to inner speed is 1.26198
and 1.20185. Thus neither fixed orientation gives exact isotropic
propagation.

Affine symmetry rotates the triangular lattice by multiples of 60
degrees. Take the union and convex hull over rotated active classes:
12 vertices, circumradius² 7/36, inradius² 21/124, ratio 1.07152.
This is an exact hexagon-symmetric *envelope* over static orientations,
not a proven cone for dynamically changing orientations nor a circle.
The residual finite angular anisotropy cannot be ignored.

## 3. Exact intrinsic dependency-layer throughput

Fix ranks s from a witnessed live pointer state. For a causal arc e->f,
round advance delta=1 if s_f<s_e, 0 otherwise.
Assign every individual exchange a unit duration (dependency layer);
the earliest possible schedule obeys max-plus recurrence

    t_(f,n) >= t_(e,n-delta)+1.

A periodic schedule t_(e,n)=T n+phi_e exists iff all cycle sums
len(C)-T sum_C delta <=0. Necessity follows by telescoping. Sufficiency
is the usual potential solution of finite difference inequalities with
no positive directed cycles; longest path on a finite graph with added
source constructs phi. For a live state all cycles have positive delay,
so minimal T=max_C len(C)/sum_C delta, exactly. Same cycle bound
and periodic witness lift to any k-cover. This is structural dependency
depth, not identification with physical proper time or total global
exchange count. The per-event Hamiltonian has not been derived.

Census:
- Missing-triple orientation: all 196 pointers T=15.
- Face-triple orientation: 246 pointers T=16,138 T=17,36 T=18.

One exact integer-offset periodic schedule is replayed for each T
and all 42 precedence arcs checked. Layer concurrency never exceeds
3 on base. The exact vacuum rank counts from prior packet give
probabilities T=15/16/17/18:
.8819930494, .0886227926, .0290971982, .0002869597.
Mean throughput is 1.387386 native exchanges per dependency layer
on base (cover can execute multiple spacelike copies simultaneously).
These probabilities use uniform identity-data clock vacuum and a
static one-round comparator, not actual distribution of physical tick times.

## 4. Major transport discriminator: the same swap primitive gives
propagating vs trapped data bands on actual covers

For each live pointer state choose any legal round containing each edge
once. Lift each exchange simultaneously to all its edges in the cover
(they are disjoint); data gate SWAP is identical everywhere. In the
infinite triangular cover, the round is an affine permutation on seven
internal vertex-type labels. Record the actual primitive displacement
of each carried label during each edge swap. On a cycle of the resulting
type permutation with length L, total physical winding is w in Lambda.
Its Bloch eigenvalues are

    exp(i (k·w + 2 pi j)/L), j=0,...,L-1,

with orientation convention for k. Thus nonzero w gives exactly
ballistic phase bands, while w=0 gives flat trapped bands. This follows
by L-th power translating all type labels by w. Native gate order
independence within a witnessed 21-round follows from commuting
disjoint exchanges on the cover too. The cycle-winding multisets are
invariant across each witnessed pointer SCC (checked all 616 pointers).

**Missing-triple class:** always five propagating carrier bands and
two flat ones. Three fixed-type bands translate by w or -w each round,
and one two-type cycle translates by w or -w every two rounds.
w=(2,-1) up to sign, primitive period vector of norm sqrt(7).
Signs balance total displacement exactly. With T=15, speeds are
sqrt(7)/15 (3 bands) and sqrt(7)/30 (2 bands), all along the same
line; other orientations rotate to three unoriented axes.

**Actual-face class:** ALL SEVEN bands flat for every live configuration!
The type permutations are 1² 2 3 or 1 2³, but every cycle has zero
spatial winding. Data remain trapped in finite exchange orbits on
the infinite cover, even though the directed causal graph supports
paths with nonzero winding and pointers keep ticking.

Thus the supplied local rank selector favors a geometry that
genuinely supports ballistic carrier motion instead of a geometry in
which identical SWAP operations result only in internal oscillations.

As an illustrative static ensemble, sample orientation/rank from
the exact previously proved identity-data vacuum probabilities,
then choose a carrier uniformly (this is an incoherent sampling
comparator, not quantum propagation in the coherent fluctuating vacuum).
Probability of a propagating band:
    (314843249/356967948)*(5/7)=224888035/356967948
    = .6299950353.
For missing class the squared speed mean is 7/450 per layer²;
all static face speeds vanish. Rotating the missing class produces
six equivalent angular directions, so covariance exactly isotropic
and fourth directional moment isotropic. The sixth directional moment
has relative cos(6 theta) harmonic 1/10, not exact rotational
invariance. See frozen ensemble moment script. This is a useful
native bridge to angular refinement work.

These phase bands are computational-basis carrier transport, not
fermion spin, electromagnetic polarizations or relativistic mass
shells. There is no nonzero-frequency propagating physical photon
claimed. Orientation changes can mix carriers; such dynamics
must be derived separately.

## 5. Exact clock twist curvature: collective clock excitations are
quadratic in signed-count twist, not automatically relativistic

On each of the 14 representative pointer SCCs define directed
forward adjacency F and symmetric Laplacian L. Couple a uniform
Peierls phase exp(i q) to every forward transition, conjugate reverse.
The lowest eigenvalue near q=0 satisfies

    lambda(q)=D q²+O(q⁴),
    D=(|arcs| - b^T L^+ b)/|V_clock|,
    b = indegree - outdegree.

Derivation: simple uniform ground at q=0, conjugation makes eigenvalue
even in q. Linearized phase correction phi solves L phi=b. Equivalent
Dirichlet minimization is sum_forward (1+phi_src-phi_dst)^2 divided
by number of vertices. Gauge-fix phi at one vertex and solve exactly
with rational arithmetic. Positivity follows from nonzero winding
around every 21-event closed round. The coefficient is about 1 to
1.09 in these clock units; e.g. 36-state SCC gives exactly 245/232.
Numerical small-q spectra and comparisons to finite ternary clock
twist 2pi/63 supplied, with exact rational coefficients for all SCCs.
These are collective signed-clock flux excitations, not spatial momenta.

Independent universal variational bound for fixed-residue connected
clock on a witnessed six-valent covering with V nodes and E=3V edges:
count t mod3E from previous lift; global ternary phase shifts t by E so
exp(2pi i t/(3E)) has zero ground mean. Each allowed edge changes t by
one and at most floor(V/2) forward moves eligible per configuration.
Therefore gap <=4 J floor(V/2) sin²(pi/(3E)) <= 2 pi² J/(81V).
It closes at large cover size even with fixed local comparison gap.
At k=48 V=16128 upper bound ~1.51e-5 J. Rank/orientation edits may
shortcut t, so this is not a full connected-vacuum gap upper bound.
The result does not establish a propagating massless particle;
it distinguishes a soft **global clock** mode from spatial fields.

## Replay

Run causal_exchange_cones.py, causal_orientation_stats.py (reads prior
ground count and cone output), clock_twist_diffusion.py,
native_swap_transport.py, swap_ensemble_moments.py. NumPy/SciPy/SymPy;
OPENBLAS_NUM_THREADS=1. All executed standalone. Exact integer/rational
structural tests; numerical eigenvalue checks labeled. No complete
TOE, experimentally verified particle parameters, full CI or hardware.

Max-plus spectral context: max-plus eigenvalue equals maximum cycle mean
for timed event graphs, see Baccelli et al., *Synchronization and Linearity*
(Wiley, 1992). No claim of novelty of that theorem; its application to
the actual native port dependency geometry and affine carrier transport
is the contribution here.

Direct physical-cover permutation replay independently confirms the affine
round formula at k=2,3,4,8,12 (up to 1008 vertices): all sites checked
after one full round and after six rounds, both orientation classes.
Run cover_swap_replay.py. All three base dependency digraphs are strongly
connected (each of the 21 roots reaches every vertex), certifying the
cycle-mixture causal envelope sufficiency.

## 7. Rotation mixing comparator with exact isotropic acoustic slope

The native nonzero winding w of norm sqrt7 has six 60-degree rotated
directions. Supply a coherent six-direction register sigma, reversal
R pairing opposite directions, conditional spatial shift
D(k)=diag(exp(i k·w_sigma)), and the uniform Grover reflection
C=2|s><s|-I, s_sigma=1/sqrt6. The flip-flop shift S(k)=D(k)R is a
Hermitian involution. One round U=S C is product of reflections; its
spectrum consists of two +1 and two -1 flat bands and a conjugate pair

    exp(±i omega), cos omega = <s,S(k)s>
      = (1/6) sum_sigma cos(k·w_sigma).

At small momentum the dispersing pair has isotropic slope |w|/sqrt2,
i.e. sqrt(7/2)/15 per dependency layer (assuming the missing-class
T=15). The group speed is globally bounded by that same value:
for any physical unit direction u, Cauchy-Schwarz gives
|u·∇ omega| <= sqrt(<(u·w_sigma)^2>) sqrt(<sin²(k·w_sigma)>)
 / sqrt(1-<cos(k·w_sigma)>²) <= |w|/sqrt2
using isotropic second moment and nonnegative cosine variance.
This is an exact finite-range quantum walk made from native winding
vectors, with supplied coherent orientation reversal and coin reflection.
961 spectra and unitarity checks passed (residual 2.34e-15).
The four flat bands and one conjugate pair are NOT two transverse
physical photon polarizations. No gauge coupling or endogenous coin
selection is demonstrated. This is one constructive response to
the native orientation-dependent directional drift obstruction.

Run rotated_carrier_walk.py > rotated_carrier_walk.json.
