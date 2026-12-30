# Quartet transmission rather than single-mode mirror relocation

**Intake and question.** The preceding dual_dynamics_20261230/chiral packet on master 5b9aeb17 established a Pati–Salam determinant atom with a unique singlet ground and exact gap >0.8g; it also showed that coupling a *single* free mode by bare hopping leaves an exact particle-hole/mod-4 ground doublet. Can the missing boundary gap be transmitted to a complete *quartet* of free modes by ordinary, unprojected hopping alone? This test extends the actual 16-mode left determinant atom, not a surrogate 4-mode atom. Latest parallel reports 13153/13154 concern gravitational radiation, shared light judges and partnership closure, rather than this question.

## Model and exact reduction

Use the same atom, with g=1, H_A=−(A+A†) and 36 signed monomials. Its four species each have four spin/weak components, numbered 0 through 15. Add four zero-energy free probe modes d_0,...,d_3 and couple by ordinary CAR hopping

    H(t)=H_A+t V,  V=Σ_j(d_j† c_{m_j}+c_{m_j}† d_j)
    m=(0,4,11,15).

The selected c monomial occurs in the determinant atom. It is a neutral Cartan quartet; selecting these four components alone is **not** invariant under the complete non-Abelian Pati–Salam group. No bare quartic interaction, projection onto even probe states, or prescribed gap is placed on the added modes. All 16 probe occupation configurations are retained. The full Hilbert space has 2^20=1,048,576 states.

Starting from all atom-ground-support bitstrings and all 16 free configurations, breadth-first traversal under every nonzero CAR matrix entry finds precisely 24,494 basis states in 15 disconnected components. All CAR signs are evaluated in the full ordering. Their complement is an exactly invariant subspace of H_A and V. By the preceding exact atom gap bound and ||V||≤4, its spectrum lies above Eg+0.8−4|t|, while the sixteen ground-connected levels are below Eg+4|t|, so at |t|<0.1 the omitted components cannot contain any of the sixteen lowest levels. This is an analytic bound, not just a numerical truncated basis assumption.

Particle-hole acts now on twenty modes, N→20−N; unlike the seventeen-mode system, r→−r mod 4 has fixed sectors r=0,2. Thus the previous odd-probe exact doublet obstruction does not apply.

## Leading induced quartet

Let G embed the sixteen-dimensional product ground manifold, P=GG†, R=(I−P)(H_A−Eg)^−1(I−P). The first-order term vanishes by atom number mod 4. Particle-hole and independent gauge/spin Cartan covariance of the atom imply H2=−G†VRVG is proportional to I: the off-diagonal two-point functions vanish, while the creation and annihilation diagonal Lehmann weights agree. Odd orders cannot connect equal probe occupations or change them by four, and more generally the third-order effective matrix here is identically zero under the same selection rules (verified explicitly). Standard fourth-order Hermitian degenerate perturbation theory gives

    X=RVG, K=RVX
    H4=−X†VK−(H2 X†X + X†X H2)/2.

We evaluated this expression by diagonalizing all connected H_A blocks of the exactly reachable subspace, including the projected resolvent. H2 = −1.359088609603186 I, maximum scalar residual 6.7×10^−16; H3=0. The nonzero offdiagonal H4 element connects probe vacuum to full occupancy with amplitude −2.082374540215122. Their diagonal entries both equal −1.58025474250637. The relative eigenvalues of H4 are

| coefficient | multiplicity |
|---|---:|
| 0 | 1 |
| 3.251519930392 | 8 |
| 3.390415310833 | 4 |
| 4.142874559686 | 2 |
| 4.164749080430 | 1 |

Thus numerically the induced determinant interaction and accompanying fourth-order density interactions split all sixteen initially degenerate free modes into a unique ground and positive gap. For the supplied finite model the perturbation expansion is analytic for sufficiently small hopping; V→−V by probe parity, giving only even orders of the eigenvalue expansions in the isolated leading eigensectors. The computed leading gap is 3.25151993 t^4 + O(t^6) (the coefficient is numerical, not interval-certified). This contrasts with the exact zero splitting of the one-probe comparator.

## Direct spectrum and two interpolators

Independent sparse exact-diagonalization of **unprojected** H_A+tV for each of the 15 components agrees with fourth order. The complement separation bound ensures that these are the full low-energy levels, within the numerical eigensolver's precision. At t=.025,.05,.075,.09 the gaps are 1.2709670e−6, 2.0375327e−5, 1.0347660e−4, 2.1508673e−4. Gap/t^4 respectively 3.25368, 3.26005, 3.27037, 3.27826 approaches the independently computed coefficient. At t=.09 the rigorous complement separation is still ≥.08, larger than the actual induced gap.

The elementary probe interpolator d_0† and the complementary composite d_1 d_2 d_3 carry identical charge modulo four. We constructed both on the original Fock graph and computed their transitions from the actual numerical ground. They share a nonzero positive-frequency pole at the *same* leading excitation:

| t | elementary weight | composite weight | cross weight |
|---:|---:|---:|---:|
| .025 | .49985550 | .49956549 | .49971048 |
| .05 | .49941976 | .49824323 | .49883115 |
| .075 | .49868573 | .49597665 | .49732934 |
| .09 | .49809704 | .49412545 | .49610727 |

In the t→0 limit both weights tend to 1/2, corresponding to the vacuum/full superposition ground of H4. At each tested nonzero t the pole occurs at a positive energy, not a Green-function zero or an inaccessible degenerate state. This is a different phenomenon from the single-probe relocation result, and suggests genuine quartet transmission may be preferable to removing boundary modes one by one. As the atom coupling becomes arbitrarily strong at fixed hopping, this induced scale behaves as t^4/g^3 and collapses; strong atom coupling alone does not produce a uniform neighbor gap. It is important to distinguish this collective scaling with hopping from a complete interacting chiral regulator.

Primary literature context: Golterman and Shamir, [Constraints on the symmetric mass generation paradigm for lattice chiral gauge theories](https://arxiv.org/abs/2505.20436) emphasizes the need to examine both elementary and composite fields; [Propagator Zeros and Lattice Chiral Gauge Theories](https://doi.org/10.1103/PhysRevLett.132.081903) describes the risk of interpreting elementary propagator zeros alone as decoupling. [Symmetric Mass Generation for Domain-Wall Fermions](https://arxiv.org/abs/2608.29963) is a recent lower-dimensional numerical comparator, not evidence of a solved 3+1-dimensional chiral gauge theory.

**Limitations.** Bare hopping to a selected quartet on a single atom with trivial background links; no full Pati–Salam multiplet on the additional wall, tangential propagation, continuum chiral spectrum, mirror anomaly inflow, magnetic fluctuations, or full dynamical gauge field. Global complement gap is rigorous given prior atom certificate; fourth-order coefficient and split levels are numerical, not interval-certified. The positive spectral gap only concerns this specified finite Hamiltonian. The four-mode selector explicitly reduces full Pati–Salam covariance. Future work should calculate the full SU(4)×SU(2)×SU(2)-invariant 16-mode probe effective interaction and ensure every charged sector remains gapped, before adding a slab or gauge fluctuations. Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py; full entrypoint run successfully, no repository-wide CI.