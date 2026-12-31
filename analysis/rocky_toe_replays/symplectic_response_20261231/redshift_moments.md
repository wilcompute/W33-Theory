# A many-body spectral obstruction to geometry-only universal time dilation

The previous native clocks show how uniform hopping geometry sets distinct clock frequencies, and parallel Life0.95/0.97 analyzes whether all 92 hidden modes rescale together. Here we test an independent microscopic architecture with identical qudits and pairwise exchange on arbitrary graphs. We derive exact spectral moments directly from local exchange words, not from one-particle spectra.

Let H=J sum_e w_e S_e on N identical d-dimensional registers, S_e swaps the two sites, and w_e real. If the exchange term is defined as I−S_e instead, the centered odd moments just change sign. Write normalized infinite-temperature trace tr=Tr/d^N, m=1/d, v=1−m² and H_c=H−tr(H)I. A permutation of N factors has normalized trace d^(c(π)−N), where c is its cycle count including fixed points. Define μ_k=tr(H_c^k)/J^k.

Exact moment laws:
    μ_2 = v Σ_e w_e²
    μ_3 = 2m v [3 Σ_tri w_a w_b w_c − Σ_e w_e³].

For the fourth moment define W4=Σ_e w_e^4, P=Σ_{e<f}w_e²w_f², A=Σ_{e<f adjacent}w_e²w_f², T4=Σ_tri w_a w_b w_c (w_a+w_b+w_c), Q4=Σ_fourcycles product of their four weights (cycles unoriented, each counted once). Then

    μ_4=(1+2m²−3m⁴)W4 + 6v² P −2v A
              +4v(1−6m²) T4 +24m²v Q4.

These formulas hold for arbitrary simple graphs, including disconnected graphs, for signed couplings and for all local d≥2.

## Proof by exchange histories

Let B_e=S_e−m I. Distinct transpositions multiply into permutations of cycle defect 2 whether they share a vertex or not; the centered trace of B_e B_f vanishes. The single-edge squared moment is v. For triple words with distinct edges, forest products join three independent cycles, hence have trace m³ and zero centered third moment; a triangle returns a transposition with trace m. Repeated-two-one words vanish by cyclic trace and B_e²=(1+m²)I−2m S_e. A single edge cubed gives −2mv.

For four copies of one edge, the fourth centered moment is 1+2m²−3m⁴. Three-one patterns vanish. Of the six orderings of two occurrences each of e and f, four adjacent-pair cyclic words contribute v², and the two alternating words contribute v² if disjoint, −m²v if the edges touch (the alternating transposition product is a 3-cycle instead of identity). Their net is 6v²−2v for touching edges. For one repeated edge and two other edges, only a triangle contributes: eight adjacent repeated-pair words contribute −2m²v each and four nonadjacent words contribute v(1−2m²) each, net 4v(1−6m²) per choice of repeated edge. For four distinct edges, only an unoriented four-cycle has nonzero centered trace: all its three-edge subwords are forests and the full product has defect 2 rather than 4, giving m²v. All 24 orderings contribute. A triangle plus another edge has full defect 2 but the triangle lower moment cancels its contribution. These are all graph word types.

Thus the variance measures total squared rate, skewness detects triangles, and fourth moment resolves touching-edge pairs and four-cycles. This is a direct many-body version of the information geometry of allowed transformations. It is a full spectral distribution statement at infinite temperature, not just transport in a single-excitation sector.

## Consequence for universal gravitational-clock rescaling

Suppose a change of geometry implements a common positive energy-gap redshift u for the entire exchange Hamiltonian, allowing arbitrary basis relabeling and scalar shift. In finite equal dimensions the centered spectra must then satisfy H'_c=u V H_c V† for some unitary V; equivalently their normalized moments rescale by u^k. (If N changes, even the weaker statement that spectral distributions rescale implies the same moment conditions.) Necessarily

    u² = Σ w'_e² / Σ w_e².

For equal microscopic coupling J and unweighted rewiring at fixed number of edges, u=1 exactly. Even changing the number of edges does not help between triangle-free nonempty graphs: their standardized skewness is −2m/(sqrt(v) sqrt(M)), so equality of standardized skewness forces the same M and u=1. At fixed M with triangles, the triangular count must also agree. The fourth moment then forces a further touching-edge/four-cycle relation. Thus an unweighted triangle-free swap network cannot implement a nontrivial universal all-state time dilation by merely changing connectivity with the same primitive exchange J.

The robust version is independent of how energy eigenstates are identified:
    inf_(V,c) ||H'−u V H V†−c I||_(2,tr)
             ≥ |sqrt(tr H'_c²)−u sqrt(tr H_c²)|.

It follows from the reverse triangle inequality in normalized Hilbert–Schmidt norm. For same total squared exchange weights the relative residual is at least |1−u| in units of the original centered RMS energy. This gives a falsifier for any claimed exact all-state redshift with fixed exchange inventory. Selected low-energy transitions can of course shift, and the abstract full spectrum may not be physically visible. Actual curved-spacetime redshift relates clocks at different positions and need not act on this supplied microscopic full Hilbert space; a state-dependent projection, changing effective couplings, emergent lapse coupling, or new microscopic rule might evade the obstruction. The theorem does not test empirical GR or claim to derive physical redshift.

## W33 application

For d=3 and the full W(3,3) point graph, M=240, T=160, four-cycles=1740, adjacent edge pairs=2640. Its centered moments (units J^k) are 640/3, 1280/9, 1226240/9. For the incidence graph (80 sites), M=160, T=0, no four-cycles, 480 adjacent pairs, moments 1280/9, −2560/27, 1610240/27. Their skewness signs differ; no uniform positive rescaling of the complete normalized spectral distributions identifies them, even if an observer ignored the differing Hilbert dimensions. Compare the previously proven distinct reachable activation groups S_40 and A_80. A normalized moment computation does not require diagonalizing the exponentially large register.

The verifier reconstructs actual normalized traces from permutation word counts for 3522 graph/dimension/weight cases (all labeled graphs up to five vertices, selected six-vertex controls, dimensions 2,3,4; signed weights included), and six direct qutrit many-body matrix controls. Standard interchange trace-loop background: Björnberg, Fröhlich and Ueltschi, https://doi.org/10.1007/s00220-019-03634-x . Our exact general weighted low-moment formulas and redshift discriminator concern this supplied exchange Hamiltonian; no claim is made that the loop expansion itself is new.

## Operational graph moments and finite-temperature selection

With known equal unweighted J, the 2nd and 3rd moments determine M and triangular count T. Let R_d be the fourth moment after removing the single-edge, all-pair and triangle terms and dividing by v. Then R_d=−2A+24 Q/d². Thus measurements with d=2 and d=3 determine independently Q=(3/10)(R_2−R_3) and A=(6Q−R_2)/2. We verified this inverse on the eight graph controls including native W33 point and incidence graphs. This is a small exact way to recover low-order topology from exchange spectra without matrix tomography, given two supplied probe dimensions and known uniform J.

There is also a conditional thermal selection principle, independent of the oscillator or dart-matter comparator. For each finite graph, log tr exp(−β H_c)=β²J² μ2/2−β³J³ μ3/6+β⁴J⁴(μ4−3μ2²)/24+O(β⁵). At fixed N,M and equal J, the leading topology-dependent free-energy correction is proportional to +β²J³ T. Thus the sign of the exchange determines whether triangles are rewarded or penalized at sufficiently high temperature. In the equal-edge, equal-triangle and equal-touching-pair comparator, four-cycles increase the fourth cumulant and lower the free energy at leading order regardless of exchange sign. This does not select an actual dynamical spacetime: graph variety, thermodynamic limit, quantum geometric tunneling and excitation statistics must be supplied. It identifies an exact microscopic geometry-response discriminator that could be used in such a model.
