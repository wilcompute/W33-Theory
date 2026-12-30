# Isospectral induced electromagnetism: equal wave speeds do not select charge

## Context and scope

Reviewed parallel Pass 13143 (filled-sea induced electric response and non-137 result), Pass 13144 (regulated single-species Wilson floor), Passes 13145–46 (self-made frames, neutral gaps) and the Rocky reciprocal_frames_20261229 and earlier shared-matter gauge response. Repository searches for induced+dimer+magnetic, isospectral+polarization and induced+charge+spectator found related effective-action/isospectral work but not this exact flat-band matched-speed construction. Heavy fermion induction is established, not new: see Anna Hasenfratz, [Fermion induced SU(N) Yang-Mills theory](https://arxiv.org/abs/hep-lat/9211016), Hasenfratz and DeGrand, [Heavy dynamical fermions in lattice QCD](https://arxiv.org/abs/hep-lat/9304001), and [The quantum geometric origin of capacitance in insulators](https://doi.org/10.1038/s41467-024-48808-x). The contribution here is an explicit isospectral, fixed-vacuum-energy, fixed-wave-speed family of local gauge-covariant microscopic blocks that changes the coefficient of the induced Maxwell action.

## Exact electrically polarizable dimer

Use one charged fermion per two-orbital dimer with Peierls phase A along its bond and staggered energies ±Delta. The one-body matrix is

    H = [[Delta, -t exp(i A)], [-t exp(-i A), -Delta]].

Its spectrum ±E, E²=Delta²+t², is independent of A, so the filled negative level has exactly zero static stiffness to the link phase. Yet the current derivative J has interband matrix element magnitude t. In the temporal gauge the Euclidean quadratic effective action for A has a frequency-dependent coefficient

    K(iω)=χ ω²/(1+ω²/(4E²)), χ = t²/(4E³).

This follows from the spectral Kubo formula K(iω)=K_dia −2Σ |J_cv|² (Ec−Ev)/[(Ec−Ev)²+ω²], with K_dia exactly canceling the zero-frequency term by gauge invariance. Thus a gapped local block changes electric response without adding static magnetic stiffness. It adds no propagating or gapless species; add a compensating static ionic charge or treat the filling relative to a neutral background.

## Exact magnetic ring and matched temporal coefficient

Take four sites of a unit square with cyclic hopping t, staggered mass ±Delta, and background loop flux π (real signed hopping, time-reversal invariant modulo 2π). The supplied background π is a control, not asserted to arise spontaneously. At deviations φ from π the two occupied energies sum to

    E_vac(π+φ) = −sqrt(Delta²+2t²+2t² cos((π+φ)/2))
                 −sqrt(Delta²+2t²−2t² cos((π+φ)/2)).

At φ=0 all eigenvalues are ±E with multiplicity two; E²=Delta²+2t². The vacuum energy is −2E. Its magnetic Hessian is

    K_B = t^4/(2E³).

This flux curvature is positive. For a uniform vector potential in either planar direction, the Peierls phases sum to zero. Write X for the diagonal coordinate, P,Q the negative and positive projectors. Since all gaps are 2E, J=i[X,H] gives

    χ = 2 Tr(P X Q X)/(2E).
    Tr(P X Q X) = (1/(8E²)) Σ_ij |H_ij|² (X_i−X_j)².

There are two unoriented unit bonds in either direction, so χ_plane=t²/(2E³), and by reflection the off-diagonal response vanishes. The dynamic response has the same one-gap rational form as the dimer. In general link space K(0)=K_B 11^T (oriented cycle convention); the static Ward identity annihilates the gradient, and the finite-frequency longitudinal contraction equals ω² times the positive density susceptibility. The proof is exact finite spectral algebra. No magnetic pure gauge term is left.

## Fixed spectrum AND fixed light speed still leave a free coupling

Place one independent ring per coordinate plane and one dimer per axis in each cubic cell, with separate orbitals and the same gauge links; repeat identically. Their blocks are disjoint in fermion-channel space and are strictly local. They can be appended as high-energy spectator bands to any supplied low-energy bare Dirac model without changing its free operator. The couplings of their fermions to link gauge transformations are all unit charge. The ground has nine occupied levels per cell.

Choose fixed E=6 for every block, u=t_ring² and t_dimer²=2u(u−2). Adjust the staggered masses to keep E fixed. For 2<u≤5 both masses and hoppings are real and positive. Then the exact coefficients are

    χ_E = u/E³ + t_dimer²/(4E³) = u²/(2E³),
    K_B = u²/(2E³).

In the long-wavelength Gaussian action normalize the spatial spacing and unit coupling so c²=K_B/χ_E. Every model has c=1, the same full set of spectator band energies (nine each ±6), same free low-energy matter Hamiltonian and same filled spectator vacuum energy −54 per cell. Nevertheless its added Maxwell coefficient varies continuously. Between u=2 (inert endpoint dimer) and u=5 it varies by 6.25; the interior already supplies a continuum without changing the orbital count or spectrum. In the convention α^{-1}=4π/e², the added inverse-coupling coefficient spans 0.1163553 to 0.7272205 for this one copy per cell. The number is illustrative, not a physical fine-structure calculation. Multiple identical channel copies add the response. One can add these matched-speed blocks to a baseline action already having equal electric and magnetic coefficients without spoiling equality. Even spectral information, positive energy, local gauge covariance, filled-sea vacuum energy, uniform c and the absence of a supplied bare photon term do not uniquely select the induced normalization in this construction. The microscopic eigenvectors / transition elements matter.

This is stronger than just varying a regulator mass: all spectator eigenvalues are fixed. It demonstrates why the finite part of the Pass 13143 induced charge cannot follow from infrared dispersion, exchange count, or a common speed alone. A genuine fundamental rule has to fix the microscopic overlap/flux embedding or forbid such sectors. We have not derived that rule.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python induced_response.py` (NumPy and SciPy). Eight baseline cells, six matched parameter cases, full current matrices, static Hessians, 16 random gauge/finite-frequency Ward tests per nonzero block. Exact eigenvalues, electric and magnetic formulas, rational dynamic kernel, gauge covariance, finite difference, and matched-speed/fixed-vacuum constraints pass. Baseline max Ward residual 1.13e−14, max finite difference 1.92e−7. These are microscopic finite quadratic response calculations with external gauge background and supplied gapped spectators; no compact interacting photon or fully interacting charge renormalization claim.
