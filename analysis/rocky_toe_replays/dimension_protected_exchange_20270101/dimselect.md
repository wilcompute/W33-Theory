# Irregular null stars: local flat fans in all dimensions, stronger global dimension restriction, and dynamical fragility

This directly stress-tests hingeclosure.py from the prior packet. That result selected d=4 for finite zero-deficit uniform full-null stars. The question here is whether that survives unequal native weights while preserving their sign assignment. Repo search "irregular null star hinge flat acute ideal simplex" returned no direct results. Related established geometry: [Davis, Geometry and Topology of Coxeter Groups, §6.8](https://people.math.osu.edu/davis.12/second_edition.pdf#page=110) and [hyperbolic Coxeter Gram methods](https://web.math.ucsb.edu/~long/pubpdf/hyperbolic_coxeter.pdf#page=7). The constructive counterexample and restricted repair are not assertions of a new general hyperbolic geometry theorem.

## 1. Exact classification of possible flat local timelike hinge valence

Use d spacetime dimensions, d>=4. A full negative star on K_(d+1) has negative apex edges and strictly positive base-edge weights. For ray Gram G with apex as origin, the inferred reduced inverse Laplacian is M=G^-1, so positive base weights are equivalent to M_ij<0 off the diagonal; negative apex weights mean row sums M_i <0. We restrict to all-null apex rays in a Lorentzian nondegenerate cell. Any d-2 independent rays spanning the given timelike hinge have a two-dimensional Euclidean orthogonal complement. The last two rays' projected Gram N is the Schur complement of the hinge block. Its inverse is precisely the last 2x2 block of M. Consequently the strict negativity of the offdiagonal of M implies N_12>0, i.e. the interior dihedral angle is strictly less than pi/2. Every finite flat fan must have integer valence m>=5, **even with arbitrary unequal cell metrics**.

Conversely every m>=5 is achievable for every d>=4 within exactly this same signed-star family. Put p=d-2, choose p null hinge rays h_i with Gram H=(I-J)/2, let w=gamma sum h_i, and let R²=gamma² p(p-1)/2=-w². In the Euclidean normal plane take unit directions n_j equally spaced by 2pi/m. Actual remaining null rays are

    v_j=w+R n_j.

They are future-null, share the same hinge and glue exactly, and adjacent sections have dihedral angle theta=2pi/m. There are m simplices [0,h_1,...,h_p,v_j,v_(j+1)], which form a disjoint-interior local flat fan in ordinary Minkowski space. Write c=cos(theta)>0. The ray Gram blocks are H, a constant cross block -gamma(p-1)/2, and the 2x2 block with diagonal zero, offdiagonal R²(c-1). The 2x2 Schur complement is R²[[1,c],[c,1]], positive. The reduced inverse M has blocks

    M_hh = 2I + C J, C=-2/(p-1) + 4/[p(p-1)(1+c)],
    M_hv = -gamma/[R²(1+c)] all_ones,
    M_vv = [[1,-c],[-c,1]]/[R²(1-c²)].

C<0 for p>=2,c>0. All base-edge weights are therefore strictly positive. The hinge-row sum is [2(1-c)-4/(gamma p)]/[(p-1)(1+c)]; the outer-row sum is (1-p gamma)/[R²(1+c)]. Thus **any** gamma satisfying 1/p<gamma<2/[p(1-c)] yields all apex-edge weights strictly negative. In particular gamma=2/p works for every m>=5 and every d>=4.

The m-sector ring is explicitly cyclic: keep all hinge rays fixed, rotate v_j→v_(j+1), then v_(j+1)→2c v_(j+1)-v_j+2(1-c) w. The transition is exactly Lorentzian, order m and closes with no residual. Exact symbolic inverse/weight/rotation certificates for d=4..16 at m=6 and d=4..8 at m=5 (18 algebraic cases), and 104 numerical cases spanning d=4..16,m=5..12. The largest angle-closure residual is below 1e-13. This proves an exact local classification:

    strict full-star sign topology + flat timelike hinge: all d>=4, exactly valences m>=5.

It directly refutes extending the former uniform local d=4 selection theorem to arbitrary rates. It is not a global higher-dimensional tessellation and not a physical spacetime law.

## 2. Dimension uniqueness returns for globally nonoverlapping Coxeter fundamental chambers

A sharply strengthened, but restricted, theorem survives unequal rates. Suppose an entire regular reflection gluing is built using congruent ideal null-ray simplices as genuine **Coxeter fundamental chambers** (no stabilizer-overlap), so every dihedral angle theta_ij=pi/k_ij for an integer k_ij. Since all base weights are strictly positive, all dihedral angles at timelike apex-containing hinges are acute, and k_ij>=3. The spacelike unit normals to the d facets containing the apex have Gram matrix

    C_ii=1, C_ij=-cos(theta_ij)<=-1/2.

Remove any one normal. The remaining d-1 normals all lie in the orthogonal complement of the corresponding null vertex ray. That null-orthogonal subspace is positive semidefinite. Their Gram submatrix must therefore be PSD. But contraction with all-ones gives

    1^T C_sub 1 <= (d-1)(4-d)/2.

For d>4 this is strictly negative, contradiction. For d=4 it is nonpositive, and PSD forces equality: every offdiagonal entry in that submatrix equals -1/2. As every pair belongs to some submatrix, all dihedral angles are pi/3. Thus among d>=4, strict acute ideal null-ray Coxeter fundamental simplices exist only in d=4, and all are regular in angular shape (radial normalizations of the rays can vary). The known ideal tetrahedron tessellation realizes it. This proof is independent of uniform rates and exact over all d. Zeros in the base weights, non-Coxeter gluing, different chambers, or reflection chamber stabilizers evade the argument. The constructed higher-dimensional local fans are not whole Coxeter fundamental chambers; indeed m=5 is not a fundamental-chamber wedge.

## 3. How expensive is irregular flatness?

For the explicit symmetric family, allow gamma to vary over its admissible interval. Compute the variance of log absolute native exchange weights (scale invariant), a supplied isotropy cost. Numerical one-variable bounded minimization for each d,m (not a global optimization over all metrics) gives the following best sampled flat fans:

| d | best m in 5..12 | min log-rate variance in symmetric family |
|---:|---:|---:|
|4|6|0 exactly at gamma=1|
|5|5|.00073739|
|6|5|.00390674|
|7|5|.01202475|
|8|5|.01853587|
|9|5|.02292231|

Thus even the five-dimensional alternative barely departs from equal rates in this family. This is not an order-of-magnitude energy gap or dimension measurement.

More generally, for any fan at fixed dimension let theta_d=arccos(1/(d-2)) be its regular-null angle. A supplied curvature/isotropy energy is

    E = kappa sum_i (theta_i-theta_d)^2 + lambda (2pi-sum_i theta_i)^2.

This is local per-hinge, not Einstein–Hilbert. At valence m>=5, minimize over arbitrary acute angles. Convexity forces equality; the optimum is

    theta*=(kappa theta_d+2pi lambda)/(kappa+m lambda),
    E_min=kappa lambda (2pi-m theta_d)^2/(kappa+m lambda).

The optimum is acute for m>=5 and can be realized in the matching symmetric conical sector (angle deficit allowed). Since kappa,lambda>0, only d=4,m=6 has zero energy. For d>=5 the optimal integer m is 5 or 6: as a function of real m the energy decreases to 2pi/theta_d and increases afterwards, and 2pi/theta_d lies between 4 and 6. This restores a *conditional energetic* dimension preference. But at kappa=lambda=1 the next energy d=5,m=5 is only .0027472559; d=6,m=5 .01574862. No particular moduli or coupling normalization arise from the microscopic exchange law.

## 4. Reversible mixing can wipe out the dimension preference

As a controlled quantum comparator, construct an explicitly supplied dimension/valence label register on d=4..16,m=5..12 (104 states). Its diagonal energy is the optimized E above with kappa=lambda=1. Let g multiply a symmetric nearest-neighbor mixer changing d or m by one. This is NOT a constructed local topology-changing simplex move; it is the smallest reversible test of an assumed fluctuating-label law. Exact Hermitian diagonalization gives:

| g | P(d=4) | spectral gap |
|---:|---:|---:|
|.0001|.99999967|.00274656|
|.001|.99994909|.00267794|
|.005|.95630278|.00131062|
|.01|.12686029|.00289326|
|.02|.08745874|.01166674|
|.1|.22382998|.06942842|

Already at g=.01 the system mostly leaves four dimensions: the kinetic energy benefits the competing connected label sectors. The mere existence of an isolated classical zero-cost target does not select robust dimension under ordinary coherent fluctuations. A genuine law would have to enforce restricted fundamental-reflection gluing, dynamically suppress dimension-changing amplitudes, or supply a stronger extensive global energy. No chosen dimension target was inserted into this toy spectrum, but its penalty, label range, reduced geometry and mixer are all supplied choices. There is no derived dimension nucleation, physical gravity, or common continuum matter coupling.

Replay: OPENBLAS_NUM_THREADS=1 python dimselect.py (NumPy, SciPy, SymPy). All 18 symbolic ring certificates, 104 signed-rate numerical fans, 13 Coxeter Gram bound cases, 52 optimized energy cases, and seven full 104-state spectral computations completed.
