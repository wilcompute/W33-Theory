# Two competing virtual Pachner directions on the reflected null tetrahedron

This is a reversible finite move model on an actual patch of the preceding regular reflected ideal geometry, not a proposed Regge action. [Primary geometric Pachner reference](https://drops.dagstuhl.de/storage/00lipics/lipics-vol244-esa2022/LIPIcs.ESA.2022.78/LIPIcs.ESA.2022.78.pdf).

Use ray metric (I-J), starting tetrahedron ((e_0,e_1,e_2,e_3)), and two neighbors across faces opposite (i=2,3). Their missing rays are (v_i=sum_j e_j-2e_i), exactly the local reflection. In the common affine slice the two neighbors have disjoint interiors: each has exactly its own negative affine coordinate; the original simplex has none. All three tetrahedra share a well-defined connected boundary patch. Each choice of face defines an actual geometric 2→3 replacement around interior edge ((e_i,v_i)). The independent exact tests check all six new tetrahedra: the replacement has determinant-volume 3/2 before and after; each new tetrahedron is all-null but has two wrong-sign base edges and two wrong-sign apex edges, so cannot be retained in the strict sector.

Introduce an excitation cost (Delta>0) for either defect patch and reversible amplitudes (a,b). Include only the two addressed flips and their inverse moves. Both use the same original central simplex, so their *addressed* simultaneous occupancy is excluded: neither original pair is available after the other flip. This is not exclusion of all other possible Pachner moves. With basis (original, flip 2, flip 3) the Hamiltonian is
`[[0,a,b],[a,Δ,0],[b,0,Δ]]`.
This is real, Hermitian and invariant under time reversal, with fixed outer geometry. It is a supplied finite restriction of the move space. The two defects split into one bright state with effective amplitude (sqrt{a^2+b^2}) and one exact dark state of energy (Delta). The strict record's projected resolvent self-energy is exactly ((a^2+b^2)/(E-Delta)).

A distinction survives the projection even without first-order strict Pachner dynamics. Write (f(x)=(Delta-sqrt{Delta^2+4x})/2). Two disjoint addressed patches with independent defects give additive low energy (f(a^2)+f(b^2)). The overlapping patch gives (f(a^2+b^2)). The difference equals
[
int_0^{a^2}int_0^{b^2}rac{2,du,dv}{[Delta^2+4(u+v)]^{3/2}}>0
]
if both amplitudes are nonzero. Hence virtual local incompatibility generates a positive linked energy, leading (2a^2b^2/Delta^3) at fourth order. At (Delta=1,a=b=1/5) the exact expression is about 0.00257670; the total virtual defect probability in that ground state is about 6.48%. This is a geometry-specific competition absent for disjoint patches.

**Obstruction.** The strict sector of this finite patch is one-dimensional, and the move graph is a tree. Therefore eliminating the virtual states only dresses the strict energy/propagator; it cannot mix distinct strict triangulations or produce a nontrivial magnetic phase holonomy. Any phases on the two edges can be independently rephased away. The result is an induced energy on a fixed recorded patch, not topology change, a propagating graviton, or a general no-go for larger virtual move graphs. Neither the amplitudes nor the defect gap are inferred from signature violations.

Replay: `python defects.py` (SymPy); outputs `defects.json`.
