# Propagating orientation-dimer modes: an exact mass–mobility relation

Baseline master f32b92d, including the previous exact orientation dimer and monogamy result and the reservation of Pass 13156 on light, moving matter and record ending. We now ask whether the dimer's highly protected internal collective excitations can actually propagate, rather than calling a localized energy splitting a mass.

## Alternating strong and weak native links

Take a path of twice as many original cells as dimers, and alternate the same matched reflection-even two-pointer interaction strengths g_s and g_w. Use precisely the previous cell parent; no new pointer gate is supplied. For a fixed finite path, the fourth-order effective Hamiltonian is a sum of bond terms with weights g_e^4/J^3, up to a scalar. This follows from the preceding tree argument: cross-edge words use two occurrences of each edge and are scalar, including with unequal strengths. After division by g_s^4/J^3 the model is
H(eta)=sum_n T(2n,2n+1)+eta sum_n T(2n+1,2n+2), eta=(g_w/g_s)^4.
Here T is the same exact 16-dimensional pair Hamiltonian as before. The fourth-order effective model is now independently studied at fixed eta; taking g_s/J small first is essential. No uniform perturbation bound for the full pointer lattice is claimed.

The unique strong-dimer ground g is maximally entangled across its two four-level cells and has E0=-1/54; its excited energies above ground are

| Delta | multiplicity | first-order hop |
|---:|---:|---:|
| 7/576 | 1 | -5/2304 |
| 5/384 | 2 | -1/512 |
| 1/72 | 3 | -1/576 |
| 17/1152 | 2 | -7/4608 |
| 1/64 | 1 | -1/768 |
| 1/48 | 6 | 0 |

All 15 one-dimer excitation levels lie below the unperturbed two-particle threshold 2*7/576=7/288, so none has a free decay channel into two or more excitations at eta=0.

## Exact crossed transfer identity

Let V_mid=I4 tensor T tensor I4 on two adjacent dimers, Pg=|g><g|, Q=I16-Pg, and Hop=(<g| tensor I16) V_mid (I16 tensor |g>). Construct T in the rational nonorthonormal product basis of singlet ground columns; g is a rational null vector of T+I/54. The inner product is implemented with its Gram matrix and all formulas explicitly include its normalization. Exact contractions give

(<g| tensor I) V_mid (|g> tensor I) = (I tensor <g|) V_mid (I tensor |g>) = mu I, mu=-5/1728,
Hop Pg = Pg Hop = mu Pg,
Q Hop Q = (T-I/432) Q/4.

This is an exact operator identity, not an eigenvalue fit. Because the local strong bond and transfer operator commute, all one-dimer mass multiplets diagonalize their first-order motion simultaneously. The on-site term is identical to the vacuum term and cancels in relative excitation energy. On a periodic dimer lattice the one-excitation band of energy Delta has
E_Delta(k)=Delta+eta (Delta-1/48) cos(k)/2 + O(eta^2).
For a fixed open chain replace k by pi j/(N+1). The physical energy normalization in the supplied microscopic perturbation is g_s^4/J^3. Thus the nine mobile modes disperse through the existing microscopic interactions, while the six heaviest states are exactly flat at first order. For the lightest mode the nearest transfer is -5eta/2304 and the first-order bandwidth 5eta/576. At small momentum the minimum is at k=0 with positive kinetic curvature. This is a nonrelativistic lattice dispersion, not a Lorentz-covariant mass relation.

## Second-order transfer of dark six

On two dimers, let T_top denote the six-dimensional spectral projector onto Etop=1/432, and write the exact reduced inverse at the corresponding two-dimer excitation energy Etop+E0 as a finite sum of products of pair spectral projectors divided by Etop+E0-a-b, omitting zero denominators. Contract twice with V_mid between |top,g> and |g,top>. The resulting six-dimensional second-order nearest-dimer transfer matrix has eigenvalues

-11/3840, -37/13440, -29/10368, -31/12288, -1/384 (twice).

Each is strictly negative; none remains a dark zero at this order. Moreover the exact local selection rule (<g| tensor I) V_mid (T_top tensor I)=0, and its reversed-site counterpart, holds on the *entire* two-dimer Hilbert space, not only vacuum-to-excitation states. Therefore two successive weak links connecting distinct dimer pairs cannot transport a top multiplet excitation: a source or target would need a forbidden single-operation vacuum transition. The off-diagonal second-order motion of that multiplet occurs only through repeated adjacent weak links, not through next-nearest transfer. Onsite cross-edge words similarly have a leaf vacuum and collapse to scalar contractions, so do not contribute to the reduced-resolvent correction. The exact same-link onsite corrections from both incident bonds, after subtracting twice the vacuum shift (-5609/5483520), give a six-dimensional matrix commuting with the hopping matrix. In fact each hopping eigenspace has a scalar onsite term. Consequently the six complete second-order branches for a periodic lattice are
E_j(k)=1/48+eta²(a_j+2 h_j cos(k))+O(eta³),

| multiplicity | h_j | a_j |
|---:|---:|---:|
|1|-11/3840|-14009/2741760|
|1|-29/10368|-124211/24675840|
|1|-37/13440|-1933/391680|
|2|-1/384|-17/3584|
|1|-31/12288|-50749/10967040|

These are exact coefficients within the fourth-order effective spin model. The verifier diagonalizes the entire two-dimer 256-state model numerically for eta=.1,.04,.02,.01,.005. At eta=.005, the first-order mobile band approximation has maximum error 3.89e-8, and the second-order top-band approximation has maximum error 7.37e-10, consistent with their predicted orders. The top-band width is 1.44e-7. The exact rational certificates and numerical checks are reproducible with collective.py; the JSON is the final object after diagnostic prints.

Hence all 15 internal levels have a mechanism for mobility, but two distinct perturbative scales separate the nine directly mobile and six virtually mobile species. The second scale carries physical order g_s^4 eta^2/J^3 in this two-stage model; uncontrolled higher original pointer perturbative terms may compete, so one should take the strong-link weak-coupling limit before the inter-dimer expansion. No exact physical species identification is implied.

## Infinite-lattice result

For the supplied fourth-order effective Hamiltonian H(eta), grouping each strong dimer into a single site gives a bounded finite-dimensional local spin system, unique on-site ground, positive local gap 7/576, and nearest-neighbor bounded perturbation eta V_mid (after constants). Yarotsky's established weak-product-perturbation theorem applies in the thermodynamic limit: for sufficiently small eta, the effective lattice has a unique gapped vacuum. The lightest eigenvalue 7/576 is simple and isolated from every other eigenvalue of the infinite unperturbed excitation Hamiltonian because the next one-site level is 5/384 and the two-particle threshold is 7/288. The quasiparticle theorem of Yarotsky (Theorem 4 of https://arxiv.org/abs/math-ph/0411042) then guarantees an isolated one-particle space with real analytic momentum dispersion at sufficiently weak perturbation. The first-order hopping derived here is nonzero, giving a dispersive branch perturbatively; Theorem 5 supplies asymptotically free scattering states in that setting for nonconstant dispersion. This established theorem is used only for the simple lightest mode; the degenerate multiplet calculations above are finite-volume perturbative statements rather than independent infinite-volume proofs. No explicit numerical threshold is claimed. See also https://arxiv.org/abs/math-ph/0412040 for the weakly perturbed gapped-state setting.

The alternating geometry is deliberately supplied, not dynamically selected. The result advances the prior isolated dimer gap to a propagating quasiparticle in a controlled effective lattice, but not yet an autonomous relativistic matter spectrum, gauge-invariant chiral matter, or a uniform thermodynamic construction from the original high-weight pointer parents.
