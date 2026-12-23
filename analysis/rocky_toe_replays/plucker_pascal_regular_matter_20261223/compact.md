# Finite higher-form relative gauge comparator: deconfined endpoints, genuine block matter and a uniform mobility gap (2026-12-23)

## Scope and provenance

This follows the compact block-local auxiliary arithmetic construction immediately preceding this pass, and the native matter patch report in dbc7fb66b4b5a343e2d66581715ee76a9358fa9c. Incoming master 00227a859efce9a4d6a2ce387b44a8cc0f76c089 adds distinct native finite-field helicity codes, canonical curvature constraints and ring exchange. I used its actual 15m × m × m skew exterior translation geometry and its spin-one chain ranks as a cross-check, not the higher-spin null-character spaces. This pass independently constructs a dual **two-form** gauge code, using ordinary directed cellular incidence. Primary references: Gaiotto, Kapustin, Seiberg, Willett, Generalized Global Symmetries, https://arxiv.org/abs/1412.5148 and https://doi.org/10.1007/JHEP02(2015)172 ; electric/magnetic lattice duality, https://doi.org/10.1016/j.nuclphysb.2013.08.014 (2D electric/magnetic lattice duality context); three-dimensional toric-code excitation and dual-lattice conventions, https://doi.org/10.1088/2058-9565/ae799e . The topological code and generalized symmetry principles are established mathematics. The project-specific contribution is their precise charge-lattice application, native chain/path replay and coupled defect-motion comparator.

## 1. What finite residue can actually survive the compact matter constraints?

Use the preceding exact compact character lattice, partitioned into B blocks of sizes m_b. Write the magnetic lattice as L_mean ⊕ R, where L_mean contains the block integer means with global mean integral, and R = ⊕_b A_(m_b−1)/K consists of fractional zero-sum relative cocharacters. The character generators u_b=1_b/m_b and s=1/N times the all-ones vector annihilate R exactly. Relative generators v_i=K P_b e_i evaluate integrally, with v_i((e_j-e_k)/K)=delta_ij-delta_ik.

Take the finite relative subgroup H = (R/q)/R, identified with R/qR, rank N−B over Z_q. This is well-defined inside the compact torus via n/q for n in R. Under local gauging of this subgroup as an electric one-form symmetry, a genuine original Wilson character e must obey

    <e,n> = 0 mod q for every n in R.

Every genuine unit block-average matter character u_b and the global character s satisfy this. Every primitive relative v_i in a block with m_b>1 fails, because it evaluates to ±1 on a relative root. The arithmetic mean generator z=s-u_0 is also neutral under H, so the prior local auxiliary mean torsion removal remains compatible.

This finite subgroup is deliberately **not** just the old residual Higgs group Z_d × product Z_m. Original integer cocharacters exponentiate to the identity at 2π, and a monopole rejected by old hard Higgs constraints is not a finite residual-group magnetic particle. The following model describes relative cocharacter **residues** promoted to independent finite two-form degrees of freedom. It is not a theorem that old confined integer monopoles deconfine under their previously fixed Hamiltonian.

There is a nontrivial storage cost if all relative residues are retained faithfully as independent finite topological channels. On a three-torus the supplied tensor-product model below has degeneracy q^(3(N−B)), not merely q^3. Native sparse patches (N=27360, B=4) give exponent 82068; all 1575 fifteen-site patches plus 3735 singleton blocks (B=5310) give exponent 66150. A smaller set of channels may retain only a quotient of the original relative residue information. We have not proven that every interacting topological realization of the same abstract group must factor this way; the degeneracies are exact for the constructed decoupled BF comparator.

## 2. Local one-form Stueckelberg mechanism and what it removes

On the external lattice, introduce relative finite link variable A and plaquette variable B. For a Z_q link gauge parameter lambda define

    A -> A+lambda
    B -> B+d lambda
    F=dA-B.

Then F is exactly invariant and dF=-dB. Because lambda may be any one-cochain, the first gauge can eliminate A completely; no separate relative photon is forced by this construction. To obtain the two-form toric code on the remaining F, supply the additional symmetry F -> F+d mu, with mu an independent one-cochain. These two transformations can coexist (the second acts oppositely on B with A fixed). This is a modeling choice, not a derived phase transition.

An original relative charged Wilson loop W_e(C) transforms by omega^(<e,lambda(C)>). A contractible loop with a spanning surface can be made invariant by inserting a surface operator with opposite transformation under the FIRST gauge; the second symmetry must also be respected. Hence a relative-sensitive point charge is not a genuine unrestricted Wilson character in this final theory. Block-mean charges remain genuine under both transformations. The 2-form sector trades relative electric point transport for magnetic point transport plus electric flux loops. This is why it does not contradict the previous Higgs-vortex string theorem.

Verified 2,100 exact modular identities of the two transformations, their curvature relation and covariance for q=2,3,4,5,6,9,15, and 170,064 exact local relative character/root arithmetic checks.

## 3. Native external 2-form CSS Hamiltonian

For each plaquette put a q-level register, with X shift and Z character obeying ZX=omega XZ. Write B1,B2,B3 for vertex-edge, edge-face, face-cube incidence. Boundary squares vanish integrally. The standard direct finite projector Hamiltonian is

    H_B = J_E sum_edges (1-P_X(B2[e,:]))
          + J_M sum_cubes (1-P_Z(B3[:,c])),

where P_U=(1/q)sum_{j=0}^{q−1}U^j projects onto U=1. All terms commute since B2 B3=0; the electric X constraints are the 2-form gauge transformations. Any nonzero electric syndrome is an edge cycle (B1 B2=0). The magnetic syndrome is the cube scalar h=B3^T F. On a connected periodic cubic lattice, sum_c h_c=0. On these native covers there are no edge self-loops and no cube self-loops; a nonzero syndrome of either species cannot have weight one. Magnetic pairs are attainable, hence if J_E=J_M=J the exact spectral gap of H_B above its ground manifold is 2J (with electric and magnetic excitations both allowed). If X checks are enforced as exact gauge constraints, only the magnetic part remains physical.

For the actual binary 3-torus refinement, choose exterior translations on Z_(15m) × Z_m × Z_m as (1,0,0), (2,1,0), (4,0,1), using the skew cubical complex. Its universal cover is ordinary Z³, quotient by a rank-three period lattice, and topological space is T³. Thus H²(T³,Z_q)=Z_q³ for all q (including composite).

Exact direct finite chain ranks:

| m | vertices / cubes | plaquettes | rank B2 | rank B3 | q-ary logical coordinates |
|---|---:|---:|---:|---:|---:|
| 1 |15 |45 |28 |14 |3 |
| 2 |120 |360 |238 |119 |3 |

Replayed ranks over p=2,3,5,7, and unit nonzero integer Smith pivots on both boundary matrices for m=1. The q-composite ground count follows generally from integral torus homology, not field diagonalization. One independent relative sector has q³ ground degeneracy.

A dual path between two cubes supplies an oriented plaquette X string with magnetic syndrome +a and −a at the endpoints. It commutes with every X check and produces no intermediate cube violation. Its energy is exactly 2J_M independent of length, a rigorous deconfined endpoint statement for the Hamiltonian. Actual native replay verified all 7,245 unordered cube pair shortest paths: m1 105 (max distance2), m2 7140 (max6). Native m2 histogram: distances 1/2/3/4/5/6 have counts 360/1080/1920/2100/1320/360. This is a genuine exact nonconfining finite *two-form defect*, not a weak-coupling compact U(1) monopole proof. Electric loop excitations still cost energy by syndrome length.

## 4. Promote endpoints to actual mobile gapped quantum excitations

The preceding string operation alone could be a static control. To give the endpoints an autonomous Hamiltonian motion, let h_c be cube charge. For each dual edge/plaquette f, use a local term X_f conditioned on one endpoint carrying nonzero residue a and the other zero, along with its Hermitian reverse, so the charge is transferred without changing its value. Sum over the allowed nonzero residues and all edges, with hopping strength t. Distinct condition projectors select orthogonal source configurations. The hopping commutes with all X checks (the h projectors do, by the boundary identity). It conserves the number n of nonzero cube charges. It vanishes identically on the entire zero-charge sector, so no ground-state renormalization.

For fixed n the adjacency has at most 6n moves, since every occupied cube has six neighboring faces. The same norm bound applies to the full quantum adjacency with phase-valued unitary blocks: triangle inequality in each row and the Schur bound give ||T||<=6tn. Hence

    E_n >= n(J_M−6t)

above the zero-charge sector. For t<J_M/6, the full model has a uniform gap at least min(2J_E,2(J_M−6t)) above its exact ground manifold, because periodic nonzero net-neutral excitation count is at least two and the electric energy nonnegative. If X gauge constraints are exact, omit the first bound.

For q>=3 fix opposite labels +1 and −1, and use the trivial logical-X sector (a basis state at each syndrome obtained by X translations of a simultaneous +1 logical-X vacuum, so closed X strings act trivially). The distinct two-particle problem is exactly hopping on ordered distinct cube pairs. t/J_M=0.05 results:

| native cover | pair basis | directed transitions | lowest energy / J_M | rigorous bound |
|---|---:|---:|---:|---:|
| m=1 |210 |2340 |1.4376498364 |1.4 |
| m=2 |14280 |169920 |1.4039295508 |1.4 |

Sparse numerical diagonalization used independent pair adjacency; the norm lower is analytic and volume-uniform. These are mobile gapped finite gauge defects, not Weyl particles or relativistic dispersions. They have supplied number-conserving hopping, no local creation/annihilation processes in H, no dynamical scattering beyond exclusion, and no physical mass prediction.

## 5. Genuine diagonal electric charges: exact local integer lift and coexistence restriction

A finite additive residue cannot intrinsically determine a conserved nonzero integer electric charge: every homomorphism Z_q -> Z is zero. One may assign charge modulo ordinary integer local particles (symmetry fractionalization), but exact Gauss charge needs additional information.

A constructive extra register is integer matter charge n_c on the external dual vertices, and diagonal compact U(1) electric flux E_f on their links, with exact constraints

    B3^T E = n
    n mod q = h = B3^T F mod q.

A local hop across plaquette f changes F_f by ±1 mod q, changes E_f by the same oriented integer ±1, and transfers the corresponding integer charge between its two adjacent cubes. Every constraint is exactly preserved. The compact angle operator conjugate to E gives the gauge parallel transporter; the matter raising/lowering at the endpoints supplies the usual gauge-invariant hopping. This is a charge lift, not a deduction of electric charge from the finite defect. q-fold fusion may leave ordinary charge-q matter in the h=0 sector. Verified 1,200 such exact integer and modular Gauss identities on the native graph.

A useful exact **restricted coexistence theorem** follows. Supply H_diag>=0 (shifted by its own ground energy) for the common diagonal gauge dynamics, H_B as above, a nonnegative matter energy vanishing at n=0, and the same charge-preserving conditional hopping but dressed with unitary diagonal link shifts. It vanishes completely in the zero-defect n=0 sector; the photon/gauge spectrum there is exactly the supplied H_diag spectrum. For n_def nonzero finite defects the hopping still satisfies the unitary-block bound ||T||<=6t n_def, giving a positive uniform lower bound n_def(J_M−6t) above the diagonal ground. This establishes coexistence of a diagonal gauge sector and gapped, reciprocally coupled mobile finite defects at fixed nonzero hopping without closing the relative gap. If H_diag independently has a photon (e.g. the exact noncompact quadratic comparator, or an independently established compact Coulomb regime), it survives unchanged in the zero-defect sector.

Crucial limitation: the vacuum is invariant precisely because pair creation and annihilation and vacuum polarization are absent, by design. This is not interacting relativistic QED, nor a proof of a fixed-coupling compact Hamiltonian spectral photon pole. The finite 2-form residue modes are not unrestricted original integer monopoles. If one insists on relative-sensitive original point Wilson lines, the additional one-form gauge symmetry must be abandoned or screened by further extended degrees of freedom. The older Higgs linear string bound still applies in the positively locked original relative channel. No unique native K, fermion statistics/chirality, gravity or mass derivation is claimed.

## Replay

`OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python compact.py`.

Includes exact exterior integral chain identities, modular ranks, native all-pair endpoint paths and exact charge arithmetic, sparse two-defect numerical Hamiltonian and analytic row-degree gap comparison. JSON is frozen from the execution. No external filesystem sources are required.
