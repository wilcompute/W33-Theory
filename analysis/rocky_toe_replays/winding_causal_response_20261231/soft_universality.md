# Conditional gravitational universality as a measurable interaction-graph gap

The preceding mass reconstruction from wedge records fixes stress under a supplied relativistic modular law; canonical closure forces a common kinetic law under supplied spacetime constraints. Is there another independent operational target for whether our candidate information excitations actually couple universally to one gravitational field? The standard Weinberg leading soft theorem supplies such a target once a Lorentz-invariant S-matrix with a massless spin-2 excitation exists. Here we give a precise interaction-graph and approximate-error formulation, applicable to candidate discrete/continuum comparators. We do not assume the native W33 has already acquired a graviton S-matrix.

In the usual leading soft graviton amplitude, each external leg contributes its own coupling g_a times p^μ p^ν/(p·q). Replacing the graviton polarization by a soft gauge shift forces the Ward condition Σ_in g_a p_a^ν −Σ_out g_b p_b^ν=0. This is the established soft universality reasoning, see Weinberg, https://doi.org/10.1103/PhysRev.135.B1049.

Specialize to a species-preserving elastic scattering between two modes a,b with nonzero momentum transfer Q=p_a−p'_a=−(p_b−p'_b). The gauge-breaking vector residue is then R_ab=(g_a−g_b)Q. One nonzero transfer implies g_a=g_b for exact invariance. Form a graph of modes/species whose pairwise scattering process has an observable nonzero transfer; zero or untested couplings do not make an edge. A connected component has exactly one allowed common coupling, and disconnected components may retain different constants. If there is a single connected measured sector, all its gravitational couplings are forced equal, including spin-two self-coupling if the graviton species participates. The magnitude of the common coupling is not fixed.

## Quantitative finite-measurement form

For each measured edge, divide the gauge-residue vector by a calibrated nonzero positive norm of its transfer (e.g. Euclidean components in the chosen observer frame) and assign nonnegative confidence/measurement weight w_ab. The total squared residual is *exactly*

    R² = Σ_ab w_ab |g_a−g_b|² = g^T L_w g,

where L_w is the weighted graph Laplacian. If λ_* is its smallest positive eigenvalue and P projects onto vectors constant on each positive-weight connected component, the spectral gap gives the sharp stability theorem

    ||(I−P)g||² ≤ R²/λ_*.

Equality occurs on the λ_* eigenvector. This is a test in a calibrated frame, not a claim that a Euclidean norm is itself Lorentz invariant; exact vanishing of the residue is covariant. Small residuals on weak/rare processes may not tightly constrain universality: two strongly connected clusters joined by a weak measured edge have λ_*→0 as the edge weight vanishes. A common propagation cone or matched free energy spectrum alone supplies no such Ward data; one must check actual interacting soft residues.

## Candidate geometry application

In a *hypothetical supplied scattering graph* equal to W(3,3)'s point adjacency, the unit-weight graph degree 12 and adjacency second eigenvalue 2 give λ_*=10. Its incidence graph degree 4 and adjacency second eigenvalue sqrt(6) give λ_*=4−sqrt(6), approximately 1.55. Thus the 40-point geometry supplies a stronger unit-weight universality stability test than its 80-vertex incidence graph, in exactly this normalization. Neither graph is claimed to physically realize those processes. The point is an explicit quantitative gauge-universality gate that can be applied once the network supplies interacting low-energy modes and gravitational couplings, rather than equating their mass through a chosen constant.

soft_universality.py reconstructs both graphs directly, verifies the sharp graph bounds with physical elastic scattering transfers in a COM-frame comparator, checks 420 coupling vectors, and demonstrates weak-bridge invisibility and disconnected sectors. This is a graph reformulation and finite-error refinement of established soft-factor universality, not an independent derivation of the soft graviton theorem, Einstein action, or observed value of G.
