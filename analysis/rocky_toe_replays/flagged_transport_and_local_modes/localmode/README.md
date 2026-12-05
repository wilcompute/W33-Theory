# Local transverse pole with separate massive discrete winding

This is an explicit cubic-lattice **control** for the W33 winding/photon question. It does not derive the cubic lattice, Maxwell Hamiltonian, or discrete flow register from W33, the Heawood dynamics, or the binary-torus multiplicity law. It shows how the two requirements can coexist with strictly local cross-coupling, and identifies a failure mode if the winding and photon use the same Maxwell sector.

## Microscopic model

On each edge of an L³ periodic cubic lattice (L ≥ 3), take noncompact conjugate Maxwell variables (A,E) and a separate qutrit with computational label j in F₃. Impose Maxwell Gauss on E and discrete Gauss on j, separately. Work relative to the nonzero-mode Maxwell ground energy, and take fixed homogeneous zero electric flux for the dispersion experiment. The equations for nonzero modes are unchanged by the treatment of the homogeneous torons.

The Hamiltonian in lattice units is
```
H = ½ Σ_e E_e² + ½ Σ_p B_p² + Δ N(j) + η Σ_p Q_p
    + (λ/2) Σ_e n_e(j) Σ_{p incident on e} B_p²,
B_p = (d A)_p,    n_e = 1[j_e ≠ 0],    N = Σ_e n_e,
Δ > 0, η ≥ 0, λ ≥ 0.
```
Each Q_p is the positive graph Laplacian on plaquette boundary labels, with an unordered edge per move j → j ± ∂p that keeps the Hamming occupancy of the four involved links invariant. Each generator term stays on a link or plaquette, preserves both Gauss laws, and commutes with N and the three mod-three winding labels. This is formal support locality of the unbounded oscillator Hamiltonian, not an assertion of exactly zero commutators outside a finite-speed front. Plaquette dynamics is nontrivial: the verifier finds 38 directed transitions on the 81 local configurations and checks a charge-free bent six-link loop that can move.

## Pole and the two distinct notions of winding

The N=0 subspace has just the configuration j=0. Q_p and the magnetic coupling both vanish there, so the local gauge-invariant E/B probes cannot take that vacuum into the winding register when these probes act on the photon factor. For nonzero k, write d_i = exp(i k_i) − 1. The physical projector is P = I − d d†/||d||²; the magnetic stiffness is ||d||² P. It gives exactly two transverse oscillators, each with omega² = 4 Σ sin²(k_i/2). For a unit-normalized transverse electric probe, the vacuum spectral line has residue omega/2 and the Euclidean correlator is (omega/2) exp(−omega τ). The verifier checks the projectors on every momentum up to L=64, the single-oscillator pole, and L omega_min approaching 2π. Residue shrinks for the unrescaled E probe as k→0, as the formula requires. Equal-length lattice momenta (3,0,0) and (2,2,1) have frequency splitting decreasing as O(L⁻²) relative to the frequency itself. This is long-wavelength scaling on a supplied lattice, not a measured photon in the repo's interacting model.

For any nonzero discrete cut label W_a, every one of the L cuts perpendicular to a sees a nonzero sum by Gauss; each must intersect at least one occupied a-edge. Thus N ≥ L and the positive operators give an energy difference at least Δ L. A straight string saturates N=L and every Q_p annihilates it (a plaquette hits no more than one of its edges). At λ=0 the gap in the sector W=(1,0,0) is therefore exactly Δ L. At λ>0 the product of that string and the free Maxwell vacuum supplies the upper bound Δ L + (2λ/3)L mean_k omega(k). This uses cubic symmetry and <B_p²> = mean_k omega(k)/3. In the axis-winding sector, equality N=L forces exactly one a-edge per cut with no other edges; Gauss then forces a straight string. If the variational upper bound is less than Δ(L+1), the magnetic dressing of that straight string is the true ground-energy shift in that winding sector, since N is conserved. The dense calculation at λ=.05 and Δ=1 passes this criterion for L=3–6: gaps 3.234045620, 4.314435017, 5.393780455, 6.472836355 (floating-point replay with the analytic bound independent of the dense calculation).

**Don't identify this gap with the gap of the Maxwell field's own winding.** For Maxwell electric flux W through every a-cut, Cauchy–Schwarz on each cut gives E-energy ≥ L W²/(2L²) = W²/(2L), saturated by uniform E_a = W/L². Thus on retaining the Maxwell harmonic sector, the difference of the infimum energies at fixed flux is precisely W²/(2L), not a persistent mass gap. For noncompact variables, the flux is continuous; this is a sector-energy statement, not a claim of discrete normalizable toron eigenstates. Even for quantized flux with the Gaussian energy, the fixed-unit cost shrinks like 1/L. The local control realizes confined discrete strings, **not** a degenerate protected topological memory. Cross-coupling renormalizes wound-sector photons; the computed vacuum pole survives because the coupling vanishes in the invariant N=0 sector, not because a generic microscopic coupling has been shown harmless. Compactness, occupancy-changing virtual loops, a native matter-induced Maxwell term, and interacting photon stability remain open.

Primary contexts: [Kogut–Susskind, canonical lattice gauge theory](https://doi.org/10.1103/PhysRevD.11.395); [Hermele–Fisher–Balents, a different three-dimensional model with a gapless photon and gapped defects](https://arxiv.org/abs/cond-mat/0305401).

Replay: `OPENBLAS_NUM_THREADS=1 python localmode.py` (NumPy; expected output in replay.txt).
