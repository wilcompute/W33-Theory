# Universal lapse response of hierarchical quantum gaps and reciprocal scalar geometry

The preceding SSH hierarchy established exponentially suppressed edge energy with logarithmically extensive differential-strain sensitivity. A universal time-lapse change in actual matter Hamiltonians is distinct from changing relative couplings. This pass gives a specific local nonuniform lapse law with exact normalized energy source, then couples it to a positive classical scalar geometry and computes reciprocal attractive binding. It also identifies a remaining equivalence obstruction: energy stored in the supplied geometry does not gravitate automatically when only the matter lapse is redshifted. The parallel phase-kickback/binding direction is complementary; no claim that this comparator derives the information-system metric or its coupling.

Primary context: [gravitational time dilation and rest/internal energy, arXiv:1311.1095](https://arxiv.org/abs/1311.1095) treats rest energy as internal Hamiltonian and static redshift. [Finite SSH edge-mode transport, arXiv:2004.09282](https://arxiv.org/abs/2004.09282) provides familiar exponential edge localization and finite-size hybridization. This is a supplied tight-binding and screened scalar comparator, not a derivation of physical gravity from those established phenomena. Repo search for phase-kickback binding Pass13159 did not return a matching indexed result; the exact prior distributed mass sensitivity packet is used without duplicating its claims.

## 1. Local nonuniform lapse gives an exactly normalized positive mass source

For arbitrary Hermitian H0 on localized sites define Φ_i real, N_i=e^{Φ_i}>0, D=diag(e^{Φ_i/2}):

    H(Φ)=D H0 D.

This replaces each link coupling H0_ij by the geometric mean sqrt(N_i N_j) H0_ij, and each onsite term by N_i H0_ii. Locality of H0 is preserved. The operator identity

    partial_i H = {P_i,H}/2,  P_i=|i><i|

is exact. Conversely if one demands precisely this operator site-energy identity for all Φ and retains H(0)=H0, integrating the commuting differential equations fixes this geometric-mean law uniquely. The identity is a modeling principle, not a consequence of geometry or Pauli algebra alone.

For any simple nonzero eigenvalue E with normalized eigenvector ψ, Hellmann-Feynman gives

    partial_i E = E |ψ_i|²,
    partial_i log|E|= |ψ_i|²,
    Σ partial_i log|E|=1.

Thus for a positive gap to a fixed zero reference the local fractional lapse source is exactly a probability distribution, independent of the gap scale. More generally degenerate subspaces have the corresponding projected perturbation, not a single eigenvector derivative until diagonalized. This is different from arbitrary gap differences between two nonzero eigenvalues; their relative local source may have either sign. Uniform lapse multiplies all eigenvalues exactly by e^Φ. Integrating along the path tΦ gives e^(min Φ)≤E(Φ)/E(0)≤e^(max Φ) on a continuous simple nonzero branch. No factor proportional to the chain length can appear in the normalized lapse response, unlike the previous differential strain.

For SSH, H0=[0 Q; Q^T 0], Q positive upper bidiagonal weak h=r, strong J=1. The two chiral edge energies are ±m, m=smallest singular value. Positive diagonal congruence preserves chiral symmetry and nonzero gap. Use the positive normalized triangular inverse M_ij=r^(i+n−1−j) for i≤j, otherwise zero (removing alternating row/column signs). The scaled nonuniform inverse is M(Φ)=diag(e^(-Φ_B/2)) M diag(e^(-Φ_A/2)), so m(Φ)=r^n/||M(Φ)||₂. If U,V are leading singular vectors of M(Φ), the exact probability source has p_B=U²/2 and p_A=V²/2. It is computed stably without losing exponentially tiny m to subtraction of nearly equal principal energies. Perron irreducibility of M M^T ensures its largest eigenvalue is simple, hence no branch ambiguity here. 54 local derivative controls compare finite differences of log m across n=4..128, three r values and nonuniform lapse samples.

The contrast to the earlier differential strain theorem is sharp: logarithmic strain in a weak or strong interior bond is approximately ±1 independent of its tiny edge-mode probability, while a calibrated lapse applied to the *same* middle site has source essentially zero for a long dimer chain. The exact common redshift law therefore avoids the enormous relative mass sensitivity from a differential deformation, conditional on choosing this specific linkage of all incident bonds.

## 2. Reciprocal classical scalar geometry

On a finite open lattice of sites take positive Dirichlet screened discrete Laplacian K=2I−T−T^T+kappa I, kappa=.3; its inverse W=K^(-1) is strictly entrywise positive. Define a supplied classical lapse field Φ and canonical momenta Π with positive inertia I_geo, and adiabatic matter branch energies m_s(Φ) for one or several assigned SSH supports:

    H_eff(Φ,Π)= Π^TΠ/(2I_geo) + Φ^T K Φ/(2G)+ Σ_s m_s(Φ).

All terms are positive. This is a genuine reciprocal Hamiltonian **on the adiabatically selected scalar-energy surface**, not a simulation of full interacting quantized matter/geometry. The same local energy derivative determines the source and responds to geometry:

    Φdot=Π/I_geo,
    Πdot=−KΦ/G−rho(Φ),
    rho_i(Φ)=Σ_s m_s(Φ) p_(s,i)(Φ).

The source is nonnegative with total Σ_s m_s(Φ). Geometry is a supplied screened scalar field, not a gravitational lapse constraint: treating the ADM lapse as a propagating unconstrained coordinate is not ordinary GR. We make no such identification. Likewise adiabatic occupation of the positive edge branch is supplied; the full chiral Hamiltonian including negative bands is not bounded below when sources freely drive exponential Φ. The positive-branch construction intentionally avoids that uncontrolled problem and does not derive the needed branch projection.

At a static global minimum (existence by positivity/coercivity of the scalar quadratic term),

    Φ_* = −G W rho(Φ_*) <=0,
    ||Φ_*||_∞ <= G max_ij W_ij Σ_s m_s(0).

The inequality follows since nonpositive Φ makes every gap no larger than baseline and all sources sum to gaps. These exact bounds do not require the matter mass to be expanded perturbatively. The numerical equilibria use fixed-point iteration in the tested weak-coupling regime, verify the nonlinear stationary equation, and do not claim global uniqueness at arbitrary G.

## 3. Weak binding scales as product of actual gaps

At G=0 fixed branch probabilities p_s(0) give rho0=Σ m_s(0)p_s(0). Since all spectral surfaces here are smooth at Φ=0, the implicit function theorem applied to KΦ+G rho=0 yields Φ_*=−G W rho0+O(G²) on the weak branch for each fixed finite system. Inserting into the energy yields

    E_eff=Σ m_s(0)−(G/2) rho0^T W rho0+O(G²).

In particular the mutual binding contribution between two separated or overlapping branches is

    −G m_1(0)m_2(0) p_1^T W p_2

to leading order, negative for the positive inverse scalar kernel. Here exponentially different cluster gaps enter a universal mass product despite their very different microscopic couplings and system sizes. The form factors p_s encode their spatial distributions; near-field responses differ with shape and support. This is a specific attractive screened binding law, not Newton's unscreened gravitational law. G and the kernel are supplied, no empirical G derived.

The 12 equilibrium controls use four n values and dimensionless alpha=G m0=.001,.01,.1. Pair controls use fixed G=.05 with different-sized chains and four separations; the binding follows the predicted mass product/Green overlap at weak coupling. Actual Hamiltonian scalar evolution from Φ=Π=0 for n=4,8 conserves H_eff while the selected matter energy and geometry exchange energy. The model supplies an adiabatic surface; this dynamical test does not prove that a quantized evolving register remains on that surface at a fixed clock rate as its gap becomes exponentially small.

## 4. Binding exposes a remaining equivalence obstruction

Even with exact universal local matter lapse response, the scalar geometry carries positive energy. Apply an external uniform background s *only to the matter branch*: H_s=Φ^T KΦ/(2G)+e^s Σ m_s(Φ) (static). On the smooth weak equilibrium branch, the envelope theorem gives

    d E_eff(s)/ds at s=0 = Σ m_s(Φ_*),
    E_eff(0) = Σ m_s(Φ_*) + Φ_*^T K Φ_*/(2G).

For nonzero source and coupling, the derivative is strictly less than the dressed energy. Therefore the dressed object's relative uniform response is not one in the actual model, despite the exact bare eigenvalue rule. Numerical finite-difference derivatives in all 12 equilibria verify the mismatch.

To recover the universal response of the **entire** dressed energy one must also specify the response of geometry energy and binding to the external lapse (uniformly multiplying the entire Hamiltonian would trivially restore it). This is a concrete nontrivial remaining requirement, not justification for inserting the observed equivalence principle. In canonical gravity the lapse, constraints and stress vary reciprocally; the model here supplies a positive scalar kinetic and potential rather than deriving those constraints. The exact microscopic matter source is only one component of the gravitational unification problem.

## 5. Replay

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. Results include 54 exact lapse derivative controls at six lengths and three weak/strong ratios; 12 nonlinear equilibria and external redshift derivatives; four pair-binding/interaction controls; and two full canonical scalar Hamiltonian trajectories on the supplied adiabatic mass surface. The exact identities are analytic; numerical SVD uses the stable scaled triangular inverse and geometry iterations validate stationarity in the tested regime. No quantum backreaction, continuum gravitational field equation, or observed particle hierarchy is claimed.
