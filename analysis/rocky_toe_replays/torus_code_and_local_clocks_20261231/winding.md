# The toroidal winding code is the projective Reed–Solomon code over F7

## Scope and provenance

The prior `tetrahedral_winding_and_exchange_20261231/tetra.py` certificate found the eight unoriented Heawood toroidal face systems, their two-dimensional integer winding modules, and the 70 four-chart subset sums. Forty-two are saturated rank seven and 28 are full rank of index seven. The complementary pairs are the 21 Heawood edges and 14 Heawood vertices; all 35 pairs realize the Klein lines of PG(3,2). The prior `toroid_dynamic.py` quantified Z3 gauge-geometry excursions. Repository searches for "Heawood bicycle", "Heawood Reed Solomon", "toroidal winding" and "normal rational curve" found those certificates and earlier unrelated bicycle and MDS work (e.g. `archive/root_docs/BREAKTHROUGH_MCCXX_MCCXXVII.md`, `analysis/PASS11224_AME10_GLYNN.md`); this pass builds a different, explicit projective field-size-seven code from the actual torus winding module. No exhaustive historical novelty claim is made.

Background: Bacher, de la Harpe and Nagnibeda, *The lattice of integral flows and the lattice of integral cuts on a finite graph* (1997), https://doi.org/10.24033/bsmf.2303, establishes the general cycle/cut determinant-group theory. Normal rational curves and projective Reed–Solomon codes have established coding-theoretic connections, e.g. the explicit geometric construction in *A Topological View of Reed–Solomon Codes*, https://doi.org/10.3390/math9050578. The new result here is an explicit projective transformation from these toroidal winding planes, matched to the integer Smith obstructions and physical local moves; the general theorems are not new.

## Graph critical group and the physical charge

Orient the 21 Heawood edges from point to block. Let B be their 14x21 incidence matrix; choose an integer fundamental cycle basis C (21x8) using a spanning tree. Chord-field coordinates x=C^T A for edge phases A have a gauge-independent meaning. The cycle Gram G=C^T C has Smith factors (1,1,1,7,7,7,7,21), determinant 50421=3*7^5. Independent reduction of the vertex Laplacian BB^T yields the same nonunit factors. Thus its critical group is (Z7)^4 x Z21 and its seven-primary part has rank five.

This prime has a structural Fano explanation. For the point-line incidence matrix M, M M^T=2I+J. The Laplacian is [[3I,-M],[-M^T,3I]]. Modulo seven, the harmonic equation reduces to (7I-J)u=0, hence sum(u)=0. The other bipartition is M^T u/3. The solution space has dimension six; quotient by constant potentials gives five independent cut/flow intersections ("bicycles"). This equals the mod-seven radical ker G of dimension five.

The rank-7 annihilator n of each four-torus sum L_S in F7^8 obeys G n=0, verified for all 70 combinations independently from 16,384 rotation systems. Thus c=Cn is a physical integer-cycle vector modulo seven that is also a cut: c=B^T phi with BB^T phi=0 modulo seven. Reconstructed potentials phi verify both identities edge by edge. The flux charge Q=n^T x=c^T A is gauge invariant modulo seven. The cut representation also makes Q=phi^T BA; this divergence-like expression is gauge invariant precisely because phi is harmonic modulo seven. This is not an extra ordinary real-valued Gauss law, and does not prove physical gauge conservation from topology alone.

## Eight tori are the eight evaluation points of a rational quartic

Let N be a matrix whose five independent columns span ker G. The quotient map N^T:F7^8 -> F7^5 has kernel im G. Each flat torus module L_i is dimension two; its quotient N^T L_i is exactly one-dimensional. Choose its unique normalized projective representative y_i (first nonzero coordinate one). For every subset S of size k, exhaustive elimination gives rank([y_i:i in S])=min(k,5).

The code constructs an explicit invertible five-dimensional transformation U, tested by exact modular arithmetic, such that

    U y_i ~ (1,t_i,t_i^2,t_i^3,t_i^4),     U y_inf ~ (0,0,0,0,1)

where the identified t_i in canonical sorted face-system order are (0,1,infinity,2,6,4,3,5). Its matrix on the canonical computed basis is

    [[1,1,2,2,1],
     [0,1,5,4,4],
     [3,4,5,4,5],
     [0,3,3,6,2],
     [4,2,1,1,2]].

Moreover all 336 actual Heawood graph-automorphism actions on the tori agree EXACTLY with the complete set of Möbius transformations of these eight tags, i.e. PGL(2,7).

Consequently the abstract charge map alpha -> (alpha^T y_i)_i is monomially equivalent to the length-eight projective Reed–Solomon evaluation code [8,5,4]_7 (quartic polynomial values, including the highest coefficient at infinity). Its full 7^5=16,807 codeword enumeration yields

    A(z)=1+420 z^4+1008 z^5+4032 z^6+6432 z^7+4914 z^8.

Every nonzero charge of minimum support has exactly four zeros. Each such four-chart subset supplies its unique projective annihilator, and there are 70*6=420 weight-four vectors: exactly the earlier list, now derived as the minimum-weight codewords. Five distinct chart evaluations determine the five-dimensional bicycle charge, while any three erasures can be recovered, and one arbitrary symbol error can be corrected. This is a classical algebraic code on ideal chart-response labels; no quantum state encoding/decoder or actual simultaneous independent chart readout is implied.

## Cross ratios resolve the two integer Smith classes

For t in the projective line, take homogeneous columns (t,1), infinity=(1,0), and define cross-ratio by the determinant ratio det(0,2)det(1,3)/(det(0,3)det(1,2)). Its unordered S4 orbit is either harmonic {2,4,6} or equianharmonic {3,5}. The count and the correspondence with the integral winding modules are exact:

| Cross-ratio class | Four-chart subsets | Integer Smith factors | Prior complementary partition |
|---|---:|---|---|
| Harmonic | 42 | 1^7 | 21 graph-edge/Klein partitions |
| Equianharmonic | 28 | 1^7,7 | 14 graph-vertex/Klein partitions |

All 70 are recalculated using exact integer Smith normal form, not inferred from group order. This resolves why the two Fano/tetrahedral types coexist: after projecting onto one graph-native arithmetic sector, they are distinguished by a field-valued projective invariant. In particular the rank-8 index-seven and rank-7 saturated sets have the same mod7 rank but distinct integer lifts.

## Actual local gauge translation test

A signed one-link phase shift A -> A +/- e_j acts on the charge Q by +/- c_j. Every equianharmonic charge has nonzero coefficients on all 21 physical links; every harmonic charge has 16 nonzero and five zero. Thus primitive electric shifts do **not** conserve this emergent charge. Treating it as automatically protected would be incorrect.

Impose charge preservation explicitly and ask what the smallest neutral shifts can generate on the physical chord quotient. Enumerate the 42 adjacent edge pairs and their signed simultaneous moves; rank is over F7. A weighted primitive move can shift two neighboring edges by a,b in residues of F7; "unit cost" is |a|+|b| represented by short signed integers. The quotient ranks for ALL 70 charges are:

| Class | Single-edge neutral | Adjacent unit-pair (cost <=2) | Adjacent pairs cost <=3 | Arbitrary-weight adjacent pairs |
|---|---:|---:|---:|---:|
| Harmonic (42) | 5 | 7 | 7 | 7 |
| Equianharmonic (28) | 0 | 6 | 7 | 7 |

Rank seven is maximal within a fixed Q hyperplane. Thus a strictly local neutral exchange architecture is constructively possible when the charge is chosen, but the equianharmonic class needs a compound three-unit move to realize full sector connectivity. If only simultaneous unit adjacent pairs are supplied, its rank-six group leaves seven disconnected components per charge sector; harmonic cases already connect at cost two. If single-edge primitive shifts are allowed as separate intermediate steps, they need not preserve charge.

Finally, shortest-path breadth-first enumeration through three signed single-link shifts was performed on the actual 7^8 gauge quotient. The exact sphere sizes are 1,42,714,6474. For each of the 70 restricted four-torus choices and each of the four excluded ("fifth") charts, there exists a charge-changing winding in that chart attained at exactly three local electric shifts, and no such winding exists at lower order. Tested 280 cases, split 168 harmonic and 112 equianharmonic.

A representative equianharmonic S=(0,1,2,6) opens chart 3. Choose the resulting flat chord field (0,0,1,1,1,0,1,0), carrying Q=2 in the normalized charge convention. One shortest sequence of shifts is +(3,7), +(5,12), -(6,10), using point/block labels of the graph. At fixed chart this path has both intermediate states gapped by 0.0016965517423 in the prior massive dart model (h=0.5, Delta=1), with all six-hex face energies computed by the same filled-band formula with seventh-root link phases. There are 42 shortest virtual histories for this endpoint; all intermediate gaps are strictly positive. The third-order coefficient from their reciprocal gap products is 14,592,008.41187 (dimension inverse energy squared) times the cube of the electric hopping strength, with the usual effective-Hamiltonian sign depending on the chosen kinetic sign. This is the shortest virtual contribution, not an all-orders or uniform finite-coupling claim. The large numerical coefficient reflects the tiny matter-induced magnetic gap; perturbation theory requires electric hopping much smaller than that gap.

This explicitly identifies the vulnerability when a new chart is permitted. It is a fixed fifth-chart winding transition after access to that chart has been granted, not a complete dynamical mixed geometry excursion returning to the restricted four-chart flat subspace. All ground endpoints of the latter subspace have Q=0 by construction. To interpret the charge as independent protected physical information, a model must generate a restriction of chart access or a local charge-preserving kinetic rule, rather than supply it.

## Reproduction and limits

Run `python winding.py` with NumPy and SymPy; it produces `winding.json` containing all 70 records, the explicit projective basis change, full weight enumerator, rank tests and one numerical matter corridor. All geometry, group permutations, Smith forms, cross ratios, code weights, charges, and shortest path counts are exact discrete calculations. Only the virtual-history energy denominators use float64. No local Windows machine was used, no physical device tested, and no infinite-volume photon, autonomous spacetime, quantum fault threshold or complete physical TOE is established.
