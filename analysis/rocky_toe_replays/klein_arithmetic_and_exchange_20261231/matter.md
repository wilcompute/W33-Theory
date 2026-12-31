# Three-dimensional gauge-dressed trions, reciprocal scattering and exchange-generated order-three logical gates

This pass extends the preceding Life v0.131 packet's species-blind one-particle gauge hops and two-body binding of the affine three-fermion E8 Cartan memory. It separates three issues: neutral-composite motion in a fluctuating field; collision dynamics of two genuine identical fixed-species trions; and collisions of information-carrying trions whose orbital species are in a protected superposition. That last distinction turns out to reproduce the project's earlier order-three exchange primitive. Context: [Z(3) Hamiltonian gauge simulation and baryon density, arXiv:2409.17349](https://arxiv.org/abs/2409.17349); [Z3 lattice gauge theory as a toy dense-QCD model, Phys. Rev. D 109, 114502](https://doi.org/10.1103/PhysRevD.109.114502); [three-component attractive fermion trions](https://doi.org/10.1088/1367-2630/14/1/013008); and [crystallization of trions and strong-binding effective hopping](https://doi.org/10.1103/PhysRevLett.98.160405). Trion composite hopping and Pauli-blocking repulsion are established methods, not general discoveries claimed here. The project-specific extensions are the exact compact finite gauge resolvents, rigorous magnetic-coupling-independent coefficient bound, full affine-code collision algebra and direct connection to the earlier information exchange rule. Repository search for "bound fermion" identifies earlier gauge-dressed connectivity variational papers, and the latest parallel Pass13164 investigates S(U(3)xU(2)) static link weights and light-strength ceilings. This packet addresses dynamical discrete Z3 gauge models and is not a derivation of the fine-structure constant or a physical SU(3) baryon.

## 1. Center-neutral composite and a dressed hopping theorem

Put three distinct charge-one fermions on a graph, with species-blind hopping -t and pair attraction -J n_x(n_x-1)/2. Use a genuine compact Z3 electric link basis E_l = 0, +1, −1, with electric energy e E_l²/2; plaquette dynamics shifts flux around each face, magnetic coefficient -K/2 for each orientation. All individual matter hops change one electric register by one unit and preserve Gauss mod3. A colocated three-particle cluster has net Z3 charge zero. Its bound configuration at any position therefore has the identical neutral gauge sector, and unperturbed matter energy -3J. This differs from U(1), where charge 3 is nontrivial and the energy of a charge-changing link shift may be nonresonant. Z3 is not a truncation intended to converge to a physical U(1) photon.

Let g be the normalized, real nonnegative neutral gauge vacuum, energy ε0. In a split intermediate after j=1,2 of the three constituents have crossed an oriented link ℓ, identify its electric basis with neutral flux coordinates shifted by j e_ℓ (unit basis vector on that link). The resulting gauge Hamiltonian H_j has electric potential e/2 Σ E'^2 evaluated at E' = E + j e_ℓ mod3 and unchanged plaquette shifts. Define

    R_j = (2J I + H_j - ε0 I)^(-1), j=1,2.

The six minimal paths of single-constituent exchanges have identical resolvents and hop amplitudes. Provided the bare neutral-vacuum cluster manifold is isolated, ordinary degenerate perturbation theory gives the exact leading matrix elements

    second-order diagonal shift per available neighbor = -3 t² α,
    third-order cluster hop = -6 t³ β,

where α = <g|R_1|g>, β = <g|R_2 R_1|g>. Charge conjugation gives α for either orientation. The second term carries the ordered product of full gauge-space resolvents, not a plug-in static field energy. In an arbitrary graph the coefficients may depend on the edge; in the cubic graph computed here symmetry makes them uniform. This is a leading weak-hopping result, with no uniform perturbative convergence claimed when lattice size increases or gauge gaps close.

There is a useful nonperturbative bound on these *coefficients*. On a single Z3 link, shifting by j changes centered squared flux by at most one, and electric energy by at most e/2. Thus H_j = H_0 + δ_j with diagonal δ_j in [-e/2,e/2]. For 2J>e/2, 2J+H_j−ε0 is positive definite and its offdiagonal elements are nonpositive (K>=0). Its inverse is entrywise nonnegative, by the standard integral of the entrywise nonnegative heat semigroup. Since (2J+H_j−ε0)g = (2J+δ_j)g, entrywise comparison gives

    g/(2J+e/2) <= R_j g <= g/(2J-e/2).

This works even for nonnegative g with zeros. Therefore

    1/(2J+e/2) <= α <= 1/(2J-e/2),
    6/(2J+e/2)^2 <= 6β <= 6/(2J-e/2)^2.

The strict positive lower bound on the leading composite hop is independent of cycle-space dimension, graph size and magnetic K. At K=0 the neutral electric vacuum has E=0, so the lower bound is attained exactly. In a finite magnetic-connected cycle sector where each link takes all three values equally often, large K drives g toward uniform coordinates; the shift of electric potential has mean zero and the high magnetic excitations separate. Both split resolvents act on the limiting vacuum as g/(2J) up to vanishing corrections, recovering hop coefficient 6/(2J)^2. This finite connected-sector argument does not assert a common gap or continuum limit.

A pure neutral center object can nevertheless couple to electric fluctuations through its charged constituents. The virtual split field is proportional to R_j g in the shifted coordinates, changing both its electric occupation and its gauge coherence. The verifier measures that conditional electric-field difference rather than simply identifying neutrality with no gauge response.

## 2. Actual microscopic 3D cubic band

On the standard open 2×2×2 cube use all eight vertices, twelve directed-positive edges and six elementary faces. Cycle dimension is five, so neutral physical electric space is exactly 3^5=243 states. For three particles in the invariant permutation-symmetric spatial sector from the preceding affine-carrier proof there are binom(10,3)=120 occupation states. The whole reduced spatial/field dimension is 29,160 (corresponding to 124,416 labeled-particle/field configurations). This is an exact symmetry reduction justified by the earlier distinct-species factorization, not a truncation of number of split configurations. All physical electric basis states enforce Gauss, and every one-particle shift changes the charge distribution accordingly.

At e=1,J=2, the isolated low-energy cluster band has multiplicities 1,3,3,1 at weak hopping. The three cubic directions are equivalent by symmetry. Direct numerical projection of the microscopic second and third perturbative orders using the sparse block resolvent agrees with the α,β formula: B2=−9α I8, B3=−6β A_cube where A_cube is the adjacency matrix. At t=.12 the actual low-band spectrum gives:

| K | Exact leading hop / t³ | Actual band spread / (6 t³) | Separation to next band | Mean overlap with bare neutral-vacuum cluster manifold |
|---|---:|---:|---:|---:|
| 0 | .296296296 | .295342098 | 1.992945 | .993583 |
| .35 | .300777071 | .300555049 | 1.592922 | .993476 |
| 1.5 | .368857184 | .372090990 | 2.966764 | .991944 |

The largest centered spectral error relative to the leading bandwidth is .00972 at this t. At K=1.5 the split resolvent field has mean added electric excitation .0734263 per active link compared with 1 in the strong-electric K=0 vacuum; the changed composite hopping is a real quantum gauge dressing. The coefficients lie within the uniform analytical interval [.296296296,.489795918]. The same Hamiltonian yields conventional nearest-neighbor effective dispersion E(k)=const−2(6β)t³ Σ_i cos k_i on a translation-invariant extended cubic network if β is uniform and the low-band condition persists. In the small open cube we certify only finite-cube sampling of that leading adjacency dispersion; not a continuum relativistic pole. Near its band minimum this comparator is nonrelativistic and quadratic, not a Dirac spectrum.

As before, replacing one original species by a coherent same-charge same-hop flag preserves the symmetric spatial wavefunction and all these gauge dressings. A true escaped charged species or a position-resolving environmental loss does not.

## 3. Two identical fixed-species trions: Pauli-blocking repulsion

If both clusters consist of the same three occupied species (one particle of each species per trion), a neighboring occupied trion blocks all the individual virtual hops along their shared link. Relative to isolated particles, six order-two virtual return paths are missing (three in each direction), so the low-energy cluster Hamiltonian has nearest-neighbor repulsion

    V_nn = 6 α t².

Third-order hopping to an empty vertex remains 6β t³. The composite is fermionic: reordering three constituent creation operators past another composite gives (-1)^9 = -1, and the effective hopping carries the ordinary fermionic sign of a single hard-core trion operator. At small hopping, the ratio V_nn / hop = α/(β t) diverges; the same primitive scale produces a slow mobile particle with relatively strong short-range repulsion.

The explicit two-trion test on a four-vertex square with all six fermions (two of each species), one compact Z3 cycle and dynamic magnetic plaquette uses 6^3×3=648 physical states. The actual CAR signs (including negative signs from crossed occupied sites) are retained. Direct second/third-order projection agrees with the predicted repulsion and signed effective fermion hopping. The complete six-dimensional bound manifold has two opposite-position pair states and four adjacent pair states. At e=1,J=2,K=1.5, the repulsive coefficient is 1.396487987 and the hopping coefficient .325762671. The exact energy spectrum at t=.1 agrees with the centered order-2/3 effective spectrum to relative error .000876; gap to the rest 2.44506 and average neutral-vacuum bound overlap .995656. This is reciprocal two-particle interaction, not yet a scattering cross section or thermodynamic equation of state.

## 4. The affine logical trions are different: collision produces a nontrivial code operator

The protected affine code has four internal orbital directions, each a coherent sum of three distinct fermion triples. Two such trions need not share the same physical species. The species-blind attraction alone is unstable against merging: if their species are disjoint, six colocated fermions cost -15J instead of -6J for two triples. To isolate bound pairs within this candidate model, supply an overcrowding penalty W binom(n,4). The finite six-particle occupancy census proves exactly W>J is sufficient and necessary for every non-3+3 partition to lie above the two-trion occupancy energy (ignoring electric/gauge additions). This supplied four-body term is a new energetic resource, not derived.

The leading adjacent-trion virtual histories go from (3,3) to (2,4) or (4,2) instead of (2,1). Without plaquettes (two-site gauge control) the positive gap is δ4=W−J+e/2, since the charge changes by one unit across the link. Let

    T = Σ_i c†_(B,i)c_(A,i),     F=T†T+TT†.

The complete leading second-order collision term is -t² F/δ4 on the full (3,3) determinant sector. This includes both return and cross-species exchange histories. Let P=C⊗C, the actual 7056-by-16 code isometry from affine line triples. The KL relation C†a_i†a_j C=δ_ij I/3 implies

    P† F P = 4 I16.

Proof: F=N_A+N_B−2 Σ_ij a_i† a_j b_j† b_i, ordinary CAR algebra on the separately even bilinears. Compressing each bilinear gives the trace contribution 9/9=1 and total N_A+N_B=6. The compressed interaction is scalar, so conventional first projection would mistakenly conclude the collision has no logical effect.

The exact leakage algebra is richer:

    L = (I−PP†) F P,
    L†L = 16(I+SWAP).

Thus six antisymmetric two-code directions have zero leakage, while every ten-dimensional symmetric direction has leakage norm sqrt(32). The certificate constructs the full 7056-state determinant sector, 9072 intermediate states and 28,224 single-fermion transition matrix entries with correct fermionic signs; compression and leakage Gram identities hold to <2e−14. The diagonal physical species-overlap observable has mean one on all code states but variance two for equal direction labels and zero for distinct directions. This demonstrates why mean energy alone did not resolve protected interactions.

### Analytical proof and a native order-three revival

The intersite operators T,T† and (N_B−N_A)/2 form a site pseudospin SU(2) with six fermions. On the fixed (3,3) sector m=0,

    F = 2 S(S+1), S=0,1,2,3.

A site pseudospin π rotation about x exchanges the sites with a factor (-i)^6; in the ordered fermion determinant convention exchanging the two triples adds (-1)^9. These signs cancel, so restricted to the logical code the π rotation is exactly +SWAP. Its m=0 eigenvalue is (-1)^S. Hence antisymmetric logical states have only S=1 or S=3 support; their mean F=4 forces S=1 entirely (since S=3 has value 24). Symmetric states have S=0 or S=2 support; their mean 4 fixes weights 2/3 in S=0 and 1/3 in S=2 (F=12 in S=2). This establishes the leakage Gram formula by spectral moments and polarization, for arbitrary code superpositions.

At effective collision angle θ=π/6,

    exp(i θ F) P = P (P_sym + e^(2πi/3) P_anti).

The symmetric code rephases exactly because e^(i12θ)=1=e^(i0θ); the antisymmetric sector acquires e^(i4θ). This **is the order-three exchange operation** of the earlier information-system research (projective partial SWAP with swap probability 3/4). In this comparator it arises from ordinary CAR hopping, spatial occupancy energetics, and the affine memory's KL condition. This goes beyond injecting a primitive abstract swap. The duration T=πδ4/(6t²) is chosen, and the effective evolution leaves the code during the collision; the final revival is exact only for the perturbative effective Hamiltonian. No passive autonomous error-tolerant logical gate or microscopic physical selection of a tick duration is claimed.

## 5. Exact full microscopic pseudospin pulses, and a finite-coupling no-go

The two-site control is integrable even outside the cluster subspace: magnetic dynamics is absent, Gauss fixes electric link modulo 3, and onsite energy depends only on m. Since the full Hamiltonian is a diagonal function of J_z plus -t(J_++J_-), the total spin S is strictly conserved. For a code start at m=0 each S sector reduces exactly to a (2S+1)-dimensional tridiagonal matrix. The eigenvalue relative to the bound vacuum at m is

    ε(m)= -J[C(3+m,2)+C(3−m,2)] +W[C(3+m,4)+C(3−m,4)]
             + e centered(m)^2/2 +6J.

Offdiagonals are -t sqrt(S(S+1)-m(m+1)); the physical doublet/triplet phases are calculated by exact matrix exponentials, not by truncated perturbation at long time. In S=0, a0=1. With a_S the full return amplitude, the symmetric code amplitude is (2a0+a2)/3 and the antisymmetric amplitude a1. The worst fidelity over arbitrary two-code input is the minimum squared norm of the complex line segment joining the symmetric amplitude and the antisymmetric amplitude corrected by the intended phase. For J=1,W=4,e=1, δ4=3.5 and T=πδ4/(6t²):

| t | worst logical fidelity | worst final code leakage |
|---|---:|---:|
| .2 | .949587029 | .050412971 |
| .1 | .993465988 | .006534012 |
| .05 | .998431038 | .001568962 |
| .025 | .999608143 | .000391857 |
| .0125 | .999902060 | .000097940 |

The final duration at .0125 is 11728.6. Strong binding suppresses error but slows this gate. An effective exact order-three revival is not an exact finite-coupling square pulse.

Indeed, for any nonzero t, the even-under-m-reflection S=1 block is

    [[0,-2t],[-2t,δ1]].

The corresponding S=2 block is

    [[0,-sqrt(12)t,0],[-sqrt(12)t,δ1,-2t],[0,-2t,δ2]].

Odd blocks are inaccessible from m=0, and every eigenvector of these two tridiagonal blocks has nonzero first coordinate because all offdiagonal entries are nonzero. If a static pulse of duration T implemented the exact desired order-three partial SWAP on the whole logical code, the first block's two eigenvalues divided by ω=2π/T would both lie in Z+s/3 (s=±1), and the second block's three eigenvalues divided by ω would be integers: its return phase must equal 1 because a symmetric logical input contains a nonzero S0 piece of fixed phase1.

Write the first normalized eigenvalues as (3k+s)/3 and (3l+s)/3. Trace of the second block then forces δ2/ω=(3M−3k−3l−2s)/3 for integer M. But its determinant is -12t²δ2/ω³, which equals

    3[(3k+s)/3][(3l+s)/3][(3M−3k−3l−2s)/3]
    = [(3k+s)(3l+s)(3M−3k−3l−2s)]/9.

The numerator is nonzero mod3. It cannot be an integer product of its eigenvalues. Contradiction. This proves a constant-pulse obstruction for the entire stated two-site pseudospin model, even allowing independently chosen finite δ1,δ2. The script checks all 54 mod3 residue cases; both nonzero residues occur. It does not rule out time-modulated sequences, ancillas, dissipation, or a more general collision Hamiltonian.

## Summary and limits

We now have an exact operator bridge from native affine protected information and elementary CAR tunneling to center-neutral matter motion, a gauge-dressed positive hopping coefficient with volume-independent leading bounds, finite three-dimensional spectra, actual fermionic two-particle repulsion, and a collision-generated effective order-three exchange. The latest exact no-go indicates why treating the low-energy phase as a finite microscopic autonomous tick would be premature. The discrete gauge group, pair binding, overcrowding term, prepared affine code and timing remain inputs; low-energy perturbative convergence at thermodynamic scales, actual multi-code scattering in 3D, true external loss, dynamical U(1) or SU3 continuum, chirality and physical masses require further work. Replay: `OPENBLAS_NUM_THREADS=1 python matter.py`.
