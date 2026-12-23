# Ternary native clock, exact ground count, and connected local orientation vacuum

Continuation of [dynamic modular eligibility](../dynamic_modular_eligibility_20261223/DYNAMIC_MODULAR_ELIGIBILITY.md).
We derived finite rank constraints selecting live Csaszar pointer states
and provided local pointer exchanges and some orientation-change witnesses.
This pass proves an actual connected zero-energy configuration space,
hence a unique coherent clock/geometry vacuum for a specified identity-data
history Laplacian. It also factors the rank registers into
static scheduling residues and active ternary clocks.

## 1. The 63-state rank register has a native ternary dynamical factor

Write every edge rank r_e in Z63 as

    r_e=s_e+21 a_e, s_e in {0,...,20}, a_e in Z3.

The local +21 exchange conserves s_e and shifts exactly one trit a_e.
At vertex v, let e0 be its current pointer. The star order must be the
cyclic ascending s order (all six residues distinct in that star).
Define the one-bit carry chi_v(e)=1 if s_e<s_e0, else 0.
Introduce a vertex trit c_v, the phase a_e0. The dynamic modular rank
constraint is EXACTLY

    a_e-c_v=chi_v(e) mod 3

for all 42 incidences of edges and vertices. Equivalence follows by
writing relative differences between first and later residues in [0,21).
This is a local additive Gauss/syndrome constraint, not a full 63-state
comparison during propagation.

Solvability: incidence graph has 28 vertices (21 edges and 7 original
vertices), 42 adjacency incidences and is connected. The F3 difference
matrix has rank 27, kernel 1-dimensional (constant), and 15 independent
cycle consistency tests. For fixed compatible s and pointers, if a solution
exists, exactly THREE phase assignments exist, differing by simultaneous
global phase shift. This is an affine ternary repetition code on 28 trits:
Z-type difference checks, global X^⊗28, any single Z as logical phase.
It protects shifts with distance 28 at fixed pointer, but phase distance 1;
it is not an intrinsically fault-tolerant clock.

During a local exchange across e=(u,v):

    a_e -> a_e+1
    c_u -> c_u + 1_(s_next(u)<s_e)
    c_v -> c_v + 1_(s_next(v)<s_e)

with both pointers advanced. These are controlled ternary shifts and
local pointer operations. Each complete 21-exchange round increments
every edge trit and each vertex trit once: the distributed logical global-X.
Three rounds restore the phase state (apart from optional data evolution).

Replay checks 128,976 local ternary updates over all 616 representative
live states and their conserved residue assignments, including all three
gauge choices. 27,344 pointer carry solutions checked.

## 2. Fixed-residue clock components and relational count

Fix any admissible scheduling residue assignment s. Represent valid r
by an integer lift (previous modular theorem), write r_e=s_e+21 m_e
for integer m_e, defined up to common change by 3.
For any touching pair of edges ordered s_e<s_f, their local span <21
implies m_e-m_f in {0,1}. All m values therefore differ by at most
the diameter of the line graph (2 for K7). A global shift can choose
their minimum zero in the integer lift; the residual common phase
is a separate mod3 translation.

Connectivity with fixed s: start at all heights m=0, pointers selecting
the smallest residue at each vertex. Given a target nonnegative height
assignment obeying the preceding differences, execute the required
occurrences (e,k) in the global order k*21+s_e, stopping when each edge
attains target height. The target inequalities ensure every prerequisite
at each endpoint is included, hence each chosen event is locally eligible.
Any extra common height is achieved by whole rounds. Completing a finite
number of rounds from the target returns to the initial configuration mod3.
This proves exactly one strongly connected lifted clock graph per admissible
s, with threefold cover of its pointer-only SCC. The global order is used
in the proof of reachability, not required by dynamics.

Define signed exchange count relative to the all-zero height state:
    t = sum_e m_e mod63.
It is well-defined since changing the integer lift by 3 on all 21 edges
changes the count by 63. A forward exchange increases t by exactly one;
reverse decreases it. No independent global count register is needed.
It measures signed history, not monotone quantum jump count.

All 14 SCC representatives have exactly 3x as many ternary states as
pointer states, one strongly connected component, and all 63 signed
count residues attained. 2,892 explicit lifted-count increments checked.
Symmetric graph Laplacian gaps on the ternary covers are approximately
.00937--.01060 for unit edge strength. These finite graph gaps are not
physical proper-time frequencies.

## 3. Reconfiguration lemma: local rank edits connect every certificate
with fixed live pointer state

Use real lifted integer ranks. For a fixed pointer/orientation, constraints
are difference inequalities r_b-r_a>=1 along star order, plus
r_first-r_last>=-(Q-1) for star spans. A strictly feasible real assignment
exists: the maximum global DAG depth of the live states is 19, so multiply
longest-path levels by a real number slightly above 1, still leaving
all star spans strictly below Q-1=20.

General fact: integer solutions of difference inequalities with a
strictly feasible real solution are connected by single-coordinate
+/-1 edits. For solutions r,t, their componentwise minimum z is also
feasible. Lower r to z one coordinate at a time. If a coordinate needing
decrease is blocked, a tight incoming inequality requires another
coordinate to be lowered first; feasibility of z implies that coordinate
also needs decrease. A cycle of tight inequalities would have sum of
right-hand sides zero (telescoping), contradicting strict real feasibility.
Hence some coordinate is unblocked. Repeat until z; increasing to t
has reversed argument. Integer steps preserve the constraints because
non-tight inequalities have slack at least 1. For modular ranks,
choose any global lifts of source and target, connect by this proof,
then project mod63. All moves are supported on one edge rank and
controlled by the two adjacent star tests.

This resolves compatibility of previously separate local star-change
witnesses. At a given live pointer state, every valid rank certificate
can be reconfigured to any other (not just compressed ones).
616 random-walk-derived rank paths independently checked; largest
observed edit path 174 steps, no invalid intermediate.

## 4. Entire native ground graph is connected, unique comparator vacuum

Reconstruct all 70 live orientation masks and obtain their 19,992 live
pointer configurations by affine K7 symmetry and global reversal from
the two exhaustive representative censuses. Reversal maps pointer to
its previous port so directed graph reverses. Every symmetry image
of an existing mask agrees on its exact live pointer set.

Project the valid ground configuration graph to (orientation,pointers).
Generate every local pointer exchange and every single-vertex orientation
flip with any new pointer at that vertex for which the result is live.
Previous joint-rank witness census proved every such star flip has
a common rank assignment on all untouched edges for both classes;
affine symmetry and reversal transfer these witnesses. The rank edit
lemma allows reaching each witness from arbitrary valid certificates.

Entire projected graph:
    19,992 vertices
    31,500 forward pointer edges
    48,888 directed orientation flip edges
    1 connected undirected component.

Therefore full modular certificates, not only their orientation
projection, form **one connected undirected legal graph** under:
1. rank +/-1 edits (local adjacent checks),
2. eligible +21 exchange with pointer advance,
3. legal star flips and six rank reassignment.
Because the rank state alphabet is finite, an identity-data
positive history Laplacian on all these local edges has exactly
one zero eigenvector, the uniform coherent superposition over valid
configuration basis states. Adding the local Delta validity penalties
separates it from invalid configurations by at least Delta. There is
no claimed uniform spectral gap within the valid component.
Controls for orientation moves have radius-two support and bounded
but >2 arity. Weight every permitted undirected edge positively;
uniqueness and uniform amplitude independent of positive rate values
for the Laplacian, not for pure hopping without diagonal degrees.

This is the wanted unique **supplied local clock/geometry comparator**
vacuum: no initial orientation or schedule must be selected in its ground
state. It does not prove relaxation into the vacuum or a physical
arrow of time. Data gates with nontrivial holonomy can change the ground
space; the uniqueness proof is for identity data (or a fixed common
invariant data input). The actual microscopic comparison/hopping law
and its physical couplings remain modeling choices.

## 5. Exact number and orientation measure of the coherent ground

Compute strict order polynomials on the finite 21-event precedence
poset of each live pointer. A rank assignment s in 0..20 chooses
at each discrete level any subset of currently minimal remaining events
(including empty); width is at most 3. Dynamic programming over ideals
counts exactly. Every admissible s chooses a unique initial pointer
(minimum residue at each vertex); its fixed-residue component has
3*SCC_size clock configurations by section 2.
Ordinary rank sums independently reproduce previous results:
7,540,961,316 per missing-triple mask and 1,754,055,954 per true-face mask.
Weight each static assignment by 3 times its pointer SCC size, and sum
over the 42 missing masks and 28 face masks. Exact all-valid ground
basis cardinality:

    52,894,082,662,848.

The unique uniform coherent identity-data vacuum has probability
0.8819930494151816 of the missing-triangle active orientation class
(genus five), versus 0.1180069505848184 actual-face active (genus six).
This is the actual *modular* selector probability; the previous 86.57%
ordinary finite-rank measure was a different ensemble. No genus or
missing-triangle reward inserted. The bias arises entirely from
certificate entropy and propagation connectivity.

## 6. Scope and replays

Run ternary_clock.py, ground_connectivity.py, exact_modular_ground_count.py
with NumPy/SciPy (OPENBLAS_NUM_THREADS=1). Frozen JSON included, copied
selector reconstruction module for standalone. The separate clock.md
derives a mediator phase-exchange realization of the comparison energy
and tests graph coverings; this report derives ternary carry constraints,
the reconfiguration/ground-uniqueness theorem, and exact modular entropy.
Native local-clock background: https://arxiv.org/abs/1311.6101.
No full CI, hardware, autonomous dissipative preparation, or completed TOE.
