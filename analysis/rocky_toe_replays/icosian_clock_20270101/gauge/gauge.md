# Autonomous finite SU(2) link parent hidden in the equal-chord records: AKLT, exact endpoint alternatives, and Gauss dynamics

This extends the equal-cost quaternion-record link calculation in the preceding Life 0.191 work. It also respects the parallel f3a0287 distinction between a supplied messenger chain and a derived physical degree of freedom: its five-step winding filters require added massive messengers and incur normalization penalties. The new result concerns local gauge-link Hilbert spaces, not the separate missing up-Yukawa or family-Higgs height. The equal-chord record construction established that one double triangle of spin-3/2 projectors supplies a pure factor i sigma·a with six fixed-cost comparisons, and that repeating independent axes approaches Haar measure and compressed group electric form. The missing ingredient was autonomous low-energy selection of the group functions and genuine endpoint actions. We identify an exact finite parent in the record axes themselves.

Established related mathematics: [Affleck–Kennedy–Lieb–Tasaki, valence bond ground states and gap](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.59.799), [Nachtergaele, spectral gaps of generalized valence bond chains](https://arxiv.org/abs/cond-mat/9410110), and [Chandrasekharan–Wiese, finite quantum link models](https://arxiv.org/abs/hep-lat/9609042). In particular, five-dimensional SO(5)-vector SU2 quantum link representations are established; the connection to the actual equal-chord factor functions and their endpoint obstruction is our distinct result.

## 1. The raw equal-chord axes already contain an AKLT link

For each axis a∈S², its normalized l=1 Cartesian spherical harmonic basis is sqrt(3) a_i. Express the pure factor i sigma·a in that basis. Its MPS tensors are precisely

    A_i = i sigma_i / sqrt(3), i=1,2,3.

The four matrix entries of a product of m pure factors are therefore the four columns of the open-boundary matrix product map

    Gamma_m |a,b> = sum_(i1,...,im) (A_i1 ... A_im)_(a,b) |i1,...,im>.

This is not a guessed representation assignment: these are the actual group-coordinate amplitudes of the previous equal-chord loop. The two-site product sigma_i sigma_j is a scalar plus antisymmetric vector, with no symmetric-traceless spin-2 component. Accordingly the two-site MPS image lies exactly in spin0⊕spin1, and the local spin-2 AKLT projector annihilates all product amplitudes. Products of length two span M2, so the MPS is injective after two sites. The standard open AKLT parent result gives a four-dimensional zero-energy ground subspace for all m≥2, with a uniform positive gap above it.

Now admit the raw l=0 axis constant and l=1 triplet. One can select these autonomously from the full rotor by a supplied positive onsite term L²(L²-2) (all l≥2 cost≥24 in this normalization), and define n_i=P_(l=1). The positive nearest-neighbor parent is

    H_link = J sum_i (n_i-n_(i+1))²
             + K_A sum_i P_(spin2,i,i+1) activated when both occupied
             + onsite higher-l penalty.

Its exact kernel is the all-l0 vacuum plus the all-l1 AKLT open-chain ground space, dimension **1+4=5**. Mixed occupancy costs ≥J; fully occupied non-code excitations are separated by the AKLT gap; higher harmonics cost the onsite penalty. This is an actual finite-range positive parent, not an imposed instantaneous group-function compression. The specific onsite filtering, occupancy matching and spin-two penalties are supplied Hamiltonian choices.

The raw electric operator from the previous equal-chord axes,

    H_E = (3/(2m)) sum_i L_i²,

commutes with this parent and is exactly 0 on vacuum and 3 on the four product-coordinate modes, matching the S3 Laplacian eigenvalues j=0 and j=1/2 (4j(j+1)). Thus both the selected finite link Hilbert space and its electric splitting are obtained using the existing axis functions. It is still the lowest finite Peter–Weyl sector, not the full untruncated SU2 rotor.

The executable constructs actual Gamma_m and AKLT matrices for m=2,...,8 (largest occupied space 6561). Known four-dimensional ground space is checked numerically at small sizes and used for exact-space deflation at larger sizes; the m8 finite gap is .3793491331 (bond projector coefficient one), with all zero-space residuals at roundoff. Uniform positive gap is the established AKLT result, not inferred merely by extrapolating these finite spectra.

## 2. Finite-m Gram and exact independent-endpoint obstruction

The transfer channel of A_i is depolarizing, with eigenvalue1 on identity and -1/3 on Pauli vectors. Let r_m=(-1/3)^m, and |I>=(|00>+|11>)/sqrt2. The exact Gram is

    G_m = Gamma_m† Gamma_m = (1-r_m) I4/2 + 2 r_m |I><I|.

Its scalar eigenvalue is (1+3r_m)/2 and the triplet eigenvalue is (1-r_m)/2. For m≥2 it is invertible. The physically orthonormal link embedding is W_m=Gamma_m G_m^-1/2. It yields an exact commuting left/right representation of SU2×SU2 on the four-state sector (fundamental and conjugate fundamental), and trivial endpoint action on vacuum. This Gram correction is not needed asymptotically, but is needed at every finite m. It corresponds precisely to the scalar/triplet norm anisotropy of the previous finite equal-chord axis measure.

There is a rigorous **endpoint locality no-go** for this corrected regular representation, not just a numerical absence of convenient operations. In the abstract orthonormal edge basis, compare W_m|00> with W_m|10>, related by a virtual left SU2 i sigma_x. Compute the expectation of the *last physical axis* spin S_z. With r=(-1/3)^(m-1), their difference is exactly

    d_m = 2 sqrt[(1-r)/(3(r+3))] - 2(1+r)/(r+3).

Derivation: a spin insertion on last axis has raw virtual matrix diagonal ((1-r)/3,-(1+r)/3,(1+r)/3,-(1-r)/3), obtained by contracting G_(m-1) with A_i† A_j and the Cartesian spin matrix -i epsilon_zij. Apply G_m^-1/2 on both sides. Equality of the two expectations would require (1-r)(r+3)=3(1+r)^2, i.e. r=0 or -2. Neither occurs at finite m≥2.

Any unitary supported on a proper left prefix excluding the last physical site cannot change its reduced state, hence cannot implement this exact independent left rotation on the finite link code. Analogous right obstruction follows by reflection. This is a concrete finite-record information-tail obstruction, not just a dimensional objection. At m8 the exact distinguishability observable contrast is .00040647309: small but nonzero.

### Controlled approximate edge actions

On a block of ell≥2 leftmost axes, define
    U_ell = I - W_ell W_ell† + W_ell (g tensor I) W_ell†.
This is an exact block-local unitary. It implements the independent left action approximately on the whole m-link code, uniformly in any SU2 g, with error at most 12·3^(-ell) for ell<m.

To see this, split the product tensor at the virtual bond: Gamma_m=(Gamma_ell tensor Gamma_(m-ell)) C, where C inserts the unnormalized virtual Bell pair, norm sqrt2. The difference U_ell Gamma_ell-Gamma_ell L is exactly W_ell [L,G_ell^1/2], bounded by twice the deviation of G_ell^1/2 from scalar. The Gram eigenvalues for lengths≥2 lie in [4/9,2/3]; thus square-root deviation is ≤1.1·3^-ell, inverse-square-root deviation ≤2.34·3^-ell. Prefix and suffix raw tensor norms are ≤sqrt(2/3) even at length1. Applying these inequalities to the factorization and to the whole-link Gram correction yields the stated conservative bound (indeed a coefficient below six suffices). This is a uniform code-isometry operator norm statement, not only one edge state's fidelity.

The actual block-unitary test through m8 yields error .000746910 for ell7, with all observed values below the bound. Increasing separation thus approaches independently local endpoints while exact gauge transformations retain a small global dressing at any finite record length. The supplied whole-link Gram-corrected action is exact and commutes with the link parent when extended by identity on its complement, but is not microscopically endpoint-local.

## 3. Strictly local exact endpoint alternative by deprojecting the axis

If exact independent *physical* endpoint actions are required at finite length, the AKLT obstruction indicates the need for additional local reference DOFs. A concrete augmented parent retains the two virtual spin-1/2 constituents of each occupied axis instead of projecting onto its triplet. Each site has vacuum plus the four occupied pair states (dimension5); the occupation flag distinguishes the vacuum from the occupied virtual singlet. This is an enlargement of the previous raw axis space l0⊕l1 (dimension4), not an identification of their Hilbert spaces.

Use the same occupancy matching, and on each adjacent occupied pair add the projector onto the triplet complement of the singlet of right virtual half_i and left virtual half_(i+1). All these positive terms commute: neighboring bonds use disjoint virtual halves, while occupancy projectors commute. The resulting exact ground space is all-vacuum or all-occupied intersite singlet dimers with unpaired end spinors, again dimension5. With unit penalties the gap is exactly1; each violating occupation or dimer constraint costs at least1. Unpaired left and right physical spinors now transform independently and commute exactly with the parent, and their gauge actions are strictly endpoint-local even at finite length.

Projecting each occupied virtual pair to its physical onsite triplet maps the dimer ground space to precisely the above AKLT quaternion product amplitudes (standard valence-bond contraction, whose Cartesian triplet tensors are sigma_i epsilon). Actual m=2,3,4 full parents (dimensions25,125,625) give kernel5, gap1, zero endpoint-action residual, and triplet-projection subspace agreement with AKLT <2.4e-15. Thus there is an exact constructive bridge between the reference-resolved link and raw equal-chord geometric record.

The price is real: the original raw onsite rotor L²=2P_triplet, evaluated on the unprojected dimer link, has compression 9/4 in its occupied sector after multiplying the old 3/(2m) coefficient, not 3. It also leaks off the dimer code. This is because each occupied virtual pair has triplet probability3/4 (one partner is maximally mixed by its singlet bond). An exact electric energy 3 is implemented there by the local occupancy term (3/m)Σ n_i, a supplied replacement inertia. Thus this deprojected construction solves exact endpoint-local group actions and constraint parent, but it does not automatically inherit the raw rotor energy/cost with no alteration.

## 4. Finite quantum link and autonomous Gauss penalty

Use either the AKLT Gram-corrected link or deprojected reference-resolved link, whose actual accessible Hilbert space is C|vac>⊕C^4. Write the four normalized quaternion states as |mu>, mu=0,1,2,3. The Haar-normalized j≤1/2 projected quaternion coordinate is

    Q_mu = (|mu><vac| + |vac><mu|)/2.

This also follows directly by multiplying the constant by q_mu and projecting onto the first harmonics (second-order even modes are outside the chosen link band). Under endpoint SU2×SU2 its four components transform as the usual SO4 real quaternion vector. The corresponding fundamental parallel transporter is Q_0 I + i sum_i Q_i sigma_i. The finite link Q_mu do not commute:
    [Q_mu,Q_nu] = (|mu><nu|-|nu><mu|)/4 (for unequal indices).
They are not classical exactly unitary group coordinates, consistent with established quantum link models. In fact no finite joint spectrum of exactly commuting classical group coordinates can carry exact continuous independent group translations, since every connected orbit in a finite spectrum is a singleton. This is not an obstruction to the finite noncommuting model.

At each vertex use the previous double pure-axis averaging Gauss term H_v=I-T2 with exact singlet kernel and uniform gap≥8/9. On a degree-two vertex of the present link cutoff its action is particularly simple: both endpoints vacant give 0; one occupied fundamental gives 1; two occupied fundamentals give 0 on their singlet and 8/9 on triplet. The neighboring vertex terms commute because they refer to opposite independent representations on every link. In the reference-resolved dimer parent these are strictly physical local vertex operations on the free endpoints and flags, and commute with the link penalties and occupancy electric terms. In the raw AKLT link representation they are whole-link Gram-corrected operations, not exact local-endpoint gates. Thus there is an autonomous finite positive Gauss parent rather than an imposed singlet projection, with an explicit tradeoff in microscopic strict locality.

A four-link square plaquette has exactly two Gauss-compatible states in the j≤1/2 band: all links empty and the closed occupied fundamental loop with singlet intertwiners at vertices. Construct the full 5^4=625 link-register ambient matrix, ALL four Gauss terms and the magnetic Hamiltonian. The Gauss parent has numerical gap 8/9 with precisely the two analytical zero states.

The quaternion trace plaquette W=(1/2)Tr(U1 U2 U3 U4) acts by the real quaternion product. Its vacuum→loop amplitude is exactly1/2 (64 nonzero signed quaternion products, each coefficient1/16 on vacuum; normalized loop coefficients ±1/8). Thus in the Gauss sector the electric-plus-magnetic Hamiltonian is exactly
    [[K,-K/2],[-K/2,K+12 epsilon]].
No singlet projection is needed in exact gauge-covariant evolution: the vertex parent commutes with this magnetic operator and electric term. At epsilon=.2,K=1 the two energies are .9 and3.5. The full finite Gauss-penalty replay (strength4) recovers them to roundoff.

### Raw finite-m coordinate anisotropy and emergent Gauss accuracy

On the actual equal-chord m-axis link, the raw first-coordinate transition strengths are instead
    v0=sqrt((1+3r_m)/4), v1=v2=v3=sqrt((1-r_m)/4).
These are the exact q_mu norms (previous Fourier moment formulas); raw multiplication is not exactly bi-invariant after finite-m orthonormalization. Form the plaquette from these actual transition strengths Q_mu=v_mu(|mu><vac|+h.c.), retaining the exact finite Gauss penalty rather than forcing the state into its singlet sector.

The analytic vacuum→singlet loop amplitude is
    alpha=[(v0+3v1)^4+3(v0-v1)^4]/32,
and exact vacuum gauge-leakage norm squared is
    (1+3r_m^4)/4 - alpha².
Proof: the 64 real quaternion products are exactly the words whose four labels sum to zero in the projective Klein-four group. Fourier counting gives the two formulas, with signs canceling in the overlap and squared norm. The amplitude differs from Haar by O(r_m²), while the leakage norm is O(|r_m|).

Actual full 625D finite-penalty dynamics gives:

| axes m/link | raw vacuum Gauss leakage norm | finite-penalty ground Gauss violation | t=2 violation |
|---:|---:|---:|---:|
|2|.0917353050|8.7094e-5|1.6386e-5|
|4|.0106268886|1.1754e-6|2.1362e-7|
|6|.0011871504|1.4670e-8|2.6651e-9|
|8|.00013198589|1.8133e-10|3.2942e-11|

At m8 the two low energies are .900000004957 and3.499999993204, approaching the ideal finite SU2 link energies, WITHOUT sending the Gauss penalty strength to infinity. This gives explicit autonomous Gauss-constrained spectral dynamics and finite-record correction scaling in the selected link subspace, not just a formal Haar/compression result.

## 5. Remaining locality obstruction and scope

Magnetic dynamics above uses the actual link-ground projected coordinate transition. Even in the deprojected exact endpoint architecture, changing a link from its all-vacuum to all-occupied ground sector changes every occupancy flag. Consequently any physical operator supported on fewer than m axis sites of a link has exactly zero matrix element between these sectors. For a square plaquette loop transition, at least 4m site occupations must change. A perturbation built solely from single-axis flag flips cannot generate its direct vacuum→loop amplitude before order4m, regardless of the detailed positive link/Gauss penalty. Local virtual occupation propagation or a separate coherent ring-exchange mediator is therefore required to implement the exact magnetic operator with bounded microscopic support. No amplitude or gap for that unresolved microscopic mediator is claimed. This is a distinct issue from exact independent endpoint actions and is relevant to the parallel messenger normalization costs.

The construction solves a substantial missing layer: actual equal-chord record amplitudes have a positive finite-range parent selecting the lowest group-representation register; exact endpoint locality is proven impossible in the unaugmented finite AKLT record, controlled approximately, and recovered with explicit virtual reference constituents in a related local parent. A finite positive Gauss Hamiltonian then gives autonomous constrained dynamics and quantitatively convergent magnetic response. The link parent terms, virtual reference constituents when exact locality is required, and projected magnetic operator are supplied architectural choices. No derivation of continuous Yang–Mills dynamics, actual electroweak coupling, chiral matter, or a complete TOE is claimed.

## Replay
- python aklt.py writes aklt.json: actual pure-factor MPS, native local spin-2 parent, finite gaps, exact endpoint no-go and block-local approximation.
- python dimer.py writes dimer.json: commuting local virtual-spinor/occupancy parent, exact physical endpoint actions, triplet projection to AKLT and rotor mismatch.
- python plaquette.py writes plaquette.json: exact 2-state Gauss sector, full625D finite-penalty raw/corrected Wilson dynamics.

All require NumPy/SciPy; dimer imports aklt helper without running its main. Exact identities and locality bounds are analytic; finite eigenspectra, Gram residuals and dynamics are numerical with explicit controls.
