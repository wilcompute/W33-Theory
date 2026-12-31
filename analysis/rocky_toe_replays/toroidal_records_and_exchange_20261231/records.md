# Growing a Császár × circle mesh does not grow its topological memory

Prior repo: parallel fa32c7a37c5e812289645b2037667f95a85a83cb
(exchange_volume_20261231) constructs exactly the 21-vertex,
147-edge, 126-tetrahedron mesh from Császár × three-edge circle,
with 3-period winding cocycles, K5 records and a forward local
curvature-budget scheduler. Earlier searches included Pachner
toric code, bistellar quantum code, Csaszar 3-torus CSS, Szilassi
volume stress, toric record K5, systole cosystole growth. Earlier
Dec3 FIVE_FRONT_BRIDGE and Dec4 TOROIDAL_OSCILLATOR_ARCHAEOLOGY
already develop toroidal edge codes and geometry transport.
Standard homological CSS and code deformation are established
(e.g. https://arxiv.org/abs/1810.10037 and
https://arxiv.org/abs/2106.02621). Here we use the actual growing
3D seed, not a new abstract toric code.

## 1. An elementary Clifford extension for both forward moves

Use a qubit per undirected edge, X vertex stars and Z triangle
boundaries. In the computational (connection) basis a flat
configuration is a cocycle a with specified H^1 label, a sum of
one fixed representative and a vertex-potential coboundary.
The uniform superposition over potentials is the corresponding
ground-state codeword. The seed has three logical qubits.

A 1→4 insertion adds four edges. Prepare the anchor new edge
(a,x) in |+>, and the other three new edges in |0>. For each
new edge (i,x), control from (a,x) and (a,i). The six CNOTs
produce exactly a(i,x)=a(a,x)+a(a,i), supplying one new free
vertex potential. A 2→3 move adds the missing diagonal (x,y)
and removes the shared face, but no old edge. Prepare diagonal
in |0>, control from (x,a),(a,y), for any shared-face vertex a.
The two CNOTs ensure a(x,y)=a(x,a)+a(a,y). The old face
flatness is implied by the new triangles. These maps are
coherent isometries on arbitrary superpositions of ground
sectors, leave their period coordinates intact and are
reversible with returned ancillas. Explicit flat local
basis assignment tests include all 16 potential choices
for each move. This is ideal endpoint deformation, not
fault tolerance while the gates run.

## 2. Independent K5 tick records disappear in topological storage

Every forward move completes K5. The independent ten-edge mask
used by the parallel packet is always the mod2 boundary of six
triangles on the new mesh: choose the inserted vertex as root
and sum the six triangles containing it and each pair of the
other four vertices. In a 2→3 move this root is one of the
apices, so the removed shared face is not used. Thus the mask
is a Z stabilizer in the stated convention, not a new winding
logical. In the dual electric-loop basis the corresponding
toggle is a stabilizer. In contrast an X toggle of the same
mask in the connection basis makes detectable plaquette flux,
rather than a new flat sector.

All three 100-block schedules produce 369 independent edge
record masks (rank369), but their image in H1 has rank zero.
The 816-edge code still has just three logical qubits.
The forward Clifford isometry uses 1138 CNOTs. When first
written, the connection-basis record toggles violate
26–228 triangle checks across the tested histories. The
large maximum is from the pinned high-degree geometry.
We preserve the parallel binary record-capacity result;
it concerns unrestricted edge bits, not gauge-invariant
topological memory. A record must be retained as syndrome,
matter/reference information, or an additional protected
degree of freedom to be a readable clock.

## 3. Systoles and cosystoles, exact not sampled

Transport integral winding labels (then reduce mod2) from the
seed; tree paths fix a gauge. Verify zero circulation at every
triangle and exact rank of boundary spans at checkpoints. BFS
on the 8-fold parity cover gives the exact shortest closed
walk for each nonzero winding class. Minimum over all nonzero
classes is the Z distance. For X, every cocycle of a given class
is the fixed representative plus a vertex coboundary. Minimize
its edge Hamming weight by exact min-sum elimination of the
new vertices in reverse birth order and enumerating all
2^20 seed potentials with root fixed. This is not a heuristic
decoder or relaxation. The recorded elimination width was
at most 8, making all three 100-block histories tractable.

The class distances ordered by binary labels 1 through 7
are initially Z=(3,3,3,3,4,4,4) and X=(36,36,36,28,40,42,40).
Every sampled 1,3,10,30,100 block pinned/rotate/spread
checkpoint has exactly the same fourteen distances.
All logical sectors, not just distance three, are tested.
More generally forward moves retain old edges and original
periods; Z distances cannot increase, X distances cannot
decrease. They need not remain exactly fixed under other
histories. This makes exact distance distinct from total
volume, stress count, maximum degree and graph diameter.

## 4. Uniform stellar refinement increases X distance without any Z gain

Instead of the curvature-balanced 2/3 flips, subdivide every
tetrahedron uniformly by 1→4, at each round. At levels 1,2 the
number of edges is 651 and 2667. The Z distances remain
unchanged; the X distances multiply by three per level.
This last relation extends to every level exactly for this seed:
for a tetrahedron with r of its boundary potentials equal to
one, let F_l(r) be the minimum number of new nonzero edges
after l full stellar rounds. A choice of inserted vertex bit
b contributes r if b=0 or 4-r if b=1, followed by four child
problems with counts r+b or r-1+b. This gives

F_l(0)=F_l(4)=0,
F_l(1)=F_l(3)=(3^l-1)/2,
F_l(2)=3^l-1.

Induction proves the closed form, and twelve exact recurrence
levels were checked. The total added edge cost for a fixed
seed potential is therefore F_l(1) times the sum over original
tetrahedra of min(r,4-r). The complete seed census verifies:
the minimum of that sum is exactly twice the original X-class
distance, simultaneously achieved with a minimum seed-edge
cost, for each of seven classes. Intersection of minimizers
follows because level-one optimum equals the sum of the two
separate minima. Thus d_X(class,l)=3^l d_X(class,0) exactly.
For stellar insertions any shortest cycle using a new vertex
can shortcut through the tetrahedron's old edges, preserving
homology and never increasing length; induction proves the
old Z-class distance lower bound. The old paths remain, giving
equality. Consequently the overall code has d=3 indefinitely.
This is an exact asymmetry between two error polarizations,
not a physical energy barrier or finite-temperature memory.

Replay: OPENBLAS_NUM_THREADS=1 python records.py > replay.json.
The independent implementation uses the original published
face list, layer staircase, mark rule and binary period basis.
All rank and optimization calculations are exact integer
arithmetic. No physical metric, quantum gravity or hardware
fault-tolerance claim follows.
