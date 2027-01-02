# Dynamical rank order from incomplete triple records; virtual defect exchange

Continuation of Life 0.216's bounded-degree fermion rank selector. The present construction drops the imposed partition into complete variable-rank cells. It supplies actual reversible rank-changing records, one unit discrepancy operator on every physical edge, global conserved fermion number, and a fixed strictly positive intensive quantum kinetic strength that preserves rank-two local order. It also derives exact single-defect particle-hole states and their leading full-Fock virtual exchange amplitudes. No physical spacetime, observed mass spectrum or TOE is claimed.

Replay within this directory:
```sh
OPENBLAS_NUM_THREADS=1 python dynamic_triples.py
OPENBLAS_NUM_THREADS=1 python locality_and_defects.py
OPENBLAS_NUM_THREADS=1 python virtual_exchange.py
```
The three scripts write same-named JSON. The first checks all 14,400 six-label configurations and 259,200 reversible transitions, larger configurations to 120 labels, effective geometry spectra, and a full 1,848-dimensional coupled CAR system. The second checks defect overlaps, nearest-label kinetic and connected transport controls. The third computes exact two-fermion resolvents and shortest virtual paths.

## 1. Remove the imposed cell partition

Let N=3T (N≥6) be the total number of label slots in T distinguishable triple records. Each triple contains three distinct labels chosen from an alphabet of N labels. Across different triples the labels may repeat without restriction. Thus incomplete arbitrary overlapping triple hypergraphs are allowed, not only the complete rank-F cells of the preceding model. The primitive triple arity is motivated by the complement rule (singleton and its opposite pair), but the connected clusters of overlapping triples have no fixed maximal rank or required completeness.

Each slot i defines one flag: its singleton label x_i and the opposite pair of its triple. It has two fixed physical ports, A_i and B_i. Join each A_i,B_i by a dimer edge. Group all A ports whose singleton labels coincide into a cycle, and all B ports whose opposite pairs coincide into a cycle. One-port groups have no edge, two-port groups have one simple edge. Choose any deterministic port order (the numerical controls use the slot order). Every physical vertex has maximum degree three. Every physical edge carries exactly the same positive number-conserving quadratic operator

    h_uv=(c_u†−c_v†)(c_u−c_v).

The one-particle parent L(x) is the resulting graph Laplacian on the common 2N ports. Fill N spinless fermions globally, not one fermion per dimer or one fixed number per cluster. Let

    d(x)=N−#distinct labels used

be the duplicate-excess defect count. If d=0, every label occurs precisely once, all triples are disjoint and the matter graph consists of N independent dimers. Its half-filled energy is exactly zero. In the previous qPascal relation F=m+1, a disjoint minimal active triple has F=3,m=2, d_chart=3. Thus rank-two active cells arise as the selected distribution from arbitrary overlapping clusters of supplied primitive triples, not from forcing full cells to have rank two.

A one-slot recolor replaces its label by any other label absent from its triple. It changes precisely one singleton group and two opposite-pair groups; each affected endpoint can be deleted/inserted by replacing at most three cycle edges in either direction. Thus the matter graph rewiring changes at most eighteen local edge links, independently of system size, and retains maximum degree three. All orbitals and global charge persist across the move. The move is exactly reversible; for N≥6 the assignment state graph is connected because each individual ordered triple of distinct labels can be recolored using unused temporary labels while other triples are unrestricted. This is an active rank-cluster changing move, not merely a permutation within a frozen cell. Replacement labels are chosen globally; the word local here refers to one modified label slot and boundedly many graph links, not a derived spatial distance.

## 2. Exact lower bound on defects (all N)

Drop the nonnegative opposite-pair edges. For a singleton group with r occurrences, the surviving graph is its cycle with one attached leaf per vertex (the other port of the dimer). For each cycle Laplacian eigenvalue λ∈[0,4], the corresponding two-port block has eigenvalues

    f_±(λ)=(λ+2 ± sqrt(λ²+4))/2.

The r=2 group is one ordinary edge and r=1 a single vertex. The lower branch f_- lies below 1, upper branch is at least 2. Thus global half filling of this comparator fills all lower branches, including every group, with no assumed local charge. The concave function f_-(λ) is bounded below on [0,4] by its chord

    f_-(λ) ≥ (3−sqrt(5))λ/4.

For r≥3 the cycle trace is 2r, hence group energy ≥ (3−sqrt(5))r/2. For r=2 the exact group energy is 2−sqrt(2), also larger than (3−sqrt(5))/2; r=1 costs zero. Summing r−1 over all occupied singleton labels yields d. The full physical parent, including all opposite-pair edges, is therefore bounded on the globally fixed N-particle Fock sector by

    H_matter(x) ≥ c d(x) I,
    c=(3−sqrt(5))/2 ≈ .3819660112501051.

This proves that zero energy requires disjoint triples, and any state with subextensive matter energy selects local rank-two order. The leaf-attached graph spectrum is a special corona-graph formula; see Barik–Pati–Sarma, *The Spectrum of the Corona of Two Graphs*, SIAM J. Discrete Math. (2007), https://doi.org/10.1137/050624029 . The energy comparison, global filling and its application to arbitrary label overlaps are separate constructions.

## 3. Fixed-positive reversible quantum kinetics preserves rank order

Let A be the adjacency operator on all ordered triple assignments for one allowed recolor. Its degree is exactly N(N−3). Set the nonnegative intensive kinetic Hamiltonian

    K_J = (J/N)[N(N−3) I − A].

This is a normalized all-label recolor, with finite per-record total rate. The exact *joint* Hamiltonian is

    H = Σ_x |x><x| ⊗ H_matter(x) + K_J ⊗ I.

The move acts as identity on physical port Fock space and hence preserves charge exactly. No Born–Oppenheimer approximation is used.

At defect d there are exactly d vacant labels and at most 2d slots carrying repeated labels. A recolor decreasing d must use a repeated old label and vacant replacement, so there are at most 2d² decreasing moves. A preserving move either exchanges unique old label for vacant replacement or repeated old label for already used replacement, hence ≤3Nd. Increasing moves are ≤N². Changes have magnitude ≤1.

In the defect-level decomposition of any normalized state, the rectangular adjacency block connecting d and d+1 has norm bounded by sqrt(N² ×2(d+1)²)=sqrt(2)N(d+1) via row/column sums. Bounding its two-way expectation by the sum of the squared norms of the level components, and adding the equal-level block, gives the exact quadratic-form bound

    A ≤ N[(3+2sqrt(2))d + sqrt(2) I].

The same operator comparison holds when tensored with the full matter Fock space. Combining with section 2,

    H−J(N−3)I ≥ [c−(3+2sqrt(2))J]d −sqrt(2)J I.

The disjoint assignment times its filled-dimer vacuum is a trial state of energy exactly J(N−3). For any fixed 0<J<c/(3+2sqrt(2))=.0655350067994, ground states satisfy

    <d> ≤ sqrt(2)J/[c−(3+2sqrt(2))J].

For example J=.05 gives <d>≤.780949 for every N, so duplicate excess density tends to zero even with all allowed rank-changing moves present. At most 2d slots carry repeated labels, therefore the fraction of triple records that overlap another tends to zero. The same conclusion holds for o(N)-near-ground states. This is an actual fixed-positive kinetic, bounded physical rewiring, charge-preserving rank selector, without hard complete-rank cells. It still supplies primitive triple records, label alphabet and cyclic grouping rule; it does not derive a finite alphabet independent of N (labels can require log N bits).

Verification: all 14,400 N=6 ordered configurations and 259,200 moves passed the operator counts. Exactly 720 configurations have d=0; minimum static matter energies at d=0,1,2,3 were 0,.5857864,1.7573593,6. The largest observed edge-toggle count at N6 was four, well below the bound 18. Random larger configurations up to N=120 confirm the spectral lower bound and bounded rewiring. At J=.05 the exact effective geometry matrix (static matter potential, not full Fock) has <d>=.00914395 and disjoint weight .990870. To explicitly check full Fock with reciprocal geometry, couple one disjoint assignment and one permitted recolor, each with six actual fermions on 12 ports, yielding 1848 dimensions; all five tested couplings satisfy the static lower and true Slater-projected upper variational bounds. The matter conditional overlap is nonunit, and geometry purity drops below one, so this is a real joint matter update rather than assumed instantaneous adiabatic following.

## 4. Labelled versus anonymous entropy; an important difference

For distinguishable physical labels, geometry dimension is ((N)_3)^(N/3)≤N^N while the disjoint rank vacuum has N! basis configurations. Its large degeneracy changes the entropy scaling relative to the previous eight-permutation cover. Full fixed-half Fock dimension is at most 4^N. Use a Gibbs variational trial uniformly mixed over perfectly disjoint assignment basis states and their actual dimer vacua; it has energy J(N−3) and entropy log(N!). Combining the lower energy bound with S≤log(dim) and log(N^N/N!)≤N gives

    <d>/N ≤ [(1+log 4)/β + sqrt(2)J/N]/[c−(3+2sqrt(2))J].

Thus any desired small defect fraction can be achieved at a sufficiently low fixed temperature uniformly in N, and β_N→∞ at any rate suffices for exact asymptotic local rank order. No factorial β≈log N barrier is forced in this *labelled* model. This is not a guarantee of zero defects at positive T, and label labels must have physical distinguishability for that entropy comparison.

If labels are treated as anonymous gauge symbols and simultaneous global relabeling is quotiented, this advantage can disappear. Orbit geometry configurations are set partitions of N slots into blocks with at most one slot from any triple. The disjoint sector is just one orbit. The number of partitions with d≤εN is at most 2^N N^(εN): choose nonminimal members of blocks, attach each to a representative. For any fixed group size s, there are at least exp[(1−1/s)N logN+O(N)] valid partitions by separately partitioning each of the three slot-position classes into s-element groups and at most one smaller group. Fix s with 1−1/s>ε. Since the Hamiltonian width is O(N), Gibbs weights can only multiply orbit-uniform probabilities by exp(O(βN)), and the Fock factor is common. Hence in the gauge quotient β=o(log N) suppresses every event d≤εN for any ε<1. This exact entropy obstruction uses no claimed classical-to-quantum equilibrium equivalence. Ground order itself is unchanged: the normalized uniform orbit state over disjoint labelings times its common dimer ground has precisely the same kinetic expectation and gives the same variational bound. Numerical DP counts anonymous partitions through N=12.

## 5. Strong locality falsifier: fixed nearest-label kinetics cannot give exact rank purity

Restrict recolors to adjacent labels on a fixed cyclic address ordering, with unnormalized rate J. This kinetic graph has minimum degree 2N/3, attained by consecutive-label disjoint triples (each triple blocks two internal adjacent pairs). A decreasing move count is ≤4d, preserving ≤6d, and up ≤2N. The adjacency expectation is bounded by

    <A_local> ≤ 6<d> + 4 sqrt(2N(<d>+1)).

Thus any hypothetical state with d/N→0 must pay kinetic energy ≥2JN/3−o(N). But a product variational control lowers the energy by a positive amount per local block at every J>0. Tile the labels into adjacent 6-label blocks, each originally two consecutive disjoint triples. In each block the allowed recolor 2→3 creates exactly one duplicate, with matter energy δ=2−sqrt(2), and raises kinetic degree by 2. The two actual conditional Slater ground states have overlap s=cos(π/8). Their coupled 2×2 variational block has offdiagonal −Js and diagonal difference δ+2J. Relative to the disjoint trial its lowering is

    ε(J)=[sqrt((δ+2J)²+4J²s²)−(δ+2J)]/2>0.

Independent blocks use disjoint label sets and port orbitals, so their tensor product gives E≤2JN/3−(N/6)ε(J). This contradicts exact defect density zero at every fixed J>0 along N divisible by six. More quantitatively, asymptotic defect density ρ satisfies

    6Jρ+4sqrt(2)J sqrt(ρ) ≥ ε(J)/6,
    ρ ≤32J²/(c−6J)² when 0<J<c/6.

The first inequality drops nonnegative matter energy, so is conservative. The second uses the disjoint variational energy and the static defect lower bound. Thus this spatially addressed local proposal yields small but strictly nonzero defect density at finite J, unlike the intensive globally chosen labels. Neither rank dynamics establishes already emergent physical distances: the local cyclic label ordering here is explicitly supplied. This is an important falsifier for attempts to identify all globally-addressed moves with physical nearest-neighbor dynamics.

## 6. A single actual rank defect has exact energy and matter-dressed mobility

For **every** d=1 assignment, exactly one singleton label occurs twice and all other used labels occur once; every opposite pair is distinct (two shared labels would require d≥2). The port graph is consequently a P4 and isolated dimers. The exact matter excitation cost relative to d=0 is

    δ=2−sqrt(2).

It is independent of the unused label and the distance between duplicated records. It is a defect energy, not an observed particle mass. Write s_i,a_i for symmetric/antisymmetric dimer orbitals, and v=(e_i−e_j)/sqrt(2) for the two duplicated slots. In the relevant difference sector the one-particle parent is [[1,1],[1,3]] in the (s_v,a_v) basis. Its lower eigenmode is rotated by θ=π/8. The conditional half-filled Slater ground is

    |Φ_v>=cos θ |Φ_0>−sin θ a_v†s_v |Φ_0>.

With a consistent phase choice the exact overlap of two duplicate-slot ground states is cos²θ+sin²θ |v·v'|². A vacancy recolor preserving the duplicated pair has overlap 1; moving one member of that pair to a different slot has overlap 1−3(2−sqrt(2))/16; nucleation/annihilation overlap is cosθ. Thus a common bare label recolor acquires different dressed mobility for vacancy and duplicate motion without supplying distinct hopping coefficients. All 6,480 N6 d=1 configurations and distinct duplicate-slot pair overlaps are directly tested. This is transport in address space with supplied label kinematics, not yet a measured relativistic mass dispersion.

## 7. Virtual defects generate the actual reversible swap schedule

Inside the d=0 rank vacuum, one recolor is forbidden as a vacuum-to-vacuum transition. At finite N perturbatively remove the d>0 sectors and excited matter states. The vacuum matter state |Φ_0> is common to every injective assignment. A single d=1 intermediate has the exact CAR resolvent on the two affected dimers

    R1=<Φ_0|H_d^(-1)|Φ_0>
       =cos²θ/(2−sqrt(2))+sin²θ/(2+sqrt(2))=3/2,
    R2=<Φ_0|H_d^(-2)|Φ_0>=5/2.

Both are verified directly with rational matrices on the full two-fermion space of four ports (dimension6), not just the projected conditional ground band. Let t=J/N and remove the constant diagonal kinetic term. PVP=0 for the entire vacuum subspace.

- Swap two label slots belonging to **different** triples. Exactly two minimal two-recolor histories exist, either order. They transit d=1 and give the leading full-Fock matrix element −2t²R1=−3t².
- Swap slots belonging to the **same** triple. Two-recolor paths are forbidden by within-triple distinctness. Exactly 2(N−3) three-recolor histories exist: use external temporary label c, replace original a→c, then b→a, then temporary c→b, or reverse. Along both intermediates the duplicated slot pair and its matter Hamiltonian remain the same; the vacancy moves. This gives leading matrix element −2(N−3)t³R2=−5(N−3)t³.

The third-order formula has no folded PVP contribution because PVP=0. These are leading finite-N offdiagonal perturbative coefficients, not exact finite-J effective amplitudes or a uniform convergence theorem. Third-order diagonal and other permutation terms are not included. The two swap amplitudes show different perturbative orders from the same elementary recolor and real local fermionic interaction. All swap targets at N=6,9,12 are enumerated.

The cross-triple transpositions form the complete multipartite graph with triples as parts. They generate all reversible label permutations (the graph is connected), but the effective second-order clock slows with size: its base Laplacian eigenvalues are 0, N−3 (multiplicity 2N/3), N (multiplicity N/3−1). The leading effective interchange Hamiltonian gap is 3(J/N)²(N−3) by the established Aldous interchange process spectral-gap theorem, Caputo–Liggett–Richthammer, https://arxiv.org/abs/0906.1238 . This is a second-order result and tends to zero as 1/N at fixed J; fixed continuum physical time has not been derived.

## 8. Conditional connected sector and parallel context

The selected disjoint rank vacuum has symmetric dimer modes filled, antisymmetric empty. Along any supplied connected bounded-degree graph of dimers, add unit positive exchange (a_i†−a_j†)(a_i−a_j) on the empty antisymmetric orbitals. It annihilates every selected matter vacuum and therefore preserves the lower rank bound while providing exact connected particle propagation with energies 2+λ_G. A positive hole version on the symmetric occupied orbitals also annihilates the vacuum. The cycle control verifies the exact spectrum; it is an optional extra interaction with supplied connectivity, not a derivation of native extended space. One could tensor the earlier fixed-kinetic 3D Heawood graph selector and derive joint ground bounds by positivity, but the graph substrate and its local metric still require an autonomous parent.

Reviewed parallel master through ab7971b0 (Life 0.216 render), ee5be638 and ba837db3 (band-slope/clock replay tolerance), and c29ad8c1 (self-selected rank/flux, quantum clock force and mass/proton falsifiers). The present result extends the actual rank packet by adding arbitrary incomplete overlapping triple assignments, reversible recolors, fixed-positive kinetic ordering, and exact matter-dressed virtual transpositions. It is a distinct mechanism from other mass-chain and exchange clocks. The remaining targets are to derive the primitive triple address rule and physical label locality, obtain autonomous connected three-dimensional propagation rather than supplied transport, test whether the d=1 defect develops relativistic spectral poles and universal gravitational coupling, and control the effective exchange series uniformly as storage grows.

No arbitrary higher-body loop projector, complete-cell requirement, prescribed rank, hardware claim, or experimentally verified particle mass is used. All microscopic Hamiltonian and label definitions, global half filling, degree-three cycle grouping and kinetic normalization are specified modelling choices.
