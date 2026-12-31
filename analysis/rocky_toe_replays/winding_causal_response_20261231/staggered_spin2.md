# Exact finite-spacing spin-two and Maxwell common cone; nonlinear and source obstructions

The earlier metric-action chart and volume-Hessian result gives six canonical pairs and a conditional local continuum kinetic. A practical intermediate objective is an exact finite-spacing linear first-class spin-two comparator with no derivative-doubling zeros. This does not derive the nonlinear action from the information system. It uses a supplied staggered lattice and linear spatial Fierz-Pauli Hessian.

## 1. Stagger actual tensor components, not a nonlocal projection

On a periodic cubic lattice of spacing a put scalar lapse and the three diagonal spatial metric components on vertices, vector displacements on link midpoints, off-diagonal spatial metric components on face centers. Put conjugate momenta at the same locations as their metric components. Equivalently the placement of h_ij is shifted by (e_i+e_j)/2 modulo integer translations. The three commuting staggered differences D_i map a sublattice to its half-step shift in direction i by centered differences of its two nearest points. In Fourier convention using their *actual physical positions*, every such map has symbol i ktilde_i, ktilde_i=2 sin(k_i a/2)/a. At a Brillouin seam the component phase twists are determined by those offsets; the operator is local and real despite the symbol not itself being periodic for a fixed component convention.

In an orthonormal six-coordinate basis of symmetric tensors, define the real symbol constraints (suppress the harmless i on momentum constraints)
    C(h)=ktilde^T h ktilde−ktilde² tr h,
    D_i(π)=Σ_j ktilde_j π_ij.
The displacement generator gives δh=ktilde ξ^T+ξ ktilde^T. Both constraints are local finite-range operators, and all their mutual Poisson brackets vanish for the linear gauge algebra. Use Hamiltonian
    H2=π:π−(tr π)²/2
      +[ktilde² h:h−2|h ktilde|²+2 tr(h) ktilde^T h ktilde−ktilde²(tr h)²]/4.

Products of derivatives in the quadratic spatial action are at compatible staggered sites: diagonal trace terms share vertices; D_i h_ij terms share the j-link sublattice. This is an actual finite-stencil realization with no Fourier division in the unreduced generator. Direct algebra gives potential invariance under displacement, and {C,H2}=2 ktilde·D, with sign/i determined by real-space convention. Thus constraints propagate exactly at every nonzero lattice momentum, without using a continuum expansion or a pointwise inverse.

For each ktilde≠0, there are three independent vector constraints and one scalar constraint, leaving two canonical pairs. Transverse trace-free representatives have kinetic Hessian 2I and spatial Hessian ktilde² I/2; their oscillator frequencies are |ktilde|. Maxwell on the same staggered complex has two nonzero curl singular values |ktilde|. The cones coincide exactly at *finite spacing*, not just to leading order. Since ktilde vanishes only at the origin in the fundamental zone, there are no additional derivative doublers. Uniform k=0 modes are separate global torus geometry, not claimed to behave like a nonzero-momentum propagating graviton.

This is a supplied free linear model, not a new proof of Fierz-Pauli theory or a derivation of the kinetic from native CP6. It gives an explicit non-doubled regulator target for the existing record geometry, with exact free shared cone and no gauge-fixed nonlocal microscopic action. Prior established lattice gravity background: [Dittrich and Höhn, Phys. Rev. D 91, 124034](https://doi.org/10.1103/PhysRevD.91.124034), [Bahr, Dittrich, He, 1011.3667](https://arxiv.org/abs/1011.3667).

## 2. Why the successful linear construction is not nonlinear gravity

On a finite set of sites, any exact derivation D of the pointwise scalar algebra vanishes. Each indicator e_x is an idempotent, hence D e_x=D(e_x²)=2 e_x D e_x, which forces every component to vanish because 1−2e_x is pointwise invertible. This is independent of locality or lattice spacing. On an infinite lattice the same argument applies to finite-support functions. Therefore an ordinary nonzero lattice difference never obeys the unmodified pointwise Leibniz law needed when the continuum field-dependent diffeomorphism algebra is copied verbatim. The exact staggered *linear* gauge algebra does not rely on this property.

An explicit one-dimensional scalar advection comparator makes the obstruction quantitative: for D centered first difference, L_ξ=diag(ξ)D. The commutator [L_ξ,L_η] generally has nonzero range-two matrix entries even though every L_ζ has range one. For example its (i,i+2) entry is (ξ_i η_(i+1)−η_i ξ_(i+1))/4 up to the chosen difference sign convention. Thus closure within that bare family fails. This does not forbid link gauge variables, suitably deformed products/constraints, nonlocal perfect actions, moving meshes or continuum limits. It identifies a required structural change for a truly nonlinear native geometry.

## 3. A specific stress-source calibration obstruction

A weak linear coupling h_(μν) T^(μν) is invariant under the free lattice displacement if and only if the supplied source has the matching staggered discrete divergence (with continuous time). Exact free spin-two / photon dispersion equality alone does not prove this source Ward identity.

For example take a standard free nearest-neighbor massive scalar excitation with energy E=√(m²+q²) along one axis, q=2 sin(k a/2)/a. Its propagation energy flux is E ∂E/∂k=sin(ka)/a=q cos(ka/2). If one identifies the physical momentum in the candidate source with the gravity derivative symbol q, the two differ by q[1−cos(ka/2)] rather than agree. A symmetric stress tensor whose momentum charge equals that specified q and whose energy current is this group-velocity flux cannot satisfy both identifications for all lattice momenta; the mismatch begins at a² k³/8. We do not rule out a different calibrated momentum/current assignment or link-smeared source (e.g. centered translation charge sin(ka)/a for the free scalar). The point is that *matching dispersion* does not force a reciprocal gravity-coupling Ward identity at finite a. A genuine native construction must supply the common conserved source, not assume it.

## 4. Executable controls

staggered_spin2.py tests 11,685 nonzero momenta on L=4,5,8,12,21, exact symbol constraint identities to roundoff, both TT frequencies and Maxwell singular values, physical real-space staggered shifts on four lattices, explicit pointwise-Leibniz and commutator-support witnesses, and refined scalar energy-current mismatch. Proofs above are symbolic; numerical controls are not a continuum or microscopic gravity derivation.
