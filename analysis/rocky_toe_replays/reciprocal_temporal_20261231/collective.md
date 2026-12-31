# Projective orientation anomaly and an exact relativistic obstruction

Baseline master 00f0ee0 (prior mobile orientation excitations, Life v0.85); previously reserved Claude-track pass on light and moving matter remains separate. We test the original supplied matched-pointer chain and its effective dimer theory. The key new result is a nonperturbative thermodynamic obstruction that explains why the preceding entangled orientation dimers are not merely a finite-chain numerical curiosity.

## 1. Microscopic projective symmetry — all coupling strengths

Use exactly the previous 256-dimensional cell of four Dirac pointers, H_cell=J(C+D), with C the collective Spin(4) squared bivectors and D=16-(sum_i K_i)^2, K_i=Gamma_1 Gamma_2 Gamma_3 Gamma_4 on pointer i. The matched interaction is V=sum_i,a Gamma_a^(i) tensor Gamma_a^(i). Define two single-cell unitaries
U=K_1, R=Gamma_1^(1) Gamma_1^(2) Gamma_1^(3) Gamma_1^(4).
(Here K_1 means the full chirality operator on the first pointer.)

The verifier checks exactly, with Gaussian integer matrices,
U²=R²=1, UR=-RU;
[U,H_cell]=[R,H_cell]=0.
U changes sign of every gamma on pointer 1 and no others. R conjugates Gamma_1 to itself and all other Gamma_a to their negatives, on each pointer. Thus U tensor U and R tensor R each commute with V. This is also an analytic proof: U commutes with each local bivector and every K_i; R rotates bivectors by signs and reverses every K_i simultaneously, leaving C,D invariant. Both transformations leave the matched link scalar unchanged under simultaneous action at its two ends.

Hence the global symmetry group acting on the observable algebra is Z2 x Z2 but its implementation on EACH CELL is nontrivially projective: the commutator phase of the two generators is -1, which cannot be changed by rephasing them. The projective class is nonzero even though the full microscopic Hilbert dimension is 256. This is not an approximate symmetry of a low-order projected theory.

For the uniform one-dimensional chain (one-cell translation, finite-range Hamiltonian, no explicit field, same supplied interaction on every bond), the established generalized Lieb-Schultz-Mattis theorem for projective on-site discrete symmetries applies directly. Ogata, Tachikawa and Tasaki (https://arxiv.org/abs/2004.06458, see also https://arxiv.org/abs/1808.08740) show that a nontrivial site projective class obstructs a unique, gapped, translation- and internal-symmetry-preserving infinite ground state. Thus this microscopic orientation chain cannot have a unique featureless gapped vacuum at ANY coupling preserving those assumptions. It must instead evade uniqueness, symmetry or the gap. The theorem does not decide between spontaneous dimerization, symmetry breaking, or a critical state. No thermodynamic phase diagram has been computed.

Blocking two cells trivializes the projective class because (-1)^2=+1, explaining why the previously supplied alternating dimer chain admits a unique gapped phase at weak coupling: it explicitly changes the primitive translation cell. A dimer's gapped ground does not contradict the one-cell LSM obstruction. This is a qualitative structural constraint on candidate vacuum selection, not a derivation of spacetime.

## 2. Exact twisted-boundary degeneracy

There is a directly checkable finite consequence of the projective class. On an odd periodic ring, global U_all and R_all anticommute and each commutes with H, so every energy eigenspace is even-dimensional. More strikingly on any periodic size N>=3, twist the final bond N,1 by U_1. Denote the twisted Hamiltonian H_U, and translation tau moving site i to i+1. The modified translation S=U_1 tau commutes with H_U: translation moves the twist to bond 1,2; two-site U symmetry allows moving its endpoint, and conjugation by U_1 restores the original twist. Global R_all still commutes with H_U because its anticommutation with U_1 contributes two canceling signs to the conjugated term. Yet S R_all=-R_all S, since ordinary translation commutes with R_all. Diagonalizing any energy eigenstate in global R parity therefore pairs it with an orthogonal partner at the identical energy. This exact degeneracy includes even N and does not assume real coefficients or use perturbation theory. It is a model-specific instance of the known discrete-symmetry twisted-boundary LSM diagnostic (https://doi.org/10.1103/PhysRevLett.126.217201).

The verifier independently checks the projected pair Hamiltonian commutation identities and effective rings of 3,4,5,6 cells (odd ordinary, even twisted), all with symmetry residual below 1e-10 and degenerate lowest eigenspaces. The algebraic proof above is for the full pointer chain; numerical ring controls use only the fourth-order effective pair Hamiltonian.

## 3. Exact representation-theoretic meaning of nine mobile and six dark states

Rebuild the prior exact rational fourth-order pair operator T in a nonorthonormal product ground basis. Reshape its entries T_ij,kl into the realigned matrix with row (i,k) and column (j,l). Its rational rank is exactly ten. With the local real Gram matrix G, every column and row reshaped as an operator L obeys GL=L^T G, i.e. it is self-adjoint over the real vector space. The G-self-adjoint space of dimension four has dimension 4*5/2=10, so the Schmidt support is precisely the full real symmetric space, identity plus nine traceless directions.

The unique maximally entangled pair ground g defines an invertible 4x4 coefficient matrix. Map each exact rational eigenvector w of T to the local operator w g^-1. The verifier certifies G L=L^T G for the vacuum plus all nine lower excited states, and G L=-L^T G for all six top states. Thus the previous first-order transfer selection is the exact real symmetric/antisymmetric split, not a numerical coincidence. The dimensions coincide with S^2_0 R4 and exterior^2 R4. Under a formal SO(4) change of basis the latter splits into self-dual and anti-self-dual triplets; the anisotropic supplied bond does NOT possess that entire SO(4) basis-change symmetry. Nor is this a derivation of gravitational (3,3) geometry. The exact two-scale propagation from the previous packet aligns with this symmetric-pair structure: antisymmetric directions require higher virtual exchange.

## 4. Universality obstruction for relativistic kinematics

Previous exact first-order dimer bands in the supplied alternating geometry are E_Delta(k)=Delta+2 eta h_Delta cos(k)+O(eta²), h_Delta=(Delta-1/48)/4, eta=(g_w/g_s)^4. If a relativistic continuum species has E(k)^2=m²+c²k²+..., then the small-k squared-energy curvature must have the same c² for every massive species when space and time are calibrated identically. Here the ratio c_eff²/eta -> -2 Delta h_Delta, in common dimensionless units (overall physical energy and length scales cancel from ratios). The exact ratios for the five directly mobile multiplets, relative to the lightest, are 1,27/28,32/35,17/20,27/35. The six heavy top modes instead have zero at this order and move at eta² by the earlier second-order calculation. Consequently no common coordinate rescaling can make these kinematic cones identical in the controlled weak-dimer limit. The discrepancy is not removable merely by interpreting each gap as a particle mass. A different collective fixed point or microscopic mixing law is required. This is a perturbative dispersion obstruction, not an experimental Lorentz-violation prediction.

## 5. A relativistic critical comparator — and its limitation

Project each strong dimer onto its unique ground and lightest excitation. Exact rational Gram-normalized contraction of the middle weak link gives simply
V_light=-5 I/1728 - 5 X tensor X/2304.
Hence the supplied two-state truncation is a transverse-field Ising chain:
H_light=sum Delta n_i + eta h sum X_i X_(i+1), Delta=7/576, h=-5/2304.
Its Jordan-Wigner dispersion is sqrt(Delta²+4 eta² h²+4 Delta eta h cos k), giving a relativistic Dirac/Majorana-like critical cone only when Delta=2 eta |h|. The formal critical eta is exactly 14/5, outside eta<=1 for our designated strong versus weak dimer geometry, and far outside the controlled weak-link range. The exact projector is NOT invariant under the middle bond: there is a nonzero coupling to the other fourteen excited internal modes, verified rationally (numerical operator norm of the leakage block 0.0060453). Thus we cannot simply extrapolate an Ising critical point to solve the full model. The transverse-field Ising reference is Pfeuty, *The one-dimensional Ising model with a transverse field*, https://doi.org/10.1016/0003-4916(70)90270-8. This comparator identifies precisely what a native critical mass-generation route would have to repair.

## Scope and reproduction

collective.py rebuilds the prior exact T, checks the full 256-dimensional onsite projective symmetry and all 32 signed gamma conjugation identities, verifies finite effective twisted-ring spectral calculations, rational Schmidt rank and symmetric/antisymmetric excitation decomposition, exact light-slice matrix and its leakage, and all cone ratios. Final JSON follows prior diagnostic prints. No complete relativistic matter, continuum gravity, unique geometry selection, experimental particle spectrum or uniform microscopic-to-dimer perturbation theorem is claimed.
