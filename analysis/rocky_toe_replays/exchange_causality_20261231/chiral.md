# Genuinely interacting strong-coupling mirror wall: volume-uniform pressure and charge-response obstruction

The preceding momentum-filtered auxiliary comparator made unwanted poles essentially invisible in an elementary propagator while their conserved-charge response retained all eight Weyl cones. Here no auxiliary is supplied and no one-particle self-energy approximation is used. We derive a volume-uniform strong-coupling pressure bound for the actual local interacting five-charge Wilson wall with the gapped sextic atom on B_last, and use it to show an eight-cone charge-response limit. The result does not exclude a nonperturbative fixed-intermediate-coupling chiral phase.

## 1. Model and local pressure bound

Take the original full-strength 3D tangential Wilson slab (unit normal hopping) with L≥2, V tangent cells, five spinful charge flavors q=(-9,-5,-1,7,8). Each last B chirality cell has the previous strictly local sextic interacting atom H_A, ground |Ω> unique, parity even and Q=0, energy E0≈−2.521459251, full gap d_A>1010/1081. Multiply by g>0. Use global charge symmetry in a static background (no Gauss projection or dynamical gauge links), and external grand canonical chemical potential μ coupled to total Q. Split the exact Hamiltonian

 H(g,μ)=H_rest(μ)+Σ_x[g H_A(x)−μQ_x]+V_B,

where H_rest is the free Wilson Hamiltonian omitting only the B_last orbitals, and V_B contains all ordinary local quadratic hoppings touching B_last, not an approximate self-energy. Let P_x=|Ω><Ω| and Q̃_x=I−P_x. These local projectors are even and commute. The atom charge bound is ||Q_x||≤30, so

 gH_A−μQ_x ≥ gE0 I + G Q̃_x,  G=g d_A−30|μ|.

For a term V_S touching one or two mirror cells, define P_S=product of associated P_x, Q̃_S=I−P_S. It satisfies P_S V_S P_S=0: every hopping term contains exactly one creation or annihilation operator on each of its mirror endpoints, and the atom has definite parity. This is true for arbitrary state of the independent nonmirror orbitals. By Cauchy and the quadratic inequality 2J ab≤ε a²+J²b²/ε, for J_S≥||V_S|| and any ε_S>0,

 V_S ≥ −ε_S I − (J_S²/ε_S+J_S) Q̃_S,
 Q̃_S≤Σ_{x∈S} Q̃_x.

This is an operator bound; it uses no commutativity of V_S and no global extensive small-norm assumption. The free hopping coefficients give the following uniform local constants in the supplied units:
* Onsite B_last–A_last Wilson term: coefficient 3, ten channels, norm bound 30 per mirror cell.
* Six oriented tangential B_last–A_last neighbor hoppings: coefficient −1/2, norm bound 5 each.
* Three undirected B_last kinetic tangent bonds per cell, each spin matrix unitary with amplitude 1/2, norm bound 5 each; a cell touches six such bonds.

For normal hopping W=M I−S, B_last couples only to A_last through the tangent Wilson mass stencil; no additional normal bond touches it. Consequently Σ_S J_S≤75 V and max_x Σ_{S contains x}J_S≤90. (Use the conservative operator norm of a number-conserving fermionic hopping, the sum of its single-particle channel singular values.) Set κ=G/180−1 and ε_S=J_S/κ. For G≥360, κ≥G/360 and the preceding inequalities imply

 H(g,μ) ≥ gVE0 + H_rest(μ) − 27000 V/G + (G/2)Σ_x Q̃_x.

### Exact free-energy density comparison, uniform in tangent volume and slab thickness

For T>0 let p_g(T,μ)=T log Tr exp(−H(g,μ)/T)/V + gE0 denote the interacting pressure per tangent cell with the atom-vacuum energy subtracted. Let p_rest be the free pressure of H_rest(μ), same volume and thickness. The upper pressure bound follows by eigenvalue monotonicity from the operator lower bound, since H_rest commutes with all local mirror excitations; the tensor trace on each mirror atom is bounded by 1+1023 exp(−G/(2T)). The lower pressure bound is the Gibbs variational principle evaluated on the exact free Gibbs state tensored with every mirror atom in |Ω>, which has zero expectation of V_B. Therefore for **all finite V,L, all T>0, and G≥360**,

 0 ≤ p_g(T,μ)−p_rest(T,μ)
   ≤ 27000/G + T log[1+1023 exp(−G/(2T))].

The analogous T=0 bound follows by ground-energy min-max or the T→0 limit. The constants do not grow with either V or L. This proves the actual interacting large-g pressure approaches that of the truncated free slab. It involves neither a thermodynamic stability assumption nor factorizing the interacting momentum sectors. It is a coarse pressure bound, not a statement about every exact excitation or an analytic susceptibility derivative at fixed g.

## 2. Exact truncated free spectrum: physical/mirror relocation

For each momentum the truncated Wilson normal hopping T from A (L layers) to B (L−1 layers) acts rowwise by A_{j+1}−M(k)A_j, where M(k)=Σ_i(1−cos k_i). Its unique normalized zero vector is z_j∝M(k)^j (and at M=0 exactly the physical A_0). Hence the unpaired two-spin Hamiltonian is +D(k)=Σ_i σ_i sin k_i at **all** momenta. It has all eight corners, not one. The other singular values are ≥|1−M| by the exact tridiagonal TT^T or triangle bound; writing x_i=1−cos k_i, s²=Σ_i sin² k_i,

 s²+(1−M)² = 1 + 2 Σ_{i<j} x_i x_j ≥1.

Thus *all* remaining massive bands have excitation gap at least one, uniformly in L and k. No high-band gap collapse can obscure the low-energy nodes.

At nonzero corners with r π-components, M=2r>1, the exact unpaired state has rightmost A-layer weight

 |z_{L−1}|²=(1−M^−2)/(1−M^−2L) → 1−M^−2.

Thus the formerly paired A_last layer hosts the relocated doubler, despite interacting only on the unpaired mirror chirality B_last. This is the exact infinite-gauge-neutral-atom freezing limit, as opposed to the previous weak near-origin mirror theorem. For r=3,L=32, last A weight is 35/36≈.972222 while left weight ≈5.53e−49. The oriented Weyl chirality at the eight corners is (−1)^r, multiplicity binomial(3,r), sum zero. The other seven sum to −1, compensating the origin. The limiting projected free currents therefore are vectorlike flavor by flavor; the total anomaly-free five-charge assignment alone does not eliminate those compensating modes. This is exact counting of the projected free chirality, not a calculation of interacting anomaly inflow at fixed g.

## 3. Consequence for low-energy conserved charge, not merely pole visibility

Use a finite-difference pressure observable to avoid interchanging a derivative with the uniform pressure error:

 χ_fd(T,μ)=[p(T,μ)+p(T,−μ)−2p(T,0)]/μ².

The previous inequality bounds the difference between interacting and free-rest χ_fd by at most 2 times the maximum pressure-error bound over |μ'|≤|μ|, divided by μ² (each pressure error lies in [0,b], so e_++e_-−2e_0∈[−2b,2b]). Let μ=η T, η fixed small nonzero, and take the tangent thermodynamic limit before T→0; L fixed (or growing slowly enough that L exp(−1/T) cannot affect the leading pressure). A massless Weyl cone per complex charge q has the continuum pressure shift

 p_q(T,μ)−p_q(T,0)= q² μ² T²/12 + q⁴ μ⁴/(24π²)

from the elementary Fermi integral. The eight-cone free rest therefore satisfies

 χ_fd/T² → 8[Σ q²/6 + η² Σ q⁴/(12π²)],

where Σ q²=220 and Σ q⁴=13684. In the **joint strong-constraint/low-temperature regime g T⁴→∞**, our rigorous pressure error divided by μ² T² vanishes; hence the actual local many-body model has the same eight-cone charge-response limit. Likewise at T=0 the finite-difference pressure's leading μ⁴ coefficient is eightfold, rigorously inherited in the joint g μ⁴→∞ regime. These are uniform-volume statements about the genuine locally interacting sextic mirror model with no auxiliary fields. The order of limits matters: they do not determine the T→0 response at fixed finite (however large) g, where our error bound exceeds the small low-energy signal. The result rules out taking g→∞ as a controlled route to a single-cone charged continuum through this architecture; it leaves open intermediate coupling and a nonperturbative analysis.

## 4. Actual interacting finite-cell checks

The verifier reconstructs the prior exact atom H_A. It couples one complete exterior spinful q=-1 flavor via both CAR hoppings of strength t=.3 to the atom (4096 total Fock states), diagonalizes the entire charge-resolved spectrum for g=10,20,50,100, and calculates finite-temperature grand pressure and charge-response differences from the free exterior orbitals at T=.05,.1,.2 and μ=±.1. The same pressure inequality applies with local total weight W=2t and C=4W²; all tests pass. This is an actual interacting spectrum, not a Gaussian pole embedding. At g=100,T=.2 the finite-difference charge response differs from the free comparator by 1.62e−9, despite nonzero interaction-induced pressure shift; this is a finite-cell check, not a lattice thermodynamic calculation. The script also tests the exact massive-band gap identity on 160 normal-chain examples and the localization/chirality census on 40 cases. The BZ numerical quadrature yields χ_fd/T²≈297.516 at T=.03, η=.05, approaching the eight-cone continuum value 295.644 (single-cone value 36.9555).

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Primary related literature: mirror-decoupling and anomaly matching https://arxiv.org/abs/0706.1043 and https://arxiv.org/abs/0901.3402; strong coupling mirror limitations in domain-wall fermions https://doi.org/10.1103/PhysRevD.61.114511; general interacting spectral constraints https://arxiv.org/abs/2505.20436 and https://arxiv.org/abs/2603.15985. This volume-uniform thermodynamic bound is specific to the supplied gapped onsite mirror architecture. It does not prove a full nonperturbative chiral gauge continuum.
