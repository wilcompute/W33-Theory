# A symmetry-protected Dirac cone for propagating triality composites, and its finite-density obstruction

This advances the previous composite.py/md certificate in the [Life native protected-composite packet](https://github.com/wilcompute/W33-Theory/commit/487cb7d87623790859a75212a0f8c99afeadc51f), where three triality fermions with local pair projectors supply an exact 350-dimensional center-neutral common kernel, and an additional supplied spinorial factor supplies a commuting Spin(5) action on the antisymmetric four-dimensional sector, making a 1400-dimensional moving payload. Ordinary flavor-blind hopping only yielded a heavy quadratic band. Below the actual constituent hopping generates a Dirac-like dispersion, with an exact magnetic-reflection node protection and a rigorous obstruction to automatically carrying the same result into a finite-density relativistic vacuum. The cubic π-flux Dirac lattice itself is established physics; see [Kimura, Hofstadter problem in higher dimensions](https://academic.oup.com/ptep/article/2014/10/103B05/1545219), [3D Dirac interactions](https://doi.org/10.1103/PhysRevB.102.155152), and [cubic multiple-Q Dirac electrons](https://doi.org/10.1103/PhysRevB.89.085124). The project-specific result is how an explicitly bound neutral composite inherits this structure from its three constituent exchanges, including the full native internal payload.

## 1. A finite local microscopic implementation

Use the previously certified three distinguishable triality species, one particle each, hopping with amplitude t and attracted on site through density-density interaction U. In the fixed one-of-each sector the binding energy relative to an intact cluster is U times the number of unequal position pairs: 0 intact, 2U split into two sites, 3U all separated. Apply the previous coincident-particle pair projectors selecting triality K (dimension 350) and, if supplied, the independent shear spinor common antisymmetric kernel L (dimension 4). Then the full Hamiltonian on their reducing subspace factors exactly into a three-body spatial Hamiltonian tensored with I_350 or I_1400, even when the constituents separate.

Now supply a *common ordinary scalar* gauge hopping sign for each constituent:

    u_j(x)=(-1)^(sum_(i<j)x_i),  j=1,2,3.

Every cubic elementary plaquette has Wilson sign -1. This is not the Spin(8) center connection: the three distinct triality central characters multiply to +1, whereas the common scalar sign multiplies to u_j³=u_j. All six shortest three-constituent hop orders therefore add with composite matrix element

    -3t³/(2U²) u_j(x).

This conclusion uses microscopic constituent hopping only; no direct composite hopping term was inserted. A scalar link acts on the internal tensor as identity, so its exact factorization persists for arbitrary supplied scalar signs. To test a massive Dirac comparator, also add a supplied scalar staggered onsite energy (m/3)(-1)^(x+y+z) to each constituent. The intact cluster sees mass m; subdividing m evenly preserves the triality interchange symmetry at the microscopic level.

The nearest-neighbor effective cluster model has an eight-sublattice cell and three spatial matrices

    Gamma_1 = X⊗I⊗I,
    Gamma_2 = Z⊗X⊗I,
    Gamma_3 = Z⊗Z⊗X,
    beta = Z⊗Z⊗Z.

They mutually anticommute and square to I; all 16 Clifford identities are checked exactly. With a midpoint Bloch gauge, the third-order Hamiltonian centered at its common binding shift is

    H_D(k) = -3t³/U² sum_i cos(k_i) Gamma_i + m beta.

Energies are ±sqrt[m² + 9t⁶/U⁴ sum_i cos²(k_i)], each with multiplicity four. The eight-dimensional representation of the four Dirac matrices consists of two four-component Dirac copies, not a single chiral particle. At the magnetic Brillouin zone corner K=(π/2,π/2,π/2), the dispersion is relativistic to leading spatial order, with dimensionless limiting velocity 3t³/U². The internal payload attaches without mixing to both branches.

## 2. Exact finite-coupling protection of the massless node

At zero staggered mass the full microscopic spatial Hamiltonian has simultaneous magnetic translations M_i translating all three constituents along axis i, with phase product (-1)^(sum_a sum_(j>i)x_(a,j)). The resulting relations use the odd number of constituents:

    M_i M_j = - M_j M_i, i != j,
    M_i² = T_(2e_i).

At K, T_(2e_i)=-I, hence M_i²=-I. Each coordinate inversion R_i, x_i→-x_i, preserves the hopping signs (they depend only on coordinate parity), and preserves the relative attraction. These reflections commute with one another and square to I. At K, R_i M_i R_i = M_i^-1 = -M_i, and R_i commutes with M_j for j≠i.

Therefore, at this momentum, choose a joint R_i eigenvector within any energy eigenspace. Applying each M_i flips its corresponding reflection eigenvalue only. All eight parity signatures occur in the *same* eigenspace and are mutually orthogonal. The 8-fold degeneracy holds for all finite couplings where these symmetries are unbroken, independently of truncating perturbation theory. For sufficiently small t/U the isolated intact-cluster band has precisely eight spatial states at each magnetic-cell momentum, so the corner is an exact unsplit node.

Our verifier reconstructs the full 32,768-dimensional coordinate basis in the 4³ torus magnetic cell, including both relative constituent positions. It verifies exact integer monomial matrices for M_i and R_i, their simultaneous commutation with the full spatial hopping and binding matrices, all six squares, nine mixed relations and six magnetic-translation/reflection pair relations. At this discrete momentum all entries are integers: the exponential Bloch factors are checked within 1e-12 of real ±1 and rounded to the exact signed representation before the operator tests.

This is more than an exact level crossing. In the analytic continuous Bloch fibers of the infinite relative-coordinate problem, the isolated cluster projector at sufficiently small t/U is analytic near K, since the unperturbed rank-eight subspace is separated by 2U and the hopping has bounded norm uniformly in volume. Let D_j be the physical momentum derivative of the full Bloch Hamiltonian projected onto that eightfold energy eigenspace. Differentiating magnetic translation covariance and restricting to this eigenspace eliminates the derivative of M_i, because H there is scalar. Hence D_j commutes with all M_i. Similarly reflection covariance gives R_i D_j R_i = (-1)^delta_ij D_j. Choose a joint reflection eigenvector phi; the states M_S phi for all subsets S form a regular eight-dimensional Clifford basis. A D_j with these symmetries is fixed by D_j phi, proportional to M_j phi, and its action on all other slots follows from commutation with every M_i. It is a scalar right-multiplication generator. Thus the three Hermitian projected velocities anticommute exactly and their squares are nonnegative scalars. The analytic strong-binding expansion gives their leading magnitude 3t³/U², with O(t⁴/U³) correction, so they are nonzero for sufficiently small t/U; cubic rotations of the scalar π-flux pattern (up to a scalar gauge transformation) equalize the magnitudes. This proves a local doubled, untilted Dirac cone at finite sufficiently weak coupling. It does not prove a relativistic dispersion away from the node, an emergent Lorentz group on the full many-particle system, or microscopic chirality. The explicit staggered mass breaks the protective magnetic translations.

## 3. Uniform control and actual finite Hamiltonian replay

For clarity set U=1 in the verifier. Let P project onto intact clusters, Q=I-P, d0=2U, v=18t, and w²=18t². The latter is the exact squared P-to-Q hopping norm: different intact clusters have disjoint sets of first split states, and there are 18 elementary ways to leave one cluster. With m nonzero, the scalar staggered field has norm ≤|m| throughout this one-of-each sector. The isolated low-energy band remains separated from broken clusters by at least 2U-2(v+|m|); the same estimate with min(2U,J,3J_s/2) applies if the full supplied internal parent is included.

Within the exact reducing payload sector, the Feshbach equation uses

    Sigma(E) = -B [D + A + M - E]^-1 B†,

where B=P H_t Q, A=QH_tQ, D=QH_bQ ≥ d0, and M=QH_mQ. Since the P block has norm |m|, all of its low-band eigenvalues are ≤|m| by min-max. It follows that |E|≤e_b=|m|+w²/(d0-v-2|m|). Define a_e=v+|m|+e_b. If a_e<d0, the resolvent expansion through second insertion yields

    (1 + 18t²/(4U²)) E ≈ m beta + S2 t² + S3 t³ + S4 t⁴.

Here S2=-9/U, S3 is the above Dirac hopping coefficient with t³ removed, and S4 is a scalar because at order four a complete cluster cannot hop to a distinct site on this cubic lattice. The exact irreducible virtual-path census on the infinite cubic lattice gives

    S4 = -165/(4U³).

For the numerical L=4 torus there are additional four-step winding paths, whose scalar addition is -9/(4U³); thus S4=-43.5/U³. The exact rational path enumerator confirms the infinite local coefficient independently of the finite torus. For the above truncated Feshbach expression a conservative error in the effective equation is bounded uniformly over volume by

    (w² |m|)/d0²
    + w² [2v(|m|+e_b)+(|m|+e_b)²]/d0³
    + w² a_e³/[d0³(d0-a_e)].

The first term discards the Q-mass insertion, the second discards the second-insertion terms involving mass or E, and the third bounds the remaining geometric series. For |m|=O(t³/U²) the absolute error is O(t⁵/U⁴). Dividing by the velocity scale yields O((t/U)²) on the centered rescaled dispersion. This is the same strong-coupling limit used to justify a bound cluster; it drives the bare speed to zero if t and U remain in fixed units with t/U→0. A common light cone with a physical photon still requires derivation rather than an arbitrary rescaling.

The verifier constructs and solves the actual 32,768-dimensional spatial Bloch fibers of the 4³ torus by self-consistent eight-dimensional Feshbach eigenvalue equations, evaluating the large sparse resolvent with a convergent Neumann series. Matrix equation residuals are <1e-12. It tests twelve momenta, couplings and masses. At t/U=.03, in units 3t³/U² the actual half bandwidth at k=(0,0,0) is 1.72452 (normalized effective prediction 1.72506), at k=(π/2,0,0) 1.40806, and at k=(π/2,π/2,0) .995652. The massless node k=K has half-width at numerical roundoff and is exactly protected by the above operator theorem. For supplied m=.4*3t³/U² the measured node mass is .398917 in these units (including the kinetic normalization). This is not a predicted observed particle mass.

## 4. Finite density: a strong repulsion and the end of naive independent flavors

At finite density the unrestricted internal modes permit multiple constituents of the same species at a site. To test a stable comparator, restrict each species to a single fixed internal direction (or impose a supplied at-most-one-per-species constraint). The native fully polarized product direction in the previous triality 350 kernel can be chosen exactly: (e0-i e1)⊗e4⊗e1 in the vector, even-spinor and conjugate-odd-spinor ordered coordinate bases. The verifier constructs all three pair Casimirs and checks each product direction lies in the 56-dimensional pair channel, so this polarized restriction is a genuine invariant native sector, not an arbitrary flavor fit. The extra supplied Spin(5) spinor register is not included in this finite-density polarized comparator.

The local interspecies attractive Hamiltonian is bounded below extensively under these onsite occupancy constraints. In the intact-trion sector two neighboring trions block six primitive virtual hopping excursions (three in each direction). Every missing excursion would have lowered energy by t²/(2U), yielding the leading nearest-neighbor composite repulsion

    V_eff = +3t²/U.

The third-order composite hopping remains 3t³/(2U²). Their ratio is 2U/t, which diverges in the strong-binding Dirac limit. Thus filling the lower Dirac band to reinterpret its upper/lower branches as a relativistic particle-hole vacuum cannot be justified by simply keeping a single-composite dispersion: the interaction scale overwhelms its velocity. This is the standard strong-coupling trionic repulsion (e.g. [Titvinidze et al.](https://strathprints.strath.ac.uk/60703/1/Titvinidze_etal_NJP_2011_Magnetism_and_domain_formation_in_SU_3_symmetric_multi_species_fermi_mixtures.pdf)); the project-specific statement is its exact applicability to this native polarized sub-sector. The scalar π flux does not remove the second-order repulsion because each outward/back phase cancels.

As a finite-density control, use a six-site ring with two same-species particles of each of the three types (total six fermions). The exact CAR Hilbert space has binom(6,2)^3=3375 states, of which 15 are intact two-trion configurations. Exact integer/fraction matrix checks give the entire second-order operator diagonal -6t²/U+3t²/U*N_adjacent and the third-order hopping operator exactly equal to that of two spinless fermionic trions with the correct exchange signs. At t/U=.025 the full finite ground energy is -0.00380857806U, effective prediction -0.00380783780U, intact probability .998067 and conditional adjacency probability .000220937. The numerical nearest-neighbor suppression confirms strong repulsion, not a finite-density relativistic gas. At t/U=.1 intact probability .966352 and adjacency .00289237. This ring has no independent three-dimensional π-flux cone; it isolates the scattering/interaction issue.

The complete 1400 payload also has an independent obstruction. Pick two identical antisymmetric spinor triple states built from the same three orthogonal directions in C⁴. Each single-constituent reduced spinor is diag(1/3,1/3,1/3,0). If one constituent from each cluster meets at a site, the same pair-symmetric projector that annihilates all constituent pairs *inside* either original trion has cross-cluster expectation

    Tr[P_sym (rho⊗rho)] = (1+Tr rho²)/2 = 2/3.

The variance is 2/9, so the product of the two intact spinorial states is not even an eigenstate of that cross pair interaction. In particular the prior one-trion no-leakage theorem does not extend to arbitrary multiple trions: cross-pair collisions can act nontrivially on internal payload. The projector expectation is an exact diagnostic rather than a full scattering amplitude. Both the strong repulsion and cross-kernel obstruction must be faced in any proposal that derives a many-body relativistic vacuum.

## Conclusion and replay

There is a controlled progression from the supplied local constituent exchange model to a symmetry-protected *propagating doubled Dirac composite*, carrying the previous exact neutral internal payload in the fixed three-particle sector. Its cone survives all virtual split histories because of the independent internal kernel, and its zero node is protected at finite coupling by magnetic translation/reflection algebra. The newly exposed ratio V_eff/t_eff=2U/t and cross-trion spinor obstruction are equally important: a relativistic spectrum does not establish an interacting relativistic vacuum. No native selection of the supplied scalar π flux, charge-conjugate fundamental species, chiral mirror elimination, common photon velocity, physical cosmological Casimir contribution, causal continuum at fixed primitive scales or full TOE is claimed.

Run OPENBLAS_NUM_THREADS=1 python trionrel.py. Dependencies NumPy/SciPy. The exact operator node test and virtual path census are independent of the numerical Feshbach and six-fermion eigenvalue calculations.
