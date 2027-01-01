# Continuous SU(2) electric tower selected by local equal-chord parents; magnetic relay and weak-field scaling

This extends the prior equal-chord axis/AKLT link work (Life 0.191 onward), including the exact independent-endpoint obstruction of the raw finite-record fundamental link. It uses standard Peter–Weyl and matrix-product-state constructions ([Perez-Garcia et al., MPS representations](https://arxiv.org/abs/quant-ph/0608197)), finite SU(2) Hamiltonian electric basis [Phys. Rev. D 109, 074501](https://doi.org/10.1103/PhysRevD.109.074501), and [quantum-link formulation](https://arxiv.org/abs/hep-lat/9609042). Our new results are the uniform-in-cutoff positive native-record parent, exact local gauge-invariant fourth-order magnetic relay, and their controlled finite-cutoff weak-field comparison. These are not continuum QCD, a derivation of the electroweak group, or a determination of a physical coupling.

## 1. All Peter–Weyl sectors at once in the actual axis records

The previous equal-cost double-triangle comparison gives a pure SU2 factor i sigma·a for a uniform axis a in S². Group product of q factors has central density f_q relative to Haar with

    ||f_q−1||∞ ≤ δ_q = (1−2^(2−q)) ζ(q−2)−1, q>3.

For spin cutoff J use the normalized matrix functions sqrt(d_j) D^j_ab(U), d_j=2j+1, with j=0,1/2,...,J. Pull these functions back along the actual q-axis product. Their Gram matrix G_q satisfies (1−δ_q)I≤G_q≤(1+δ_q)I, uniformly in J, since their Haar norms are orthonormal. Each function on individual axes is a polynomial of degree at most 2J, so the raw site cutoff l≤2J suffices; the exact subspace can be selected by a supplied positive local onsite projector. The q-axis map is injective whenever the product measure has full support (already true with two axes); q≥5 makes it nearly isometric. Its polar decomposition is W_q S, S=G_q^(1/2), with W_q an isometry. A first local parent term I−W_q W_q† selects this complete block register, dimension D=Σ_j d_j², without needing a microscopic matching-occupancy assumption.

Now use B blocks, q axes/block. In the abstract register basis per block |j,a,b>, the normalized unfiltered B-block product map is the direct sum over j of the state with fixed free left/right a,b and normalized maximally entangled bonds between the intermediate matrix indices; all site j labels match. Its kernel parent is commuting: local adjacent pair constraints enforce label matching and a maximally entangled bond of the common label, acting on disjoint virtual halves once labels agree. The product identities for the actual group matrix functions show that the raw B-block product subspace is exactly the tensor-local invertible filter S^⊗B of this matched-dimer space (followed by W_q on each block). The factor d_j^(-(B−1)/2) comes from the normalized functions; no sector rescaling ambiguity is needed for its image.

Define a positive parent H=Σ_i(I−P_i,i+1), with P onto the filtered two-block image, and add block complements in the actual raw axis Hilbert space. This parent has local support at most 2q axis sites (q fixed, independent of J or total length). The common ground space is exactly the filtered B-block image: invertible local S transforms intersections of all local support subspaces into the corresponding commuting dimer intersections. Ground dimension is D, including every representation through J. Block-complement sectors remain invariant, and any defect costs at least one unit. This is an autonomous spectral selection of the entire link tower, not a demanded instantaneous group-function compression.

### Quantitative uniform spectral gap

Set r=(1+δ)/(1−δ). A k-block filter has condition number ≤r^(k/2). Rescale this positive filter by the midpoint of its extremal eigenvalues. If the rescaled filter is I+E, ||E||≤e, then any normalized vector in the filtered subspace differs from its projection to the original subspace by at most e/(1−e). Equal-dimensional subspace projector distance therefore obeys

    ||P_filtered,k−P_fixed,k|| ≤ b_k = (r^(k/2)−1)/2.

For adjacent ground projectors their unfiltered product equals the unfiltered three-block common projector. The filtered common projector is the actual three-block product image. Triangle inequality gives

    ||P_i P_(i+1)−P_(i,i+1,i+2)|| ≤ c = 2 b_2 + b_3.

This is the largest nontrivial cosine of principal angles; complementary projectors have the same nontrivial cosines. For H_i=I−P_i, the elementary two-projector principal-angle decomposition gives {H_i,H_(i+1)}≥−c(H_i+H_(i+1)). Nonadjacent terms commute, yielding H²≥(1−2c)H. Thus the exact parent has a length- and **cutoff-uniform** nonzero gap ≥1−2c. At q=5 it is at least .6131946197; q=8 gives .9898526354. This proof does not require an asymptotic finite-size gap fit, nor does it claim that the 2q-site projectors are simple pair exchanges. Within a fixed finite-dimensional onsite cutoff they are concrete supplied positive interactions local in the axis block metric.

` tower.py` computes actual Gram matrices by exact-degree group quadrature: product polynomials of degree≤4J, so only spins≤2J in f_q contribute, and finite Chebyshev U, Legendre and azimuth nodes integrate those products. It constructs filtered two/three-block images and exact overlap-angle numerical residuals. D=5,14,30, q=5,8: intersection dimensions exactly D by numerical rank, common projector image residual <2e−15; minimum computed three-block gap .995860622 (q5) and .999847522 (q8). Exact uniform bounds are analytic; Gram/angle finite checks are floating-point.

## 2. Electric form, exact endpoint group and local alternatives

Global exact SU2×SU2 endpoint translations are obtained by orthonormalizing the full raw product image. They preserve the selected band. At any finite length they need not be independently endpoint-local (indeed the earlier fundamental case has a rigorous no-go). The alternate deprojected construction retains at a site explicit direct-sum spin correlators ⊕_j V_j⊗V_j*: label matching and bond-singlet projectors commute, with exact gap1 and free physical left/right endpoint spinors of any j. It is the unfiltered dimer parent above, and maps to the native raw band by the local filtered tensor isometry/projection. This adds explicit reference DOFs relative to the original individual pure axes. Exact local electric operator (4/m)Σ_i j_i(j_i+1) on m such sites preserves every selected band and gives the correct S³ Laplacian eigenvalues 4j(j+1). Independent vertex actions and the earlier two-comparison Gauss penalty I−T₂ are local, gap≥8/9 uniformly in J, and mutually commute across vertices.

The raw native electric operator is still (3/(2M))Σ_i L_i², M total axes, with induced form bounds from the earlier equal-chord conditional-density derivation:

    (1−δ_(M−1)) E_Haar ≤ E_raw ≤ (1+δ_(M−1)) E_Haar,
    (1−δ_M)||ψ||²_Haar ≤ ||ψ||²_raw ≤ (1+δ_M)||ψ||²_Haar.

These hold uniformly for every cutoff. Its compression has relative spectral bounds by min–max, but raw rotor need not preserve the selected image. Our new parent permits a finite penalty interpretation at any fixed cutoff: on l≤2J, raw rotor norm ≤(3/2)(2J)(2J+1). For a bounded additional perturbation V (including a finite-volume magnetic term) and parent gap Δ, low eigenvalue errors from ideal compression are bounded by ||V||²/(Δ−2||V||) when Δ>2||V||, by the block Schur complement. The penalty must grow sufficiently with J if one uses this bound; it is not a fixed-penalty ultraviolet theorem. In the reference-resolved architecture the electric label term preserves the selected band exactly.

## 3. Genuinely local magnetic dynamics on a square via endpoint relays

The previous long-link AKLT model would require 4m single-axis occupation changes to create a fundamental plaquette loop. Instead use a single split link: left and right endpoint registers each carry ⊕_j V_j independently, and a supplied local link energy J0 enforces matching labels (do not project it away). At a degree-two vertex, the two endpoints have a singlet exactly when their spins coincide, and that singlet is unique. The full local Hilbert has additional non-singlet sectors. Give them the same exact Gauss penalty I−T2, and define a vertex operator supported solely on the local invariant singlets: it shifts the common label k=2j by ±1, annihilating other vertex sectors. Hence this operation exactly commutes with the vertex gauge actions, and the link penalty also does. **Gauss law stays exact at every intermediate step**, including those violating virtual link-label matching.

On a square the entire Gauss-invariant ambient space consists of N^4 vertex labels x=(k1,...,k4), N=2J+1; H0=J0*# unequal adjacent labels. The zero band is uniform x=(k,k,k,k), which is precisely the one-plaquette electric tower. A local mixer −hΣ_v(S_v+S_v†) changes just one vertex. No shorter transition between distinct uniform labels exists than four local moves. For a uniform k→k+1, all 24 shortest histories contribute. First and third intermediate mismatch costs are 2J0. If first two vertices are adjacent the middle cost is 2J0 (16 histories); if opposite it is 4J0 (8 histories). Thus

    t_W=−h⁴/J0³ [16/8+8/16] = −(5/2)h⁴/J0³.

The Wilson half-trace on the exact continuous group one-plaquette character basis has matrix element 1/2 between adjacent spins, by χ_(1/2)χ_j=χ_(j+1/2)+χ_(j−1/2). The relay therefore generates precisely −K cos φ with K=5h⁴/J0³ in its leading low-energy effective Hamiltonian, up to a common constant. No magnetic plaquette term was inserted directly. The label-shift and mismatch costs are modeling decisions; the amplitude is derived from them. The endpoint-split architecture is an alternative local implementation, not the unmodified raw long-axis chain.

### Boundary self-energy counterterms

The finite-range label interval has fewer possible moves at k endpoints. Let n_k=1 at interval endpoints, 2 inside (N≥2). The induced second-order diagonal energy is −2 n_k h²/J0 on a uniform state. A local on-vertex addition +(h²/J0)n_k/2 cancels it. The fourth-order Schur diagonal including that second-order correction is

    −n_k(2 n_k+1) h⁴/(6 J0³).

Proof: in units J0=1, the positive insertion of the second-order counterterm contributes (3n²+n+n₂)/2 on a uniform label, where n₂ counts valid moves two steps in the same direction. Irreducible return histories all on one vertex contribute −n₂/2. Histories using two distinct vertices contribute −[2n+4n(n−1)/3+n²/2]: for adjacent vertices the double-flip mismatch cost is 2 for equal shifts and 3 for opposite shifts, otherwise 4; count four permitted interleavings per pair. The sum is −n²/3−n/6. Adding the local on-vertex +(h⁴/J0³)n_k(2n_k+1)/24 cancels it. These are explicit supplied counterterms, not automatic cancellations. Without them the boundary-dependent lower-order potentials spoil the leading uniform Wilson tower. With a supplied local electric term ε h⁴/J0³ Σ_v k_v(k_v+2), the low spectrum in units h⁴/J0³ is

    diag(4 ε k(k+2)) − (5/2) adjacent shift + O((h/J0)²)

for every fixed finite cutoff. Analyticity follows from a finite gap to mismatched states and evenness under h→−h via the parity of sum of labels. The leading magnetic amplitude is exact; error control here is finite-cutoff perturbation, not a cutoff-uniform scaling proof.

`relay.py` enumerates all shortest virtual histories with Fraction arithmetic for N2..8, including the diagonal terms, and performs full real symmetric ambient eigensolves for N2,3,4,6 (largest 1296 Gauss-invariant states, including all virtual matching violations). At h/J0=.02, N=6, maximum scaled eigenvalue error=.0015825469, maximum excited-mismatch probability=.0007988799966. No Gauss violation is possible by construction. This is a local ring-exchange construction for a degree-two square, not a generic lattice vertex where intertwiner spaces have multiplicity. On adjacent plaquettes sharing links, one must derive compatible local transitions on multi-valent invariant tensors; this remains open. The current construction shows how a local magnetic term can emerge from virtual exchange even with exact continuous gauge symmetry, and identifies the needed counterterms rather than hiding them.

## 4. Finite-cutoff and weak-field limits are distinct

With exact gauge covariance, a fixed graph and arbitrary finite Peter–Weyl cutoff approximate the ordinary compact lattice Yang–Mills Hamiltonian in the limit J→∞. The finite electric representation spans a dense form core as the cutoff grows, and bounded Wilson multiplication does not alter this, so Ritz low eigenvalues approach those of the fixed-graph Hamiltonian. Projected fundamental coordinates are not commuting classical group variables: the unprojected coordinates commute, but for P=P_(j≤J), the commutator of P M_a P and P M_b P is supported by transitions through j=J+1/2; applied to a vector its norm is ≤2||P_j=J ψ|| for normalized real coordinates. In bounded electric-energy states this vanishes as J grows. No claim that the operator norm commutator vanishes on the entire cutoff (top band still fails). No many-volume continuum limit claimed.

The physical one-square Hamiltonian is H=4 ε L²_S³ + K(1−cos φ), with ε the per-link electric coefficient and radial character labels n=2j+1. On the character basis,

    H_nn = 4ε(n²−1)+K,
    H_(n,n+1)=−K/2.

At weak field K/ε→∞, use the exact radial map ψ→sin φ ψ, obtaining Dirichlet interval (0,π) Schrödinger operator −4ε ∂²_φ−4ε+K(1−cos φ). Near φ=0 this yields the half-line oscillator; its odd levels have leading energies (4l+3)√(2εK)−4ε plus corrections of order ε for fixed l. The scaled gap tends to4. This follows by the usual rescaling φ=(8ε/K)^(1/4)z, with potential convergence on bounded z and quadratic confinement 1−cos φ≥2φ²/π² on the interval.

A fixed cutoff N cannot approach that regime: even the magnetic part alone has smallest eigenvalue K[1−cos(π/(N+1))], so the lowest energy in oscillator units diverges if N=o((K/ε)^(1/4)). Sufficient cutoff scaling for convergence of all fixed low levels is N/(K/ε)^(1/4)→∞ (equivalently in Fourier sine space the rescaled momentum cutoff goes to infinity, since smooth localized oscillator wavefunctions have rapidly decreasing Fourier tails). This is a precise finite-resource requirement for deriving continuous gauge dynamics, rather than assuming the lowest five-dimensional link suffices. At K/ε=1e6, cutoff N16 gives scaled ground12.2703 vs asymptotic3, N32 gives4.04056, N64 gives3.000152 with gap4.05177, and N127 gives2.999115835 with scaled gap3.996461899 and ground relative error ~4.3e−14 against N380. These are finite-square rotor weak-field tests, not a propagating photon, continuum non-Abelian plasma, or proof of a four-dimensional mass gap.

## Replay and scope

- `python tower.py` → `tower.json`, actual group Gram and two-/three-block angle calculations, exact analytic lower gap formula.
- `python relay.py` → `relay.json`, exact rational virtual-history coefficients and local gauge-conserving full finite ambient eigenvalues.
- `python continuum.py` → `continuum.json`, complete truncated character tower weak-field comparisons and cutoff boundary residual.

All use NumPy/SciPy; no network or prior files required. All ran successfully. The derived ingredients bridge equal-cost geometric exchange records to arbitrary finite continuous-group representations, exact Gauss constraints, local magnetic virtual dynamics and controlled fixed-graph gauge limit. Remaining modeling choices include the local multi-axis projectors, endpoint reference enlargement, vertex relays, local self-energy counterterms, and electric normalization. The decisive next step is compatible multivalent local recoupling relay dynamics with shared links, and then a volume-uniform continuum test.
