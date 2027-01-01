# Reciprocal cooldown clocks and the polar volume of virtual exchange histories

2027-01-01. Continuation of Life v0.204, `analysis/rocky_toe_replays/reciprocal_cover_20270101/clock`. That work derived q-Pascal from a binary history tree, the weighted partition law, the conditional Fibonacci/Rogers–Ramanujan restriction, and path Temperley–Lieb (TL) recouplings. It explicitly left the cooldown externally imposed and found that its braid operators did not conserve the clock's weighted count. We now give an actual positive local parent for the constrained history ensemble, uniform physical charge accounting, a reciprocal encoded braid, and an exact graph-geometric law for the elementary virtual exchanges. A deeper repository check identified the already established virtual-history polar zonotope identity and tetrahedral maximum in `reciprocal_exchange_history_20270101/tree/tree.md` (and equilibrium `reciprocal_capacity_20270101/action/action.md`). We replay those known identities for reciprocal rail exchange, extend the explicit native optical and Heawood cases, and derive a new serial-subdivision Gaussianization route distinct from the former whole-field CLT obstruction.

## 1. Physical charges rather than imposed stage-dependent fugacities

A stage m contains m identical two-rail charge cells. Each has exactly one unit of charge across its rails, so its logical occupancy bit f is 0 or 1: charge is in the complementary reservoir rail or the counted probe rail, respectively. A single cell carries no stage-specific energy. Let L=M(M+1)/2 be the number of physical pairs. A local equality bond inside each stage penalizes neighboring unequal f, and a local exclusion bond between stages penalizes their two endpoint occupancies both equal to one. The probe charge is W=sum of all individual f, with uniform unit cost.

In the subspace with no violations, every stage is uniform, so it is represented by one bit f_m, and neighboring f_m cannot both be one. The physical probe cost is now exactly W=sum_m m f_m, not a supplied stage-dependent field. The total charge of probe+reservoir is identically L. With supplied positive inverse cost parameter beta and uniform charge cost epsilon, q=exp(-beta epsilon), the restricted Gibbs weights are exactly q^W; the prior Rogers–Ramanujan/Fibonacci normalizer follows without rejecting independently generated history words. This is an equilibrium construction with an enforced constraint, not an actual chronological first-passage sampler. Stage lengths and the two bond types remain supplied by the layout.

### Finite-energy obstruction, quantitative upper and lower guarantees

At finite common violation energy J, write r=exp(-beta J). The complete unconstrained partition function Z_all is computed by a two-state transfer matrix: at a physical bond, append the next bit b with weight q^b and factor r if the bond's predicate is violated. The legal partition Z_0 follows the previous weighted Fibonacci recurrence. For a configuration with k violated bonds, mark every stage with an internal violation and both stages touching an exclusion violation. Reset all marked stages to zero. At most 2k stages are touched, and the repaired word is legal, with no greater W. Given the legal word, the set of k violated bonds, and the initial bit for each marked stage, the original is reconstructed: internal equality-violation locations invert a binary bit, and unmarked stages retain their legal bits. Consequently at most 4^k C(L-1,k) preimages occur per repaired word. For q<=1,

    Z_all/Z_0 <= (1+4r)^(L-1),
    Pr(legal) >= (1+4r)^(-(L-1)).

Conversely select floor(m/3) disjoint interior equality-bond pairs in each stage m (select cells 0,1, leave 2; select 3,4, leave 5, etc.). Across the whole physical chain no selected pairs are adjacent. Conditional on the other cells, the pair decisions are independent in the nearest-neighbor Gibbs measure. One fixed unequal pair pattern has one unit of probe charge and at most three violated affected bonds; its weight is >= q r^3 and the conditional normalizer <=4. Thus

    Pr(legal) <= (1-q r^3/4)^(sum_m floor(m/3)).

For any fixed positive q and r, exact global legality is exponentially rare in L, even though the local defect density may be small. To keep global legality bounded away from zero at growing L requires beta J >= (log L)/3-O(1), and beta J >= log L+O(1) suffices. An exact superselection constraint or growing penalty budget is necessary for *perfect* large histories. This is explicitly not a claim that finite-J dynamics cannot preserve a prepared constrained sector under a different commuting microscopic law.

`cooldown_parent.py` enumerates all physical binary states through L=15, all 315 coefficientwise repair bounds, and checks transfer matrices through M=100, L=5050. Integer counts are exact, cost weights numerically evaluated.

## 2. Time-independent coherent history parent and size-independent gap

On the logical stage bits write p_i=|0><0|, n_i=|1><1|, z_i=q^i and

    |v_i> = (sqrt(z_i)|0> - |1>) / sqrt(1+z_i)
    H_RK = sum_i p_(i-1) |v_i><v_i| p_(i+1),

where absent neighbor projectors are identity. This is a time-independent nearest-three-stage positive interaction. On legal paths its unique zero-energy state is

    |Omega> = Z_0^(-1/2) sum_(legal f) q^(W(f)/2) |f>.

Indeed each permitted local pair of configurations differs in amplitude by sqrt(z_i), and every legal configuration can be reduced to the empty word by removing its occupied stage bits. The local flip graph is connected, forcing a unique common kernel. On the full logical bit space, add J_bad sum_i n_i n_(i+1). Every permitted RK flip preserves the actual set of violated adjacent bonds because the neighbors are zero. The illegal sector therefore costs at least J_bad, with no constraint approximation in this logical Hamiltonian.

The corresponding stochastic similarity transform is exact: if D=diag(sqrt(q^W/Z_0)), Q=-D^(-1) H_RK D is the continuous-time reversible single-site heat-bath generator. Each site has unit update rate, and when both neighbors are unoccupied its probability to be occupied is z_i/(1+z_i). Inverse transitions have the correct detailed-balance ratio z_i. This gives a mathematical route to a stationary distribution from dissipative local exchange, but the quantum Hamiltonian itself is closed and unitary; it does not cool arbitrary initial states into the ground state. The RK interaction is supplied on logical stages, with its fugacity already determined by the physical probe-cost encoding, not derived as an elementary constant-strength interaction on the repeated rails.

Known weighted hard-core state constructions are due to [Lesanovsky, PRL 106, 025301 (2011)](https://doi.org/10.1103/PhysRevLett.106.025301). We independently obtained the following explicit all-size gap bound, including the q=1 legal-word counting limit.

### A simple rigorous gap >=1/12 even at q=1

Consider also a block heat-bath generator on all adjacent two-site blocks at unit rate. For two legal configurations differing at exactly one site, any block containing that site can be coupled identically, removing the discrepancy. A block not containing or bordering it can be coupled identically, leaving the discrepancy. A block bordering the discrepancy at one endpoint sees different boundary conditions. If its other endpoint is not blocked, the unblocked distribution on 00,10,01 has weights 1,x,y with 0<=x,y<=1; the blocked first-site distribution has weights 1,y on 00,01. Couple matching masses, putting the residual 10 mass into 00 or 01. The expected number of introduced discrepancies is

    x/(1+x+y) + y/(1+y)-y/(1+x+y) <= 1/2 + 1/6 = 2/3.

If the other endpoint is blocked, the bound is at most 1/2. At a path boundary at least one block removes the original discrepancy, and at most one bordering block introduces it; in the bulk two remove it and at most two introduce it. The expected Hamming distance contracts at least at rate 1/3. Hamming distance on legal paths is the shortest path metric of single legal flips (remove all differing ones, then add target ones); standard path coupling extends the contraction to every pair. In particular the Lipschitz seminorm of any nonconstant generator eigenfunction contracts at rate >=1/3, so the block spectral gap is >=1/3.

A conditional block of length two itself has single-site gap >=1/2: site coupling can create at the sole other site at most 1/2 disagreement while the differing site's own update removes it at rate one. With a blocked site the claim is trivial. Hence the block conditional variance is <=2 times the sum of its two single-site conditional variances. Summing over blocks, each site is counted at most twice, so the block Dirichlet form is <=4 times the single-site form. The single-site spectral gap is >=1/12, uniformly over path size and arbitrary fugacities <=1. The corresponding nonzero quantum spectrum has the same bound. For M=1 the parent is just a single projector of gap one. With finite J_bad the full logical model has gap >=min(J_bad,1/12).

The sparse verifier computes 15 spectra up to M=18 and 6765 legal configurations, 441 local boundary couplings, and 12 full illegal-register spectra. At q=1 and M=18 the gap is .3001216227, ground residual 6.4e-16. This does not give a uniform physical gap for the enlarged repetition blocks with only weak elementary rail exchanges (section 4).

## 3. Exact cost-conserving braid on joint probe and reservoir

The previous clock construction found Fibonacci TL projections P_i with parameter phi, where internal stage i can change only when both neighboring labels agree. In the subspace of both neighbors zero the rank-one projector acts on (sqrt(phi)|0>+|1>)/phi; if both are one, only the center-zero state is legal and P_i is identity; if unequal it vanishes. R_i=I+(exp(3 pi i/5)-1)P_i obeys braid relations. But P_i changes W by +/-i.

The physical repetition encoding above includes complementary charges. Acting on a stage m with both neighbors zero, exchange every probe and reservoir rail in that stage by the product of m ordinary local paired-rail SWAPs. The resulting logical bit flip changes W by m and the reservoir charge by -m, exactly. Thus the compressed joint projector has the identical P_i matrix, including its off-diagonal factor phi^(-3/2), and commutes with the physical sum of probe and reservoir number. The other diagonal cases satisfy the same. The full path TL and braid identities follow by conjugation with the charge-preserving encoding isometry. A macro projector can be extended by zero off the code and the unitary macro-braid by identity; it is local in the stage layout (three adjacent stages), but its off-diagonal product is an m-pair operation, not yet an elementary fixed nearest-neighbor Hamiltonian term. This proves reciprocal coherent computation in the joint system, not separate conservation of the visible clock reading.

The reservoir is not invisible: complementary bitstrings differ for every distinct legal path. Tracing out all reservoir rails dephases the probe states in their path basis. The nontrivial local TL projector image loses trace distance .485868 from its ideal pure path state. The reservoir must participate in a coherent readout; declaring it a free unchanged battery is incorrect.

One can alternatively use a common integer energy ladder with battery levels 0,...,B. For any total charge E in [W_max,B], the full legal path basis embeds by |f> -> |f,E-W(f)> in one conserved-charge sector. Conjugating the entire algebra gives exact braids on every complete sector. Outside that interval some paths are missing, so a uniform full representation cannot be asserted. For normalized battery support on K consecutive levels and shift m, the largest possible real overlap with translated support is cos(pi/(ceil(K/m)+1)). Proof: optimize the quadratic form of (S_m+S_m^dagger)/2; its graph is a union of simple residue-class paths, and the longest contains ceil(K/m) vertices. The maximal absolute overlap has the same bound (remove phases along each path). Thus no finite normalized battery is exactly shift-invariant. Boundary sectors and resource coherence remain real constraints. See [Åberg, catalytic coherence](https://arxiv.org/abs/1304.1060) for established energy-conserving shift-reservoir constructions; our result applies the algebra to weighted Fibonacci memory and an alternative distributed dual-rail encoding.

`reciprocal_braid.py` constructs the actual encoded block swaps and TL/braid matrices for stages 3--10, through 55 pairs and 144 paths. At 10 stages all 620 directed off-diagonal transitions exactly conserve total charge, maximum braid residual 2.38e-16. The visible-clock-only commutator is nonzero, as required. Twenty finite ladder shift overlaps agree with the path formula.

## 4. Elementary reciprocal exchange and geometrical tunneling

A repeated stage of m dual-rail cells can be represented by one charge in each pair. On each pair exchange is the elementary X operation, conserving total probe+reservoir charge. A supplied ferromagnetic equality cost J_e on neighboring logical pair cells makes the two configurations all-probe and all-reservoir degenerate with every other binary pattern penalized by its cut energy. On any connected graph G of n cells the Hamiltonian is

    H_0 = sum_e J_e (1-Z_u Z_v)/2,
    V = -h sum_i X_i.

Unlike an externally inserted n-body SWAP, the first off-diagonal connection between the two uniform ground states needs n elementary charge exchanges. Each shortest ordering contributes h^n times the reciprocal of each intermediate cut energy. The leading amplitude is -h^n C_G with

    C_G = sum_(permutations p) prod_(k=1)^(n-1) 1 / sum_(e in boundary S_k) J_e,

where S_k contains the first k cells in ordering p. All denominators are strictly positive and contributions have same sign. Global X parity interchanges the two uniform states, so the perturbative diagonal shifts agree and leading physical splitting is 2 h^n C_G. This model also applies to each flippable stage with its neighboring stages fixed zero; the supplied layout is essential. Neighboring occupied stages change the classical degeneracy. The all-stage quantum recoupling has not been microscopically derived from this Hamiltonian.

### Existing exact graph-geometric identity, replayed on reciprocal rail exchange

Set d=n-1. Place real flip times t_i on vertices, fix one root time to zero, and define

    F_G(t) = sum_e J_e |t_u-t_v|.

Partition R^d into chambers ordered by the n times (ties are measure zero). On the chamber ordered by p, let x_k=t_(p(k+1))-t_(p(k))>=0. The linear change from the pinned t coordinates to x has absolute determinant one: differences are an oriented path tree on the vertices. The energy is exactly sum_k x_k J(boundary S_k). Therefore chamber integration gives the shortest-history product, and summing proves

    C_G = integral_R^d exp[-F_G(t)] dt.

This real integral is an auxiliary calculation of perturbative energy denominators, not a postulate of continuous physical time. F_G is the support function of the centered weighted graphical zonotope

    Z_G = sum_e [-J_e d_e, J_e d_e],

where d_e is its signed incidence vector with the root row omitted. The unit ball F_G(t)<=1 is the polar Z_G^circ. Positive degree-one homogeneity gives

    C_G = d! Vol(Z_G^circ).

The ordinary zonotope volume formula and total unimodularity of reduced incidence give

    Vol(Z_G) = 2^d sum_(spanning trees T) prod_(e in T) J_e = 2^d T_G(J).

In particular T_G is the same weighted Kirchhoff tree polynomial entering the earlier tetrahedral determinant/ADM response calculation. The graph-dependent tunneling coefficient is literally the volume of its convex polar. Their product is scale invariant, proportional to the Mahler product.

Applying the established [Reisner zonoid Mahler inequality](https://doi.org/10.1007/BF01164009) yields C_G T_G >= 2^d, with equality iff the zonoid is a parallelotope. For connected simple graphs with strictly positive edge weights this means precisely a tree: each distinct edge direction is a generator direction of a zonotope edge, and a parallelotope has only d such directions. Blaschke–Santaló gives the complementary upper bound

    2^d <= C_G T_G <= d! pi^d / [2^d Gamma(1+d/2)^2].

No new universal convex geometry theorem is claimed. The exact virtual-history/tree-volume duality was already proved in our earlier `reciprocal_exchange_history_20270101/tree/tree.md`, including the global equal-weight K4 maximum. The new application here is the energy-accounted dual-rail clock, tree/cactus assembly and native theta/Heawood rational certificates; the same identity is used for the serial refinement limit below. It is not an Einstein equation, nor a gravitational coupling determination.

For a tree transform to independent edge differences; the integral factorizes exactly:

    C_tree = product_e (2/J_e).

On a uniform m-cell chain C=2^(m-1)/J^(m-1); the leading gap is J(2h/J)^m. One primitive exchange generates exponentially separated collective clock recoupling rates without programming distinct local couplings. However that very hierarchy obstructs a single fixed-time pulse producing identical macroscopic braids at all unbounded stage sizes in the weak-hopping regime. Stage-by-stage compensation or a different protected transport mechanism is required. Perturbation is a finite-cluster statement, not uniform as m->infinity. For fixed graph with finite n the exact parity splitting tests approach the leading coefficient as h->0.

Each additional positive edge strictly reduces C at fixed existing edge couplings by adding a positive integrand cost on a set of positive measure, although T increases. At an articulation vertex one can change the pinned root to that vertex, and the integral separates across components. Thus both C and T multiply over biconnected pieces, giving arbitrary cactus assemblies from tree and cycle blocks. The former uniform-cycle Catalan result C_n=2^(-(n-1)) binomial(2n-2,n-1) is a special case. For the complete graph K_n at equal unit weights all cuts at step k have energy k(n-k), so C=n/(n-1)! and T=n^(n-2). We make no all-n maximizer claim beyond the checked five-vertex census.

### Tetrahedral 3+2 response

At equal unit weights on K4, the values are C=2/3, T=16, CT=32/3, consistent with the prior exact spanning-tree determinant. The log derivative of C is the negative mean absolute time difference on each edge, and its Hessian is the covariance of those differences (positive semidefinite). The log derivative of T is the spanning tree edge probability divided by its weight; the Hessian is the negative squared transfer-current matrix at unit weights. We compute the full matrices with rational permutation products and reduced graph Laplacian.

    eigenspace           uniform  triplet  doublet
    Hess log T            -1/2     -1/4     -1/8
    Hess log C            +1/2     +5/27    +1/12
    Hess log(CT)            0      -7/108   -1/24

The triplet consists of differences on opposite tetrahedral edges; the doublet consists of centered sums of opposite edge pairs. These are *the same* 3+2 coordinate subspaces used in the previous stiffness and internal exchange algebra, not just equal multiplicities. The combined product has zero gradient at equal weights (homogeneity and symmetry) and negative Hessian on the five centered directions, hence equal-weight tetrahedral geometry is a strict local maximum of this scale-independent dual response on shape perturbations. A physical principle maximizing this product is not derived.

### Native optical theta networks and full Heawood

The previous cover energy selected exactly 28 native three-path optical networks at rank six. Their endpoints are a nonincident point and line of the Fano plane, and there are three internally disjoint length-three paths. For each such actual network the above integral can be integrated via the convolution of three equal edge kernels f(t)=exp(-|t|). Its third convolution is

    K3(t) = exp(-|t|)(t^2+3|t|+3)/2.

The remaining integral is integral_R K3(t)^3 dt =2270/243. Each of the three branches can stay intact, and one edge breaks in each remaining path, giving T=3*3*3=27. Thus CT=2270/9. The same rational coefficients are verified independently by subset dynamic programming on all 28 actual labeled networks. The full Heawood 14-vertex graph gives C=1230725591/996451875 and T=50421; its interaction is supplied rather than obtained from an emergent spatial graph.

`tree_tunnel.py` enumerates 771 connected labeled graphs through n=5, exact positive rational weighted controls (tree chains through n=16), 28 native theta subnetworks and the full Heawood graph, 6 separate numerical primal/polar convex hull reconstructions, exact 6x6 tetrahedral Hessians, and both physical all-rail parity Hamiltonians through n=6. For n=6 uniform cycle h=.02 the exact finite gap / perturbative leading term is .9993712. All equalities in combinatorial and Hessian sections are checked with integers or exact fractions; spectra and hull volumes are numerical.

## 5. Local serial refinement generates the determinant rather than inserting a Gaussian

The prior `reciprocal_exchange_history_20270101/tree/tree.md` established a precise anisotropy obstruction: applying a standard CLT to independent copies of an entire pinned Laplace time field does not produce the graph-Laplacian covariance required by the tree determinant. Here we change the organization of elementary exchange histories instead of simply duplicating them. Let G be a fixed connected core, n vertices, E edges, g=E-n+1. Replace each edge e by a serial path of length l, uniform microscopic weight J_e>0 on the path. The refined graph has vertex count n+E(l-1), dimension d_l=El-g. Keep the very same elementary absolute-time action on each physical bond. Integrating the new internal times amounts to convolution of l independent unnormalized Laplace kernels on each path.

Let p_{l,J} denote the probability density of a sum of l independent centered Laplace(J) variables (each with density J exp(-J|t|)/2). Then the unnormalized path kernel is (2/J)^l p_{l,J}. The refined graph coefficient therefore satisfies

    C_l / product_e (2/J_e)^l
      = integral_R^(n-1) product_e p_{l,J_e}(t_u-t_v) dt.

Set t=√l y and g_{l,J}(y)=√l p_{l,J}(√l y). Its exact characteristic function is (1+k²/(l J²))^(-l). By local CLT,

    g_{l,J}(y) -> J/√(4 pi) exp(-J² y²/4).

This convergence can be used under the core graph integral, not only as weak convergence of individual variables. For J in any compact positive interval, Fourier inversion is dominated uniformly by a multiple of (1+k²/J_max²)^(-1) as (1+x/l)^l>=1+x. For exponential spatial domination, shift the Fourier contour by fixed imaginary ±a, with 0<a<J_min/2. The shifted characteristic has absolute value bounded by

    (1-a²/(l J²))^(-l) (1+k²/(l J²-a²))^(-l),

whose first factor is uniformly bounded and second is dominated by an integrable reciprocal quadratic. Hence |g_{l,J}(y)|<=C exp(-a|y|) uniformly in l. The product bound is integrable over pinned heights of the connected core: already the factors of any spanning tree give integrability by independent tree edge coordinates. Dominated convergence thus applies. Differentiating in J once or twice adds polynomial factors of k to the contour estimate, with uniform bounds for large l by keeping more powers of (1+k²/(l J²))^(-1) (e.g. l>=6); the same domination permits first and second weight derivatives on compact interior intervals. This is also why the path refinement can approach the actual determinant response rather than just equal-energy matching.

The pinned Gaussian integral has reduced metric Laplacian L_G(J²), hence the exact leading limiting formula is

    (4 pi l)^(g/2) C_l / product_e (2/J_e)^l
       -> (product_e J_e) / sqrt(T_G(J_e²)).

After stripping the explicit local normalization (including product_e J_e) and squaring the inverse, the recovered functional is exactly T_G(J_e²). Therefore the supplied microscopic linear edge weights enter the core Gaussian geometry as squared weights. If the physical metric variables are assigned z_e=J_e² then the tree determinant Hessian is recovered in those variables by this serial local limit. It is **not** the Hessian with respect to J_e itself; the nonlinear change is material. The geometry, serial refinement, stripping of local factors and clock-to-metric identification remain supplied, not an emergent Newton or ADM action.

For unit weights the refined graph has T_l=l^g T_G: a core spanning tree retains every bond in each selected path, while each excluded core edge requires exactly one omission in its l-path. Thus the exact Mahler ratio has a nontrivial asymptotic

    [C_l T_l / 2^(d_l)] / sqrt(T_l/pi^g) -> 1.

For r parallel paths of equal serial length l (theta generalization), T_l=r l^(r-1). The general l-fold convolution of e^-|t| is exp(-|t|) times polynomial with j-th reverse coefficient (l-1+j)!/[j!(l-1-j)!(l-1)!2^j]. Fourier transform 2/(1+k²) and the explicit half-integer modified Bessel K formula give this polynomial; equivalently it follows by convolution induction. Multiplication of r such polynomials and termwise gamma integration computes C exactly as a rational sum. `subdivision_limit.py` checks 21 theta values through l=32 and r=4 (the l=3,r=3 case exactly 2270/243), and independently evaluates the core K4 limit by Gauss–Hermite quadrature for three nonidentical positive weight assignments, through l=256. The numerical quadratures use the exact Laplace convolution densities via log-factorial polynomial coefficients, not Gaussian-replacing input densities. At l=256 the reconstructed determinant ratio is within .006 of one and orders 12/18 agree to 1e-12. These are numerical checks, while the convergence and normalization above are analytical. The fixed-core refinement is not an infinite-dimensional spacetime or a full gauge/gravity continuum limit.

## 6. Scope and replay

The four scripts are self-contained with Python 3, NumPy, SciPy, SymPy:

    python cooldown_parent.py
    python reciprocal_braid.py
    python tree_tunnel.py
    python subdivision_limit.py

Each writes its frozen same-name JSON in place. There is no required network access for replay. The new results do not identify physical time with these auxiliary flip times, derive primitive lattice geometry, implement an actual fault-tolerant anyon apparatus, or supply a gravitational action. They distinguish an exact constrained stationary quantum clock, finite-penalty failure, reciprocal macro algebra, and the microscopic virtual tunneling that would have to generate it. The prior physical energy-branch ambiguity and gravity constraints remain.
