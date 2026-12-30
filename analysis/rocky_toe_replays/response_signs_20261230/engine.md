# Clock process tomography does not determine the exchange law; a local source can recover it in a sharply specified comparator

## Intake and relation to existing work

Read parallel Pass 13147 report and clock.py (master cd7c9645e50dfe5f476d8c7e41a2dc4230aca8db). Its clock–length relation comes from an imposed Regge/lapse variational law, and the wave comparison depends on supplied weighted geometry. Read native_exchange_eligibility_20261223/clock.md, local_exchange_clock_mobility_20261229/eligibility.md and constrained_geometry_20261230/engine.md. The last packet constructed a reversible moving clock head with one local collision gate; these results leave the actual choice of microscopic eligibility and coupling open. Repo searches for "equitable clock", "clock quotient", "dark clock", "eligibility clock" and "clock Peierls" identify substantial clock and quotient work, but the following joint all-process/local-source counterexample is a different construction. Equitable graph quotients and their quantum walk transfer properties are established [Bachman et al., Perfect state transfer on quotient graphs, arXiv:1108.0339](https://arxiv.org/abs/1108.0339); compare topology-known gateway Hamiltonian identification [Burgarth and Maruyama, New J. Phys. 11 103019](https://doi.org/10.1088/1367-2630/11/10/103019), and black-box quantum identification [Burgarth and Yuasa, Phys. Rev. A 89 030302](https://doi.org/10.1103/PhysRevA.89.030302). The novel project-specific extension is to complete depth-controlled quantum instruments with data and reference, equal-spectrum oriented response obstruction and an explicit finite source reconstruction.

## 1. Exact all-process reduction for a reversible autonomous clock

Let a graded configuration graph have mutually disjoint finite layers L_j, each edge changing net history depth by ±1. A time-independent one-head Hamiltonian H has off-diagonal blocks H_{j,j+1}; reverse moves have conjugate matrix elements. This is a reversible continuous-time autonomous hopping comparator, not a count of all unsigned microscopic events. Let V map |j> to the normalized layer-uniform vector. If HV=VQ for a Hermitian tridiagonal quotient Q, then

    exp(-itH)V = V exp(-itQ)

for every real t. In the unsigned biregular case, each vertex in L_j has b_j neighbors in L_(j+1), each vertex in L_(j+1) has c_(j+1) neighbors in L_j, with primitive edge strength J. Then Q_(j,j+1)=J sqrt(b_j c_(j+1)). For complex edge weights, a constant row sum and constant column sum give the analogous exact quotient through normalized layer sizes.

Supply arbitrary reversible payload gates U_j conditional on net depth, with accumulated history unitaries R_j; the physical transition from j to j+1 applies R_(j+1)R_j† and its adjoint in reverse. Gauge-transform H⊗I by sum_j P_j⊗R_j. The previous clock intertwining remains exact in this larger system. It extends to arbitrary untouched reference systems as well. Every operator controlled by depth alone and acting on the payload has form sum_j P_j⊗K_j; its action intertwines with the corresponding quotient operator. In particular *each branch* of an arbitrary depth-conditioned quantum instrument has this property. Inducting through products of propagators, branch Kraus operators and classical adaptive choices proves equality of the full observed process, including sequential measurements, arbitrary matter preparation and output tomography, and variable waiting periods. This is stronger than equality of one-time position probabilities. The hidden complement cannot be accessed by these instruments, not even through an arbitrary number of them. A uniform depth observable cannot identify microscopic eligibility.

## 2. Exact partial inverse and normalization ambiguity

Suppose the quotient has positive real off-diagonal coefficients a_j, no long-range edges, and root |0>. At the first nonzero short-time order,

    Pr(j,t) = [(a_0 ... a_(j-1))/j!]^2 t^(2j) + O(t^(2j+1)).

Put C_0=1 and C_j equal to the leading coefficients. Then

    a_(j-1) = j sqrt(C_j/C_(j-1)).

All positive effective hopping rates are uniquely determined by ideal continuous-time depth probabilities if the time unit is independently calibrated. In a zero-diagonal real quotient the remainder improves to O(t^(2j+2)). For unknown time calibration, even the common overall scale is not identifiable. Crucially, a_j=J sqrt(b_j c_(j+1)) does not distinguish primitive J from combinatorial multiplicities. A binary rooted tree with unit-strength links, for example, realizes a path quotient with coefficient sqrt(2)J; a physical path with strength sqrt(2)J gives exactly the same depth and matter process. This equality is not approximate, and both have bounded degree. Supplying a count unit alone cannot define a dimensionful physical exchange energy.

## 3. Fixed strength, graph size and degree do not repair eligibility

Use four layers with sizes 1,4,4,1. Connect the singleton root and singleton sink to all four vertices in the adjacent layer by unit positive links. For the middle adjacency B take either the circulant with first row (1,1,0,0), or B=I_2⊗J_2, where J_2 is the all-ones matrix. Both are row- and column-regular of degree two. Both graphs have ten configurations, sixteen undirected edges, identical per-layer degrees, unit local exchange strength, and exact quotient Q, a four-vertex path with all off-diagonal coefficients 2. They can be implemented as a supplied fixed list of reversible head hopping transitions, no external schedule. Yet the middle graph is respectively C8 or two disconnected K2,2, with zero versus two middle four-cycles. Root and sink keep the full graph connected. Local fourth return moments at any vertex of layer one are 22 vs 24, despite identical root return functions and all clock/matter observable processes above. The full graphs have distinct total counts of four-cycles and cannot be isomorphic. Inserting this diamond gadget into a longer clock preserves bounded degree; it need not become a high-degree hub as the history length increases.

## 4. Clock probes plus even complete energy spectrum cannot determine oriented response

Keep the 1,4,4,1 graph, but now use a complete middle bipartite graph with the circulant complex link-phase matrix

    B(theta) = circ(1,1,z,-z), z=exp(i theta).

All exchange magnitudes are one; row/column sums are two for arbitrary theta, so Q stays exactly the same as above. Total degree is bounded by five. Fourier diagonalization yields B singular values squared

    4, 4, 4+4 sin(theta), 4-4 sin(theta).

The radial singular channel is 2, and the nonuniform modes are dark for depth-only interrogations. Thus varying theta changes the microscopic spectrum, even nodal dark modes, without affecting any radial record. For theta and -theta, the full Hermitian matrices are conjugates, hence exactly isospectral, in addition to exact depth/matter equivalence. Yet gauge-invariant loop phases differ in sign in the fixed oriented labelled laboratory; this is not a claim of distinguishing physically unlabelled, orientation-reversed devices without a declared source convention.

Consider a local source multiplying one specified middle link b=z by exp(i phi), and its reverse by exp(-i phi), keeping all other edges fixed. This changes loop flux, not merely gauge. In this source family define mu4(phi)=<0|H(phi)^4|0>. In units J=1, H(phi)^2|0> has root component 4 and layer-two vector with three entries 2 and one 2+(exp(i phi)-1)b. No other components. Therefore, exactly,

    mu4(phi)=28+|2+(exp(i phi)-1)b|²
    mu4'(0)=-4 sin(theta)
    mu4''(0)=2-4 cos(theta).

For theta=±pi/2 the derivative is respectively -4 and +4 even though the entire physical energy spectrum and the complete depth-controlled process coincide at zero source. One can choose theta=±pi/4 for nonzero dark gap if desired. Comparing theta=0 and pi gives second derivatives -2 and +6; those full spectra also coincide. This is a short-time return-moment source response, not a ground-state electromagnetic susceptibility or actual gravitational coupling. It supplies a minimal constructive falsifier for deducing the microscopic response law from unperturbed exchange counts and eigenvalues. A genuine microscopic law must select response to oriented local interventions, not merely arrange identical free dispersions or total costs.

## 5. A positive result: source intervention recovers hidden eligibility and complex weights

Within the same comparator, allow arbitrary middle matrix B with row and column sums two and all entries |b|≤1 (including absent links b=0). Retain known positive outer links of strength one. The same formula for mu4 under a single labelled source remains valid for every candidate middle edge b=x+iy. Only three finite phases are needed. Let

    y = -[mu4(pi/2)-mu4(-pi/2)]/8,
    u = [mu4(pi)-32]/4.

Then u=|b|²-2x, and

    x = 1 - sqrt(1-y²+u).

The other root is excluded by x≤1 (they coincide at x=1). This reconstructs every complex entry, including zero edges, in the gauge calibrated by the positive root/sink links. Thus passive equivalence has an explicit operational escape: two oriented flux samples and a sign reversal per candidate link determine the entire eligible middle Hamiltonian. This is exact and requires only fourth short-time moments, not full dark-mode spectroscopy. Near x=1 the square-root inversion has poor conditioning; no robust finite-error rate claimed. In a physical experiment controlling the potential source at an absent edge is part of the assumed probe architecture. The general microscopic TOE has yet to generate these source couplings, the graph itself or the overall energy/time unit.

## 6. Executed verifier and boundaries

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python engine.py. Actual run passed 456 depth probability comparisons (max 8.882e-16), 114 sequential conditioned matter+reference instrument branch comparisons (max 2.633e-16) on full 60-dimensional Hamiltonians, and 16 exact integer-complex source phase identities. The 304 numerical source reconstructions recover all middle links across 19 graphs to max error 2.9803e-8, dominated by cancellation at a square-root double root, with exact algebraic reconstruction. All 17 phase spectra agree with conjugate partners exactly to stored precision, middle singular-value formula residual 3.553e-15, exact local moment source formula residual 7.106e-15. Exact rational leading quotient coefficients recover the four independently supplied hoppings (2/3, 5/4, 7/9, 11/5). A direct local marked-return moment distinguishes the two unsigned geometries although their full radial process is equal. All free-gauge and instrument assertions follow algebraically from invariant subspace intertwining; computation tests the actual matrices. No repository-wide CI, hardware, physical Maxwell coupling, absolute time derivation or universal gravity claim. The comparison concerns net directed history depth, not operational total exchange count, and does not prove all conceivable records insufficient. The precisely defined additional probes are sufficient in this bounded-degree model.
