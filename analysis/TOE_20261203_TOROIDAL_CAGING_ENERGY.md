# Topological caging: energetic obstruction and flat gauge repair (2026-12-03)

Base: 8cf6bf91fc9b224190625347e656050ff9c317df. Builds on Pass 12781 (sphere even-degree criterion) and analysis/toe_20261202l_toroidal_color_holonomy.js (parallel flat torus obstruction); not a claim of priority for coloring monodromy. See Izmestiev, Klee, Novik, "Simplicial moves on balanced complexes", https://sites.math.washington.edu/~novik/publications/cross-flips.pdf and "Colouring Eulerian Triangulations", https://www.sciencedirect.com/science/article/pii/S009589560192074X.

## Model and result
Vertices (i,j) modulo L,M >=3; edges in positive directions (1,0),(0,1),(1,1), each counted once. H/J is number of monochromatic links. This is an ideal static caging comparator, not a derivation of physical hopping or gravity. All vertex degrees are six.

Let E be minimum defect count. Then E >= max(M [3 not dividing L], L [3 not dividing M]); if exactly one dimension is divisible by three this is equality, and if both are divisible E=0.

Proof: a strip between adjacent rows is a zigzag cyclic word of length 2L; consecutive edges are vertical and diagonal cross edges and distance-two edges are the two boundary horizontal rows. If there is a monochromatic cross edge it contributes 2 to weighted cost W = h(row1)+h(row2)+2 cross. Otherwise consecutive color differences in F3 are +/-1 and a monochromatic distance-two edge corresponds precisely to a sign flip. The number of flips on a cyclic word is even. If W=0 the differences are constant, requiring 3|2L, impossible for 3 not dividing L. Thus W>=2 on each of M strips; every edge contributes twice to the total, giving E>=M. Exchange axes for the other inequality. The assignment c(i,j)=i+j mod 3 with canonical representatives attains the bound when just one dimension is incompatible: wrapping the incompatible axis produces exactly one monochromatic edge per transverse position, in either the axial or diagonal edge family, depending on residue.

## Flat gauge sector
Use a seam connection a_uv equal to hx times the x-wrap plus hy times the y-wrap. Its curvature on each triangle is zero. Define H_a/J = sum delta(c_v-c_u-a_uv,0). Local color translations and connection shifts by their coboundary leave energy invariant. Lift to the universal triangular lattice and subtract the accumulated seam potential. A proper coloring is forced by the colors of one triangle and has form s(i+j)+b, s=+/-1, b in F3. Quasiperiodicity imposes hx=-sL, hy=-sM mod 3. Hence the zero-defect count is 3 times the number of such signs: 6 in trivial-compatible sector when both periods divisible by 3, otherwise 3 in each of two matching sectors, and zero elsewhere. These are counts before gauge quotient. Nontrivial color-monodromy can be canceled by flat gauge holonomy. This does not select a dynamical gauge Hamiltonian.

## Exact checks
Run python analysis/toe_20261203_toroidal_caging_energy.py 3 4 5 6
Integer min-plus trace with S3 start-state orbit reduction, widths 3-6 and lengths 3-12. All 40 satisfy bounds, 36 tight, all 20 single-twist cases tight. Exceptions (4,4):6, (4,7):8, (5,5):7, (5,8):10. Exhaustive brute force checks all 9 holonomy sectors at 3x3 and 3x4, 551124 assignments in total. Exact energy in other doubly twisted sizes and physical microscopic realization remain open. This does not prove a TOE.
