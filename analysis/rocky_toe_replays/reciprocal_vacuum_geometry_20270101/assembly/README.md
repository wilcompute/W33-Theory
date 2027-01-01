# Local permutation assembly: thermodynamic connectivity without three-dimensional geometry

## Context and model

The preceding packet exchange_cayley_20270101/dimension established that a simultaneous Abelian deck translation has exponentially small massive-band Slater overlap as the number of sheets grows; a transposition of two entries of a single permutation matching instead changes exactly four incidence entries and has a dimension-uniform positive overlap. The present calculation takes that bounded-support escape to its full permutation-cover thermodynamic limit. It uses the same Heawood graph, massive filled-band comparator (mass 1 and hopping 1/2), and entirely removes the prior Abelian voltage-rank restriction. The earlier vacuum_selection_20270101 and reciprocal_cover_20270101 packets distinguish matter-selected finite projective-plane components from graph connectivity; this theorem explains the entropy cost of those components in the unrestricted cover ensemble.

Random lifts and their uniform connectivity are established results, e.g. [Amit–Linial, Random graph coverings I](https://www.cs.huji.ac.il/~nati/PAPERS/rlg_connectivity.pdf), [Silas, randomly generated subgroups and lifts](https://arxiv.org/abs/1607.01330), and [Bordenave–Collins, Ann. Math. 190 (2019)](https://annals.math.princeton.edu/2019/190-3/p03). Our statements concern **correlated, energy-weighted** lifts, not merely uniform independent permutations. We do not claim the strong extremal-eigenvalue theorem of Bordenave–Collins for the Gibbs law.

Fix a spanning tree of the Heawood graph and choose independent *coordinates* (not necessarily independent random variables) \(\pi_j\in S_N\), one for each of its 8 cotree edges. All tree matchings are identity. A state \(P=(\pi_1,\ldots,\pi_8)\) specifies a graph with 14N vertices, 21N edges, and bipartite incidence matrix B(P) of size 7N. The energy of the fully occupied negative massive band is

\[
 E_N(P)=-\operatorname{Tr}f(X),\quad X=B^TB,\quad f(x)=\sqrt{1+x/4}.
\]

We use labelled sheet coordinates and Gibbs weight \(\mu_{N,\beta}(P)=e^{-\beta E_N(P)}/Z_N(\beta)\), \(\beta\ge0\). A relabelled graph is counted according to its labelled coordinate multiplicity. Quotienting to one state per unlabelled cover would change the measure. Adding uniform tree-matchings instead of gauge-fixed matchings multiplies the partition function by the constant \((N!)^{13}\): relabel sheets at each base vertex with the root fixed to gauge-fix those thirteen edges. Consequently all gauge-invariant graph observables have the same distribution in the full 21-matching ensemble. This is useful for local neighborhood exposure.

## 1. Uniformly bounded energy for a genuinely bounded-support exchange

The previous dimension packet gave \(|\Delta E|\le1.5\) for a single physical transposition. Here the true Heawood cover girth and incidence constraints improve that to

\[
 |\Delta E|< C=9/250=0.036
\]

uniformly in N and every geometry, not only near the vacuum.

Two rows of B in the same source fiber have disjoint support; denote their difference v, and let u be the difference of their exchanged target columns (new minus old for the first row). Then

\[
 \Delta X=(v+u)u^T+u(v+u)^T,\qquad
 u\perp(v+u),\quad \|u\|^2=2,\quad \|v+u\|^2=4.
\]

The two nonzero eigenvalues are \(\pm\sqrt8\); hence \(\|\Delta X\|_*=4\sqrt2\). Every cover is cubic, bipartite, and has no 4-cycles (a simple 4-cycle in a cover would project to a nonbacktracking 4-step closed walk in the base, impossible). Thus \(\operatorname{Tr}X=21N\) and \(\operatorname{Tr}X^2=105N\) are constant. On the straight interpolation \(X_t=(1-t)X+tX'\), all eigenvalues remain in [0,9]. The exact trace derivative formula yields

\[
 \Delta E=-\int_0^1\operatorname{Tr}\big[(f'(X_t)-\ell(X_t))\Delta X\big]\,dt,
\]

since the integrated trace against any affine function \(\ell\) vanishes by the two moment identities. Set \(\ell(x)=119/1000-309x/50000\); exact rational bounds in the verifier certify \(\sup_{[0,9]}|f'-\ell|<63/10000\). Specifically, the residual is convex, so its maximum occurs at an endpoint; its lower tangent at \(x=17/5\) is bounded below by \(-1251/200000\). Bounds on derivative values follow from squared rational endpoints, checked without floating-point interval assumptions. The trace bound then gives \((63/10000)4\sqrt2<9/250\).

The energy is also exponentially quasi-local **for a switch**, despite being a whole-band spectral trace. Define

\[
 Y=(2X-9I)/9,\quad q=9/17,\quad
 f(X)=\sqrt{17/8}\sum_{k\ge0}{1/2\choose k}q^k Y^k.
\]

Both old and new Y have operator norm at most 1. The trace difference of the kth power is at most \(k\|\Delta Y\|_*\) by telescoping; \(\|\Delta Y\|_*=8\sqrt2/9\). Truncating at degree K therefore approximates a single-switch energy variation with uniform absolute error at most

\[
 \sqrt{17/8}(8\sqrt2/9)\,q^{K+1}\frac{(K+1)-Kq}{(1-q)^2}.
\]

The finite polynomial trace difference uses only closed walks of length at most 2K that touch changed edges, so it is determined by the corresponding finite-radius graph neighborhoods before and after the change. This gives a constructive uniformly controlled finite-neighborhood approximation to energy-dependent transition weights. It does not claim exact finite range at finite K.

## 2. Every finite-temperature extensive limit is locally an infinite tree

Let \(R_\beta=e^{\beta C}\). For any one matching and any set of already specified matching entries (in this or any other matching), the conditional probabilities of assigning two possible unexposed images of a fresh domain point differ by at most \(R_\beta\). Proof: exchange those two unmatched images by one physical transposition; this is a bijection of all remaining completions, preserves the specified entries, and changes each Boltzmann weight by at most \(R_\beta\). With L available images, each has conditional probability at most \(R_\beta/L\). The same holds for inverse matching queries.

Explore a full graph ball around a chosen root, exposing the matchings sequentially. While no collision has occurred, every fresh outgoing edge is a query of this kind; known edges are merely the edge already traversed to enter a vertex. Expose also the unused outgoing edges of radius-r vertices, so cycles among the boundary vertices are detected. For cubic graphs, at most \(M=3(2^{r+1}-1)\) fresh queries are needed, and at most M+1 previously seen vertices can cause a collision. For N>M, the union bound is

\[
 \Pr_\beta(B_r(v)\text{ not a tree}) \le \min\{1,R_\beta M(M+1)/(N-M)\}.
\]

This holds for each root, each finite beta, and each N. In particular r can grow as \((1/2-\epsilon)\log_2 N\), for fixed \(\epsilon>0\). The fraction of vertices failing this local test tends to zero in probability, by the same expectation bound and Markov's inequality. Neither the mass nor the exact attractive vacuum selection of the previous pass changes this conclusion at fixed beta.

Consequences:

* In the local weak thermodynamic limit the graph is the infinite 3-regular tree. Its radius-r ball contains \(1+3(2^r-1)\) vertices, not order \(r^3\).
* The empirical adjacency spectral measure converges in probability to the cubic Kesten–McKay measure because every fixed even closed-walk moment agrees on tree neighborhoods and the spectrum is bounded by 3. The limiting density is \(3\sqrt{8-x^2}/[2\pi(9-x^2)]\) on \([-2\sqrt2,2\sqrt2]\), zero outside. The normalized random-walk spectral radius there is \(2\sqrt2/3<1\), giving return probability bounded by \((2\sqrt2/3)^{2t}\) at even times \(2t\). This is not a finite-dimensional Euclidean acoustic limit; no assertion about finite-N extremal nontrivial eigenvalues follows from the weak limit.
* The energy per sheet under the Gibbs law tends in probability and mean to

\[
 e_{\mathrm{tree}}=-7\int\sqrt{1+x^2/4}\,d\mu_{\mathrm{KM}}(x)
                 =-9.119620001387144\ldots
\]

independent of beta. The isolated base energy is \(e_H=-\sqrt{13/4}-6\sqrt{3/2}=-9.151244866081528\ldots\), which is lower by \(0.0316248646943853\ldots\).
* After subtracting the leading combinatorial entropy, \(F_N(\beta)=\log Z_N(\beta)-8\log(N!)\) satisfies \(F_N(\beta)/N\to-\beta e_{\rm tree}\). Indeed \(F'_N/N=-\mathbb E_\beta E_N/N\) converges at each beta, is uniformly bounded on compact beta intervals by the degree bound, and \(F_N(0)=0\). Thus there is no finite-beta thermodynamic matter-energy transition in this annealed normalized free-energy limit. The limit beta→∞ after N→∞ does not reproduce the finite-N zero-temperature matter vacuum, because the two limits need not commute.

The tree energy number is not based on quadrature: the verifier computes exact integer radial walk moments (first even moments 1,3,15,87,543,3543...), uses 80 rational terms of the uniform binomial expansion above, and bounds the tail geometrically. The final energy interval has width <1.84×10^-21 before floating-point rounding, with outward decimal enclosure [-9.119620001387144,-9.119620001387143]. The positive tree/base cost is thus rigorously certified.

## 3. Exact insertion law and connectivity at ALL finite temperatures

A stronger finite-size statement is available. Each permutation on N+1 letters decomposes uniquely into a permutation on N letters plus a slot \(a\in\{1,\dots,N+1\}\). If \(a=N+1\), the new label is fixed. Otherwise insert it immediately after a in the old cycle, setting \(\pi'(a)=N+1\), \(\pi'(N+1)=\pi(a)\). Do this independently for the 8 cotree coordinates. This is a bijection, and physically adds an isolated Heawood cell followed by *at most eight* elementary two-bond switches.

Choose the old graph from the Gibbs law and independent uniform insertion slots. For each fixed K the 8 randomly selected old matching edges have disjoint tree neighborhoods of radius 2K with probability tending to one: each edge source is uniform in its fiber, the preceding local theorem bounds a non-tree ball, and the chance that another uniform source falls within a fixed distance of the previously chosen endpoints is O(2^{4K}/N) by the deterministic cubic ball-size bound. Slots selecting the new label itself have total probability O(1/N).

On this event, delete the selected old edges and use the two halves of each to attach the old tree branches to the corresponding endpoints of the newly added cell. The new cell retains precisely the base spanning tree internally. Hence all radius-K neighborhoods potentially affected by the swaps or the new vertices are trees, before and after insertion, with the same cubic rooted moments at all old vertices. Outside that bounded union the local moments are unchanged. For any polynomial of degree at most K in \(X=B^TB\), the trace increment is therefore exactly seven times its root moment on the cubic tree. The verifier checks these integer identities for K=2,3,4 on 512-, 4096-, 32768-sheet graphs, by enumerating local walks at every affected line root and no approximate diagonalization. The selected-slot controls are conditional certificates, not sampled probabilities.

For the actual f, uniform switch-tail bounds from Section 1 and the bounded contribution of the added cell let K tend to infinity after N. Thus

\[
 E_{N+1}(P')-E_N(P)\ \longrightarrow\ e_{\rm tree}
 \quad\text{in probability},\qquad
 |\Delta E_{\rm insert}-e_H|\le 8C.
\]

Exactly by the insertion bijection,

\[
 \frac{Z_{N+1}}{(N+1)^8 Z_N}
   =\mathbb E_{\mu_{N,\beta},\,a}\exp[-\beta(E_{N+1}-E_N)]
   \longrightarrow e^{-\beta e_{\rm tree}}.
\]

Dominated convergence follows from the dimension-uniform bound on the insertion energy. This establishes the first difference \(F_{N+1}-F_N\to-\beta e_{\rm tree}\), not merely the extensive limit.

Connectivity is equivalent to transitivity of the 8 cotree permutations. For a specified proper sheet subset S of size s, preservation by all 8 is exactly the event that all graph edges respect its division. The energy is additive across such a splitting. Therefore

\[
 \Pr(S\ {\rm invariant})=\frac{Z_s Z_{N-s}}{Z_N}.
\]

For s=1 this is \(N^{-8}\exp[-\beta e_H+F_{N-1}-F_N]\sim N^{-8}\exp[\beta(e_{\rm tree}-e_H)]\). The union over N singleton subsets gives the leading disconnect probability. To certify that no larger component sizes contribute at this order, condition on all other permutations. In a given matching, the event of preserving S can be mapped bijectively onto the event that its image is any specified s-set by at most s transpositions. The total weight for each image set is at least \(R_\beta^{-s}\) times the weight for image S. Thus preservation probability is at most \(R_\beta^s/\binom Ns\). This bound survives conditioning on any of the other matching-preservation events, so an elementary union bound gives

\[
 \Pr(\exists\ {\rm invariant}\ S,\ |S|=s)
 \le R_\beta^{8s}\binom Ns^{-7}.
\]

For fixed beta choose small \(\delta>0\) so \(R_\beta^8\delta^7<1\). For \(2\le s\le \sqrt N\), using the exact binomial for s=2 and \(\binom Ns\ge(N/s)^s\) for s>=3 makes the sum \(o(N^{-7})\). For \(\sqrt N<s\le\delta N\), the bound is exponentially small in \(\sqrt N\). For \(\delta N<s\le N/2\), use the exact additive partition formula: the bound is \(\binom Ns^{-7}\exp(F_s+F_{N-s}-F_N)\), and the exponent from the F terms is uniformly \(o(N)\) by the already proven extensive limit. This final region is exponentially small in N. The Bonferroni correction for multiple singleton events is negligible since their sum of pair-event probabilities is bounded by the sum for invariant two-sets.

Consequently

\[
 \boxed{\Pr_\beta(P\ {\rm disconnected})\sim
       N^{-7}\exp[\beta(e_{\rm tree}-e_H)]}
\]

at **every fixed finite beta**, including arbitrarily strong but fixed thermal preference for the isolated Heawood matter vacuum. The exponent -7 comes from the 8-dimensional graph cycle space, not the coordination number or a fitted dimensional law. The prefactor is exactly the known difference between the limiting tree insertion energy and the isolated sheet energy. At beta=0 the formula specializes to the usual uniform random-lift connectivity asymptotic. It does not apply to arbitrary beta increasing with N. Full connectedness and a non-Euclidean local limit coexist.

## 4. Autonomous positive switch parent, and limitations

One can implement this distribution without externally scheduling swaps, in a supplied geometry-coordinate Hilbert space: for each pair P,Q related by a single physical transposition, put the positive rank-one term

\[
 h_{PQ}=\frac{(\sqrt{w_Q}|P\rangle-\sqrt{w_P}|Q\rangle)
                 (\sqrt{w_Q}\langle P|-\sqrt{w_P}\langle Q|)}
                {w_P+w_Q},\qquad w_P=e^{-\beta E_N(P)}.
\]

The sum is a static Rokhsar–Kivelson (detailed-balance) parent. Its exact ground state is the normalized positive amplitude \(\sum_P\sqrt{w_P}|P\rangle\); uniqueness follows from the connected transposition Cayley graph on the 8 permutations and all weights being positive. Matrix elements only depend on the switch energy difference, so the explicit local polynomial approximation above constructs rates with uniform finite-neighborhood accuracy. The elementary moves each rewire four incidence entries; the full interaction schedule still supplies all pairs eligible for rewiring, a growing set of potential neighbors. The parent requires the detailed-balance weighting and an effective energy after integrating out the matter band. It is not an exact local fermion-plus-geometry Hamiltonian, does not demonstrate a size-independent relaxation gap, and is not a derivation of temperature from exchange. Large-N ground geometry in this particular construction is connected, but it does not give a 3D spacetime continuum. The result is a sharp criterion for future geometry models: additional constraints or an N-dependent scale are necessary to preserve a finite density of local short circulation loops.

## Replay and verification

Run python annealed.py. It writes annealed.json with exact rational interval checks, 14 full filled-band controls through N=128 (1792 physical graph vertices), 256 exhaustive two-sheet configurations, uniform polynomial-tail checks at 5 truncation orders for every sampled switch, and exact integer local insertion traces through N=32768 (458752 physical graph vertices). The finite samples are not used as proof of any large-N theorem; the above estimates imply the limit. The only third-party dependency is NumPy. No hardware or repository-wide CI result is claimed.

At N=32768 and polynomial degree 4, only 248 old line-root neighborhoods and 255 new ones enter the local trace difference, yielding [7,21,105,609,3801] exactly, despite the extensive graph. This is a computational demonstration of the local insertion mechanism underlying the thermodynamic theorem.

## 5. A model-independent interacting-matter obstruction

The local tree exposure proof is independent of the free spectral formula. Let H(P) be any finite-dimensional quantum matter Hamiltonian on the same physical registers for each geometry, including noncommuting interactions, with

\[
 \|H(P)-H(Q)\|\le C_{\rm int}
\]

for every one-matching physical transposition P→Q, uniformly in N. For example, changing only O(1) bounded edge interactions gives this by the triangle inequality even if the terms do not commute. At finite temperature, define the annealed geometry weight by the actual quantum trace \(w(P)=\operatorname{Tr}e^{-\beta H(P)}\). Eigenvalue min-max implies \(e^{-\beta C_{\rm int}}\le w(P)/w(Q)\le e^{\beta C_{\rm int}}\). There is no use of operator monotonicity of the exponential. The same conditional image-exposure proof applies verbatim. Thus **even interacting thermal quantum matter with uniformly bounded physical switch cost cannot by itself force a fixed-radius lattice density to survive against the entropy of all labelled permutation matchings** at fixed finite beta.

If beta is allowed to depend on N, the proof still makes every fixed local radius tree-like whenever \(\exp(\beta_N C_{\rm int})/N\to0\). In particular, thermal feedback satisfying \(\beta_N C_{\rm int}\le(1-\epsilon)\log N\) cannot retain a nonzero local loop density. The logarithmic threshold is a necessary condition for this route, not sufficient; eligibility restrictions, nonuniform prior measures or a different microscopic geometry configuration space may circumvent it. The exact free energy and connectivity prefactor of Section 3 require the specific filled-band additive comparator and are not claimed for general interacting H.

## 6. Bare quantum switch kinetic: a second rigorous comparator

The RK parent is not the only regime that selects highly connected geometry. Consider the actual uniform-amplitude quantum hopping on all cotree-coordinate swaps rather than detailed-balance weights,

\[
 L=\sum_{j=1}^{8}\sum_{a<b}(I-T_{j,ab}),\qquad
 H_{\rm bare}=J L+\operatorname{diag}(E_N(P)).
\]

This is a graph-sector Hamiltonian after the static comparator energy is inserted; it does not contain matter excited states or geometry dressing overlaps. The kinetic L is the product interchange generator on eight complete graphs. Its unique zero ground is the uniform amplitude u. By the interchange spectral-gap theorem, [Caputo–Liggett–Richthammer, arXiv:0906.1238](https://arxiv.org/abs/0906.1238), the gap of each complete-graph generator with unit rate per edge is N (the same as its one-particle Laplacian), and the product has this same gap.

The isolated Heawood cover is an exact global energy minimum \(N e_H\) in this family. To verify without using any earlier claim, interpolate f at x=2 with multiplicity two and x=9 with multiplicity one by a quadratic p. Its Hermite remainder on [0,9] has sign

\[
 f(x)-p(x)=\tfrac16 f'''(\xi)(x-2)^2(x-9)\le0
\]

because \(f'''>0\), and at the interpolation points equality holds. The moments \(\operatorname{Tr}(1,X,X^2)\) are exactly fixed across covers, and the isolated Heawood spectrum lies at the interpolation points. Hence \(\operatorname{Tr}f(X)\le\operatorname{Tr}p(X)=-Ne_H\).

Let \(\sigma_N=\sqrt{\operatorname{Var}_{\rm uniform}E_N}=o(N)\) from the already proved tree energy convergence at beta=0 and boundedness of \(E_N/N\). Write \(\psi\) for a normalized ground state and Q for the projection orthogonal to u. The variational upper bound on the ground energy is \(E_u=\mathbb E_{\rm uniform}E_N=N(e_{\rm tree}+o(1))\). On Q, \(QHQ\ge N(J+e_H)Q\). If

\[
 J>e_{\rm tree}-e_H=0.0316248646943853\ldots,
\]

the Q-block is separated from the actual ground energy by at least \(N(J+e_H-e_{\rm tree}+o(1))>0\). Its projected eigenvector equation gives

\[
 \|Q\psi\|\le
 \frac{\sigma_N}{N(J+e_H)-E_u}\longrightarrow0 .
\]

We have therefore established full connectivity with probability tending to one and the same infinite-tree local weak limit in this **bare quantum ground state** for the specified unnormalized kinetic coupling regime; there is no supplied RK detailed balance in this comparator. The threshold is sufficient, not proven necessary. Crucially, the number of eligible swaps scales as \(N^2\), and J here is fixed per eligible pair. This is not an intensive fixed-rate-per-physical-site regime (which would use J/N and is not settled by this spectral argument). The individual updates remain bounded support, but the degree of eligibility itself grows. Nor does the result transfer automatically to the full matter-dressed kinetic Hamiltonian, whose overlap and extra excited-sector effects require a separate proof.

The additional standalone verifier switch_parent.py constructs the entire 256-dimensional two-sheet geometry Hamiltonian with 1024 undirected swaps. It verifies exact prescribed Gibbs amplitudes numerically for six beta controls with residual below 6×10^-16, and the bare Hamiltonian's perturbative overlap inequality at seven J values. At J=.04 the bare ground's uniform probability fidelity is .99721368, versus the lower-bound certificate .98257798. Finite N=2 results are controls, not a proof of a macroscopic gap. Run python switch_parent.py after annealed.py; both need only NumPy.
