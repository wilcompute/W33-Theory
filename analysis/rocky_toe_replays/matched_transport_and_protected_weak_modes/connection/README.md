# Non-Abelian gauge curvature alone does not evade the scalar stiffness bound

On a connected graph with N vertices, each carries a d-dimensional Hilbert fiber with counting measure, and each link carries arbitrary unitary U_e (all holonomy allowed). Define positive stiffness L_U by
`<f,L_U f> = sum_e c_e || f_v-U_e f_u ||²`, with every c_e >= c>0.
This allows frustrated cycles and arbitrarily varying connection or fiber dimension with the volume, but not a separate extensive internal spectrum or a nonunitary edge map.

**Finite normalized bulk bound.** Choose a spanning tree, trivialize U on that tree by unitary vertex frames, and duplicate the resulting fiber values along the DFS traversal with 2N−1 visit positions. This linear injection increases squared norm. Its unweighted vector-path energy is exactly twice the unweighted tree energy and at most 2/c times the original energy: all non-tree edges enter positively. Minmax gives, including zero eigenvalues and multiplicities,
`lambda_k(path_(2N−1) tensor I_d) <= (2/c) lambda_k(L_U)`
for each of the Nd available indices k=0,...,Nd−1. Thus, for 0<E<2c, the normalized total count is at most
`1/N + [(2N−1)/N] (2/pi) asin(sqrt(E/(2c)))`.
Possible flat modes are no more than d (one root value determines a covariantly constant section). Every weak large-volume empirical limit has CDF O(sqrt(E)) and normalized resolvent trace O(sqrt(X)) by integration by parts. The same applies to a finite assembly of components if their count divided by volume vanishes. Any form-dominating stiffness A>=aL_U^p obeys the corresponding O(X^(1/(2p))) bound. In particular p<=6 cannot yield a leading X^(1/13).

**Fixed local probe.** For an infinite locally finite connected graph, fix a normalized fiber vector η and write f=P_[0,E] δ_root η, p=||f||². A simple infinite ray exists. Parallel transport all f(v_j) back to the root along the ray. Their scalar components along η differ from p by at most sqrt(j E p/c), using Cauchy–Schwarz and the full energy bound Ep. The first floor(cp/(4E))+1 squared magnitudes are >=p²/4; summing gives p<=4 sqrt(E/c). Thus each normalized rooted vector and, by positive-projector Cauchy–Schwarz, any fixed finite support probe obeys the same response bound as the previous scalar theorem.

**Sharpness/witnesses.** On a ring, trivialize a spanning path and retain only one unitary holonomy. Its eigenphases θ_j give energies 2−2 cos((2π k+θ_j)/N) by twisted Fourier modes. For fixed fiber rank, the normalized limit is that of the ordinary path in any holonomy: the resolvent equals sqrt(X/(X+4)), attaining the 1/2 exponent. The replay checks random noncommuting U(2)/U(3) cycle-rich examples, exact zero-mode bounds, and independently checks twisted ring eigenvalues. Thus adding finite transport channels and genuine curvature is not itself an escape. One needs e.g. weak weights, higher-order stiffness, a changing probe, or low internal modes not governed by this vector Laplacian. This is a transport stiffness bound, not a claim about all gauge many-body theories or constitutive ground-state energy.

For related magnetic graph Laplacian and switching background, see [Lange–Liu–Peyerimhoff–Post](https://arxiv.org/abs/1502.06299). The replay concerns the DFS path comparison and normalized infrared count, not a reimplementation of the Cheeger estimates.
