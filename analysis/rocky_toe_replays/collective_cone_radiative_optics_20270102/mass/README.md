# A common collective matter / photon exchange scale

This extends the preceding `curved_superconnection_robust_histories_20270102` charged spin-wave and dimer analyses, with cross-reference to the tetrahedral exchange/clock constructions in `toroidal_phase_and_reciprocity_20261231` and `exchange_charge_and_spatial_cover_20261231`. The familiar coherent Dicke enhancement has been measured in primary experiments (Fink et al., *Dressed collective qubit states and the Tavis–Cummings model in circuit QED*, Phys. Rev. Lett. 103, 083601, https://doi.org/10.1103/PhysRevLett.103.083601); here the same finite symmetric spin register enters both the earlier gauge ring and the new matter dimer mechanism. We do not assume an enhanced microscopic matter hopping constant.

## 1. Exact physical charge-preserving enhancement

Let one actual link carry a spin S represented by the fully symmetric subspace of 2S binary flavors, with m the integer electric coordinate and elementary unit-amplitude flavor raises. Three single-fermion orbitals comprise a at one link endpoint and b,c at the other. The interaction is

    H = t(b† a S⁺ + a† b S⁻) + Δ(b†c+c†b) + t c† A c,

with A a supplied Hermitian internal matrix at the second endpoint. Both endpoint Gauss generators Q_A=m+n_a and Q_B=−m+n_b+n_c commute exactly with each term, since a→b transport raises m. Restrict the one-particle sector to initial m. The a component has flux m and b,c component has m+1. The exact bright matrix element is

    L² = (S−m)(S+m+1), T = t L.

In the Dicke realization, each destination subset of k+1 raises has k+1 parents of size k=S+m; comparing normalized subset states gives sqrt[(2S−k)(k+1)] without tuning. The same individual raises were used in the earlier ring model. The full finite charge sector is invariant, not a perturbative replacement of t. All 26 explicit Dicke subset controls and full binary-spin/orbital checks for S=1,2,3 reproduce the bright dimer.

For each eigenvalue a of A,

      [ 0   T    0 ]
    H=[ T   0    Δ ]
      [ 0   Δ   t a],

    E³−taE²−(Δ²+T²)E + t T² a=0.

The middle branch has E(0)=0 and exact derivative f=t T²/(Δ²+T²). At the previous Gauss-selected m=−S/7, S a multiple of seven,

    f / [(48/49) S² t³/Δ²]
       = [1+7/(6S)]/[1+(tL/Δ)²].

Thus the collective matter scale is precisely the same S²t³/Δ² AND the same 48/49 filling factor as the prior controlled charged-spin photon velocity c_gamma=√10 (48/49) S²t³/Δ². For t/Δ=S^(−p), 4/3<p<2, the ratio tends to 1. Typical O(sqrt(S)) flux variations change L²/S² by O(1/sqrt(S)); 15 finite checks accompany the analytic result. This removes the previous need to tune t_m/t_g~S^(2/3), not merely replacing the exponent by an adjustable primitive coupling.

For S=896,p=1.9, t/Δ=2.458186e−6, f/Δ=1.169684e−11. With unit target gap, the previous curvature correction F of amplitude g=S²t³/Δ² has energy/g≈g/(2ε)=0.509755 (compared to 401408 for the unenhanced dimer). This controls the *relative* scale in the supplied superconnection model; it does not generate F or its compensating differential.

## 2. Integer tetrahedral exchange can produce the remaining sqrt(10)

One supplied group-invariant microscopic architecture yields the exact remaining coefficient with no fitted real coupling. Use four interchangeable labels, their complete tetrahedral adjacency K=J_4−I_4, and an internal two-state orientation record. The elementary pair exchanges are K⊗X (six undirected pair blocks of norm one); the self-record terms are I⊗Z (four norm-one diagonal blocks). Their sum is

    B=K⊗X+I⊗Z,
    B²=(K²+I)⊗I.

On the uniform tetrahedral sector K=3, so B=3X+Z and eigenvalues ±sqrt(10); on the three-dimensional centered sector K=−1, so ±sqrt(2) each have multiplicity three. The **unique maximal B mode** is symmetric in the four labels and has orientation fixed by 3X+Z. A local selection term −ΔB, shifted by the physically irrelevant Δsqrt(10)I, chooses this mode with gap Δ(sqrt(10)−sqrt(2)). It does not require inserting a normalized projection or fitting a coefficient to the photon.

Use exactly the same B for the third dimer leg by taking A(k)=B⊗D_W(k), where D_W=Σ_i α_i sin k_i+βΣ_i(1−cos k_i). The standard Wilson directional link matrix is −(β+iα_i)/2, a rank-two **unit-norm partial isometry** since α_i and β anticommute. Thus every elementary pair or self block in the combined weak transport B⊗D_W uses the same t, not t/2 or sqrt(10)t. The onsite β term is a sum of three directed-axis contributions. The ancillary selector and target commute, and projection onto the uniquely selected sector is exactly A_bright=sqrt(10)D_W. The physical low Dirac cone is therefore

    c_f = sqrt(10) t T²/(Δ²+T²)
    c_f / c_gamma = [1+7/(6S)]/[1+(tL/Δ)²] → 1.

This is an explicit matching of the **entire leading coherent velocity**, including the filling and integer geometric factors, rather than a numerical fit. At S896,p1.9 the exact/leading ratio is 1.0012973188. Nearest-neighbor Wilson target has precisely one zero of the squared spectrum, with doubler suppression from βΣ(1−cos k_i). Four full momentum grids comprise 4,699 checks, each with just one zero node. Ninety-six full 96-dimensional Bloch Hamiltonians recover all bright/dark/upper/lower levels; worst spectral residual is ~1.5e−14 and smallest dark energy across tested cases is 0.36458 Δ. Moreover ||D_W(k)||≤6 on the entire torus. For S≥7 and p≥1.4, both t and tL are maximal at S=7,p=1.4. The Weyl/triangle bound on each dark sector λ gives E≥sqrt(10)−λ−sqrt(1+T_max²)−6t_max|λ|; minimizing λ∈{−sqrt(10),±sqrt(2)} gives the strictly positive uniform lower bound 0.0775063Δ, including all untested momenta. This adds a finite gapped internal selector rather than ten degenerate bright arms.

A separate exact comparator stacks ten equal copies of the prior nine-square curl, giving the same norm sqrt(10) and both photon polarizations. It demonstrates the geometric meaning of the coefficient, but has 87 zero modes in its 97-dimensional Hodge-dilation and is not acceptable as a physical matter regulator. The tetrahedral-selector Wilson realization avoids *those* zero modes.

## 3. Limits and a genuine remaining autonomy test

This is a constructive compatibility theorem, not a unique microscopic theory. Tetrahedral symmetry alone cannot force B: aK⊗X+bI⊗Z is equally symmetric for any a,b and its bright norm is sqrt(9a²+b²). Equal primitive strengths and anticommuting pair/self record operators are supplied wiring. If the self operator commuted with pair exchange instead, the bright norm could be 4, not sqrt(10). Therefore it remains necessary for the microscopic exchange law to generate exactly this orientation wiring and selector. The coincidence is stronger than matching counts but not a physical derivation of Lorentz invariance.

The full microscopic local Gauss test is on one link, its two endpoints and internal auxiliary dimer. Bloch A(k) is an external translation-invariant target block. A spatially varying dynamical gauge connection on the c-c transport requires additional link transport, and if that transport invokes *another* unnormalized spin ladder an extra factor of S would change the scale. The present calculation does not hide that third-link difficulty. A full interacting finite-volume common cone, a dynamical gauge-invariant intercell Wilson link, shared fermion/photon corrections beyond the sequential harmonic limit, many-body chiral spectra and the shared regulator limit remain open. The finite dimer's lower band is intended as filled valence; exact middle-band Dirac dynamics is vectorlike. Matter speed equality at leading order does not determine the absolute physical scale or observed mass ratios.

Replay `python collective_dimer.py && python tetra_bright.py` (NumPy only).
