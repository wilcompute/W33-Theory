# Coherent five-color recoupling, protected multiplicity and frozen frame curvature

This extends the [cross-lineage refinement and immutable-color obstruction](https://github.com/wilcompute/W33-Theory/tree/f3a247d0b77f5104447e2680c986875c3c24b2a1/analysis/rocky_toe_replays/exchange_records_and_physical_gaps_20261231), the [record gluing K5 pentagram](https://github.com/wilcompute/W33-Theory/tree/0a88749323e68aeaf6abccff9ddece1d4cbf8bca/analysis/rocky_toe_replays/record_gluing_20261231), and the preceding [physical exchange and response](https://github.com/wilcompute/W33-Theory/tree/facd4c53d43d8d583d92dc8326ad78694dfd25f8/analysis/rocky_toe_replays/physical_exchange_and_response_20261231). Run `OPENBLAS_NUM_THREADS=1 python space.py` (Python, NumPy, SymPy). All three-qubit unitary calculations are exact.

## 1. A genuine unitary recoupling, preserving every shared-face check

Use ten real three-qubit Pauli labels for the edges of K5 in lexicographic order:

    01 XII   02 IXI   03 IIX   04 XXX
    12 IIZ   13 IZI   14 XZZ   23 ZII
    24 ZXZ   34 ZZX.

The six edges of any K4 form a symplectic basis modulo phase. The three edges of any triangle F are independent mutually commuting observables A1,A2,A3. Their complementary two colors may be interchanged without changing those shared edges. In their common eigenbasis set Q_j=(I-A_j)/2 and define the exact involution

    C_F = product_(i<j) (I-2 Q_i Q_j).

This is three CZ gates on the three compatible eigenvalue bits. It fixes each face observable exactly, not just modulo sign, and conjugates all ten edge labels to the transposition of the two complementary colors **up to their computed Pauli signs**. Each C_F has eight modifications by products of the three face Pauli observables; all still fix the face signs exactly and square to I. The script checks all 80 choices.

For the four adjacent transpositions of S5, choose the modifications given in the certificate as numbers 1,1,1,2, using binary tuples in lexicographic order. These generators obey the Coxeter relations exactly, including signs: 64 of the 8^4 assignments obey the projective relations, of which nine already obey the +I relations with the specified phase convention. Thirty-two projective choices have positive disjoint commutation (and can rephase generators to fix adjacent Coxeter signs); the other 32 have negative disjoint commutation. A full group enumeration gives the chosen **ordinary** lift of order 120, with 1200 exact Pauli conjugation checks. Each of its ten transpositions remains, up to an overall phase, one of the eight face-compatible modifications of C_F. General S5 frame permutations transform signed Pauli records covariantly; the sign of a general permuted edge is not necessarily positive.

### One entire logical qubit survives arbitrary frame curvature

The ordinary 8D unitary representation has trace 2(#fixed colors−1) on all 120 elements. Hence it is exactly two copies of the irreducible four-dimensional standard representation of S5:

    H_(three qubits) ≅ C^4_frame ⊗ C^2_logical,
    U(p) = D_standard(p) ⊗ I_2.

There is a four-dimensional full commutant, a logical M2 algebra. The code independently constructs it by exact averaging of all 64 physical Pauli operators over the group. In the chosen lift an explicit anticommuting normalized logical triple is

    X_L = (IIX+IIZ−IXI+IZI+XII+XXX−XZZ+ZII+ZXZ−ZZX)/sqrt(10)
    Y_L = YYY
    Z_L = (XXZ−XYY−XZX−YXY−YYX+YYZ−YZY+ZXX−ZYY−ZZZ)/sqrt(10).

Their squares equal I, they satisfy the Pauli algebra (Y_L=i X_L Z_L) and each commutes with all 120 U(p). Thus a moving reference carrier retains a logical qubit through arbitrary sequences of frame changes, mixtures of such changes, and coherently controlled superpositions of such changes (when only frame transformations and the history register are involved). No code is claimed against arbitrary physical Pauli noise, nor have we derived that a particle carries this representation. Crucially no cloning is entailed: a single transported logical qubit is not copied onto all newborn lineages.

The rank of the full fixed-vector subspace is 0 for S5, 2 for S4, 4 for S3 and 6 for a complementary transposition. This is a noiseless *subsystem*, not the invariant subspace. Even a connection with no invariant vectors at all can preserve the logical qubit. Independent mathematical context: [Knill, Laflamme and Viola, general-noise quantum error correction](https://arxiv.org/abs/quant-ph/9908066), [Kribs et al., operator quantum error correction](https://arxiv.org/abs/quant-ph/0412076), and [Mermin pentagrams from Veldkamp lines](https://arxiv.org/abs/1608.03400).

### A physically consequential projective alternative

The second set of Coxeter signs is not interchangeable. The explicit generator choices 0,0,0,5 produce the exact projective group of order 240, with central −I and disjoint adjacent-generator pairs anticommuting. Its character norm gives commutant dimension **2**, not 4. The certificate stores the explicit normalized twelve-Pauli central involution. The verifier also finds a traceless central involution with two four-dimensional eigenspaces, demonstrating two inequivalent irreducible components rather than a two-dimensional noiseless multiplicity. A phase/frame convention therefore changes the protected information capacity even though unsigned Pauli permutations are identical. In particular, the chosen ordinary lift gives a quantum bit, whereas the full projective lift permits only a commuting two-sector observable under the corresponding noise algebra. The input prescription that selects one lift is not derived.

## 2. A local frame-connection repair on the actual shared-lineage geometry

Give each tetrahedron T a local chart: its four ordered vertices get colors 0,1,2,3 and color 4 is absent. Across a triangular face f a link p_(T→U) maps exactly the three shared vertex colors; there are exactly two permitted permutations for the remaining colors. Changing its binary option is precisely one face-complement transposition. Promote this option to a local frame record. An ordinary-lift controlled unitary realizes its correction while fixing the common face Pauli observables. No permanent, global five-color assignment to every physical vertex is assumed.

Every elementary Pachner move in the preceding packet has support on five vertices. Assign them a temporary common K5 coordinate frame. Reset the internal old face records to the compatible chart transitions within that common frame (zero internal links for a 1→4, one for 2→3, three for 3→2); each reset is either identity or the permitted complementary transposition. Retain the correction bit, as demanded by reversibility. Build the new internal connections using the same common frame. For a boundary face with old chart T, new chart T' and untouched outside chart O, put

    p_(T'→O) = p_(T→O) c_T^-1 c_T',

where c_T and c_T' map local chart coordinates to the same temporary common coloring. This keeps the transported outside observable exact, including signed Clifford conjugation, because the selected ordinary U is a group representation. It only depends on the local patch and its outside faces. The same local chart relation transforms the old and new reference carrier. This update is a coherent record-compatible prescription with history; it is not autonomously selected, and does not supply physical hardware moving or synchronizing the reference carrier.

Replayed the entire previous metric-preserving barycentric refinement:

| Record or geometry item | Verified |
|---|---:|
| Native tetrahedra before / after | 126 / 3024 |
| Local Pachner moves | 2142 |
| Old internal face links | 1911 |
| Actual internal face-option switches | 756 |
| Boundary transport identities | 11802 |
| Constructed new internal links | 7707 |
| Physical volume | 21 sqrt(3)/2, unchanged |

The inherited 2142 integer volume identities, 1617 strict exact bipyramid checks and 399 orientation-preserving relocations all pass again. Unlike immutable globally colored edge births, the local frame recoupling is valid for every intermediate patch. Each recoupling is in the group that preserves the logical multiplicity. The frozen certificate retains all 2142 internal correction masks (756 set bits), and reconstructs the original 1911 internal transition maps from them and the prescribed local chart; this is not a full inverse geometry-history replay. The old record bits must be retained or separately reversibly uncomputed; resetting an unknown quantum gauge record without this retention would not be invertible.

## 3. Actual frame holonomy need not be metric curvature

Compose the local face permutations around each geometric edge (the dual loop). They fix its two endpoint colors and act on the remaining three. The initial canonical transition (identifying opposite vertices and leaving color 4 unchanged) is the usual simplicial projectivity. Local even-valence links have identity projectivity; see [Joswig, projectivities in simplicial complexes](https://www.emis.de/journals/AG/3-2/3_191.pdf). The actual seed has all 147 local edge holonomies trivial yet global transport group of order four (nontrivial topology/frame monodromy). No global four-color assignment exists.

The constructed barycentric refinement has 3066 trivial and **504 transposition** edge holonomies; its full transport group is order six, isomorphic to S3. The mesh remains intrinsically flat. Each frame holonomy acts trivially on the noiseless logical factor. Choosing instead the canonical global four-coloring by parent simplex rank changes 3024 face bits and makes every local and global holonomy trivial. This is a genuine reference-frame realignment, not a proof of physical flatness or the absence of gravitational excitations. Conversely the presence of nontrivial frame holonomies on a geometrically flat torus shows that a raw frame commutator is not by itself the physical Riemann tensor.

The sign of an S5 permutation is an exact Abelian diagnostic. Flipping one face bit multiplies the holonomies of all three bounding edges by transpositions (up to conjugation), toggling all three signs. No other edge sign changes. Around any vertex the product of incident edge signs is +1 because each face bit occurs twice; this is the local sign Bianchi identity, verified at all 546 vertices. The 504 odd-flux edges thus form mod-2 closed strings, not isolated charges.

## 4. A force-as-correction model that becomes trapped

Supply the gauge-invariant local energy E=J sum_e 1[Hol(e) != identity]. This is an error-syndrome energy for frame compatibility, not the Regge action. It measures gauge curvature while every physical dihedral deficit of the embedded refinement is zero. A local recoupling has energy difference given entirely by its three neighboring edge loops. On the actual grown flat mesh the exhaustive 6048-face audit yields

| Change in E/J for one correction | Number |
|---:|---:|
| +1 | 1512 |
| +2 | 1512 |
| +3 | 3024 |

There is NO downhill or even neutral single correction, although a supplied global rank recoloring reaches E=0. The state with E/J=504 is a strict single-update local minimum. Hence a naive law equating forces to single local syndrome descent cannot restore the flat reference frame; cooperative moves or quantum excursions are necessary. This obstruction holds even though frame corrections do not damage the logical subsystem.

No pair of distinct face corrections can give a strict descent either. Nonoverlapping edges have additive costs. Two triangles can share at most one edge. If its initial holonomy is identity, the combined shared-edge contribution lowers the sum of the two single-flip costs by at most two; if initially nonidentity, by at most one. The two single costs are each at least one. The script enumerates all candidate neutral shared-edge pairs (both single costs +1 and initial shared identity), in addition to proving that strict two-face descent is impossible. Of 2268 candidate pairs, exactly 756 are neutral. After each neutral pair, 16,632 neighboring third-face candidates were additionally checked in total; none gave a downhill update. This does not enumerate all triples, particularly pairs that first raise the total energy. At least ceil(504/3)=168 local bit changes are necessary to remove the original nontrivial loops, since each update touches only three. The 3024-change global rank prescription is sufficient, not claimed optimal. This uses a deliberately supplied energy and a particular frame connection, not a measured interaction, actual metric stress or a derivation of gravitational dynamics.

## Parallel reconciliation and open interface

[Pass 13165](https://github.com/wilcompute/W33-Theory/blob/7ea9958/analysis/PASS13165_WHOSE.md) reports curved fourfold star growth with an approximately two-dimensional rim, and a distinct six-return exceptional root gate sector preserving trinification and splitting the 27 matter states into three nines. The present construction takes a fixed intrinsically flat three-torus and solves shared-lineage **frame** compatibility during barycentric refinement; it is not a competing continuum growth estimate. In particular its topological dimension is supplied. The S5 ordinary/projective three-qubit lifts are not the Weyl reflection gates acting on the 27 exceptional weights: their (anti)commutation and representation dimensions differ. Combining them requires an explicit common carrier/interaction. No claim of emergent physical three-dimensional volume, Newton's constant, chiral matter or a universal gravitational force is made.

The main repair is concrete: globally immutable K5 labels are unnecessary if local gauge frame recoupling is tracked, and the right ordinary unitary lift gives an exact noiseless qubit. The newly exposed limitation is equally concrete: local syndrome-energy minimization can be strictly trapped on an intrinsically flat geometry. Autonomous dynamics must decide which frame lift, which cooperative correcting moves, and which physical metric coupling exist, rather than equating any one of those structures with the TOE.
