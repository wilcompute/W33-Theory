# What can select a dimensionless constant? Counterfamilies and held-out tests

**Result.** A shared photon cone, compact gauge and charge normalization, integral winding, Gauss law, electric-magnetic duality, and conformal fixed-point behavior do not uniquely select alpha. Even complete *unlabelled* free Maxwell spectra can miss its electric value. Ordinary same-theory modular self-duality is stronger, but is at the wrong coupling if matched directly to the measured low-energy fine-structure constant. Two independent extensions show why separate flavor spectra and the universal soft graviton response also leave physical parameters undetermined.

## Exact flux control on a cubic spatial torus

Use free compact U(1) Maxwell theory on a spatial cube of side L with periodic spatial identifications, no dynamical charged matter, fixed unit Wilson line exp(i∮A), and a unit magnetic flux 2π. External charged probes are permitted. Denote the kinetic action coefficient by 1/(2g²) in form notation, alpha=g²/(4π), and the theta angle divided by 2π by t. Nonzero transverse modes have energy ℏc|k| independent of g and t. The compact holonomy around an axis is a period-2π rotor. For winding m its magnetic field is 2πm/L²; the rotor momentum n is integer and theta shifts its kinetic momentum to n−tm. Quantizing the rotor gives the energy of labelled flux sectors on one axis, above the zero-flux vacuum, normalized by the lowest photon energy Eγ=2πℏc/L:

    Q(n,m) = Δ(n,m)/Eγ = alpha (n−t m)² + m²/(4 alpha).

There are three independent axes, and the same expression adds over axes. Rotating g continuously changes neither the velocity c nor the Dirac charge lattice, the Gauss constraint, the geometric torus, or the distinction between oscillator and global flux modes. This is an exact Gaussian counterfamily, not an interacting QED model, not a compact finite-link rotor truncation, and not an inferred lattice speed or observed spectrum. Every constant positive kinetic coefficient gives a free flat-space conformal Maxwell theory. Vanishing beta in this theory is a line of possibilities, not an isolated RG fixed point. The Wilson probe fixes normalization: the static unit-charge Coulomb potential in infinite space is ℏc alpha/r, so field redefinitions that change the unit Wilson observable do not remove the ambiguity.

T sends t→t+1 and relabels n→n+m. In terms of τ=t+i/(2 alpha), Q=|n−τm|²/(2 Im τ). S sends τ→−1/τ and (n,m)→(−m,n). With t=0 this means alpha→1/(4 alpha) and exchanging electric and magnetic labels. Therefore the full unlabelled flux and photon spectrum is unchanged, not just a few eigenvalues: for example alpha=1/100 and alpha'=25. The complete *labelled* spectrum distinguishes the two immediately. Exact modular covariance is not the assertion that every member is invariant at unchanged parameters or unchanged line-operator labels. See [Witten's original continuum duality analysis](https://arxiv.org/abs/hep-th/9505186) for the partition function on general four-manifolds and [Anosova, Gattringer and Sulejmanpasic](https://doi.org/10.1007/JHEP04(2022)120) for a distinct lattice construction with exact duality. General-manifold modular weights do not change the flat-torus energy argument.

### A parameter-free held-out measurement

Measure the photon gap, Q10, and the signed flux splitting S=Q11−Q1,−1=−4 alpha t. The splitting and Q10 set the two unknowns alpha and t without observing Q01. Make a **held-out** prediction for Q01:

    4 Q10 Q01 − (Q11−Q10−Q01)² = 1.
    Q01(predicted from Q10 and signed splitting S) = (1 + S²/4)/(4 Q10).

At t=0 this reduces to Q10Q01=1/4, so geometry and charge quantization fix a product but not a ratio. Off-axis fluxes give additional held-out checks. Equivalently the normalized quadratic flux form has determinant 1/4, invariant under all integral unimodular relabellings. This is a sharp gate for the supplied Maxwell control, not an empirical assertion about an unspecified microscopic model. A non-Maxwell interaction can violate the gate or only approach it under controlled infrared scaling.

### Why an ordinary modular fixed point cannot directly produce the observed alpha

For a nonidentity PSL(2,Z) matrix (a,b;c,d) fixing τ in the upper half-plane, c≠0: when c=0 an upper-half-plane fixed point would make the transformation identity. The fixed equation is cτ²+(d−a)τ−b=0. Its discriminant is (a+d)²−4. Hence its integer trace is 0 or ±1, and Im τ = sqrt(4−trace²)/(2|c|) ≤ 1, in every electric frame with this unimodular lattice. Consequently alpha ≥ 1/2. The usual theta-zero S fixed point has alpha=1/2. For the physical Thomson-limit fine-structure constant, [NIST's 2022 CODATA value](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv) gives 1/alpha≈137.035999177, corresponding to Im τ≈68.518. The mismatch is already a factor of at least 68.5 in alpha. Identifying the electron as a higher integer charge would multiply the selected minimal-unit alpha by the charge squared and cannot close this gap.

This excludes only direct matching to an ordinary nontrivial PSL(2,Z) same-theory fixed point of a single compact Abelian sector with this normalization. It does not exclude a UV fixed point followed by independently derived charged thresholds, multi-field kinetic mixing and embeddings, a different line lattice or duality, or duality that maps rather than fixes the physical theory. Those alternatives require genuinely new selection dynamics and explicit low-energy matching; an ad hoc rescaling of what counts as the electron is not a matching calculation.

## Isospectral flavor, variable mixing; same representation, variable masses

For two nondegenerate generations write H_u = Y_u Y_u† = diag(a,b) and H_d = V(s) diag(c,d) V(s)†, where V(s) is a real rotation and s is its squared sine. a,b,c,d are positive squared Yukawa magnitudes. All four values in the two separate spectra are independent of s and the representations, charge assignments and gauge anomaly counts do not depend on s either. But the common left-handed charged current, which is part of the theory, measures |V_us|²=s. Varying any fixed tree-level eigenvalue changes a mass ratio without changing those charges or representations. The same construction embeds block-diagonally into three generations; allowing arbitrary three-family unitary misalignment also admits an independent CP phase when the spectra are nondegenerate. The gauge kinetic terms plus a common metric put no condition on the relative Yukawa eigenbasis. See [PDG's explicit Yukawa and charged-current derivation](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-ckm-matrix.pdf).

There is a basis-invariant way to tell the isospectral controls apart. Let X=tr(H_u H_d), X0=ac+bd, X1=ad+bc, and C=−tr([H_u,H_d]²)/2. Then

    X=(1−s)X0+sX1,
    C=(a−b)²(c−d)² s(1−s)=(X0−X)(X−X1).

Separate spectral guesses do not predict X or s. A candidate shared operator that computes X can hold out C, providing an independent joint check; these equations recover the single mixing magnitude only in the two-family truncation. Degenerate families have X0=X1, as expected when the angle is not identifiable. For a three-family physical claim, use additional independent shared invariants including a CP-odd one. Compare renormalized matrix data at a specified common scale and scheme, then run to independently measured observables rather than treating quark masses as free-particle poles.

## Gravity: universality is a ratio statement, not the absolute scale

In general relativity as a low-energy EFT, multiply the Einstein-Hilbert term in units ℏ=c=1 by 1/(16πG) and couple all species to the same metric. Diffeomorphism invariance and the common graviton light cone are compatible with continuous positive G; varying G changes the normalization of the canonically normalized spin-2 coupling to the total stress tensor, not its equality across species. Around flat space, the common leading soft graviton residue is proportional to one free overall κ with κ²=32πG in this convention. Concretely, soft gauge invariance makes a weighted external-momentum sum vanish. In elastic scattering with nonzero momentum transfer between two species, this contraction is proportional to (κ₁−κ₂) times the transfer, so it forces κ₁=κ₂, not a particular κ. The dimensionless strength at a declared physical threshold m* is G m*²/(ℏc), not the numerical value of G in a chosen unit system. Equivalently for two equal-mass unit-charged probes, at leading long range the magnitude ratio of gravity to Coulomb forces is G m*²/(ℏc alpha). Changing G alone changes this observable while leaving gauge charges, matter ratios and classical common cones fixed. Universality does predict equality of mass-normalized gravitational residues between test pairs, an independent check if one common normalization has been measured. See [Weinberg's soft-graviton derivation](https://doi.org/10.1103/PhysRev.135.B1049) and [Donoghue's quantum GR EFT](https://arxiv.org/abs/gr-qc/9405057).

This joint matter-plus-gravity deformation is a symmetry-allowed low-energy EFT family, not an exact nonperturbative interacting quantum UV construction. Its renormalized inputs and any matter thresholds have to be declared. A microscopic fixed point could eliminate deformations or predict relations, but calling a deformation relevant or irrelevant is not yet a computation of its finite low-energy integration constant.

## A selection checklist for a native model

1. Declare the operational observable and normalization (unit electric line and low-energy alpha; reference threshold for gravity; renormalization scale and scheme for masses and mixing).
2. Vary all symmetry-preserving microscopic deformations and recalculate the same observables. Discrete topology, unchanged labelled spectra of subsystems, shared cones, and an exact Ward identity may survive those deformations. A continuous flat direction or an isospectral relabelling is an explicit nonuniqueness certificate.
3. Derive a selector from the dynamics (e.g. classify stable fixed points, independent initial data and relevant/marginal directions), not a preference based on matching a known number. A full-rank local Jacobian can test isolation, but disconnected alternatives and threshold uncertainties remain separate checks.
4. Freeze the derived theory before accessing at least one independent observable per claimed relation. Examples here are the compact-flux determinant, the mixed flavor commutator, and cross-species universality; they are consistency tests, not determinations of the physical constants.
5. A positive TOE result must remove the counterfamily's free directions by a native mechanism and show which new observable it predicts without fitting. Nothing here proves such a selector is impossible.

Run `python verify.py` for rational-arithmetic replay. The mathematical fixed-point bound is analytic; the finite matrix enumeration is only a check. The estimate against CODATA is a comparison, not a fit.

## Direct reuse of the repository's Singer cubical Maxwell control

The [parallel Singer result](https://github.com/wilcompute/W33-Theory/blob/59b8663572f10c62e216f91406e1f0e4b9615dac/analysis/TOE_20261204_SINGER_SPACETIME_FUSION.md) supplied a noncompact Maxwell Hamiltonian on the cubical q=3 quotient, with transverse curl eigenvalue d²(k). Its whole linear dispersion is exactly unchanged under the reciprocal electric/magnetic deformation

    H_g = (g²/2) ΠᵀΠ + (c²/2g²) Aᵀ C A.

For each nonzero transverse mode the product of the oscillator coefficients is c²d²(k). The change A→A/g, Π→gΠ is canonical and makes the neutral unlabelled oscillator equivalence explicit. At the same time, fixing the Gauss generator and its external source normalization makes test charges physically distinguish g: minimizing the static electric energy subject to D†Π=ρ gives V_g(ρ)=g² ρᵀ (D†D)^+ ρ/2, where D maps vertex voltages to edge differences. In particular the neutral adjacent pair source δ₀−δ₁ has energy exactly proportional to g² on the *same* graph and in the same clock convention. The replay uses the three published Singer q=3 axis sets; it verifies the identical transverse frequencies and computes independently normalized static source responses via the graph Fourier spectrum. This section tests the actual supplied noncompact graph control; it does not assume its compact global zero modes have already been derived.

There is an additional exact graph invariant here. Average V_g/g² across the three nearest-link source directions of the cubical quotient. Summing their resistance numerators gives d²(k) at each nonzero Fourier mode, so the directional average is (N−1)/(6N): 13/80, 121/728, and 1093/6560 for the N=40, 364, and 3280 controls. It converges to 1/6 but leaves the overall g² untouched. This gives another independently checkable product of charges, geometry, and chosen normalization, not an anchor for the physical coupling.
