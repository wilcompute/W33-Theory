# Magnetic low-frequency weight with fluctuating discrete defects

This is a supplied, exactly controllable noncompact lattice-gauge model, not a derivation of physical photons from the repository's discrete geometry. It removes the frozen-defect condition of the 92f881b control for **local two-state plaquette defects**; it does not carry over that control's separate conserved winding gap.

## Local Hamiltonian and exactly dressed point

Use an L³ periodic cubic lattice with real canonical link variables A,E, plaquette-link curl incidence C and B=CA. Remove harmonic zero modes and work on the Gauss-law transverse space. A two-state system on each oriented plaquette has Pauli matrices X,Y,Z and physical defect occupancy n=(1-Z)/2. At zero detuning set

    H0 = (E·E+B·B)/2 + Δ∑ n_p,    U=∏_p exp(i g B_p Y_p).
    H(h) = U H0 U† − h ∑ Z_p.

The factors of U commute and can be scheduled in bounded depth by coloring overlapping plaquettes. Conjugation changes E to E−g CᵀY, leaves B fixed, and only rotates each on-site spin term using its own plaquette flux. Thus H(h) is finite range and gauge invariant: divergence of the extra electric term is zero. Δ>0, g real, and h real. At h=0 the Hamiltonian is dressed-product solvable, not a theory with an interaction-induced photon self-energy. Its physical spin components nonetheless fluctuate, and physical X has magnetic photon spectral weight.

For a face orientation the Gaussian ground-state variance is σ²=(1/3L³)∑_{k≠0}ω_k, with ω_k²=4Σ_j sin²(k_j/2). Let d=exp(−2g²σ²). The physical defect density at h=0 is (1−d)/2, its site variance is (1−d²)/4, and its total occupancy increases by g² d ω_k in a normalized one-photon excitation. The one-photon matrix element for physical X on a face has magnitude 2|g| d times that for B (Gaussian sine), despite X being a finite spin observable. The two Maxwell polarizations remain exact at h=0.

## Fixed nonzero detuning: exact spectral certificate

In the U† frame the detuning is no longer a product operator. It rotates Z into a combination Z cos(2gB_p) ± X sin(2gB_p), so it contains genuine mixed spin/field terms; we do not claim to exclude all other possible hidden reductions. The finite-volume first-order shift of either lowest one-photon polarization is +2h g² d ω_k. The first-order matrix is obtained by subtracting the vacuum expectation of the normal-ordered cosine: its one-photon piece is −4g²d β_{p,λ}*β_{p,λ′}, and ∑_p β*β=ω_k I/2. This certifies an actual spectral response to the detuning, not just a redefinition of observables. Perturbation theory applies at an isolated finite-volume one-photon energy such as the minimal branch for sufficiently large L given fixed Δ; its remainder is not claimed to be uniform in volume.

There is also a nonperturbative fixed-h result. Choose a real normalized transverse Fourier coordinate q and its conjugate p at any nonzero wavevector (cosine or sine basis), so the corresponding magnetic component is ω_k q. In the U† frame the kinetic term is canonical and the entire remaining Hamiltonian is a coordinate/spin matrix potential V; thus [H,q]=−ip. Write m_j(q)=sum of excitation energies to power j times q spectral weights from a ground state. The double-commutator identities yield

    m1(q) = 1/2,
    m3(q) = m1(p) = <∂² V/∂q²>/2 ≤ ω_k²(1+4|h|g²)/2.

For the bound, the second derivative of each unit Pauli axis with respect to B has operator norm 4g², and ∑_p(∂B_p/∂q)²=ω_k². This gives an exact Markov bound on **energy-weighted** response: at least 1−a⁻² lies at positive frequencies ≤a ω_k sqrt(1+4|h|g²) for any a>1. Multiplying q by ω_k gives exactly the same normalized bound for the magnetic component in the physical frame because U commutes with B. The estimate holds for every transverse polarization combination and at fixed h as the smallest wavevector goes to zero. It does not show a sharp pole, nonvanishing unnormalized infrared weight, a matching lower speed, or a free-photon universality class. At small L this result still applies irrespective of resonances with spin flips.

The all-zero **physical** defect configuration cannot contain any eigenstate for g≠0 on L≥3. In the physical Hamiltonian the squared electric term contains a nonzero double-spin-flip on any adjacent plaquette pair sharing just one link, with coefficient g²(C Cᵀ)_{pp′}. No other operator can produce that same pair of flips on a zero-defect input. This is a finite-volume non-freezing certificate, not a uniform lower bound on density in the thermodynamic limit.

## Replay and sources

Run `python verify_fluctuating_discrete_defects.py` (NumPy) to reproduce `results.json`. This checks cubically isotropic covariances and transverse matrix normalization through L=64, and independently diagonalizes a one-mode/one-spin truncation for occupation, the physical-spin photon matrix element, the detuning derivative, and the exact-moment control. The proof, not one-mode ED, establishes the fixed-h lattice statement. For the original lattice Hamiltonian context see [Kogut and Susskind](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.11.395); for an early noncompact lattice QED Hamiltonian comparison see [the Hamiltonian variational treatment of noncompact lattice QED](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.19.619).
