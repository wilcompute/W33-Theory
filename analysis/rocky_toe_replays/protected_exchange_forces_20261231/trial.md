# Center-neutral fermionic triality composites and a six-state quantum frame selector

This advances the preceding [native-eight-torus Spin(8) triality certificate](https://github.com/wilcompute/W33-Theory/tree/352878df9b94ed3bfa8efcd4de636fe12833ae2c/analysis/rocky_toe_replays/causal_exchange_and_quantum_records_20261231) and its precursor [native Majorana winding geometry](https://github.com/wilcompute/W33-Theory/tree/74f4220be225c83d67e88eb7ddf8514d124d98eb/analysis/rocky_toe_replays/tetrahedral_winding_and_exchange_20261231). The previous investigation showed that the complete equal-mass triality set has 8 periodic and 16 antiperiodic flavors for every nonidentity central holonomy. The prior positive-sea Casimir stability condition is strictly n_periodic > 7 n_antiperiodic / 8, so at least seven neutral fermion colors were missing. Instead of adding unrelated fundamental fields, investigate native odd-particle composites.

## 1. A center-neutral odd composite already exists inside triality

Reconstruct all sixteen hexagonal rotation systems on the Heawood graph from the cyclic Fano plane. Opposite orientation identifies eight unoriented toroidal maps. As previously, their eight labels index eight Jordan-Wigner Majorana directions gamma_i. Use their even and odd eight-dimensional chiral blocks for S+ and S-, alongside V, the original real eight-dimensional vector action. On their full 512-dimensional tensor space,

    A_ij = v_ij⊗I⊗I + I⊗(gamma_i gamma_j/2)_+⊗I
                           + I⊗I⊗conj((gamma_i gamma_j/2)_-).

The conjugate odd spinor is equivalent to the ordinary odd spinor; this convention lets the explicit Clifford tensor be invariant literally. The nonidentity central elements z have one positive and two negative character values on V,S+,S-. Hence

    chi_V(z) chi_+(z) chi_-(z) = +1.

Every triple state is center-neutral. If each constituent is a spatial fermion in a different triality multiplet, a composite creation operator with one creation operator from each species is odd under total physical fermion parity. This statement does not assign independent fermionic statistics to the original finite label register. It is a conditional realization in a supplied spatial matter theory.

The tensor T_ijk = (gamma_i)_{j+,k-} is the invariant triality tensor. Its norm squared is 64 and all 28 equations A_ij T=0 hold exactly. This is the Clifford version of the standard octonionic triality tensor, whose algebraic setting is explained in [Chenevier and Renard, Triality and functoriality](https://gaetan.chenevier.perso.math.cnrs.fr/articles/triality_arxiv.pdf) and [Baez, The Octonions](https://math.ucr.edu/home/baez/octonions/node7.html).

## 2. Full native internal spectrum and a nontrivial neutral band

Define C = -sum A_ij^2. Numerically convenient exact Gaussian integer matrices are obtained by multiplying all generators by two and hence C by four. Verifier multiplies sparse integer-valued complex128 matrices with a checked l1 bound on every accumulation: maximum absolute product-sum bound 58,095,304,704 < 2^53. Therefore the rounded-to-machine-doubles representation incurs **no** floating point rounding for the integer products used in the certificate. Verify the annihilating polynomial

    C(C-12I)(C-16I)(C-24I) = 0.

Then exact polynomial-projector traces and idempotency establish the complete spectrum

| Casimir | multiplicity |
|---|---:|
| 0 | 1 |
| 12 | 56 |
| 16 | 105 |
| 24 | 350 |

The 56 is not a numerical coincidence. For each of the three constituents a, differentiate T using that constituent's generator only. With twice-normalized generators let D_a be the 512×28 matrix of resulting vectors. We find

    D_a†D_a = 64 I28,
    D_a†D_b = -32 I28 (a ≠ b),
    D_0+D_1+D_2=0,
    C D_a=12 D_a.

Thus their span is exactly two adjoint modules. Under the diagonal Lie algebra each map is adjoint-equivariant: acting on A_i^(a) T reduces to the commutator of generators since A_j T=0. Its multiplicity rank is exactly 2. The whole 56-dimensional band is physically center-neutral, and in the supplied three-fermion realization it is odd. A model parent J(C-12I)^2 gives that entire band energy zero, with gap 16J. It commutes with Spin(8) and its triality automorphisms. No arbitrary center-neutral color label was added to the representation.

In the earlier matched-mass independent-fermion Casimir comparator the leading coefficient is proportional to 8*n_periodic-7*n_antiperiodic. It was -48 for the unrestricted elementary triality triplet. If a full 28-dimensional center-neutral adjoint were an independent propagating low-energy fermion band, the coefficient would be +176; for the full pair of adjoints, +400. The algebra therefore supplies far more than the seven required neutral directions.

**Crucial boundary:** no new independent particle species or Casimir contribution follows from an internal tensor product alone. Bound states can dissolve at short circumferences or be double-counted against constituent states. A controlled binding, spatial hopping/dispersion and vacuum spectral-density derivation that includes composites without double counting is required; this is at most a possible *effective finite-length* stability repair, not a proof against ultraviolet collapse. The mass equality also remains a supplied assumption.

## 3. A restriction on pairwise dynamical formation

Could a triality-symmetric pairwise Spin(8)-invariant interaction naturally isolate the adjoint band? For each distinct pair of constituents the tensor product contains one 8 and one 56 (of Casimirs 7 and 15 respectively, each occurring only once). Direct verifier checks the annihilating pair-polynomial identity for each pair. Let P_ab be the projector onto its 8. Then

    P_ab=(15I-C_ab)/8,
    sum_(a<b) P_ab=(24I-C)/8.

The latter is also checked as a complete 512-dimensional operator identity. On each pair every Spin(8)-invariant interaction is an affine combination of P_ab and I by multiplicity-free decomposition. Triality exchanging the three pairs imposes common coefficients. Therefore every such triality-symmetric pairwise parent is affine in C on the single-occupancy triple sector. A nonconstant one favors either the singlet or the 350, **never the desired 56 adjoint band**. This proves an obstruction to obtaining the proposed light neutral carrier from merely a triality-symmetric exchange sum. At least more general multi-constituent terms or ancillary dynamics are needed. The polynomial parent above is one explicit such model, not a derivation of its interactions.

**A simpler alternative actually survives:** use the frustration-free pair parent H_pair = J sum P_ab. Its common kernel is the 350-dimensional Casimir-24 sector, with gap J. All its directions are also center-neutral and fermion-odd in the three-constituent realization. Thus a purely pairwise, Spin(8)- and triality-symmetric parent can select a larger candidate neutral composite band without the higher-body polynomial. Its formal independent-band leading Casimir coefficient would be +2,752. No spatial masses, independent spectral density or physical binding were derived, and the cost of 350 effective low-energy fields would be substantial. This is a simpler internal Hamiltonian construction, not a claim that 350 emergent particles exist in nature.

## 4. A hard, symmetry-equivariant frame selector

There is a distinct selection route that does not require extra colors. Label the three nonidentity central holonomies z by the unique triality character that sees +1. Let r mark the omitted triality representation, the other two forming the physical parity pair. If r=z, both remaining species see a negative sign and the previous collapse channel is present. If r≠z, one is periodic, one antiperiodic. Thus the exact relational condition is

    chi_r(z) = -1.

No particular triality label is picked; the condition is invariant under simultaneous S3 permutations of r and z. Make both registers quantum. On the six allowed ordered flags (r,z), permit a single-coordinate switch whenever it preserves this condition. Their graph is C6. The Laplacian H=J(2I-A) has spectrum

    {0,1,1,3,3,4} J.

It has a unique, exactly triality-symmetric ground state uniform over the six flags, with gap J. Both registers have uniform marginals: the orientation is genuinely relational rather than a selected absolute label. All six S3 equivariance identities are checked. The rule can be expressed as the constrained eigenvalue -1 of the joint diagonal character operator, or as a supplied discrete gauge constraint. It is not automatically generated by the 28 native bilinears.

A fixed-energy soft penalty for the forbidden flags cannot replace the hard condition when the prior collapse really extends to arbitrarily small length L. Let a bad basis state have diagonal energy -c/L^p+o(L^-p), c,p>0. Add *any* Hermitian operator B(L) of uniformly bounded norm, including coherent mixing with the six good flags. Rayleigh-Ritz on that bad state gives E_min≤-c/L^p+o(L^-p)+||B||, which tends to minus infinity. Thus ordinary quantum superposition is no cure. A microscopic relation excluding the unbalanced sector exactly, an unbounded stiffness at the same order, or a new ultraviolet response is necessary. The C6 selector demonstrates a coherent, symmetry-preserving *conditional* construction rather than claiming the relation has been derived.

Replay: OPENBLAS_NUM_THREADS=1 python trial.py. Dependencies NumPy and SciPy. Frozen trial.json contains exact integer-valued certificate results; the small graph eigenspectrum is checked numerically against the exact cycle spectrum. No prior JSON, code or hidden fit is needed.
