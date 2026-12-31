# Matter-selected lifts, metric response and cross-face cooperative correction

This extends the [cooperative frame selection packet](https://github.com/wilcompute/W33-Theory/tree/84f93d8299b1af85b4cd5683274d91188ec69625/analysis/rocky_toe_replays) and the [quantum frame repair](https://github.com/wilcompute/W33-Theory/tree/72f64eafa8075e404d12c6b4e6f6b52ea1363054/analysis/rocky_toe_replays). The parallel [Pass 13166](https://github.com/wilcompute/W33-Theory/blob/6e29d574f7dfca66ad10eb0e87bf5814109c2171/analysis/PASS13166_LAW.md) found that copying fidelity can favor a tetrahedral A2^3 law against other A2^3 laws but fails against enlarged A5A1/D5 competitors; its correction is [c39ae243](https://github.com/wilcompute/W33-Theory/commit/c39ae243800d59cb92573b3127962d44a9e5a620). The present result does not compare those gauge algebras. It gives a physically explicit conditional zero-temperature fermionic selector for ordinary/projective Clifford lifts, and a new cooperative route around the previous restricted barrier. Run `OPENBLAS_NUM_THREADS=1 python space.py` with NumPy and SymPy.

## 1. Zero-temperature lift selection from fixed fermion charge

The earlier model used thermal single carriers in six separate Coxeter relator rings (three four-site square rings, three six-site hexagon rings), with eight internal carrier states. The Clifford hopping around each square/hexagon has Wilson unitary W=(g_i g_j)^m, m=2/3. Gauge transformation reduces it to eight scalar rings with boundary phases, and the 4096 possible assignments of the four face-compatible Clifford generators give all possible choices considered here.

Use fermionic many-body Fock occupation with conserved total charge, and positive scalar hopping magnitudes. For any scalar ring with strictly positive hopping weights a_j and arbitrary fixed real onsite energies, the ground energy E(phi) satisfies

    E(phi) >= E(0), with equality only at phi=0 mod 2pi.

The elementary proof is the Rayleigh quotient comparison after taking componentwise absolute values, plus irreducibility/Perron-Frobenius: the unique zero-flux ground state is nonvanishing, and equality requires hopping phases to align consistently around the ring. In the eight-channel lift, no one-particle mode can lie below E(0), and the degeneracy exactly at E(0) is the multiplicity of eigenvalue +1 of W. Thus filling the lowest eight fermionic orbitals on this ring gives >= 8 E(0), with equality iff W=I. No separate conservation of phase-eigenchannel charges and no thermal bath is needed. The argument works even if the next excited orbitals from other channels cross the nonzero-phase orbital branches. Numerical checks on 24 randomly weighted rings confirm strict excess for just one nontrivial phase and seven trivial phases.

If each of the six loops has independent charge eight, this strictly selects the same nine ordinary S5 lifts as the earlier thermal selector. All nine have character two copies of the four-dimensional standard representation, so the same noiseless qubit. The charge prescription and the microscopic presence of these fermionic channels still need independent derivation.

### One common particle reservoir

For uniform identical hopping h in all six loops, there is a common absolute lower bound -2h per occupied orbital. In the ordinary strict-positive lift all six Wilson matrices equal I, so there are 48 orbitals at this bound. The code evaluates the exact integer dimension of ker(W-I) for each of the 384 two-generator relators and sums these over all six loops and all 4096 assignments. The largest capacity of any *rejected* assignment is 44 (81 assignments). Exactly nine assignments have capacity 48. Therefore any global fermionic charge N=45,46,47,48, shared freely across the six common-strength rings, selects *only* the nine ordinary lifts at zero temperature. For N<=44 at least one rejected assignment still saturates the bound. This is an exact minimal high-capacity selection threshold, not merely a numerical band fit. Different loop weights remove the common ground energy and require the separately conserved loop charges or another reservoir prescription.

The complete numerical 241-sector spectrum comparison also shows other occupancy regimes, for example N=96 selects only one assignment that is neither the ordinary nor the half-filled preferred projective sign class. N=192 (holes conjugate to N=48) selects the nine ordinary lifts again. The complete charge scan is provided, although degeneracy counting outside the analytically characterized regimes uses numerical tolerance.

### A robust opposite phase at half filling

At total charge N=120 (half of 240 common-strength one-particle states), the negative levels fill, plus any zero modes. On a staggered 2m ring the filled negative-band energy per phase channel is

    −sum_(j=0)^(m−1) sqrt(Delta² + 2h² + 2h² cos((2pi j + phi)/m)).

The ordering of holonomy phases follows exactly by the positive integral representation sqrt(x) = integral_0^infinity log(1+x/t²) dt / pi. The determinant product inside the logarithm is a positive phi-independent factor times 1−2(-rho)^m cos(phi)+rho^(2m), with 0<rho<1 on the integration domain. This factor is largest at phi=pi for m even and phi=0 for m odd. Thus the negative-band minimum is π on each square and zero on each hexagon—even with a staggered mass. This is the familiar flux-phase mechanism, now applied to the actual relator-choice matrices; see [Lieb, Flux Phase of the Half-Filled Band](https://arxiv.org/abs/cond-mat/9410025).

Exactly seven of the 4096 assignments simultaneously achieve all of these preferred signs, all with projective disjoint-generator sign −I and braid-loop sign +I. Their lifts have the nontrivial double-cover relations, not the ordinary S5 relations. The common-strength N=120 explicit Fock filling agrees exactly with this sign-selecting set. This is a conditional occupancy-induced change of the protected algebra: low filled bottom multiplet vs half-filled negative band. It does not identify the physically correct charge density.

## 2. Exact metric-dependent frame-defect energy

Attach the four adjacent color exchange amplitudes to the four directed-generator bonds 01,12,23,34 of a regular triangular bipyramid in three-dimensional space (the physical positions and hopping law are supplied). A strain metric g changes the fractional squared bond lengths u_i = n_i^T(g-I)n_i, where n_i is the normalized reference bond. Use positive metric-dependent hopping a_i=h exp(-kappa u_i). Every relator alternates the amplitudes of its two generators.

At eight particles per loop and ordinary W=I, the lowest one-particle energy is exactly -(a_i+a_j), even after metric deformation, because uniform row sums give the Perron state. The total selected-lift energy is

    E_ordinary = -24 sum_i a_i.

This is additive in the four physical exchange bonds, so lift selection alone does not produce cooperative metric stress in this ordinary zero-temperature filling prescription.

For a projective square (W=-I), the lowest energy per particle is -sqrt(a_i²+a_j²). Its frame-defect energy relative to the ordinary square is exactly

    Delta E_ij = 8(a_i+a_j-sqrt(a_i²+a_j²)).

It is strictly positive when both links are nonzero, but tends to zero if either exchange amplitude closes. Frame coherence can therefore become fragile at weak geometrical links.

At equal reference hopping and kappa=1, the two eigenvalues of the defect energy Hessian with respect to the two independent fractional squared-length strains are

    common strain:       8 - 4 sqrt(2) > 0,
    differential strain: 8 - 8 sqrt(2) < 0.

Thus this frame-defect energy resists uniform fractional strain but softens differential strain. The exact metric derivative on the actual model bipyramid is recorded as a 3x3 tensor, with four independent traceless strain finite-difference verifications. It is the derivative of this particular discrete ground energy, not yet the continuum gravitational stress tensor or a claimed universal elastic modulus. The negative sign of a Hessian of the defect energy does not alone determine stability of the full geometric energy (other bonds and bare geometric terms matter).

At half filling the massive weighted square instead prefers the projective flux for *all* positive a_i,a_j:

    E_0 = -sqrt(Delta²+(a+b)²)-sqrt(Delta²+(a-b)²),
    E_pi = -2 sqrt(Delta²+a²+b²),  E_pi<E_0.

The latter inequality is strict concavity. Forty-eight weighted cases verify it numerically. The physical coupling and occupation law therefore change both lift ordering and geometric response.

## 3. Actual second-order tunneling out of the single-face trap

Return to the previous 504-defect native barycentric connection, with supplied diagonal energy E=J times the number of nonidentity edge holonomies. Supply a uniform coherent bit-flip perturbation -t sum_f X_f on the compatible face-option records. This Hamiltonian is a comparator, not derived from physical particles.

All 6048 elementary one-face energies increase by J,2J,3J with counts 1512,1512,3024. There are exactly 756 neutral two-face updates; both one-face intermediate states have energy E0+J. In degenerate perturbation theory for the *entire* E0 energy shell, the initial-state second-order diagonal shift is therefore

    delta E^(2) = - (1512 + 1512/2 + 3024/3) t²/J = -3276 t²/J.

Every initial-to-neutral-pair virtual coupling is exactly -2 t²/J. The squared norm of these off-diagonal couplings is 3024 (t²/J)² (norm 54.9909 t²/J). A four-state corridor (initial, target, and their two distinct one-face intermediates) has exact splitting (sqrt(J²+16t²)-J)/2, tending to 4t²/J; direct spectra agree.

However, checking the actual geometry reveals that **all 756 neutral targets have four neutral single-face moves**. All affected neighborhoods were re-evaluated; no downhill singles occur. Thus the initially frozen state can couple at second order into a larger network which subsequently allows ordinary first-order resonant transport. An isolated two-level model, or projection onto only the 757 initial and neutral-pair configurations, would miss these extra energy-shell states. The derived matrix elements are perturbative coefficients, not a full volume-uniform tunneling lifetime. Compare the general [Schrieffer-Wolff perturbative construction](https://arxiv.org/abs/1105.0675).

## 4. The important cooperative breakthrough: a 3J barrier, not 53–77J

The preceding packet grouped all 24 corrected faces belonging to *one old tetrahedron*, obtaining a sequential-complete-tetra-block communication barrier bounded by 53J and 77J. These were never bounds on the unrestricted record model. Look instead at a **shared original triangle**: each of its two old tetrahedra contributes six refined correction faces, three incident to original vertices and three to old-edge centers. Correct all 12 as one block. All such blocks are disjoint as sets of physical correction records, and there are exactly 252 shared triangles.

For each old tetrahedron count r of its four old faces whose shared block has been completely corrected. Its original vertex-to-tet-center defects have parity 3 minus the number of selected faces containing the vertex. Its old-edge-to-tet-center defects have parity equal to the number of selected faces containing the edge. Its face-center–tet-center loop holonomies return to identity, and the shared boundary edge effects cancel because both sides of each selected old face correct together. Therefore the exact defect energy as a function of r is

    f(r)/J = (4,4,6,6,0),  r=0,1,2,3,4.

This yields a distinct collective reduction on the old tetrahedron-dual graph: selected *edges*, rather than selected vertices, play the role of shared repairs. A matching of selected edges costs nothing above the original defect energy. Completing all four selected faces around an old tetrahedron removes its four interior defects. This route is among the configurations excluded by the earlier macro-block barrier.

For one shared-face block the 12 physical binary corrections admit an exact finite dynamic program over 4096 subsets. The local state of the remaining three old faces on each side is one of eight masks, giving 64 possible contexts. Given a partial 12-bit correction, count (a) mismatches of the six paired boundary bits across the old face, (b) changed vertex/edge defect parities on each side, and (c) the two nonidentity face-center–tet-center loop words (alternating transpositions after removing corrected bits). This gives the exact local energy of the partial block. Optimize the maximum energy along a monotone sequence of 12 elementary moves via the subset recurrence. All 64 contexts are solved. The very first shared-face block has barrier only J and endpoint energy unchanged.

Two deterministic-seeded greedy orders of the 252 shared faces produce an exact global repair path with peak 3J above the original 504-defect energy. The verifier does not simply evaluate the reduced model: it runs **all 3024 elementary face corrections on the actual native connection**, re-evaluates every affected edge holonomy, verifies every block endpoint and peak against the dynamic program, and reconstructs all 6048 canonical rank-color face links at the end. Full elementary and macro traces are retained.

A matching lower bound holds for the sequential complete-shared-face-block architecture, even if complete block steps may be reversed. Before the first selected old tetrahedron has degree two, the selected old faces form a matching and total energy remains unchanged. The first degree-two endpoint increases the macro energy by at least 2J. Immediately before the last elementary flip of this block, the still-mismatched boundary edge and the nontrivial center loop contribute two extra defects; the remaining vertex/edge contribution can compensate by at most one. Its energy is at least one unit above the block endpoint. Hence the minimum communication barrier in this architecture is exactly

    B_shared = 3J.

For completely unrestricted elementary face updates, the initial one-face gap J gives only J <= B_unrestricted <= 3J. In particular we do not claim the exact unrestricted barrier or an Arrhenius/tunneling rate. The previous 53–77J bracket remains correct for its stricter tetra-block choice but dramatically overstates the barrier available to genuinely interacting lineages.

This is the main new correction mechanism: cooperative regrouping across shared geometric faces makes repair almost two orders of magnitude cheaper in energy than treating tetrahedra as independently repairing objects. The intrinsic torus remains flat and the physical volume stays fixed. These are frame-gauge energy barriers, not spacetime curvature energies.

## 5. Scope

The new results identify three pieces of missing microscopic physics rather than bypassing them: the correct matter occupancy (ordinary/projective frame ordering reverses), the metric dependence of hopping (defects can have anisotropic stress and gap collapse), and the allowed cooperative repertoire (the correction barrier depends decisively on the allowed local lineage interactions). None is fixed by exchange counting alone. In the parallel selection study, rival exceptional algebras also defeat a copying-only selection mechanism; the present conditional lift selection is a different, concrete finite Hamiltonian comparator and does not cure that rival-law problem. No Standard Model coupling, observed particle density or gravitational field equation has been derived here.
