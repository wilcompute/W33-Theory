# Force, coherent error recovery, and the energetic record that cannot be erased for free

The previous record-geometry pass gave an actual rank-three dark memory in four levels. Two different polar-holonomy orders are invisible in its released dephasing channel, but can be recovered by retaining the physical memory and the classical Fourier erasure label. This pass adds a specified Hamiltonian to that memory: a deformation has a measurable energetic force, and recovering from the deformation requires either an energy-coherent resource or loss of logical phase information. We derive both an exact constructive fidelity/work tradeoff and a general obstruction to perfectly coherent energy-conserving recovery.

## 1. State-dependent force from geometric error, with a specified Hamiltonian

Let the retained physical memory have a rank-three dark subspace orthogonal to bright ray e, and Hamiltonian

    H_b = Δ |b><b|,  Δ>0.

Take v initially dark, and deform the geometry by replacing e with

    b_θ = cosθ e + sinθ v,
    v_θ = cosθ v − sinθ e.

All other dark directions are unchanged. Take 0≤θ≤π/2 and write c=cosθ, s=sinθ. A sudden deformation changes the supplied Hamiltonian but leaves the actual memory density operator ρ fixed at that instant. The injected work and force conjugate to the deformation coordinate are exactly

    W(θ) = Tr(ρ H_bθ) = Δ s² ρ_vv,
    f_θ = −∂_θ W = −Δ sin(2θ) ρ_vv.

Thus the geometry error produces a restoring force in this specified passive quench comparator. For the Choi-assisted maximally mixed dark memory, ρ_vv=1/3. For an unknown logical state it instead depends on actual retained information. If the state is actively transported simultaneously, it can remain dark and the instantaneous generalized force computed on it vanishes; the control work and controller must then be accounted separately. One cannot conflate the sudden-quench force with the fully controlled path.

For a general differentiable bright ray b(x) with initial dark ρ, the exact Hessian at x=0 is

    χ_ij = 2 Δ Re<∂_i b |ρ| ∂_j b>.

The dependence on the quantum memory state is a positive weighted metric on bright-ray derivatives. This follows by differentiating Tr(ρ |b><b|); cross terms involving the initial b vanish because ρb=0. The verifier independently calculates finite-difference Hessians for 25 random physical memory states and three simultaneous tangent perturbations. This is a supplied Hamiltonian response, not a derivation of physical gravity from quantum geometry. In particular Δ and coupling between geometry and the memory projector are not fixed by the earlier Choi data.

## 2. An actual energy-conserving active recovery that leaves zero energy but damages information

The natural error syndrome of the deformation is dark versus bright occupation. At the post-quench Hamiltonian H_bθ, append a two-level bath/work register with energies 0,Δ, initialized |0>. Swap the equal-total-energy states

    |b_θ,0> ↔ |v_θ,1>,

and act as identity on all other basis vectors. This is a genuine energy-conserving unitary, not an abstract projection with missing work. It returns the memory to its new dark subspace for every input in the old dark code.

For old logical |v> the final joint state becomes

    |v_θ> ⊗ (c|0>+s|1>),

while for all orthogonal old dark vectors w the final state is |w>⊗|0>. The bath therefore retains a state-dependent energy/coherence record. Discarding it multiplies logical v-to-other coherences by c, with all populations intact. The Bell entanglement fidelity to ideal dark relocation in logical dimension d is exactly

    F_reset = [(d−1+c)²+s²]/d²
            = 1−2(d−1)(1−c)/d².

The output system energy is exactly zero for every logical input; the bath gains the full W(θ). For example d=3 and θ=π/4, W=Δ/6 and F_reset=0.869825. Hence **even exact energetic cooling and force relaxation do not establish faithful quantum recovery**. This is the central distinction between unitary comparison geometry and an active error-recovery mechanism. The old logical state is retained coherently only if the bath record can be erased or otherwise controlled.

The record can in principle be corrected perfectly: let β=c|0>+s|1>, and measure the bath in basis

    f_±=(|0>±β)/sqrt(2(1±c)).

The two branch Kraus maps on the dark code are proportional to I and the reflection I−2|v><v|, respectively, under the intended relocation identification, with outcome probabilities (1±c)/2 independent of logical data. One conditional reflection restores arbitrary input/reference entanglement exactly, despite the bath having carried the error syndrome.

But this measurement mixes different bath energies. Its effects do not commute with H_bath unless s=0 (or a trivial phase-degenerate case). A detector whose initial apparatus is invariant under energy translations, whose unitary conserves total energy, and whose pointer effects are invariant cannot implement this readout without an additional energy-coherence resource. This follows from the standard conservation-law measurement argument and is an instance of the [Wigner–Araki–Yanase constraints](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.131.210401). We use no claim about measurement collapse being explained by that theorem.

Any energy-invariant bath POVM is diagonal for this two-level nondegenerate bath, hence obtainable by classical postprocessing of its energy readout. Even permitting arbitrary conditioned receiver channels, the resolved energy readout has optimum unconditional Bell fidelity F_reset, not one. For proof, given a branch K, singular values k_i and any TP recovery Kraus R_j, the vectors of diagonal entries (R_j)_{ii} in the polar-aligned basis each have norm ≤1. Triangle inequality gives Σ_j |tr R_jK|²≤(Σ_i k_i)², attained by the polar-correcting unitary. Apply to K0=diag(c,1,...,1) and K1=s|v><v|. Coarse graining cannot improve the resolved measurement. The code executes the active cooling swap and the coherent-erasure measurement/feedback separately, and verifies the stated noncommutation with bath energy.

## 3. Finite coherent work battery gives a controlled approximate repair

Instead of irreversibly recording the excitation, append equally spaced battery levels |n>, energies nΔ, initially prepared in a coherent normalized vector B supported on L interior levels n=1,…,L. The full battery has L+2 levels, with one padding level on each side. Use the following fixed-energy rotation in each block spanned by |v_θ,n+1> and |b_θ,n>:

    |v_θ,n+1> → c|v_θ,n+1>−s|b_θ,n>,
    |b_θ,n> → s|v_θ,n+1>+c|b_θ,n>.

All other basis states are unchanged. This is an actual unitary, preserving every total-energy sector. It is the energy-conserving lift of the ideal polar recovery, with the work shift stored in an adjacent battery level. The established use of a coherent energy ladder to approximate coherent operations under conservation is due to [Åberg](https://arxiv.org/abs/1304.1060); finite reusable reservoir limitations are discussed by [Vaccaro et al.](https://arxiv.org/abs/1804.05154). Here the explicit force and active-recovery comparison on the same dark memory gives a sharper model-specific formula.

Let T± be the one-level translations on initial interior support and η=Re<B|T_+ B>. For old logical |v> the joint output is exactly

    |v_θ>⊗(c² B+s² T_+B) + cs |b_θ>⊗(B−T_-B).

For other dark logical vectors w it is just |w>⊗B. Thus

    leakage(v) = 2c²s²(1−η),
    final mean memory energy (maximally mixed input) = Δ·2c²s²(1−η)/d,
    net battery energy gain = Δ[s²−2c²s²(1−η)]/d,
    F_batt = 1−[2s²(d−s²)/d²](1−η).

All four quantities come from the same actual block rotation. The energy gain plus the final residual memory energy equals the initial quench work exactly. The battery outputs can of course be correlated with the logical state; their energy gain need not be fully extractable thermodynamic work, and the controller's preparation cost is not silently omitted.

Within this fixed recovery pulse, the optimal finite-support battery profile is exact. The adjacent coherence η is the quadratic expectation of the open chain with off-diagonal 1/2. Its maximum eigenvalue and normalized eigenvector are

    η_max = cos[π/(L+1)],
    B_n = sqrt[2/(L+1)] sin[πn/(L+1)], 1≤n≤L.

The fidelity loss therefore scales as O(L^-2), versus O(L^-1) for the uniform-amplitude profile. A number-state battery has η=0. All three choices have the same finite ladder Hamiltonian but different state coherence. This derives the needed reservoir profile rather than just selecting a large energy capacity.

Example d=3, θ=π/4:
* L=4 sine battery: F≈0.946949, with nonzero residual system energy.
* L=16 sine battery: F≈0.995270.
* L=32 sine battery: F≈0.998742.

The active bath extraction has F≈0.869825 while transferring all of W; the coherent battery may leave a small energy residue but retain much more logical coherence. Neither compares complete thermodynamic cycle free energies, because bath and battery preparation/reset protocols differ.

## 4. General conservation obstruction and finite-width converse

The finite battery errors cannot in general be eliminated just by finding a better interaction. Suppose a closed energy-preserving unitary at the fixed post-quench H_bθ exactly maps the entire old dark code isometrically to the new zero-energy dark code, with an independently initialized finite-mean ancillary environment. Perfect coherent recovery implies its complementary state is independent of logical input (purify a mixed initial environment if necessary). But old logical v has energy Δs² while an orthogonal dark w has zero energy, and the two desired outputs both have zero energy. Conservation thus requires the environment mean energy after recovery to differ by Δs² between these two inputs, contradicting its input independence for s≠0. Therefore no perfect such energy-recovery isometry exists with a finite-mean independent resource. This argument distinguishes exact bare memory recovery at the fixed Hamiltonian from alternative encodings in which a correlated energy degree is retained as part of the logical target.

A general quantitative bound follows whenever the total post-quench Hamiltonian has finite spectral width Δ h. Let F be the entanglement fidelity to the desired d-dimensional dark relocation and purify the environmental input. Project the resulting normalized joint Choi vector on the ideal target Bell vector; the normalized environment component η has overlap sqrt(F) with that full target. The average squared norm discrepancy of the d physical output branches from their ideal dark outputs tensor the same η is

    (1/d) Σ_i ||ψ_i−target_i⊗η||² = 2(1−sqrt(F)).

The conserved total energy difference of input branches v,w is Δs². Their ideal target branch energies are equal, since both are zero on memory and share η. On normalized vectors the expectation difference of an observable of spectral width Δ h is at most Δ h times trace distance, itself at most Δ h times vector norm difference. Thus

    Δs² ≤ Δ h (||δ_v||+||δ_w||)
        ≤ Δ h sqrt(2d·2(1−sqrt(F))).

Rearranging yields the universal finite-width converse within these assumptions:

    1−sqrt(F) ≥ s⁴/(4d h²).

The explicit sine battery of L+2 energy levels has total width h=L+2 in units of Δ and achieves inverse-square error scaling at fixed nontrivial θ. The converse proves that this asymptotic scaling cannot be improved in general for such a bounded-width single-use closed recovery, although the prefactors need not match. It is not a bound for unbounded energies, geometry Hamiltonians changed during recovery by uncounted external work, or a fully encoded joint target containing battery correlations.

This theorem addresses the proposed force-as-recovery idea precisely: geometry deformation generates a calculable energy response and information error; active relaxation can remove the energy but not necessarily the information error; faithful unitary comparison under strict conservation needs a coherent resource whose width diverges as demanded error vanishes. A force law cannot be inferred from recovered information alone and a relaxed energy cannot be inferred to mean corrected information.

## 5. Repo reconciliation and verification

Repository searches “dark recovery force susceptibility battery”, “energy conserving recovery battery coherence” and “force error recovery geometric susceptibility” found the earlier [finite ladder thermal reset and fixed-energy-shell recovery](https://github.com/wilcompute/W33-Theory/blob/c86873c9c6d652dd43f954ec6d843f039710accc/papers/life/sections/08q_collision.tex), [encoded paired work register](https://github.com/wilcompute/W33-Theory/blob/c86873c9c6d652dd43f954ec6d843f039710accc/analysis/rocky_toe_replays/native_centres_paired_records_20261229/control.md), and [previous frequency-dependent elastic susceptibility obstruction](https://github.com/wilcompute/W33-Theory/blob/c86873c9c6d652dd43f954ec6d843f039710accc/analysis/TOE_20261206_NATIVE_GAUGE_COLLECTIVE.md). The present leverage is a directly observable geometric quench on the retained four-level memory of the previous pass, the exact active-reset fidelity at equal energetic relaxation, the explicit optimal sine battery profile in this fixed block rotation, and the finite-width converse. We do not duplicate the prior thermal-shell encoding nor claim to discover conservation-law coherence resource theory.

Replay OPENBLAS_NUM_THREADS=1 python process.py. Constructs physical dark projectors and complete energy-conserving block rotations in actual system/battery dimensions through 136, checks unitary and commutator identities, energy balance and reference entanglement fidelity for 72 angle/profile/size cases, four actual active-reset and coherent bath-erasure measurements, and 25 random multicoordinate susceptibility checks (finite difference). No physical hardware, derivation of gravitational coupling, energy-free clock/record initialization or completed TOE claimed.
