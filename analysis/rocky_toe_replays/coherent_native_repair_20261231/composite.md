# Propagating neutral triality composites with independent spinorial exchange

This develops the prior [Life v0.145 native triality and spinorial shear investigation](https://github.com/wilcompute/W33-Theory/commit/1cc94b92d9e5f42212efec0e903d67ea3b977062), including its two reports trial.md and shear.md. The subsequent parallel [Pass13169](https://github.com/wilcompute/W33-Theory/commit/855c468d4e1794bb89aeb68fa4e8733d7e752ee6) develops separate splitting-tree selection and gauge witnesses; this investigation instead supplies an actual low-body transport parent for a neutral composite. Standard attractive three-color Hubbard models already yield composite fermion trions and effective third-order hopping; see [Rapp, Hofstetter and Zaránd, PRB 77, 144520](https://doi.org/10.1103/PhysRevB.77.144520) and [Titvinidze et al., New J Phys 13, 035013](https://strathprints.strath.ac.uk/60703/1/Titvinidze_etal_NJP_2011_Magnetism_and_domain_formation_in_SU_3_symmetric_multi_species_fermi_mixtures.pdf). The project-specific advance here is the exact native large internal kernel surviving the split histories, the independent spinorial payload and the center-curvature response.

## 1. A genuinely finite local Hamiltonian with exact payload protection

The previous native eight-torus Majorana representation supplied V, S+, S- (eight-dimensional triality representations). Let three fermion species a=0,1,2 carry these internal spaces, with exactly one particle of each species in this calculation. Their canonical species-ordered Fock basis identifies the Hilbert space with H_space^⊗3 ⊗ (V⊗S+⊗S-); hopping within a species acts without a residual exchange sign in this ordered one-of-each sector. The composite is odd under total fermion parity.

For constituent pair ab the Spin(8) projection P_ab onto its 8-dimensional pair representation obeys the previous identity

    sum P_ab=(24-C_total)/8.

The common kernel K=intersection ker(P_ab) has dimension 350. We independently reconstruct the three actual Clifford matrices, pair Casimirs and 512-dimensional total Casimir, and verify all three complete matrix annihilation identities P_ab R=0 on the integer-numerator projector R onto K. Its trace gives exactly dimension 350. The checked sparse Gaussian integer multiplication bound is 58,095,304,704 < 2^53, so integer-valued double computations are exact here.

Put the three particles on a finite simple z-regular lattice, with nearest-neighbor hopping t>0 and local attraction U>0. In the one-of-each sector define

    H_b = U sum_(a<b)(1-delta_(x_a,x_b)).
    H_int = J sum_(a<b) delta_(x_a,x_b) P_ab.
    H_t = -t sum_(a,<xy>,i) (c†_(xai)c_(yai)+h.c.).

The constant 3U in H_b is merely a single-sector choice of zero; the remaining part is an onsite interspecies density-density attraction. H_int is likewise a supplied quartic fermion interaction on coincident pairs. All operators are spatially local, translation and cubic-rotation invariant when the lattice is cubic, and Spin(8)-invariant. Equal t,U,J for the three species respects the outer triality permutation. In each physical split position configuration P_ab acts on the same internal sector whenever its two particles coincide. It vanishes identically on K. Since hopping is flavor-blind, the following all-order exact reducing subspace holds:

    H |_(H_space^⊗3 ⊗ K) = (H_b + H_t) ⊗ I_350.

This is stronger than checking the intact cluster endpoint. The entire sequence of virtual constituent displacements, including separated particles, retains the full 350-dimensional internal payload without a separate time-dependent decoding control. It does not prove arbitrary physical error correction; it proves exact invariance under the supplied interactions.

At t=0, the ground consists of the N spatially coincident clusters with payload K. Broken clusters cost at least 2U; other internal states in intact clusters cost at least J (the previous pair-projector spectrum is 0,1,3/2,3). The hopping norm is bounded by v=3zt, independent of lattice volume in this three-particle sector. Thus if 2v<min(2U,J), the *full* Hamiltonian has a low band of precisely 350N eigenstates, isolated by gap at least min(2U,J)-2v. This remains an exact uniform finite-volume statement as N increases with particle number fixed.

## 2. Real propagation from constituent exchanges, rather than a supplied composite hop

Within K let P project onto coincident cluster positions, Q=I-P, D=QH_bQ>=2U and V=H_t. PVP=0. The second-order diagonal is -3zt²/(2U): each constituent may hop to z neighbors and back. Moving the complete cluster across a given nearest-neighbor edge requires each of its three constituents to cross; exactly 3!=6 shortest histories, each with two denominators -2U. Therefore the third-order effective nearest-neighbor off-diagonal is

    -6 t³/(4U²) = -3t³/(2U²).

On a hypercubic lattice without length-three wrapping loops, third-order closed histories vanish. The effective Bloch energy to this order is

    E(k) = -3zt²/(2U) - 3t³/U² sum_j cos(k_j) + O(t⁴/U³).

This standard spatial trion coefficient is not a new algebraic discovery; the exact 350-dimensional native payload that survives every history is the new ingredient.

A volume-independent error estimate follows directly from Feshbach. Set d0=2U, v=3zt<d0. The low-band energies are nonpositive by the min-max principle on P. The Q spectrum is at least d0-v; hence |E|≤v²/(d0-v). Expanding the zero-energy resolvent through one insertion of QVQ and separately bounding its displacement from E to 0 gives

    |E(k)-E_third(k)| ≤ v⁴/[d0²(d0-v)] + v⁴/(d0-v)³.

For each total momentum the P block is scalar. The same Feshbach equation gives intact-cluster weight

    ||P psi||² ≥ 1/[1+(v/(d0-v))²].

The bound is conservative but proves uniform convergence at strong coupling. The internal payload remains exactly intact even when the spatial cluster has nonzero split weight.

The verifier constructs the full relative-coordinate Hamiltonian (the two relative positions, total-momentum phases on the first carrier), independently diagonalizes it and checks the Feshbach bounds at 26 momentum/coupling configurations in one, two and three dimensions. Largest matrix is 4096-dimensional (4³ spatial sites, 64² relative states). Example at t/U=.025 on 4³ and k=0:

* E/U = -0.005774603757; third-order -0.005765625.
* Intact spatial cluster probability = .9970352304.
* At k=(π,π,π) E/U = -0.005491925158; bandwidth agrees with the third-order 0.00028125 within 0.00000143.
* At t/U=.01 the actual tested energy errors are below 2.18e-7 U.

The dispersion is quadratic at its minimum, not a relativistic Dirac dispersion. The composite is heavy (effective lattice hopping ~t³/U²), so taking finer lattice spacing at fixed t,U does not itself give a physical propagating continuum. We have not shown many-trion thermodynamic stability, physical chiral interactions, or a relativistic antiparticle completion. A positive single-cluster spectral gap is not an independent zero-point contribution to the vacuum; including the trion band in a Casimir computation without double-counting requires a genuine many-body vacuum/spectral-density calculation.

## 3. Center-neutrality is not electromagnetic inertness: exact virtual flux response

Introduce static central gauge links z_xy in the Spin(8) center Z2×Z2 and dress each constituent hop by its own character chi_a(z_xy). All these characters are scalars on the internal representation, so the exact K factorization persists for arbitrary central gauge backgrounds. The coincident-cluster operator is gauge-neutral because chi_0 chi_1 chi_2=1. All six nearest-neighbor third-order histories acquire exactly this product and the composite hopping is unaffected.

Nevertheless, one constituent can circulate an elementary square plaquette, returning to the cluster in four hops. Each of the three intermediate states again costs 2U. Summing both orientations and all three species, the flux-sensitive diagonal term for every incident elementary square is

    - 2 t⁴/(2U)³ sum_a chi_a(W_p).

At identity the sum is 3; for every nonidentity central holonomy it is -1. Thus the relative excitation energy is exactly t⁴/U³ at leading order, positive and independent of which nonidentity center element occurs. Backtracking loops and folded second-order terms are flux-independent. This establishes a local curvature polarizability of a neutral fermionic composite in a specified geometry and gauge group, without adding a separate plaquette-dependent matter potential.

The script enumerates every irreducible spatial history through fourth order on a four-cycle for all four center fluxes with exact rational denominators. It also diagonalizes all 64 spatial states in that comparator. The mean isolated-band energy difference divided by t⁴/U³ is 1.00024975, 1.00099633, 1.00394103, 1.01504572 at t/U=.01,.02,.04,.08. The ratio tends to 1 rather than zero. This is a static central-link potential response, not a dynamical Maxwell derivation. General noncentral Spin(8) links rotate individual separated constituents and need not preserve the global kernel at nonzero curvature; the exact factorization here relies on central links or gauge-equivalent flat backgrounds.

## 4. Two distinct symmetry actions on the same moving composite

The previous shear result derived a five-component Clifford vector from the tetrahedral edge deformation representation and exhibited its projective Spin(5) lift on the native four-direction memory. To test what that can add to the triality matter system, equip each constituent with the same separate four-dimensional Spin(5) spinor register S. This tensor factor is a supplied resource, not claimed to be contained in V,S+,S-. Use the actual five gamma matrices of the preceding shear packet. For each coincident pair add the positive pair-symmetric projector (I+swap_ab)/2 with strength J_s. The common nullity of all three is precisely

    L = Lambda³ S, dim L=4.

Its total pair-projector spectrum is {0^4,(3/2)^40,3^20}. In particular a triality-symmetric pair exchange selects a four-dimensional spinorial payload, gap 3J_s/2. The verifier constructs six signed permutations of each three-of-four basis vector and checks exact pair annihilation and all ten diagonal Spin(5) generators preserve L, with Casimir 5/2. The central spin lift -I on each S acts as -I on L, i.e. the composite retains a projective spinorial shear response. An orientation need not be selected. This is not yet a spacetime Lorentz spinor, even though the continuum spin double cover is a useful comparator.

Use flavor- and spin-blind spatial hopping. Every split constituent configuration preserves the independent internal kernels, so the resulting exact moving payload is

    K⊗L ≅ C^350 ⊗ C^4,
    [Spin(8) generators, Spin(5) shear generators]=0.

The joint dimension is 1400; the center character is trivial for Spin(8) but odd for the Spin(5) lift. The band is protected under the specified exchanges even while spatially split. The same Feshbach theorem now gives a low-band gap lower bound min(2U,J,3J_s/2)-2v. Thus one can construct spatial and internal response channels that commute *operator-wise* instead of trying to identify an internal Standard Model charge with a spatial quadrupole that transforms under rotations. We did not derive why elementary matter should carry the extra spinor register, or why the spatial Spin(5) deformation should yield ordinary Lorentz transformations. The center-neutral trion may couple through its separate spinorial response, but no physical gravitational universality follows without deriving its stress-energy and common causal cone.

## Verification and limitations

Replay with OPENBLAS_NUM_THREADS=1 python composite.py. Standalone dependencies NumPy/SciPy. The 350 kernel and 4 spinorial kernel, pair projector identities and path recurrence are exact finite certificates; spatial eigenvalues are numerical within conservative explicit perturbative bounds. No hardware, full CI, interacting compact gauge dynamics, continuum Casimir energy or actual particle-mass prediction is claimed.
