# Vacuum-relative mass and source from a particle-hole paired dimer medium

The preceding [equal-exchange trion graph](https://github.com/wilcompute/W33-Theory/tree/83f599b7f8638fb423942592c7da866445a83ee6/analysis/rocky_toe_replays/exchange_selected_clock_memory_20270102/mass) reproduced a common-cone target with three native singular gaps but produced a scalar binding charge of order (t^2/K), larger than the (t^3/K^2) target mass. Flat-space subtraction could not establish a physical lapse law. Here is a distinct **free-fermion** repair in which a vacuum and its excitations share microscopic binding fluctuations by construction, with no state-dependent counterterm. Repository searches for particle-hole/mediator/vacuum found previous charge-conjugate stars, reciprocal vacuum geometry, and paired odd virtual paths, but not this one-body serial dimer Schur identity. It is a tight-binding realization, not a dynamical trion proof. Perturbative Hamiltonian engineering has general precedent in [Jordan and Farhi (2008)](https://arxiv.org/abs/0802.1874); the present cancellation is exact at zero energy and does not require perturbative gadget fitting.

## Microscopic dimer, not inserted negative energy

For every low orbital, add two physical orbitals (s,a), coupled by an ordinary strong exchange with real magnitude (K>0). The central orbital (c) couples to (s) with magnitude (t). Only the (a) layer carries the signed or complex nearest graph edges of the target (A), with the same magnitude scale (t). Multiple signed integer links can implement integer weights. The full one-body operator is

$$
H=\begin{pmatrix}0&T&0\\T&0&D\\0&D&B\end{pmatrix},\qquad
T_{ii}=tN_i,\quad D_{ii}=KN_i,\quad B_{ij}=t A_{ij}(N_i+N_j)/2.
$$

Here (N_i>0) is a supplied local lapse. All fermionic operators anticommute; the second-quantized Hamiltonian is (\hat H=\sum H_{ij}c_i^\dagger c_j). No negative diagonal onsite term is introduced. The strong dimer itself generates one positive and one negative bonding energy. The physical zero-temperature, grand-canonical vacuum at chemical potential zero fills all negative-energy states. For a gapped symmetric target on (n) orbitals, this has (3n/2) fermions. A particle or hole changes the vacuum’s occupancy by exactly one quasiparticle. The energy difference is a transition in the same parent rather than a manually canceled single-carrier binding.

## Exact Schur form (arbitrary spatial lapse and complex target)

The high block (Q=\begin{pmatrix}0&D\\D&B\end{pmatrix}) has the exact inverse

$$
Q^{-1}=\begin{pmatrix}-D^{-1}BD^{-1}&D^{-1}\\D^{-1}&0\end{pmatrix}.
$$

Consequently the zero-energy Schur form is
$$
S(0)=-[T,0]Q^{-1}[T,0]^*=TD^{-1}BD^{-1}T=(t/K)^2 B.
$$
The direct virtual (t^2/K) return cancels, and even the would-be higher geometric corrections to this **zero-frequency** Schur form vanish. There is no assumed weak coupling in the identity. (Q) has inertia ((n,0,n)) because (D>0), and congruence block diagonalizes (H) into (Q) and (S(0)). Thus the complete signs and zeros of the target low sector are retained for every finite (t,K>0). Every kernel vector (Bx=0) gives the exact zero vector ((x,0,-D^{-1}Tx)). We tested 48 random complex Hermitian matrices (sizes 2–16, unequal positive lapse, some exactly singular), the complete inertia, and exact kernel transport; maximum direct Schur residual is recorded in the JSON. This statement does not claim all nonzero eigenvalues match at finite frequency or that the central block is an exactly invariant subsystem.

## Exact uniform spectrum and common cone

For uniform unit lapse, diagonalize (A), with eigenvalue (a). Each independent physical three-orbital block has characteristic equation
$$
f^3-ta f^2-(K^2+t^2)f+t^3a=0.
$$
The central continuation is the middle eigenvalue (f_t(a)); it is odd, strictly increasing, and satisfies
$$
f_t'(0)={t^3\over K^2+t^2},\quad
f_t'(a)={t^3-t f_t(a)^2\over K^2+t^2+2ta f_t(a)-3 f_t(a)^2}.
$$
Strict monotonicity follows from the Hellmann–Feynman expectation of the projector onto (a) times (t), which cannot be zero for a nonzero eigenvector when both (t,K>0). All roots are simple for real (a) because the three-site Jacobi matrix is irreducible. At fixed target (a) and (t/K\to0), (f_t(a)/(t^3/K^2)\to a). In particular it has **no order-(t^2) gap** even away from the massless node.

For the actual marked-bit count graph from the prior pass the three smallest positive target masses are ((.000744908134518,.084021315067712,.405202322096089)). It has the common target squared cone (a_j(k)^2=g_j^2+4|k|^2+O(|k|^4)). In the dimer realization the exact rest gaps are (f_t(g_j)); the squared small-momentum speed is (4 f_t(g_j) f_t'(g_j)/g_j), which converges to (4(t^3/K^2)^2). At (t/K=.1,K=1), normalized by the *exact* massless derivative (c_0=t^3/(K^2+t^2)), the three squared speeds are 3.9999999991, 3.9999890369, 3.9997450389. At (t/K=.02) they agree with 4 to approximately (4.2\times10^{-7}) for the heaviest of the three. At zero mass parameter, inertia preserves the three nonzero-spin target zero branches at the origin and excludes ordinary corner doublers at all seven other corners (the analytic prior target had no other zeros anywhere). The code checks 33 full momenta and all eight corners plus finite-difference curvatures. At finite coupling, unequal speed corrections remain. All ratios and the Dirac stencil are native prior supplied structures, not observed masses; physical sectors beyond the symmetry compression are still present.

## Actual many-body particle source and local strain

Scale all local exchanges by the same lapse on their support, as in (H). Uniform lapse gives exactly (hat H(N)=Nhat H(1)); with arbitrary fixed spatial profile, (sum_i N_i\partial_iH=H). Given the true filled vacuum (|\Omega\rangle) and a single normalized positive-energy orbital (v), the **difference of exact expectation values** between (c_v^\dagger|\Omega\rangle) and (|\Omega\rangle) is
$$
\Delta E=\epsilon_v,\qquad
\Delta\langle\partial_i\hat H\rangle=v^\dagger(\partial_i H)v,\qquad
\sum_iN_i\Delta\langle\partial_i\hat H\rangle=\epsilon_v.
$$
No choice to couple a flat Hamiltonian offset to the lapse has been made. The comparator is a different physical state of the same full finite CAR parent. For the unequal-lapse case, (t/K\ll1) gives the leading central Hamiltonian ((t/K)^2B) because the Schur energy derivative adds an (O(t^2/K^2)) normalization. The local source differences therefore agree with derivatives of the leading relativistic dispersion in this strong-binding limit. Our four-address signed path uses twelve physical fermionic modes. Exact sparse CAR diagonalization of the five-, six- and seven-particle sectors (dimensions 792,924,792) gives ground energies approximately (-4.02931661713523,-4.02991502116851,-4.02931661713524) at (t=.1,K=1). Particle and hole gaps are 0.0005984040, despite the much larger negative vacuum energy. The source is obtained by differentiating the full Hamiltonian in four independent positive lapse coordinates; Hellmann–Feynman, finite differences of differences of unshifted total energies, and the local uniform-scaling sum rule agree. Relative discrepancies of the scaled source from the leading effective theory at (t=.1,.05,.02,.01) are .00993,.002496,.0003999,.00009999, explicitly quadratic. Hole source equals particle source in this bipartite control.

This is a repair of the single-carrier **excitation** binding mismatch, not the cosmological vacuum-energy problem. The actual vacuum sources remain large and negative, not zero; no universal mechanism removes them from a dynamical Einstein equation. The occupancy reference is chosen by a quadratic ground-state prescription at zero chemical potential, and the dimer geometry with strong and weak exchange plus the signed target is supplied. Gauge covariance under static background links is immediate because dimers connect orbitals at the same address and all (B) hops can carry the same transport; a reciprocal dynamical electric Hamiltonian generally invalidates this one-body high-block elimination. Neither non-Abelian dynamics, robust chiral matter nor self-generated metric/lapse is derived.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python dimer_vacuum.py` from this directory with Python 3, NumPy, SciPy. Frozen `dimer_vacuum.json` contains inertias, complete source vectors, finite CAR energies and native momentum controls. No fitted empirical inputs.

## Reciprocal compact quantum link: independent interacting control

The exact one-body Schur theorem alone cannot include a dynamical electric register. An additional full CAR calculation tests whether its useful **excitation** cancellation survives reciprocal link dynamics in a small interacting neutral system.

Use two physical addresses, each carrying two central orbital flavors and their two dimers (12 fermion orbitals in total). Fix total occupation six with background charge three at each address. The unique oriented Z3 link label of a physical occupation basis vector is (E=(n_L-3)\bmod3). Inter-site hops on the two a-layer transport paths change that link label, and electric energy (e,1(E\ne0)) feeds back on the matter. Since there is only one link (a tree), representing the Gauss sector by its occupations is exact: no independent loop degree is omitted. All crossing hops and CAR signs are explicitly checked. The local a-layer couplings have target eigenvalues ±1 on the left and ±2 on the right (two equal links for the latter); other weak exchange strengths are equal. In the neutral low limit the two sites each have one occupied central orbital. With (N_L=.9,N_R=1.1), their leading three neutral excitation energies in units (t^3/(1+t^2)) are 1.8, 4.4, 6.2. This leading argument uses first-order matrix elements of projected local links; crossing low-mode hops change charge and do not act in the zero-electric, fixed-local-occupation space. The leading intersite binding shift of order (t^2) comes from high dimer states and is independent of the central occupancy at (t=0).

The complete 924-dimensional physical Hamiltonian is diagonalized for three positive electric penalties (e=.2,.5,1) and four hopping ratios. At (e=.5,t=.02) the three scaled gaps are 1.7998108,4.3998625,6.1997373. Its actual vacuum has nonzero electric excitation probability about (6.4\times10^{-5}) (virtual charge fluctuations); no flat-field projection is made. Exact local strain differences are tested by Hellmann–Feynman and two independent finite differences of unshifted many-body eigenenergies (maximum residual < (2\times10^{-10})). The uniform weighted lapse sum equals each exact neutral excitation gap. The calculation audits 181,440 directed forward terms over all builds, of which 30,240 cross the quantum link; there are 75,600 negative CAR signs, and zero Gauss violations. These counts include repeat builds for finite-difference tests.

This is only a **neutral local excitation** control, not propagation of a charged relativistic particle at fixed nonzero gauge coupling, and not a proof of all-order excitation cancellation in an interacting thermodynamic system. It demonstrates that nonzero reciprocal electric fluctuations need not immediately restore the spurious (t^2) *excitation gap* in this finite model. The full vacuum continues to carry nonzero stress. Run `OPENBLAS_NUM_THREADS=1 python quantum_dimer.py` to regenerate the corresponding JSON.
