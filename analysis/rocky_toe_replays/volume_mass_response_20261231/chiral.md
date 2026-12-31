# Local all-momentum finite Wilson slab with the five-charge mirror atom

The previous normal-projection investigation showed an obstruction to a uniformly exponentially local exact all-momentum zero-mode projection at the Wilson mass crossover. This pass does **not** put such a projection into the interaction. Instead use the original local Wilson hopping at full Wilson scale, and local sextic atoms on the last unpaired chirality of every tangential real-space cell. A controlled finite-volume weak-coupling theorem holds at all lattice momenta, including all corners. Its certified mirror gap falls with volume, so it is not a complete chiral gauge continuum construction.

## 1. Exactly local all-corner free slab

Take an even-sided periodic cubic tangential lattice of side n and volume V=n³, finite normal thickness L≥1 and five spinful fermion flavors q=(-9,-5,-1,7,8). Charge sums and cubes vanish, and no two charges sum to zero. With supplied units J=1, set D(k)=Σ_i σ_i sin k_i, M(k)=Σ_i(1−cos k_i). The full normal one-particle matrix in chirality A,B form is

  h(k)=[[I⊗D(k), W(k)⊗I₂], [W(k)ᵀ⊗I₂,−I⊗D(k)]],
  W(k)=M(k) I−S,

where S shifts one normal index down and has no periodic wrap. This is the usual local full-strength Wilson slab, not the small global Wilson-norm model of the previous pass. For k=0, M=D=0, there are exactly two unpaired chiral edge orbitals per spin/flavor: A_0 and B_{L−1}. All other normal modes at k=0 are J-dimers. Importantly A_0(k=0) never appears in the mirror interaction, which uses only local B_{L−1}(x) fermions, and commutes with every even term of the interacting Hamiltonian independently of g. This is an exact physical 10-complex-mode Fock factor, irrespective of normal projection locality.

For any other k, h² is block diagonal with D²+WWᵀ and D²+WᵀW. If s(k)=|sin k|>0, all one-particle energies have magnitude at least s(k). At any nonzero corner, s=0 and M=2r for integer r≥1. Triangle inequality gives σ_min(W)≥M−||S||≥1. Thus all nonzero k are uniformly gapped in normal thickness by Δ=sin(2π/n) for n≥4, and Δ=1 for n=2. The 20 complex edge modes at k=0 are the only free zeros. This statement is global in the discrete Brillouin torus, not a near-origin approximation. The filled negative modes give a unique high-mode Gaussian vacuum of even parity and total charge zero because all flavors are identical copies and Σq=0.

## 2. Projection of the real-space local interaction is an exact collective atom

On each B_{L−1}(x), use the supplied onsite mirror Hamiltonian from the prior chiral_5 packet,

  H_atom=H4+H6/2+40(Q²+S²),

with five explicit quartic CAR exchanges H4, the gauge-/spin-/parity-preserving sextic H6=(n_4−1)(T1+T1†), and no Majorana bilinear. In that prior proof H_atom has unique neutral even spin-singlet ground, gap >1010/1081. Crucially Q²+S² contains only Majorana grades zero and four; H6 is pure grade six. Use physical local interaction gΣ_x H_atom(x). We only project it for *perturbative analysis*; the Hamiltonian itself is strictly local.

Let P project to all k=0 mirror modes with the high free modes in their Gaussian vacuum (the exactly independent physical modes are omitted). For each local B_last Majorana γ_{x,a} decompose

  γ_{x,a}=V^(−1/2) γ_{0,a}+tildeγ_{x,a}.

There are no high-mode anomalous correlations since the free vacuum has fixed particle number. For k≠0 the B diagonal block of sign(h) is
−D(k)⊗[s(k)² I+W(k)ᵀW(k)]^(−1/2), with spin/normal factors ordered appropriately. It is odd under k→−k, while the scalar W and s² are even. Consequently the high-mode one-site B_last normal covariance is **exactly** (1−1/V) I/2, with no spin/flavor off-diagonal entries. The k=0 high-mode contribution on B_last is zero, since that orbital is precisely the unpaired mirror. Thus contractions between distinct local tilde Majoranas vanish. Wick's theorem implies that in a product of distinct local Majoranas of grade 2r, every term containing any high operators vanishes after projection, either by odd parity or zero contractions. The surviving term has coefficient V^(−r). This identity does not require projection to be tangentially local.

Summing V atoms, modulo an additive scalar, gives **exact first-order collective mirror Hamiltonian**

  g P(Σ H_atom)P = (g/V) [H4+40(Q²+S²)+H6/(2V)].

The quartic term scales as g/V, the sextic term as g/V² rather than g/V. Independent-momentum atoms would incorrectly have a volume-independent local interaction splitting at k=0. The collective compression explains why a finite-volume weak-coupling theorem may fail to give a thermodynamic mirror gap.

## 3. Exact lower bound for the collective splitting

Put t=1/V. In the six-dimensional neutral even spin-singlet basis of the previous atom, whose Gram is G=diag(1,2,2,2,2,1), the effective H4+t H6/2 matrix is

  A(t)=[[0,-2,-2-t,0,0,0],
        [-1,0,1,-1,0,0],
        [-1-t/2,1,0,0,1,0],
        [0,-1,0,0,1,1-t/2],
        [0,0,1,1,0,1],
        [0,0,0,2-t,2,0]].

At t=0, the three eigenvalues −2, 1−√3, 1+√3 each have multiplicity two (the canonical particle-hole Kramers symmetry of pure grade-four atoms). Projecting A'(t) onto the lowest doublet gives exact eigenvalues ±√2/3, while ||A'||=1/√2 in the Gram physical norm. The remaining four states are at least d=3−√3 above the ground pair. For t≤1/2, min-max separates the two lowest states from the rest by d−2t/√2>0. The two-dimensional Schur correction has norm bounded by κ=t²/(2(d−√2 t)) and is negative semidefinite on the shifted low band. Hence the gap between the two lowest singlet eigenvalues is at least

  2√2 t/3 − t²/[2(d−√2 t)] > 0.49 t.

The inequality follows by monotonicity after dividing by t and evaluating at t=1/2. Outside the neutral singlet sector, Q²+S²≥3/4 and ||H4+t H6/2||≤22, so energies ≥8; they cannot beat the negative singlet ground. Thus the first-order collective mirror has unique ground and gap >0.49 g/V² for all V≥2. For V=1 previous exact result applies. The leading relative splitting is 2√2/(3V), not an assumed constant.

## 4. Full interacting finite-volume spectral theorem

Remove the independent physical Fock factor A_0(k=0), and let the free H0 have low eigenspace P of dimension 2^10=1024 (solely mirror k=0 modes) and high gap Δ above it. The atom norm is bounded by A=36372: ||H4+H6/2||≤22, maximal |Q|≤30, maximal spin 5/2, so ||40(Q²+S²)||≤40(900+35/4). Therefore ||gΣ_x H_atom||≤ν=gVA.

For ν<Δ/4, the lowest 1024 eigenstates stay separated from the high states by Δ−2ν. Relative to the exactly projected first-order Hamiltonian, the Schur correction to those sorted eigenvalues has norm at most ν²/(Δ−2ν) and is nonpositive (same block inertia proof as prior normal-chain packet). Choose the explicit nonempty window

  0 < g ≤ (0.1 Δ)/(A² V⁴).

Then ν<Δ/4, the Schur correction is ≤0.2g/V², and the full interacting mirror ground is unique with gap strictly greater than **0.25g/V²**. In particular no additional free or interacting zero state is left at any Wilson corner, within this finite-volume weak-coupling spectral statement. The physical ten-mode Fock factor is exact and its excitations remain zero at k=0. The ground of the mirror and high modes retains global gauge neutrality and even parity: for sufficiently small g the unique collective singlet ground has these quantum numbers, and the isolated interacting gap never closes over the displayed interval; high vacuum also has charge zero and parity even.

No high-mode projection was inserted into the original real-space Hamiltonian, and no independence of interacting momentum sectors was assumed. This advances the finite-volume construction beyond the earlier doubled small-norm theorem and single twist. Yet the rigorous coupling interval shrinks as Δ/V⁴, and its guaranteed mirror gap even more rapidly. The gap is not uniform in V. The theorem does not prove a fixed-coupling massless chiral continuum, anomaly inflow spectral flow with gauge fields, or absence of additional modes whose energies vanish as volume tends to infinity. It delineates a genuine all-corner finite-size weak mirror-gapping result and a precise need for nonperturbative thermodynamic analysis. Strong-coupling whole-layer versus projected-chirality relocation remains the complementary normal-chain warning.

## 5. Reproducibility and research context

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. The verifier calculates the exact Gram-self-adjoint A(t), quartic spectrum, projected splitting slopes and derivative norm, then checks effective gap scaling through V=4096. It checks the entire discrete free Wilson spectrum and B_last high covariance for twenty combinations of periodic tangential sides 2,4,6,8 and normal thickness L=1,2,4,8,12, at full Wilson mass up to six (not norm-small). Tests analytic finite-volume bounds for each. An independent exact CAR projector control on two tangential sites, three complex channels per site and three Gaussian auxiliary modes, verifies all products of grades 2,4,6 on either local site (62 tests, residual <8e−16). It reconstructs the pre-existing atom polynomial rather than diagonalizing the exponentially large many-site interacting slab. The full interacting finite-volume assertion is the analytic min-max/Schur theorem.

See Poppitz and Shang https://arxiv.org/abs/0706.1043 and https://arxiv.org/abs/0901.3402 for lattice chirality and the requirement for anomaly-compatible mirror dynamics; Golterman and Shamir https://doi.org/10.1103/PhysRevLett.132.081903 for propagator-zero warnings; https://arxiv.org/abs/2608.29963 for separate Majorana-chain SMG numerical tests. This is a supplied Hamiltonian comparator, not a derived microscopic TOE.

The independent weak-coupling size-collapse result also resonates with the perturbative irrelevance of six-fermion gapping terms in a distinct one-dimensional chiral model, https://arxiv.org/abs/2606.24713; that work uses nonlocal hopping and strong-coupling numerical evidence. Our theorem here is finite three-dimensional tangential volume, strictly local Wilson hopping, and an analytic first-order spectral certificate, not a reproduction or generalization of their continuum claim.
