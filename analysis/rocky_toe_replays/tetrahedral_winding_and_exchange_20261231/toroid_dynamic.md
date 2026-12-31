# Quantized toroidal geometry and winding: reciprocal local tunnelling and the limits of phase pinning

## Intake and scope

Latest master [2affee8](https://github.com/wilcompute/W33-Theory/commit/2affee803c8836acab52efc832e51b5db13b6837), Life 0.127, established the eight unoriented Heawood torus face systems, their 2D ternary flat spaces, pairwise intersection only zero, and unique conditional geometric selection by each of 64 nonzero compatible phases. Parallel [4eb485a](https://github.com/wilcompute/W33-Theory/commit/4eb485a991fe8e1f47f013cbf6614e3ee2477938) reserves Pass 13163; prior completed [8bcb7c74](https://github.com/wilcompute/W33-Theory/commit/8bcb7c74d982bf90916d3a5b8c920b9e7c78bc6b) concerns quantum repair weights and growing worlds. Earlier [fbe2842e5](https://github.com/wilcompute/W33-Theory/commit/fbe2842e5) established the static dart matter selection and geometry–gauge excitation equality. The present question is whether the geometry-selection argument persists when both winding and rotation bits are quantum variables. Relevant established physics includes [Konopka, Markopoulou and Severini, Quantum graphity](https://doi.org/10.1103/PhysRevD.77.104029) and [Breakdown of a perturbed Z_N topological phase](https://iopscience.iop.org/article/10.1088/1367-2630/14/2/025005), describing dynamical geometry and local perturbations of protected winding respectively. Repo searches for Heawood dynamic geometry/winding corroborated earlier winding and material results, not an exhaustive historical audit.

## 1. An explicit autonomous Hermitian effective Hamiltonian

Use all 14 vertex rotation bits r on the Heawood graph and a compact ternary gauge field on its 21 oriented edges. Restrict to the neutral Gauss-invariant sector. Tree gauge identifies its physical basis with f∈F3^8: each entry is a fundamental cycle integral. The physical one-link electric translation on edge e shifts f by the e-th column d_e of the signed fundamental cycle incidence matrix, not exclusively by coordinate shifts on the eight chords. Every 21×2 nonzero signed local shift is distinct; including the tree-edge shifts is essential.

The joint finite-dimensional effective Hamiltonian is
H = V(r,f) − g Σ_{v=1}^{14} X_v − κ Σ_{e=1}^{21}(T_{d_e}+T_{−d_e}),
on 2^14 × 3^8 = 107,495,424 gauge-invariant basis states. V is the sum of static filled negative-band dart energies
E_l(φ)=−Σ_{k=0}^{l/2−1} sqrt(Δ²+2h²+2h² cos((2πk+φ)/(l/2)))
over the actual oriented face cycles of rotation r, evaluated at their Wilson holonomies φ. For the reported calculations Δ=1,h=.5. V(r,f) is reciprocal in the operational sense: changing the geometry changes the gauge flux energy and changing the gauge phase changes the relative geometry energy. The kinetic terms are time-independent, Hermitian, gauge invariant, and local in the original geometry-bit and edge-register labels. V is an effective nonlocal closed-circulation energy obtained after eliminating matter, not a demonstration that the same microscopic Hamiltonian generates g and κ or that matter adiabatically follows every update.

The earlier exact static theorem gives V_min on precisely the 144 joint minima: 16 oriented torus face systems, with 9 flat fields each. Of these 16 have f=0; the other 128 are the 64 distinct nonzero phases, each with two globally reversed orientations in its unique unoriented face system. The verified all-coupling equality of one flipped vertex handle cost and one pair of opposite gauge fluxes makes the one-step gap common to both elementary kinetic terms. At h=.5 it is δ=.0067840786374802065.

## 2. Exact transformation-order hierarchy

Perform BFS on the 6561-state electric translation graph, and enumerate all 2^14 rotation systems. The number of local steps to transform (r,f) to (r',f') is exactly popcount(r xor r')+d_E(f'−f), since the two kinetic generators act separately on their respective coordinates. Joint energy constraints can increase the energy barrier but not this kinematic distance. Counting every unordered ground-state pair gives:

- First winding change without geometry change: 3 local link operations, 432 pairs. The two remaining nonzero winding differences per torus have distance 5 (144 pairs).
- First change of unoriented geometry: 6 vertex reversals. There are 56 such pairs with *both windings zero*, and none with unchanged nonzero winding.
- First direct change of geometry and nonzero winding together: 6 vertex reversals + 2 link shifts, total 8, for 672 pairs. The two phases differ and are nonzero; no intermediate joint minimum occurs in a shortest history.
- Other geometry changes at fixed zero phase require 8 orientation reversals (56 pairs), or full reversal of 14 bits. This last transformation leaves the unoriented face system unchanged.
- The 144 minima are disconnected at cumulative local order≤2, become sixteen connected 9-state winding components at order3, and are all in one component at order6, because every winding component can reach its zero-flux state and these zero-flux geometries connect. Thus pinning by a *specified conserved nonzero flux* does not imply protection from geometry transitions when the flux is allowed to fluctuate.

Every count uses actual signed electric translations, not Hamming distance in an arbitrary gauge-fixed basis.

## 3. Actual perturbative matrix elements, including simultaneous joint transitions

Shift V_min to zero and call its ground projection P, Q=I−P. For a pair of ground states with total transformation distance L, the leading off-diagonal contribution to the Feshbach kernel at energy zero from its shortest histories without intermediate ground states is
−g^{d_r}κ^{d_f} Σ_{histories} ∏_{j=1}^{L−1}[V(r_j,f_j)−V_min]^{−1}.
There are no signs to cancel because the kinetic steps all have negative real amplitudes and the complementary denominators are positive. This is the first nonzero coefficient of that particular off-diagonal kernel entry. Paths visiting P and higher-order energy-dependent or folded contributions are not counted as irreducible shortest paths. This does not constitute the full low-energy expansion through order8.

The verifier enumerates all such shortest paths through order8 using exact integer recursive history counting and floating arithmetic for their actual positive matter denominators:

| (geometry flips, electric shifts) | Pairs | Histories per pair | Coefficient × δ^(L−1) |
|---|---:|---:|---:|
| (0,3) | 432 | 42 | 42 |
| (0,5) | 144 | 7560 | 3980.666667 |
| (6,0) | 56 | 720 | 166.778117 |
| (6,2) | 672 | 40320 | 2911.534911–3136.464147 |
| (8,0) | 56 | 40320 | 2325.748426 |

The mixed process is genuinely nonzero. Every one of its 8! shortest histories survives the complementary projection, with no intermediate joint minimum. Its coefficient varies across pairs even though their local transformation counts agree: virtual geometry/gauge energies are not equivalent to a pure count of exchanges. In dimensionless couplings g/δ,κ/δ its matrix element has magnitude δ C (g/δ)^6 (κ/δ)^2, while geometry-only zero-flux exchange is δ·166.778117(g/δ)^6. Winding tunnelling is δ·42(κ/δ)^3. A weak electric kinetic term strongly suppresses direct simultaneous transformations but does not produce an exact conservation law. The mixed process subgraph connects 96 of the 144 minima, with 48 isolated vertices when considered alone.

The order3 adjacency on each fixed torus is exactly K_{3,3,3}, with eigenvalues 6 (1), 0 (6), −3 (2); hence the leading winding PF vector is uniform and its intra-chart gap is 6·42 κ³/δ². The second-order energy shift is common to all minima, −(14g²+42κ²)/δ. For the irreducible fourth-order diagonal at h=.5, the coefficient of each monomial κ⁴, g²κ², g⁴ is the same for zero and nonzero winding (checked for every minimum). The lower-order folded diagonal corrections are also common if built from this common second-order scalar. We do not claim fourth-order off-diagonal completeness or an all-orders equivalence. The numerical verifier additionally constructs the 256-state product corridor for one mixed pair, retaining all shortest histories, and evaluates its exact local projected Feshbach coupling at three small finite couplings; that independent matrix calculation converges to the tabulated leading coefficient. This corridor is a supplied projection, not a diagonalization of the full 107 million-state Hamiltonian.

## 4. Quantum fluctuations defeat static geometric selection in the unconditioned vacuum

There is an exact qualitative obstruction at *all* positive g,κ. The full basis graph is connected because all fourteen bit flips and a spanning set of eight chord translations are present. The off-diagonal signs are nonpositive. Thus Perron–Frobenius applied to a sufficiently shifted negative Hamiltonian gives a unique, strictly positive ground vector. No geometry/flux basis state or nontrivial union of disconnected static sectors remains an exact ground state. This is a finite-system theorem, not a statement about spontaneous symmetry breaking in a thermodynamic limit.

All 168 Fano point automorphisms permute the corresponding A blocks, inducing automorphisms of the Heawood graph. Transport their actions to rotation systems using the parity of the cyclic order, and to gauge fields by relabeling oriented edges and taking their transformed fundamental cycle integrals. V and both kinetic sums are invariant. Global reversal of all rotations similarly reverses face cycle directions (up to cyclic relabeling) without affecting their energies. The verifier finds the orbit of the starting flat geometry under these symmetries is all 16 flat rotation systems. The unique positive ground is invariant, hence its probability of occupying each of the 16 oriented flat geometries, summed over flux fields, is exactly the same at all positive couplings. Conditional on the event that the geometry is flat, it is exactly 1/16 for each one, even though a classical nonzero frozen winding selects a unique unoriented torus.

As g=κ=ε→0⁺, standard finite-dimensional degenerate perturbation theory gives an even stronger limit. The gap above the exact static minima is positive at fixed h; the complement probability goes to zero. The first-order projected perturbation vanishes, second order is the scalar above, and third-order diagonal loops consist only of electric translations, with common counts and denominators (same δ at both intermediate states), hence a scalar. The off-diagonal third-order blocks are the sixteen K_{3,3,3} winding graphs. For their negative adjacency terms each block ground is its unique uniform 9-state vector. Any limit of true ground vectors lies in the span of those sixteen vectors. Symmetry transitivity and positivity force equal weights, so the full ground vector tends to the uniform superposition over the 144 minima. The joint probability of measuring nonzero winding and then recovering its unique unoriented torus is 128/144=8/9 in that limit; the unconditioned geometry has 8 equally probable unoriented possibilities. The phase is a *quantum correlation record*, not spontaneous selection of one absolute geometry. To select one conditional chart operationally one requires a flux measurement, imposed superselection rule, an environment or a symmetry-breaking mechanism.

## Boundaries

Run python toroid_dynamic.py to regenerate toroid_dynamic.json (NumPy, SciPy). Exact integer basis/translation, graph and symmetry checks; floating denominators and matrix comparisons explicitly tabulated. No full 107-million-state ED, no uniform thermodynamic perturbation bound, no autonomous derivation of the gauge/geometry kinetic coefficients, no photon ontology, no experimentally validated gravitational mass. Next: derive the geometry/electric kinetic moves from the original dynamical matter (rather than the static integrated-out potential), and investigate many coupled toroidal cells under an explicit local frame/flux conservation law with an actual symmetry-breaking transition.
