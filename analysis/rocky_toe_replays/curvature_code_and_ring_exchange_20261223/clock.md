# Induced native magnetic constraints from massive charged oscillator ring exchange

Continuation of the coherent carrier orientation-memory graph in the previous packet (native causal transport and helicity locality 6898190, dbc7fb6). That graph has 139,944 internal nodes and 391,608 undirected arcs per triangular period cell and one quadratic scalar acoustic history band. A direct graph gauge field would have 251,665 quotient cycle directions without magnetic face constraints. This pass constructs a local contraction/ring basis on the actual graph and an induced magnetic energy that automatically sums all native closed hopping paths, rather than choosing a list of Wilson plaquette rewards. Massive matter oscillator and electric gauge kinetics remain supplied; no nonperturbative interacting compact Coulomb proof.

## 1. Exact contraction of native orientation/carrier graph

Reconstruct all 19,992 live orientation/pointer states, the 31,500 forward pointer exchanges and 24,444 undirected orientation-only flips. The orientation-only giant has 19,488 states; remaining 504 isolated. On each physical carrier type, orientation edges do not move the carrier. Contract a spanning tree of the giant at that type (19,487 edges, BFS radius ≤27), leaving the isolated nodes. The same contraction translates over all physical cells. The pointer-arc census is exact:

| geometry endpoints | native forward pointer arcs |
|---|---:|
| giant to/from giant (GG) |29,904|
| giant to/from isolated (GI)|1,176|
| isolated to/from isolated (II)|420|

Crucially EVERY isolated geometry state has at least one direct pointer arc to the giant. Counting degree pairs (number of giant neighbors, number of isolated neighbors): (3,0):84, (3,1):84, (1,3):84,(2,2):168,(3,2):84. Choose one such attachment for each isolated carrier node (one pointer arc, possibly physical hop), giving 504*7=3528 tree attachments per cell. Every original graph node now has an anchor in the giant at some physical site. The remaining graph contains all ordinary native triangular links: for each unordered physical edge choose one GG representative pointer swap on one direction/type (previous all-21 holonomy census). Thus retain exactly 21 representative spatial hops per cell after contracting trees and attachments.

The entire internal cycle surplus decomposes as follows:
- Non-tree orientation edges: 7(24444−19487)=34,699, all loops at fixed physical carrier position.
- GG spectator pointer arcs (five data types unaffected at endpoints): 149,520 self-loops at physical anchors.
- GG moving pointer arcs beyond 21 spatial representatives: 59,787 parallel-edge loops.
- Remaining isolated attachments/redundant pointer arcs: 7*(1176+420)−3528=7644.

Total 251,650 extra cycles; plus the triangular quotient graph cycle dimension 21−7+1=15 gives the old **251,665** exactly. Each surplus edge defines a zero-displacement closed loop with its return along tree/attachment paths and ordinary triangular spatial representatives. At a GG spectator it is one arc plus orientation return; for any isolated-to-isolated case the anchor displacement is a path of at most three native spatial steps (one attachment at each end and the original arc). A representative spatial step at anchor can be made by an orientation path ≤27, native arc, reverse orientation path ≤27, total ≤55. Thus these ring words have lengths bounded by 2*(27+1)+1+3*55=222, independently of cover size. The orientation-only tree chords have length≤55. Add the 14 actual triangular face cycles of the periodic physical triangulation, each using the representative spatial paths (length ≤165). After tree collapse, each surplus cycle relation contains its own surplus edge exactly once and otherwise only retained native edges. Elementary elimination yields precisely the native triangular torus cohomology, H1 rank2. Face relations are independent except standard triangular face relation; no residual internal graph-cycle parasitics.

### How many of these cycles are actually short?

Exact BFS of orientation-only shortest paths for every GG arc's endpoints, cutoff eight flips:

| shortest orientation-return length | GG pointer arcs | corresponding spectator closed rings |
|---|---:|---:|
|4|3864|19320 five-step rings|
|6|2184|10920 seven-step rings|
|8|5712|28560 nine-step rings|
|>8|18144|not counted at this cutoff|

The 58,800 rings through order9 are linearly independent as loop constraints modulo orientation-only chains, because each uses its own unique spectator pointer arc and otherwise only orientation edges. This is a rigorous rank lower bound for naturally short magnetic rings, not an assumption that they exhaust all needed 251,650 surplus relations. The longer bound comes from graph contraction paths.

For 3D stack the entire orientation/carrier graph with vertical nearest-neighbor edges (period product with line). Add all vertical squares across its 2D edges. Contracted vertical-square relations identify vertical edges at attached orientation nodes with core edges and leave ordinary triangular lattice×line; the 3D quotient H1 rank3. Per cell: 139944 vertices, 531552 directed-positive undirected edges. The 2D loop relations plus vertical squares remove every independent surplus edge cycle except three spatial periods. This constructive face completion uses finite physical range and a finite motif, but its large loops are not elementary native faces. The oscillator model below makes ALL these rings appear from a common hopping interaction: no selection of this face subset is required in the physical energy.

## 2. Induced magnetic energy: all attractive closed walks from one charged oscillator

On the periodic orientation/carrier graph put massive complex charged harmonic oscillators with gauge-covariant Hermitian stiffness K(A)=μ²[I−x A_graph(A)], where A_graph(A) is nearest-edge Hermitian adjacency with unit modulus U(1) parallel transport on each edge, x>0 and x*dmax<1. Choose ordinary quadratic charged canonical oscillator kinetic term, with gauge links held static in the matter vacuum computation. A complex oscillator contributes two real zero-point modes, giving matter ground energy E_0=Tr sqrt(K) in the normalization used here. Up to constant,

    E_0(A)=−μ Σ_(l≥1) a_l x^l Tr A_graph(A)^l,
    a_l=[binom(2l,l)/4^l]/(2l−1)>0.

Every rooted closed graph walk contributes its flux phase. Reverse-walk conjugates produce cosines with NEGATIVE coefficients in energy, all same sign even for odd loops. Thus each loop term favors zero flux; second derivatives at flat are positive sums of circulation squares:

    δ²E_0[α]= μ Σ_l a_l x^l Σ_(rooted closed walks w, length l)
                         (Σ_(e in w) sign_e α_e)^2.

This is an exact convergent virtual ring-exchange expansion, not isolated perturbation to one chosen hexagon. It uses massive reciprocal charged matter on the actual fluctuating carrier graph; arbitrary chosen face projectors are unnecessary. All the loop relations in section 1 have nonzero coefficient (unless the loop circulation is identically zero, which the retained basis excludes). Distinct surplus-edge loops contain their own unique extra arc, so choose this finite basis as a lower comparison to the full positive sum. A simple ℓ-cycle yields exact leading Wilson coefficient −2 μ ℓ a_ℓ x^ℓ cosΦ and leading flux stiffness +2 μ ℓ a_ℓ x^ℓ. Non-simple relation words also occur and have at least the two reverse walks if circulation nonzero. Standard gauge-covariance under vertex phases follows because Wilson loops are closed; if the links are quantum electric rotors, the corresponding coupled matter hopping operates jointly on charge and link phases and respects Gauss constraints. The integrated expression itself is static zero-point energy; Born–Oppenheimer corrections to electric kinetics and actual reciprocal many-body spectrum are not computed.

The positivity proof is special to massive supplied bosonic oscillators and positive stiffness. It does not claim generic fermion effective actions produce every Wilson term with this sign. A relevant broader induced-action context is heavy bosonic matter inducing plaquette actions; the sqrt vacuum expansion here is derived directly. No native selection of oscillator species or mass is claimed.

### Numerical controls and stiffness hierarchy

The actual graph maximum degree is 10; after vertical stacking it is 12. Choose x=1/24, so K positive, oscillator gap≥μ/√2. Ring stiffness on a pure ℓ-site chain with periodic flux Φ evaluated two ways: (i) mode sum E_0=μ Σ_j sqrt(1−2x cos((2πj+Φ)/ℓ)), differentiated twice; (ii) closed walk counting by binomial coefficient with winding count w≠0 in the above positive Taylor expansion. Agreement in numerical absolute error; for tiny stiffness values the direct derivative has severe cancellation and the positive expansion is the useful evaluation. Exact leading term and positive full sums (μ=1):

| loop length | log10 leading stiffness | full ring stiffness (positive sum) |
|---|---:|---:|
|3|−4.5666|2.72328e−5|
|4|−6.0260|9.47082e−7|
|5|−7.4642|3.45876e−8|
|7|−10.3082|4.97095e−11|
|9|−13.1288|7.53878e−14|
|14|−20.1327|7.53678e−21|
|21|−29.8862|1.34556e−30|
|55|−77.0274|1.03142e−77|
|222|−307.8279|~2.18e−308 (floating subnormal; analytic lower >0)|

These isolated-cycle coefficients are controls, not the exact full graph stiffness: additional walks add positive contributions. Nevertheless the long-loop basis proof by itself yields an extremely weak uniform internal-gap estimate. One cannot infer physically reasonable photon speed or gap scales from positivity alone. Finding shorter local generators for the remaining cycle directions is a critical optimization.

A volume-independent magnetic Hessian operator norm bound holds. By Cauchy-Schwarz each loop circulation squared ≤ l Σ_{positions} α_e². Fixing any oriented edge at one walk position leaves at most dmax^(l−1) choices; accounting both orientations gives ≤2 l² dmax^(l−1)∑_e α_e² for the sum over rooted walks. Thus ||Kmag||≤(2 μ/dmax) Σ_l l² a_l (x dmax)^l. With y=x dmax, generating sum = y/(2√(1−y)) + y²/[4(1−y)^(3/2)]. At dmax=12,x=1/24 the upper bound is .08838835 μ. It is conservative and uniform.

## 3. Exactly two acoustic transverse canonical modes, conditional on electric term

Work on infinite physical cover or thermodynamic limit. Around zero magnetic flux, Hessian from all closed walks is exponentially local because x*dmax<1 (interaction range tail bounded by polynomial×(x*dmax)^distance). Every finite loop in the section 1 path basis has positive coefficient independent of cover size. Hence the full Hessian dominates a fixed constant-positive finite-range face-completion stiffness. Tree gauge and elimination of unique surplus-edge relation pairs gives native triangular-lattice×line cell complex modulo invertible finite Laurent-polynomial chain operations. In the quotient, exactly three harmonic one-forms come from spatial periods; at k≠0, one is pure longitudinal gradient, two have curl singular values comparable to |k|. All other non-gauge modes have positive optical gap at k=0. Thus the full induced Hessian lower-bounds the same two acoustic dispersions and all internal gaps (constants may be tiny).

For upper scaling: trial harmonic representatives at k=0 are constant physical vector potentials (link phase proportional to edge displacement) plus periodic exact-gauge corrections. Around small k, the loop circulations of continued Bloch trial vectors are O(|k| l²) on loops of length l, with convergent square-weighted series. Project away discrete gradients (Hessian annihilates them); among the three continued harmonic directions at least two independent transverse trial vectors retain finite norm near zero. This gives two Rayleigh upper bounds O(|k|²). Together Hessian has exactly two physical acoustic eigenvalues Θ(|k|²), not a huge internal zero sector. With independently supplied canonical electric energy U∑ E_l²/2 and Gauss law, frequencies satisfy ω²=U λ(Kmag) and exactly two transverse linear-frequency branches ω=Θ(|k|). This is a statement about the noncompact quadratic Maxwell expansion of an induced magnetic *interaction*, not the quadratic single-carrier history Hamiltonian. No claim of exact rotational metric/speed matching or Coulomb phase at fixed compact coupling.

Finite physical torus: charged matter winding paths can also produce a potential for global spatial Wilson loops (strict finite-size harmonic zero modes not exact). Minimum winding walk length grows at least k for refinement side k (unit graph edge displacements, physical periods of length≥k). Its total vacuum energy per vertex is bounded by μ Σ_(l≥k) a_l (x dmax)^l ≤ μ (x dmax)^k/(1−x dmax); Hessian tail bounded by polynomial k² times same exponential. Therefore these winding effects vanish uniformly under growing physical volume, consistent with restored thermodynamic harmonic sector. This is distinct from allowing monopoles or proving confinement/nonconfinement.

## Replay and scope

Standalone Node clock.js executed V8: exact projected live graph, pointer arc/attachment census, 29,904 native GG shortest orientation-return BFS up to8, cycle surplus identities, 18 isolated-ring stiffness comparisons, maximum degree and norm controls. Output JSON frozen. Analytic positivity, rank completion and acoustic comparison don't rely on floating derivative cancellation. No full-repo CI/hardware. Massive oscillator sector and electric term supplied, all closed walk interactions then generated by one uniform hopping law. Geometry is still a coherent internal-memory comparator rather than independent background fluctuations at each site. Interaction-induced ring stiffness positive and scale hierarchy derived, but no full dynamical charged gauge many-body theory, fundamental coupling/canonical structure, or TOE solved.

Primary induced-gauge literature context: [Kazakov and Migdal, Induced QCD at large N](https://arxiv.org/abs/hep-th/9206015); [Matsuura and Ohta, Graph zeta functions and Wilson loops in a Kazakov–Migdal model](https://academic.oup.com/ptep/article/2022/12/123B03/6815789); [Brandt, Lohmayer and Wettig, Induced QCD I: Theory](https://doi.org/10.1007/JHEP11(2016)087). Their Euclidean heavy-boson induced actions are established; our static zero-point square-root expansion and its exact application to the native dynamic carrier graph are distinct comparisons. No priority claim for induced gauge theory.
