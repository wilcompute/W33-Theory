# Coupled geometric fronts and the symmetry price of two tensor modes

The immediately relevant parallel packet is [record_gluing_20261231](https://github.com/wilcompute/W33-Theory/tree/0a88749323e68aeaf6abccff9ddece1d4cbf8bca/analysis/rocky_toe_replays/record_gluing_20261231), specifically its single-front treewidth bound, periodic cover comparator and 82-term finite tensor filter. The intrinsic toroidal mesh here follows [exchange_volume_20261231](https://github.com/wilcompute/W33-Theory/tree/fa32c7a37c5e812289645b2037667f95a85a83cb/analysis/rocky_toe_replays/exchange_volume_20261231) and the immediately preceding intrinsic Regge Hessian certificate in this project's January 1g packet. The new calculations are independent of the earlier equilateral-deficit counter and concern actual lengths and physical volumes. Run `OPENBLAS_NUM_THREADS=1 python space.py`; the saved 82 integer coefficients divided by 32 are the actual parallel stencil, not newly optimized.

## 1. Distributed fronts on the actual toroidal cover

The Császár × circle flat seed has 21 vertices, 147 edges, 126 tetrahedra; its metric is G_c=diag(A2,1), where A2 has diagonal 1 and off-diagonals -1/2. Its period matrix is

    P = [[7,-2,0],[0,1,0],[0,0,3]].

Represent each old vertex by (i,0,l), where i=0,...,6 and l=0,1,2. An oriented edge i→j has developed physical displacement w_ij and hence integer deck translation d_ij=P^-1(w_ij+r_i-r_j). This relation is checked for every edge, including new edges. Take the finite cover with deck group (Z/m)^3 and connect each copy (i,n) to (j,n+d_ij). This produces an extended geometry without degrading its microscopic degree as m grows.

Choose the first marked tetrahedron and the three compatible opposite faces containing its first vertex. Solve the strict convexity inequalities for a 1→4 birth followed by all three 2→3 flips (same linear inequalities as the preceding intrinsic proof). The exact chosen tetrahedron is (0,1,3,10), with barycenter a=(1,1,1,1)/4 and minimum strict linear feasibility margin 1/4; the three exact opposite barycentric vectors are (1,0,1,-1), (0,1,-1,1), (1,-1,1,0). Each patch consists of eight distinct old vertex IDs; therefore its lifts to the deck cover have disjoint support, and the lifted moves commute. There are m³ actual local fronts, each of four exchanges. Old edges persist. The resulting quotient cell has 22 vertices, 154 edges and 132 tetrahedra; physical volume stays 21 sqrt(3)/2. Each cover has 22m³ vertices and degree at most 15.

The lifted vertices of coordinates [0,m-1]^3 are distinct modulo mP and all standard axis edges exist. They give a literal open m×m×m cubic subgraph (not just a count or a numerical spectral fit); the code explicitly checks all 3m²(m−1) edges. The family therefore has unbounded treewidth, unlike the parallel single-front process. At m=8 there are 11,264 sites, 78,848 edges, 512 cubic-subgraph sites, eccentricity 16 and physical volume 9,311.50514149. The cover can be constructed from seed deck data, but choosing/realizing a larger deck group and coupling the copies is an input, not a demonstrated sequence of irreversible births from one compact seed. Pachner moves on a fixed geometric torus only refine it; a physically extended cover requires a global connectivity/period change or a distributed initial support.

## 2. Scalar propagation through actual flat exchanges

Use piecewise-linear tetrahedral FEM with scalar stiffness and consistent mass

    K_T=V_T (grad N) G_c^-1 (grad N)^T,
    M_T=V_T (I + J)/20,

where N are the four affine basis functions. For any 1→4 insertion at barycentric coefficients a, prolongation I_a sets the new scalar value to the same affine interpolation. The coarse function is affine on all four children, so I_a^T K_ref I_a=K_old and I_a^T M_ref I_a=M_old exactly by integration over the same region. Interior deviations vanish on the parent boundary; integration by parts against a coarse affine gradient shows orthogonality to the prolongated field. Therefore the minimizing new value is a·u_old and the static Schur complement is exactly K_old. The script directly measures residuals for a barycenter. This is an exact static scalar coarse-graining identity; it is not an assertion that dynamic mass Schur complements are frequency-independent or that an arbitrary 2→3 flip preserves coarse stiffness.

Compute Bloch matrices K(k),M(k) with local phase exp(i k·w). The generalized eigenvalues are omega². For flat periodic P1 FEM, the leading acoustic eigenvalue is k^T G_c^-1 k: the affine coordinate function solves the cell corrector identically, and integrating its constant gradient gives the continuum stiffness and total cell mass. The unique constant zero mode is simple; reality implies even expansion, hence corrections O(|k|⁴). The verifier calculates eigenvalues before growth, after barycentric birth, and after the fully flipped block, for 20 physical momenta each. At m=128 and four reciprocal directions the maximum relative squared-frequency discrepancy from continuum is 0.191169% (seed), 0.191127% (birth), 0.192013% (birth+flips); optical squared gaps remain above 5.39 in these samples. For context, see [Patil and Matlack, Bloch-wave homogenization in 3D periodic lattices](https://doi.org/10.1121/1.5091690) and [Franca et al., enrichment and elimination of local bubble functions](https://www.lncc.br/~alm/public/fmv.pdf). A static shape/count exchange can thus change local degrees of freedom without changing the leading scalar cone. No nonlinear gravitational field equation or preferred law of physical volume birth follows.

## 3. A no-go theorem for *symmetric* rank-one optical filtering

This uses the distinct binary Freudenthal lattice and metric G=I-J/4, as in the parallel tensor section. Seven unoriented positive edge directions are the four short vectors e1,e2,e3,111 and three longer pair vectors. The four vectors (e1,e2,e3,-111) sum to zero. All their permutations, and overall sign, preserve G and the edge set, giving 48 spatial operations.

At k=(pi,pi,pi), short edge phases are -1, pair phases +1. The displacement+scale matrix D has displacement components only on short directions and scale component only on pairs. The stress space decomposes into

* short singlet (proportional to (1,1,1,-1) on the short directions), odd under inversion at a lattice vertex;
* pair sum-zero doublet, even under inversion and transforming as the standard S3 representation under axis permutations.

A vertex-centered filter that is a scalar under axis permutations and inversion has to be both S3 invariant and inversion even; neither block permits that, so it vanishes at this corner. The no-go can be strengthened to the *penalty* W†W, not merely a chosen row gauge, for one finite Laurent row W(z) normalized at zero momentum to the invariant w0_e=(-1)^(weight(e)+1) and nonzero everywhere on the real torus:

1. Divide the seven row polynomials by their common Laurent gcd (it cannot vanish on the real torus). The transformed primitive row is still primitive. If its rank-one penalty was invariant, each transformed row is pointwise proportional to the original, since the two rank-one lines agree. All 2×2 minors vanish on the torus and hence as Laurent polynomials.
2. Two primitive proportional rows over the Laurent UFD differ by a unit c_R z^n_R. At zero momentum the row is invariant, so c_R=1. Spatial transformation sends translates to translates, whence n_R is an integer translation 1-cocycle. Finite-group averaging gives n_R=c−Rc, with c fixed modulo Z³.
3. Axis permutations force c=(a,a,a) modulo integers; swapping e1 and -111 maps this to (-a,0,0), forcing a=0 modulo integers. Thus c is an integral lattice vertex. Translate the primitive row to remove this cocycle. It is now exactly vertex-centered, inversion even and axis-permutation invariant.
4. At the corner the stress decomposition just shown then forces the row to vanish, contradicting global nonvanishing.

This result does not forbid two acoustic modes with additional gapped modes, non-rank-one penalties, a symmetry-breaking regulator, nonlocal/topological filter constructions or a different complex. It says that an everywhere-nonzero one-row finite-support filter with this specified Γ continuation cannot preserve all 48 geometric symmetries through its rank-one penalty. This is a local algebraic instance of a symmetry-center obstruction; compare [Bradlyn et al., Topological quantum chemistry](https://arxiv.org/abs/1703.02050) and [Cano et al., Elementary band representations](https://arxiv.org/abs/1709.01935). These works are conceptual background; the exact stress splitting, Laurent filter obstruction and calculation are specific to the present model.

## 4. Symmetric positive repair preserves low-energy two-polarization behavior

Take the 48 symmetry images W_R of the parallel 82-term row; average either the rows or their positive quadratic penalties. The code checks exact rational corner constraints and all numerical sampled D annihilations. The two averages yield dramatically different physics.

At k=(pi,pi,pi), the optical-penalty eigenvalues on the 3D stress quotient are:

* one original symmetry-breaking row: (0,0,5/2);
* symmetry-averaged row, then squared: (0,0,0);
* symmetry average of positive W_R† W_R: (3/4,3/4,1), exact rational characteristic polynomial.

The last construction is a positive space-group-invariant interaction that gives up having exactly two unpenalized modes at every wavelength. Yet it does preserve precisely two acoustic branches at leading order. In midpoint coordinates, every row image has exact first-moment matrix c_R w0^T (all 48 rational identities verified); for the original row c=(1/4,1,5/4). Therefore W_R^mid=e^{ik·c_R} w0^T+O(|k|²). On the at-least-two-dimensional intersection of stress space and ker w0 the quadratic penalty is O(|k|⁴) by min-max. Its third eigenvalue tends to 7. Adding the supplied acoustic term omega0²=sum_{e short}|exp(i k·e)-1|² then yields

    omega_{1,2}² = k^T G^-1 k + O(|k|⁴),
    omega_3² = 7 mu² + o(1)

for fixed finite mu (squared penalty multiplier mu²). At homogeneous k=0 there are additional shape moduli because the displacement rank drops; the statement is the nonzero-momentum limit. The exact corner acoustic baseline is 16. At unit direction (1,1,1)/sqrt(3) and |k|=.1 the two averaged positive penalties are both about 3.455e-8, versus the base 0.0399223. The unwanted optical direction remains finite. This is a geometrically symmetric *infrared* tensor-wave repair rather than an exactly-two-mode microscopic constraint. The oscillator dynamics, metric and displacement/scale quotient remain supplied; no Einstein constraint closure, Newton constant or gravitational source universality has been derived.

The key connection: distributed exchange can preserve an ordinary long-wave scalar cone under actual metric refinement; a fully symmetric tensor regulator can preserve a two-polarization infrared cone without pretending it is an exact two-mode system at all scales. The supplied periodic geometry is an honest remaining premise of both constructions, and the metrics of the two experiments are not identified.
