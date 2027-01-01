# Protected-volume transport on an actual reflected null Pachner complex

This extends the two-defect calculation in [reciprocal volume](../reciprocal_volume_witness_20270101/defects.md), and the cyclic signed-volume operator in [volumecode](../reciprocal_volume_witness_20270101/volumecode.md). Parallel packets 7d2565b4, dd03ac15, da272827 and aa0d1523 establish exact scalar affine-patch actions, nonlinear supplied Regge refinement identities, signed-return determinants, orientation-capacity and protected whole-graph determinant histories, while warning that these do not derive gravity or automatically preserve flat-subdivision invariance. The current calculation goes after the actual geometry-move relations themselves rather than supplying an arbitrary graph. Background: [Francisco Santos on geometric bistellar circuits](https://arxiv.org/abs/math/0204044); [Dittrich and Steinhaus on Pachner and Regge invariance](https://arxiv.org/abs/1110.6866). Latest reviewed master e40153.

## 1. Connected geometric move component

Start with the four future null basis rays in G=I−11^T. Reflect cell F through its face opposite column i by replacing its ith ray by the sum of the other three rays minus its original ith ray. The exact new Gram is still G. The birth list in the executable chooses eight additional cells, each neighboring an existing cell, with 11 distinct future null rays. Project every ray v to v/(sum v) on the common affine hyperplane; this is a 3D angular cross-section of the four-dimensional cone, not a general curved spacetime triangulation. The 36 pairwise convex tetrahedron intersections of the initial nine cells are exhaustively checked by exact active-facet vertex enumeration. Each equals precisely the simplex spanned by their shared vertices.

For every five-element subset of the 11 rays compute the signed four-column determinant cofactors, hence the affine circuit sign split (all normalization factors positive). Exclude zero cofactors and non-2/3 sign splits. Each nondegenerate 2-versus-3 circuit has two triangulations of its convex hull. The rule admits replacement only if the complete old triangulation of that convex circuit occurs in the current mesh and the alternative is absent. As the replacement occupies the identical geometric support, all other tetrahedra remain disjoint and the common boundary is unchanged. This proves legality inductively from the initial pairwise intersection certificate. Both circuit sides have identical exact oriented boundary and determinant volume. Breadth-first exhaustive moves under this rule yield:

| quantity | exact result |
|---|---:|
| initial ideal regular cells | 9 |
| distinct null rays | 11 |
| candidate nondegenerate 2/3 circuits | 231 |
| reachable triangulations | 135 |
| reversible moves | 255 |
| cycle rank | 121 |
| independent boundary triangles | 18 |
| common normalized determinant volume | 65/18 |
| distinct tetrahedra encountered | 109 |
| strict signed-star tetrahedra | 9 |
| entirely strict triangulations | 1 |

All 135 geometry states have the identical oriented boundary chain and volume. All 109 raw ray-Gram inverses were evaluated exactly. Thus the strict-space rigidity persists even in this much richer move graph (no alternative entirely strict state in this reachable component; this is not a census including degenerate circuits, interior insertions or moves outside the patch).

There are 150 unoriented squares; their boundaries span a binary edge-cycle subspace of rank 119. After filling *all* squares as 2-cells, the binary first homology has rank two. Gauge-fixing a spanning tree leaves the two free edge labels; BFS on the graph lifted by these two binary labels from every vertex finds a shortest nonzero homology loop of length 16. The executable preserves the actual state-index path. This is a homology calculation on the stated move/square complex, not a proof about the full continuous piecewise-flat diffeomorphism group or all higher Pachner relations.

## 2. The naive local volume transport is maximally obstructed

Test the following supplied record rule: every forward 2→3 move acts by the signed order-three cycle on the three vertex spinor records of the removed common face. Define the cycle orientation by the ordered face determinant with the lower-index opposite endpoint of the introduced diagonal; indices are fixed once for the patch. Reverse move is exactly the inverse permutation, so the full edge connection is unitary and oriented. This fixed-label convention for choosing the endpoint is an assumption, not a gauge-invariant derivation of transport.

The gate has the native signed-volume identity: on the four-spin singlet containing the three cycled records and another spectator, V=8i(C−C†). All gates preserve global total spin because they are just permutations. Compute exact products of all square cycles. The 150 results are 79 double transpositions and 71 three-cycles, never identity. The 16-step shortest non-square-homology representative gives an order-seven cycle on the physical vertex labels.

Now transport all square products back along a spanning tree to the initial state. These 150 permutations generate a subgroup of A11. Exact Schreier–Sims certifies its order 19,958,400=11!/2, hence it is all of A11. This is stronger than a failed individual loop: imposing trivial action for all elementary square relations forces the state to be invariant under the entire A11 acting on eleven spinor records. At each Hamming weight its action is transitive on binary strings, since any odd mapping permutation between strings can be multiplied by a stabilizing transposition of two equal bits (there are eleven bits). Therefore invariant states are exactly the fully symmetric spin-11/2 multiplet. Appending an uncoupled spectator spinor makes the ambient 12-spin singlet space nonempty, of dimension Catalan(6)=132, but the symmetric spin-11/2 sector combined with spin-1/2 has total spin 5 or 6, never zero. There is **no square-invariant protected singlet**.

This gives a direct negative control for an attractive proposed microscopic move law. It is not a universal no-go for other transport rules, compensating edge ancillas, or state-dependent gauge constraints. A genuine gravity mechanism must derive transport consistent with redundancies rather than merely attach the old oriented-volume readout gate to each move. The loop holonomy here lives in triangulation space even though the embedded geometry is flat; it is not Riemann curvature. If triangulation relations are treated as gauge identities, this particular rule fails them.

## 3. Virtual Wilson energy from an actual root square

The root square (0,1,11,5,0) has a three-cycle holonomy on ray labels (0,2,3). Retain only the root geometry and the three defect geometries in this square as a finite Hamiltonian comparator. Edge hopping is −t times the corresponding transport, a supply of dynamics rather than a derived action. Penalty Δ>0 is common to each defect state, zero on the root. A tree gauge removes the transport on three edges; the remaining edge is the holonomy W. Diagonalizing W gives four-by-four scalar ring sectors with boundary phase φ.

Feshbach expansion of the three-site defect path at small t/Δ gives the exact leading root band energy
    Eφ = −2t²/Δ + 2(1−cosφ)t⁴/Δ³ + O(t⁶/Δ⁵).
The coefficient follows from b†b=2, b†A_path b=0, b†A_path²b=2+2 cosφ and the resolvent evaluated at E=−2t²/Δ+O(t⁴). Thus the linked transport term is −(t⁴/Δ³)(W+W†), generated by genuine reversible geometry loop histories. A three-cycle restricted to the four-spin singlet on its three labels and a fourth spectator has phases ±2π/3, so both orientations have equal quartic shift 3t⁴/Δ³ relative to the trivial W sector (the trivial phase is not in that local protected doublet). Numerical diagonalizations through t/Δ=.01 give normalized shift 2.99820075 and opposite signed flux derivatives approaching ±sqrt(3)t⁴/Δ³. The four-spin sign cannot be selected by the real Wilson energy alone.

As a further comparator insert a dynamical ternary flux on the remaining edge, φ=2π(chirality+k)/3 with k=0,1,2, and symmetric electric hopping −u between flux values, separately in each geometry state. The full 12-dimensional sectors are conjugate. At t=.1, Δ=1, u=.00002, the positive orientation ground state puts 98.9134% of probability in flux k=2 (cancelling its phase), and the negative orientation puts the same probability in k=1. Opposite signs have identical ground energy. This is a reciprocal relative orientation response on an actual geometric move loop; no preferred global chirality, autonomous assignment of the gauge link, spin-2 propagation or Einstein constraint closure follows.

The new result is an operational tension: virtual geometric histories can induce a nontrivial protected transport coupling, but a naive order-three volume connection violates all commuting Pachner squares and destroys its protected singlet if those redundancies are imposed. This gives a sharply testable requirement on any exchange-derived gravitational connection.

Replay: OPENBLAS_NUM_THREADS=1 python volpachner.py (Python, NumPy, SymPy; JSON printed to stdout).
