# Local finite-register ground-state selector for live native exchange

This continues [native exchange eligibility](../native_exchange_eligibility_20261223/NATIVE_EXCHANGE_ELIGIBILITY.md).
The last pass showed that native mutual-pointer exchanges on Csaszar K7
jam in the flat orientation, while exactly 70 orientation masks (three
or four local reversals) have live states. Bare kinetic energy instead
favored deadlock. Here we supply a local, finite-register interaction
whose zero-energy configurations are *exactly* certificates of liveness,
and whose elementary exchange preserves those certificates indefinitely.
The rule and auxiliary degrees of freedom are supplied, not yet derived
from a more primitive TOE.

## 1. Liveness equivalently a finite precedence DAG

For each vertex, cut its six-element cyclic link order at its current
pointer, following its orientation bit. This is a linear order of the
six incident edges. Construct precedence graph on 21 edges: impose
e_j<e_(j+1) for consecutive edges at each of seven vertices.
If it has no directed cycle, any topological sort is a valid 21-event
exchange round. Afterward each pointer returns and the same process
can repeat. Conversely any infinite schedule eventually executes every
edge, since at least one vertex advances without bound, requiring all its
neighbors to advance, with connected graph. The order of first
occurrences of the 21 edges respects every cut star order, giving a
topological sort. Thus acyclic iff live. This theorem is general for
this mutual-pointer rule on connected finite graphs with cyclic ports.

## 2. A finite modular rank selector, not an externally assigned schedule

Put an auxiliary modular rank r_e in Z_M on each native edge.
Use Q=21, M=3Q=63. For each vertex, let e_0,...,e_5 be the six ports
read from pointer and orientation. Define differences

    d_j=(r_(e_j)-r_(e_0)) mod M, represented in 0,...,M-1.

The local energy at the vertex is zero iff

    0=d_0 < d_1 < ... < d_5 < Q;

otherwise it is Delta. Total H_cert is the sum of those seven local
commuting diagonal projectors. There is no term testing global liveness,
actual triangular faces or genus. Each check touches a vertex control
and its incident edge ranks. The ranks are auxiliary variables over
which the energy is minimized, not fixed externally.

Proof of exactness on K7:

* If a live pointer state has a precedence DAG, assign the longest-path
  ranks (or any topological order) 0,...,20 to the 21 edges. This gives
  a zero energy certificate. In calculations the largest required depth
  is 19 for the live Csaszar states.
* If all local tests hold, assign each star a real/integer local lift of
  its ranks with span <Q. For incident edges the signed difference is
  unique in (-Q,Q). For three pairwise incident edges, these three signed
  differences sum to 0 mod M, and absolute value of the sum is <3Q=M,
  hence sum is exactly zero. In particular for a triangle of the original
  complete K7, the three edges are pairwise incident. Local star lifts
  can be aligned across each original edge; the resulting difference
  cochain on original K7 has zero period on every triangular cycle.
  All cycles of K7 are generated integrally by triangles, so it is an
  exact cochain. A single global integer lift of all edge ranks therefore
  exists and strictly increases in every cut star order. The precedence
  graph is acyclic.

This proof uses actual completeness and modular bounds rather than
assuming a globally fixed coordinate time. For arbitrary graphs a
spanning-tree lift and M larger than Q times the longest fundamental
line-graph cycle suffices; simply-connected triangular complexes
permit M=3Q if triangular faces generate integral H1. For other
refinements residual periods must be controlled separately.

## 3. Local exchange preserves the selected ground sector

If e=(u,v) is mutually eligible, it is the first port at both vertices.
The elementary exchange is

    advance both pointers,    r_e -> r_e+Q (mod M).

All other ranks remain unchanged. Since e was first in each local cut
order and both star spans were <Q, the new rank r_e+Q lies strictly
after every other port in the common lift. The new cut star span is
r_e+Q-r_(next port) <Q at both endpoints. The local test is preserved,
and no other test changes. Reverse transition uses e as last port at
both endpoints and subtracts Q. Thus all zero-energy configurations
remain live under *arbitrary* eligible exchanges, forward or reverse.
Disjoint eligible operations commute exactly.

This solves the consistency problem of a priority field that only
certifies its initial schedule. The modular field is reusable indefinitely,
without unbounded storage or external renormalization. A complete
21-event round increases all ranks by Q, with pointers restored.
After 3 such rounds (63 exchanges), ranks also return exactly mod63.
If a common rank-origin shift by Q is treated as a gauge symmetry,
the certificate returns modulo that shift after a single round.
This is distinct from the earlier 63-dimensional winding/count register;
the numerical equality is not an identification.

Replay: independently reconstructed the deadlock basin for each of
five orientation representatives. Tested 15,000 sampled acyclicity/live
comparisons, all 616 live states from the two active classes, all 964
initial local transitions/inverses, and 184,800 successive arbitrary
modular exchanges with explicit global-lift consistency checks.
The greatest observed global rank span was 33 (local spans always <21).
Finite modular cycles did not corrupt the lift.

## 4. Quantum ground selection with local commuting constraints

Define T_e as the partial isometry that makes exactly the preceding
pointer/rank change on eligible configurations with both endpoint
tests valid, and optionally applies a specified data gate on those
endpoints. Its domain and image are disjoint ("first" versus "last"),
and every other local energy constraint is untouched. The positive
local propagation term

    L_e=T_e^dagger T_e+T_e T_e^dagger - T_e-T_e^dagger

is the two-state history Laplacian (with data unitary transport).
It preserves every local validity sector. Choose H=H_cert+J sum L_e.
For identity data gates each valid connected component has a zero
eigenstate given by a uniform superposition of its legal configurations.
For supplied data gates with a common invariant state (e.g. SWAP on
all-zero data), same conclusion. Therefore all global ground states
satisfy each local certificate, hence all their pointer components
are live. Any invalid certificate has energy at least Delta. This is
a genuine finite local Hamiltonian selecting sustained-exchange
configurations without a direct global liveness or genus energy.

Alternative usual -J sum(T_e+T_e^dagger) kinetic term has row/block
degree at most six (three forward, three backward), hence norm <=6J.
For Delta>6J its lowest energy must also lie in the all-valid sector
(the valid subspace has a state with expectation <=0).
This removes the specific prior bare-kinetic-vacuum counterexample
using supplied local comparison constraints.

The program is coherent and time-independent, but a closed finite
Hamiltonian has reverse histories and recurrence. We do not claim
strict monotone elapsed microscopic jump counts in unitary evolution,
or spontaneous thermalization to the ground without a cooling mechanism.
The controller and penalty are explicit microscopic modeling choices.
Local-clocks context: Breuckmann–Terhal, https://arxiv.org/abs/1311.6101.

## 5. Orientation itself can fluctuate within the selected ground sector

A single orientation change needs to reverse the cyclic order at one
vertex. To maintain local cert validity, allow its pointer to change
and reassign its six incident-edge ranks. All other pointers, orientation
bits, and 15 edge ranks remain fixed.

For each possible pointer flip, form joint precedence DAG:
21 original edge ranks; duplicate the six star-edge ranks for the
final state (27 total rank variables). Share the other 15.
Test cyclic consistency of the combined inequalities, choose
longest-path ranks, and check both local modular certificates using
the SAME Q=21,M=63. This produces a local reversible transition witness,
not a numerical optimization. Control conditions inspect only stars
whose incident edge values change (radius-two support in general).

Exact results on the two representative classes:

| initial type | live pointers | pointer states admitting some such flip | feasible combined transitions |
| missing triple |196|184|504 (452 to face,52 to missing) |
| actual face |420|420|990 (678 to missing,312 to face) |

All transitions for which the modified pointers were live also admit
the joint rank certificate, with longest-path depth 16–20.
Every one of the four possible flips maintaining three/four minority
vertices is realized in each representative class. Affine symmetry
and global reversal transfer witnesses to all 70 masks. Therefore
the orientation projection of the legal local flip graph contains
all edges of the connected bipartite middle-level graph of the
7-cube (70 masks, degree4, 140 undirected orientation pairs).
This does NOT by itself prove the full pointer/rank configuration
graph is connected.

Individual legal before/after local assignments can be implemented by
a conditional partial swap on the changed variables, controlled by
the nearby local tests; its Hermitian history Laplacian is PSD and
preserves the cert sector. Thus orientation transitions no longer
necessarily require an excursion into invalid scheduling configurations.
We have both microscopic exchange and orientation hopping compatible
with the same ground-energy condition. Actual microscopic rates,
unique vacuum, and emergent continuum geometry remain unresolved.

## 6. Independent static entropy vs dynamic finite-register construction

The complementary clock.md counts static strictly ordered linear rank
certificates and their entropy, including an explicit bias between
the live orientation classes. That selector does not assume the
particular cyclic resource dimension here. Do not identify its
ordinary finite-alphabet entropy counts with the modular local-span
measure used in this report. Both give local selection mechanisms,
but their thermodynamics and allowed transitions differ.

## Replay

python modular_live_selector.py > modular_live_selector.json
python orientation_star_transport.py > orientation_star_transport.json
(selector_functions.py is shared reconstruction module, NumPy/SciPy).
All new entry points executed; no full repo CI/hardware. No claim of
a completed Theory of Everything.
