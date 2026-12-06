# Quantitative mesoscopic photon shells at weak fixed coupling

This extends the [fixed-coupling hard-wall result](https://github.com/wilcompute/W33-Theory/blob/042e0fcbcf9e29e726de8f24061cc9e33bb3407c/analysis/rocky_toe_replays/tetracode_boundary_and_dynamical_tests/fixedg/README.md). Work on the actual continuum-link, neutral coexact Dirichlet model at even cubic side L, after taking K to infinity at each fixed L. This is **not** a fixed-clock result, nor a proof of an asymptotic infrared pole as k tends to zero at strictly fixed g. It identifies a quantitative mesoscopic pole window and a much slower joint weak-coupling sequence for the lowest mode.

Let ψ be the true ground state, E its energy, B the free oscillator vacuum energy, and choose a real orthonormal coexact normal-mode basis. Its frequencies are ω_j = 2 sqrt(sum sin²(π k_i/L)) with two transverse polarizations at each nonzero k. Real sine/cosine conventions give the same count and frequency. Write F_j = ω_j v_j·A, S_j = ||(H−E−ω_j) F_j ψ||² and m*_j = g²ω_j/2. Define the dimensionless relative squared-mode residual q_j = S_j/(ω_j² m*_j).

The preceding exact sum rule and uniform wall energy upper bound give
    Σ_j ω_j q_j = 4(E−B) ≤ C g² L³ exp(−c/g²).
One may take any fixed c<h²/(2√3) for wall height h by choosing the even log-concave cutoff of the preceding proof to equal one up to r<h with c<r²/(2√3). Each plaquette tilt has variance proxy at most √3 g², so the one-factor deletion argument costs at most a cutoff-dependent constant times exp(−r²/(2√3 g²)). The constant C is independent of volume and of sufficiently small g.

Let m0 = ||F_j ψ||² and m1 = <F_j ψ,(H−E)F_j ψ>. The same preceding result gives 0<m0≤m*_j and m1=ω_j m*_j exactly. By Cauchy–Schwarz on the spectral measure, (m*_j−m0)²≤q_j m0 m*_j, hence
    1−m0/m*_j ≤ sqrt(q_j).
For ν_j the spectral measure in F_j ψ normalized to unit mass, the elementary second-moment inequality gives, for q_j<1,
    ν_j(|(E_exc−E)/ω_j−1|>ε) ≤ q_j/[ε²(1−sqrt(q_j))].
These expressions refer to the spectrum of the actual hard-wall Hamiltonian.

**Mesoscopic shell.** For 0<κ≤1/4 and Lκ greater than an absolute constant, the interval [κ,2κ] contains at least c_0 L³κ³ modes: use momenta with 5κ/4≤p_x≤3κ/2 and |p_y|,|p_z|≤κ/4, then ω is between κ and 2κ by elementary bounds on sin. Thus mean q_j in this shell is at most C_0 g² exp(−c/g²)/κ⁴. For any tolerance τ<1, at most mean(q)/τ of the shell modes have q_j>τ; on the others the preceding residue and spectral-width bounds hold uniformly. For example, along sequences with A=g² exp(−c/g²)/κ⁴ tending to zero and Lκ growing, discard O(A^1/2) of modes, use q_j≤A^1/2 in the remainder, and a relative spectral window A^1/8 contains 1−O(A^1/4) of their weight. At fixed weak coupling this is a quantitatively narrow response for frequencies well above the exponentially small crossover controlled by the bound. It says nothing about arbitrarily small κ at that fixed coupling.

**First mode on logarithmic joint refinement.** Without averaging, q_j≤4(E−B)/ω_j≤C_1 g² L⁴ exp(−c/g²) for every nonzero mode. Choose g²(L)=a/log L with a<c/4 (indeed a=c/4 also makes this bound vanish by the log factor for a fixed proved c). Then the weakest nonzero transverse mode itself has its Maxwell residue and a spectrally concentrated response in a shrinking relative window: take relative width q_bound^1/4, outside mass tending to zero. This addresses the true hard-wall ground without requiring it globally close to the free Gaussian. It is a joint weak-coupling result with the discretization removed first. A true fixed-g infrared proof needs a mode-uniform, momentum-sensitive bound on S_j or a separate control on renormalized frequency and spectral weight; the extensive sum rule cannot supply that by itself.

The optional replay checks the shell count and logarithmic scaling, and independently tests the single-mode inequalities on a finely discretized one-dimensional Dirichlet oscillator. That is an illustrative algebra/continuum-limit control, not simulation of the cubic hard-wall spectrum. Run with NumPy and SciPy.
