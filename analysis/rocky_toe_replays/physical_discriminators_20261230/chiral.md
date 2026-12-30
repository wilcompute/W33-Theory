# Direct mirror interactions via local blocking: spectrum relocation and a composite-pole diagnostic

**Intake.** The preceding response_signs_20261230/chiral.md proved a fixed-rank Wilson-layer clipping obstruction and a matrix Lehmann bound for interactions only on complementary orbitals. The incoming Passes 13148–13151 study length/clock dynamics, gravity waves and entanglement-derived curvature; none derives a new interacting chiral regulator. Here we explicitly reach the previously relocated kernel, in a new three-dimensional model, using canonical local high-pass orbitals and copies of the actual five-charge sextic atom. This is a controlled comparator starting from the eight-cone Weyl lattice, not a simulation of the complete Wilson slab or the Standard Model.

**Background.** [Golterman and Shamir, Constraints on the symmetric mass generation paradigm](https://arxiv.org/abs/2505.20436) and [their subsequent Nielsen–Ninomiya analysis](https://arxiv.org/abs/2603.15985) emphasize testing elementary and composite interpolators together; [Witczak-Krempa et al.](https://arxiv.org/abs/1406.0843) exhibit limitations of zero-frequency topological Hamiltonians; [Nielsen–Ninomiya](https://doi.org/10.1016/0550-3213(81)90361-8) is established quadratic doubling theory. Our contribution is the explicit direct-interaction blocking construction, its nonperturbative volume-uniform asymptotic spectral inequalities, and a particular exact derivative-composite completion of the native atom's zero-frequency resolvent.

## 1. Directly interacting with the seven unwanted channels just moves the nodes

Start with one Weyl doublet of each of the five charges q=(-9,-5,-1,7,8) on a cubic lattice. The free one-particle Hamiltonian is h(p)=t sum_j sigma_j sin p_j; every flavor has eight cones, the origin included. The charge-anomaly sums are sum q=0 and sum q^3=0. Put the sites into disjoint cubic blocks of B^3 sites, B>=2. In each block and for each spin/flavor choose the normalized uniform orbital d and any orthonormal complementary high-pass orbitals b_a (a=1,...,B^3-1). For B=2 take the product Hadamard transform, so the eight orbitals at reduced K=0 are precisely the original eight TRIM modes. In particular the high-pass interactions below act **directly** on the seven unwanted old TRIM channels.

Let A be the native ten-mode five-flavor sextic atom, shifted by its unique neutral even ground energy to be positive, with exact gap Delta=2sqrt(2)-2. For every block x and high-pass orbital a install a copy A_(x,a), acting on the two spins and five charges of that orbital. The Hamiltonian is

    H_R = R sum_{x,a} A_(x,a) + T,

where T is the original nearest-neighbor Weyl kinetic operator second quantized. High-pass fields are actual canonical CAR modes, not a nonlocal momentum projector: an orthogonal orbital transform within one finite block is exactly unitary and preserves U(1). H_R has spatial range bounded by one block plus one nearest-neighbor bond. Gauge covariance with background links could be implemented by dressing the block transform with parallel transports to its anchor; the present calculations have trivial links. Translation symmetry is only by a block, a deliberate supplied modulation.

In the projected high-atom ground subspace, high-pass CAR expectation values of charged odd fields vanish, and the remaining low-pass Hamiltonian differs from dGamma(P h P) only by a scalar. The one-particle h(K) in the block Bloch representation uses a twisted shift U_j whose wrap entries carry exp(iK_j). Its dimension is 2B^3. The exact compression is

    h_low(K) = (t/B) sum_j sigma_j sin K_j.

Indeed the uniform orbital sees B-1 internal shift entries and one wrap per direction, giving average (B-1+exp(iK_j))/B; the antisymmetric imaginary part leaves sin K_j/B. At every reduced-zone TRIM K in {0,pi}^3, h_low=0. At K=0 even the off-block matrix element C=(1-P)hP vanishes, so the target global creation operators commute with H_R exactly. If r is the number of pi coordinates, the orthogonal images of the centered differences along the r axes have norm squared 2/B per axis, and

    C^dagger C = (2r t^2/B) I_spin.

Hence physically scaling momentum back to original lattice coordinates, the seven new projected Weyl doubles occur at offsets pi/B with velocity t and signed chirality (-1)^r. Enlargement of a local interacting block crowds the spurious nodes towards the origin rather than removing them. Recursive uniform blocking simply replaces B by the product of block sizes. This is not the prior fixed-rank normal-layer clipping model: here all high-pass modes, including the old unwanted TRIM, receive actual local non-Gaussian interactions.

## 2. Volume-uniform finite-strength spectral relocation

Projection alone is not a finite-coupling claim. The following explicit conservative inequalities show that strong finite interactions actually shift elementary low-frequency spectral weight from high-pass probes to low-pass probes. Put the blocks on a finite periodic torus with even extents; average a ground density over block translations. Let N be the block count, Q_(x,a) the atomic excited projector, and p=sum_a Tr rho Q_(x,a) the per-block total excitation probability.

Split T into forward microscopic bonds per spinful flavor. Each Hermitian bond term T_b has norm <=t (two singular values t/2 and paired signs); there are at most 15 B^3 N terms. For the at-most-two blocks S supporting a given bond, let P_S be their high-atom joint ground projector. Let bar T_b denote its high-ground matrix element, extended by identity on high-atom modes. It acts only on low-pass fields; ||bar T_b||<=||T_b||. Since P_S(T_b-bar T_b)P_S=0 and <1-P_S><=2p, the cross and excited blocks give

    |<T_b-bar T_b>| <= 2t sqrt(<1-P_S>) + 2t<1-P_S>
                     <= 4t sqrt(2p).

The first factor 2t bounds the two cross terms; the second is the norm of the excited-excited block. Writing E_bar for the lowest eigenvalue of bar T=sum_b bar T_b, the variational product trial of that low-pass ground and all high-atom grounds gives E_g<=E_bar. The opposite estimate is E_g>=E_bar+R Delta N p-60 sqrt(2) B^3 t N sqrt(p). Therefore

    sqrt(p) <= 60 sqrt(2) B^3 t/(R Delta).

In particular this is a volume-independent R^(-2) bound on p itself, not an assumption of weak hybridization.

For a stationary ground density define ||O||_rho^2=< {O^dagger,O} >, the total signed addition/removal Lehmann weight of the odd operator O. This seminorm has the triangle inequality and the Liouvillian [H_R,O] multiplies spectral amplitudes by signed omega. A normalized linear charged high-atom creation probe b^dagger(v) has operator norm ||v|| and total signed spectral weight ||v||^2. Its atom ground-to-excited and reverse components can be inverted by the local atomic Liouvillian, defining an odd charged X(v) by

    [A,X] = (1-P) b^dagger P + P b^dagger (1-P),
    ||X|| <= ||v||/Delta.

Here the two off-diagonal blocks are obtained by applying (A|exc)^(-1) with opposite signs. Since the atom ground is charge neutral and unique, P b^dagger P=0, and the residual r(v)=b^dagger-[A,X]=(1-P)b^dagger(1-P) obeys {r^dagger,r}<=2||v||^2(1-P). Odd operators on disjoint orbitals anticommute. Thus for any set of coefficients v_a, with c^2=sum_a ||v_a||^2, the sum X_x over high orbitals and its normalized Fourier transform X_K obey

    ||X_x|| <= sqrt(2)c/Delta,
    ||X_K||_rho <= sqrt(2)c/Delta,
    ||r_K||_rho <= sqrt(2p)c <= 120 B^3 t c/(R Delta).

A local commutator [T,X_x] receives at most 30 B^3 incident microscopic bond terms, each norm <=t, so has operator norm <=60 B^3 t sqrt(2)c/Delta. Its support is the block and its nearest neighbors. Distinct such odd commutators anticommute unless their block centers have Manhattan distance <=2 (at most 25). Summing anticommutators of normalized Fourier transforms therefore yields the conservative uniform bound

    ||[T,X_K]||_rho <= 600 B^3 t c/Delta.

At a reduced-zone TRIM, select any normalized spinor of one flavor in the canonical low-pass orbital d_K^dagger. It commutes with all high atoms, and its kinetic commutator is exactly b_K^dagger(v), with c=t sqrt(2r/B). Define the dressed operator d'=d_K^dagger-X_K/R. Then

    [H_R,d'] = r_K-[T,X_K]/R.

Project its signed Lehmann measure onto |omega|>=eta and use the spectral first-moment norm bound and the triangle inequality with d_K^dagger-d'. Since the canonical d_K^dagger has total signed mass one, its fraction **outside** |omega|<eta is at most

    min(1, [c/(R Delta) * (sqrt(2)+720 B^3 t/eta)]^2).

This holds uniformly for every normalized spinor direction, for all finite periodic volumes (and for limits of those spectral measures). No actual hard gap in the high-sector coupled spectrum was assumed. The target r=0 has c=0 and exact zero-frequency mass at all R. The other seven low-pass modes recover near-zero weight as R tends to infinity. At finite R this is a soft-window statement, not proof of exact nodes or linear cone poles at every coupling.

Conversely for any normalized charged high-pass linear probe with c=1, write b^dagger_K=[H_R,X_K]/R-[T,X_K]/R+r_K. Projecting onto |omega|<eta bounds its low-frequency mass by

    min(1, [(sqrt(2) eta+720 B^3 t)/(R Delta)]^2).

Thus there is genuine strong-coupling spectral suppression of the old high-pass probes, but it does not cure doubler proliferation. For B=2, t=1, eta=.1, R=10^6 the minimum low-pass spectral mass at every new TRIM is >=0.9854962960, while the high-pass low-frequency mass is <=4.834568e-5. At R=10^8 the corresponding bounds are >=0.9999985496 and <=4.834568e-9. These are evaluations of proven (loose) inequalities, **not many-cell diagonalization or measured spectral weights**.

## 3. Exact composite completion: a zero of the native atom's elementary Green operator is not a physical pole

An independent diagnostic follows from the signed positive matrix Lehmann measure M(omega) for any m canonical charged creation probes D (integral M=I). Suppose the probed spectrum is hard-gapped about zero. Define G(z)=integral M(d omega)/(z-omega) and M_1=integral omega M. The derivative-composite operators B=[H,D] have signed amplitudes omega times those of D, exactly. The resolvent for the combined probes is therefore

    G_aug(z) = [[G(z), z G(z)-I],
                [z G(z)-I, z^2 G(z)-z I-M_1]].

This follows directly from polynomial division of omega/(z-omega) and omega^2/(z-omega), so no self-energy approximation is invoked. At z=0 let U be an orthonormal basis of ker G(0). Keep all D probes and only the composites B U. Then

    G_completed(0) = [[G(0), -U], [-U^dagger, -U^dagger M_1 U]].

This is nonsingular: decompose elementary space into ker G and its orthogonal complement. The complement block is invertible, and the remaining block [[0,-I],[-I,-U^dagger M_1 U]] is invertible regardless of M_1. No spectral pole was added because composites only reweight already-existing transition frequencies. This provides an explicit finite-operator realization of kinematic zero removal, in the spirit of Golterman–Shamir, not a claim that this construction produces a smooth globally complete gapped set on a Brillouin torus. The choice U may vary with momentum, and can fail to give a fixed global local interpolator basis.

For the actual ten-mode native A, exact sparse operator tests show H commutes with unitary particle-hole C=product_j(c_j+c_j^dagger), with C c C^dagger=-c^dagger, and with SU(2) spin generators S_+ and S_z. The sextic imaginary term breaks the antiunitary particle-hole symmetry but not this unitary one. Since its ground is unique and a spin singlet, each charge's spin-doublet addition spectral matrix is a scalar identity; unitary particle-hole pairs it with the identical removal spectrum reflected in frequency. Consequently G(0)=0 and M_1=0 for all five charges, exactly. The completed matrix is [[0,-I],[-I,0]], with all singular values one at zero frequency, in the unnormalized derivative-operator convention. Yet the physical spectrum stays atomically gapped.

The actual charge-probe minimum positive transition energies for charges (-9,-5,-1,7,8) are approximately (162.54813,50.63631,2.592359,98.32048,129.26687). Ground gap Delta=.828427124746. All 1024 atom Fock states were diagonalized in charge/parity blocks. No inverse-Green ghost conclusion should be drawn from the elementary zero alone. A true chiral phase would require studying both elementary and composite low-energy poles with dynamical links; strong atom freezing on a subset does not suffice.

## 4. Replay and scope

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. The direct sparse twisted shifts were built for B=2,3,4,8,16, all eight reduced-zone TRIM plus 24 random momenta per B: 160 tests, maximum compression residual 4.603e-16. The charge/spin/P-H sparse commutations have zero residual. All 30 complete resolvent matrix comparisons at complex frequency have max residual 1.104e-13. Ten inverse-atomic-Liouvillian excitation transition checks have max residual 1.170e-15. The spectral tail certificate is analytical and valid uniformly at finite volume; the numerical results evaluate its constants, not a many-body interacting lattice spectrum. Finite-R, intermediate coupling, new couplings reaching the low-pass orbitals directly and dynamical gauge fields are not ruled out. No hardware/CI. The key lesson is to avoid repeatedly gapping selected nodes via larger local frozen subspaces: even directly interacting with the old corners and suppressing their spectral weight leaves recurred low-pass modes. A subsequent genuine SMG mechanism must do more than local blocking and test globally complete interpolating fields.
