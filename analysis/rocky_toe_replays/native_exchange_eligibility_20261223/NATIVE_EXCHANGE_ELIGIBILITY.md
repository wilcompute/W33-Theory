# Native orientation controls deadlock-free exchange, quantum clock cycles, and computation

New independent direction: instead of specifying a global list of exchange
gates, use the actual cyclic vertex links of the Csaszar toroidal
triangulation as local controllers. This is distinct from previous
Csaszar opposition registers, Heawood rotation holonomy or CRT clocks.
Repo keyword search "rendezvous Csaszar" returned zero. Context for
local-clock Hamiltonians: Breuckmann–Terhal, https://arxiv.org/abs/1311.6101.
The particular native eligibility rule and census below are new in this
packet. The rule is supplied, not yet derived from a primitive physical law.

## 1. Local exchange eligibility, no global schedule

Use actual vertex set Z7 with triangular faces {i,i+1,i+3},
{i,i+2,i+3}. At vertex i, the cyclic link is
i+(1,3,2,6,4,5). Give each of the seven vertices a six-state pointer
to its next neighbor. The undirected edge {i,j} is eligible exactly when
i points at j and j points at i. After exchange both pointers advance
one step along their respective cyclic links. Independent local orientation
bits allow advancing either along or opposite the native link order.

There are 6^7=279936 pointer states for each of 2^7 orientations.
At most three mutually eligible edges occur; all are pairwise disjoint.
Two eligible exchanges commute both in pointer state and in data gates
acting only on their own endpoints. Executing one does not disable any
other currently eligible exchange. This is a local diamond law.

A terminating schedule reaching deadlock must eventually execute every
initially enabled edge: until it fires, no other eligible edge can touch
its endpoints. Move that edge to the front by commuting the disjoint
preceding operations. By induction on the remaining length, all schedules
from a terminating state terminate at the same pointer state and after
the same number of exchanges. Thus reverse reachability from deadlocks
classifies *all* schedules, not just the arbitrary order used by the code.
A live state has no path to deadlock and every maximal forward sequence
is infinite. Finiteness gives a reachable cycle. In any closed sequence,
each vertex completes an integer number of local cycles; each of its
incident edge counts is that same integer. Connectivity implies all
vertices have the same number of cycles, so every nonempty closed
forward sequence uses all 21 edges equally often.

## 2. Exact exhaustive orientation census

Program orientation_rendezvous.cpp enumerates all 35,831,808 orientation
and pointer configurations. For each, it computes the entire reverse
deadlock basin. Each propagated predecessor also verifies unique
terminal state and consistent remaining distance. Initial deadlock
count is independent of orientation: 138,690 for each orientation.

Remarkably, the original flat toroidal rotation system (both orientations)
never sustains exchange: all paths jam in at most SEVEN events.
The entire orientation census is:

| number of orientation reversals (minority) | class | number of masks | live states per mask | max terminating steps |
| 0 | native link | 2 | 0 | 7 |
| 1 | single reversal | 14 | 0 | 13 |
| 2 | pair reversal | 42 | 0 | 19 |
| 3 | actual triangular face | 28 | 420 | 19 |
| 3 | missing triangle (arithmetic progression) | 42 | 196 | 19 |

Here complement masks reverse every local cyclic order and have
the same liveness. Exactly the 70 masks reversing three (or four)
vertices support any indefinite exchange. Among these the actual
14 faces give 420 live pointers; the 21 missing triangles give 196.
Total live orientation/pointer configurations 19,992.
This distinguishes actual faces from absent arithmetic-progression
triangles without inserting those labels into the eligibility rule.

Compute face cycles of the corresponding K7 rotation map by dart reversal
followed by successor in the local cyclic order. The genus census is:
native g1, 1 flip g3, 2 flips g5, missing triple g5, actual face triple g6.
Thus the two active geometries occur at genus5 and genus6 in this model.
Genus alone is not sufficient (both a dead and a live class at g5).
This is a different rotation experiment from changing orientations
on the cubic Heawood dual. The new rotation map may be an abstract
cellular embedding, not a straight-edge polyhedron.

Affine transformations of Z7 preserve cyclic links because all nonzero
multipliers are powers of 3 and act by link rotations. They are transitive
on the face triples and on the missing progression triples separately.
This explains why a representative suffices for class-sensitive further
tests; all 128 orientations were nonetheless checked.

The alternative cyclic midpoint color order (seven 3-edge matchings)
supports 2,219 live pointer states, including the all-zero initial
pointer choice, and a simple 21-exchange witness cycle. Its common color
ordering is an additional supplied scheduling convention. The native
face-reversal rule does not require this common convention.

## 3. Exchange cycles perform quantum gates

Every live pointer state admits a 21-exchange round in which all edges
fire exactly once and the pointers return. To see why, retain only the
first occurrence of each edge in any sufficiently long forward path;
dependencies of the first occurrence at its endpoints are precisely
earlier incident first occurrences from the initial link orders. Thus
the retained subsequence is an eligible linear extension of the finite
precedence order. A path from a live state must be sufficiently long
to include each edge, because repetition at a vertex forces all
incident edges to repeat and graph connectivity propagates this.

Two such rounds differ by transpositions of incomparable events, which
have disjoint endpoints. Their data unitaries agree for any fixed
two-site gate on each edge. The code explicitly checks opposite greedy
tie-breaking orders for all 616 live states in the two representative
orientation classes. This is an autonomous local eligibility law, not
an assertion that every arbitrary infinite interleaving reaches the
initial state after exactly 21 steps; some can begin the next round on
a local edge before another edge finishes its first.

With identical SWAP on each eligible edge, rounded pointer-state cycles
produce these logical permutations of the seven data carriers:

- Actual face reversal: 384 pointers give cycle type 1^2 2 3 (order6);
  36 pointers give 1 2^3 (order2). Ten live strongly connected components
  of sizes 36,40,42,46 (multiplicities 1,3,3,3).
- Missing triangle reversal: all 196 give 1^5 2 (one transposition).
  Four live SCCs of sizes 48,50 (two each).

The geometry therefore selects qualitatively different computational
holonomy even with identical elementary gates and the same 21 exchanges.

For a genuinely quantum counterpart use the SAME two-site unitary
(I+i SWAP)/sqrt(2) everywhere. In the one-excitation sector its 21-step
cycle is an exact Gaussian-integer matrix divided by sqrt(2)^21.
All 616 initial live pointer states admit an initially product
single-excitation input with entangled output. Exact integer unitarity
checks and opposite-order identities passed. One face-reversal witness
has a vertex with output probability exactly 1/2, giving single-site
linear entropy 1/2, i.e. one ebit between that vertex and the rest
within this two-level excitation subspace. The exact probabilities,
input vertex and full round are in rendezvous_holonomy.json.

## 4. Closed autonomous local Hamiltonian and spectral holonomy

For every edge let T_e advance the mutually matching pointer states
and apply the chosen endpoint data gate G_e; it is zero on other
pointer pairs. The time-independent Hermitian Hamiltonian

    H=J sum_e (T_e+T_e^dagger)

uses only native adjacent pairs and a common coupling J. It promotes the
causal schedule to coherent superposition of forward/backward histories.
The exact census shows live pointer components are disjoint from all
deadlock basins even under reversing edges, so they are invariant under H.
Starting in a live component needs preparation; no energetic selection
between orientations has been derived. Signed clock winding is not
the continuously increasing number of Hamiltonian jumps.

There is a nontrivial spectral bridge. For each SCC choose a spanning
tree, form accumulated path transport U_v and signed history height h_v.
A closed pointer path has net signed edge count 21k: each local pointer
returns and all incident net counts equal its number of signed complete
rotations, then connectivity makes these equal. For each directed edge
v->w, k=(h_v+1-h_w)/21 is integer and tree-gauge transformed transport
is U_w^dagger G_e U_v. It equals W^k, where W is the root's 21-step
round holonomy, in every tested live component for SWAP and sqrt-SWAP.
For this census this is a computational identity (for SWAP the
permutations can be integer checked; sqrt-SWAP products use floating
unitary arithmetic). Thus diagonalize W and the full local autonomous
Hamiltonian separates into scalar clock graphs twisted by its eigenphases.

All 14 representative live SCCs, both gate choices, were diagonalized
in the single-excitation sector; direct vs scalar-twisted spectra agree
within 2.27e-14, chord transport residual <=1.89e-15. The local closed
Hamiltonian therefore retains measurable holonomy dependence despite
arbitrary causal interleavings. This is not proof of deterministic
end-to-end real-time completion or permanent output readout: a finite
unitary system recurs and backward motion is essential.

The rule, orientation and pointer registers are still specified.
Next gate is dynamical orientation selection and a local clock/readout
mechanism that does not assume an externally imposed time coordinate.

## Replay

g++ -O3 -std=c++17 orientation_rendezvous.cpp -o /tmp/rendezvous
/tmp/rendezvous > orientation_rendezvous.json
python native_rendezvous.py > native_rendezvous.json
python rendezvous_holonomy.py > rendezvous_holonomy.json
OPENBLAS_NUM_THREADS=1 python closed_rendezvous.py > closed_rendezvous.json

The genus file is generated by native_rendezvous.py. NumPy/SciPy required.
No full repository CI or tested hardware. This is an explicit mathematical
geometry-driven scheduler comparator, not a derivation of real time or TOE.

## 5. Important negative control: bare kinetic energy does not select liveness

I tested the scalar data-identity Hamiltonian -J times the symmetric
adjacency of the pointer transition graph. Each deadlock basin can have
coherent forward/backward motion despite not admitting a sustained
forward schedule. The ground energies are negative of adjacency spectral
radii. Numerical Rayleigh lower and Collatz–Wielandt upper estimates
(using positive vectors, in real arithmetic these are rigorous; floating
evaluation is not interval-certified) give:

| reversal | live radius | dead radius |
| native | none | 3.676243 |
| one vertex | none | 3.81038–3.81048 |
| two vertices | none | 3.894009 |
| missing triple | 3.719859 | 3.887860 |
| face triple | 3.707127 | 3.887529–3.887860 |

The AGL(1,7) symmetry and global reversal cover all orientation masks
by these five representatives. Bare exchange hopping is not enough:
the lowest kinetic energy is in the two-vertex jammed class, and
even each orientation having live states also favors a terminating
component. This negative result is independent of trying arbitrary
linear tie-breaking schedules. The comparison uses the supplied
data-identity Hamiltonian only; it is not an all-interaction no-go.

There is an exact way to distinguish activity without inserting a genus
penalty: assign a common Peierls phase exp(i theta) to every forward
exchange, conjugate to every reverse. On a deadlock basin every edge
lowers the unique remaining-distance function by one (proved by the
reverse census), so the phase can be removed by a diagonal clock gauge
transformation. Its entire kinetic spectrum is theta independent.
On a live component, 21-step loops have phase exp(21 i theta), which
cannot be gauged away for generic theta; the closed-rendezvous spectral
replay explicitly measures this type of holonomy dependence.
This is a candidate *observable* of liveness, not autonomous energetic
selection of the live sector. The direction of any virtual energy bias
from a dynamical phase mediator remains to be derived.

Additional replay: OPENBLAS_NUM_THREADS=1 python rendezvous_vacuum.py
> rendezvous_vacuum.json (numerical spectral bounds).
