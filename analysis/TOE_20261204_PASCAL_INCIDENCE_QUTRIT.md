# Gaussian Pascal incidence qutrit memory and the exact 14+21 torus erasure split

Date: 2026-12-04. Snapshot: 204d535d4ed43708d1215ae1f962368ea322f5f0. Independent server-side exploration; workstation offline. Weekly inventory 450 commits retrieved; full diffs not all reviewed. Relevant prior source read: analysis/rocky_toe_replays/pascal_surfaces_and_fluctuating_modes/pascal/{README.md,singer_pascal.py}, analysis/TOE_20261204_DART_MATTER_AND_FULL_HOLONOMY.md, analysis/2026-10-22_pascal_css_logical_transvection_jordan.md, analysis/2026-10-28_twistor_klein_AG_CSS_six_frontiers.md and analysis/2026-10-28_f2_klein_native_gauge_bridge.md. Earlier binary Klein CSS and same-characteristic symplectic point CSS are different codes. No claim of mathematical priority: modular incidence homology is established (Siemons and Smith, https://arxiv.org/abs/1110.5031 ; https://doi.org/10.1016/S0022-4049(99)0053-5). CSS interpretation is standard, e.g. https://doi.org/10.1103/PRXQuantum.2.040101. Recent cycle bounds: https://arxiv.org/abs/2608.07683.

## 1. Two distinct fields and a chain complex

Let L_n(q) be the subspace lattice of F_q^n, with C_k the free vector space over F_p on k-subspaces. Define d_k(U) as the sum of its codimension-one subspaces, with no signs. For a codimension-two subspace W of U, exactly q+1 intermediate subspaces occur, so d^2=(q+1) times codimension-two incidence. Hence d^2=0 if p divides q+1. For q=2, p=3, the full binary Gaussian-Pascal lattice is a ternary chain complex. The coefficient-field choice is essential. Over the reals the unsigned incidence is not a chain complex; assigning +/-1 cannot cancel three intermediates.

The rank-four Gaussian row is (1,15,35,15,1). The point-line matrix A has shape 15x35 and line-plane matrix B has shape 35x15. A B=0 mod 3 because each incident point-plane flag lies on three lines. Exact ranks are both 14. Thus CSS(A,B^T) has 35 physical and seven logical qutrits. A polarity exchanges the check spaces. Exhaustive radius-three syndrome collision test enumerates 54,811 sparse vectors (all ternary vectors of weight <=3). Every distinct collision difference has weight 6 (5600 unordered pairs); at least one is outside the stabilizer row space. Any weight <=6 vector is the difference of two vectors of weight <=3, so this proves both distances equal six, not a sampling claim.

One explicit non-boundary cycle in binary subspace notation (vectors encoded as four-bit integers), with coefficients in F3:
(0,4,8,12):2; (0,4,9,13):1; (0,6,8,14):1; (0,6,11,13):2; (0,7,9,14):2; (0,7,11,12):1.

## 2. Actual ordinary-to-Gaussian Pascal correspondence

Use F8=F2[t]/(t^3+t+1), g=t; label seven toroidal vertices by g^i, i mod7. Set D={0,1,3}, since 1+t+t^3=0. The 14 actual oriented torus faces as unordered triples are translates of D and -D. The missing 21 triangles are all arithmetic progressions {m-d,m,m+d}, d=1,2,3. Every missing triangle determines a unique pair of endpoints, giving all 21 K7 edges.

Write F2^4=F8 direct sum F2; the affine point (x,1) has homogeneous representative, and (x,0) is at infinity.
- Positive face D+i maps to the binary line at infinity spanned by its three nonzero F8 vectors.
- Negative face -D+i maps to the radial affine line between (0,1) and (g^(i+1),1).
- Missing progression maps to the affine secant between (g^(m-d),1) and (g^(m+d),1).

The first set gives all seven lines at infinity, the second all seven through the affine origin, and the third all 21 remaining affine lines. This is a bijection between 35 ordinary triples and 35 projective lines. The shift i+1 is not arbitrary: 2D=D-1 mod7, so it makes the map equivariant under Frobenius x->x^2. Checked every triple for both generators i->i+1 and i->2i (Singer normalizer C7:C3). This is an equivariant labeling, not a simplicial chain map from the torus.

## 3. Exact erasure and subsystem certificate

For coordinate set T, with complementary R, the number of independent Z logical labels supported in T is |T|-rank(A_T)-[rank(B^T)-rank((B^T)_R)]. Swap check types for X. Computed (cycles, supported stabilizers, supported logicals), Z then X:
infinity (1,1,0),(0,0,0);
radial (0,0,0),(1,1,0);
all 14 faces (1,1,0),(1,1,0);
all 21 secants (8,1,7),(8,1,7).

Hence the designated 14-coordinate region carries no nontrivial logical Pauli, so it is a correctable erasure for arbitrary encoded states. This is not a claim of correction of all weight-14 erasures (distance is six). The complement carries both full seven-dimensional logical label spaces. Its local stabilizer space has two generators, uniform X and uniform Z over the 21 secants. An encoded pure state reduced to the 21-coordinate complement has a 7-qutrit logical subsystem tensored with 12 maximally mixed gauge qutrits after a suitable Clifford coordinate decoder; 2 fixed check coordinates remain. For pure encoded input, the face-region entropy is 12 log 3 independent of the encoded state. This follows from the stabilizer reduced-state rank on a correctable region, not a gravitational area law. Restricted radius-three tests find 56 signed weight-six nontrivial cycles in each Pauli sector, so edge-supported minimum logical weights remain six. This is not a standalone [[21,7,6]] subspace code: the mixed subsystem matters. No physical encoder or erasure circuit has been implemented. The toroidal surface code on its actual edges has two logical qutrits, so do not identify these seven with the original torus homology.

## 4. Higher rows and algebra

Exact binary-lattice ternary boundary ranks for n=2..6 yield unique middle homology dimensions 1,0,7,0,217 respectively (zero denotes acyclic). Known incidence homology theory provides the general even-rank result; Gaussian alternating Euler sum at n=2m is (-1)^m product_{j=1}^m (q^(2j-1)-1), with odd ranks zero. The Euler characteristic alone does not prove concentration. For q=2 the middle ranks 1,7,217 are not an extrapolated TOE prediction. The real unsigned incidence up/down operators separately obey [D,U]|C_k=([n-k]_q-[k]_q) I: off-diagonal terms cancel by unique sum/intersection when two k-spaces differ by one dimension. This is a rescaled quantum sl2 commutator with parameter sqrt(q). These operators act in a complex Hilbert representation, unlike the F3 chain complex. See Srinivasan's symmetric Jordan bases and https://doi.org/10.1016/j.indag.2025.05.011 for prior art.

## 5. Scope

This adds a native arithmetic selection principle for CSS commutation and an explicit symmetry-respecting 14/21 geometry-information partition; the algebra does not derive physical qutrits, continuum spacetime, coupling constants, a matter Lagrangian or Einstein dynamics. All assertions concern finite combinatorics or standard stabilizer theory, not experimental claims. No full repository CI run. The source is standalone and regenerates the result JSON on stdout. No changes to existing papers, website or other parallel research.

## Concurrent result reconciled

While publishing, master advanced to 20a60882a80f5c1a63e752d07543846073f9f4e3. Its rank-four Pascal report constructs a distinct genus-31 Singer surface with 105 edge qutrits and 62 logical qutrits, plus a K15 three-torus comparator. Our 35 line-coordinate CSS code uses the unsigned modular incidence chain, not the Singer surface cells. Both are retained; equal Gaussian counts do not imply equivalent topology or codes.
