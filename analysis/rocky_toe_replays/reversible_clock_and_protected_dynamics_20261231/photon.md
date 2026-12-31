# All-order acoustic protection from photon-transparent magnetic record updates, and reciprocal response

## Scope and prior comparison

Jan01j established that elementary magnetic dipole pair hopping in an enlarged integer-record Villain Hamiltonian cannot generate an O(h²) photon mass; higher orders remained open. This packet gives an all-orders constructive result for a different, precisely restricted set of local magnetic updates, alongside an exact obstruction to making an elementary dipole transparent. It does not claim an all-orders result for arbitrary individual plaquette hopping or for the usual compact cosine rotor. The unbounded integer record is supplied. We apply the established [modified Villain approach of Sulejmanpasic–Gattringer](https://arxiv.org/abs/1901.02637), the [Brascamp–Lieb extensions of the Prékopa theorem](https://www.sciencedirect.com/science/article/pii/0022123676900045), and compare the dipole-conservation obstruction with [Pretko's fracton gauge principle](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.98.115134). This comparator is not asserted to realize that rank-two gauge theory or real monopoles.

Repo commit searches "coexact monopole", "dipole conservation", "convex photon" gave no matching titles; "closed sheet" produced unrelated algebraic sheet/zero-sheet results. Most recent retrieved substantive parallel commit 72f64eaf incorporates the earlier record-lift second-order photon calculations in Life v0.137; c433e70 is reserved. Prior parallel 7ea9958 finite 8³×16 Euclidean Wilson simulations remain complementary evidence for the ordinary compact weak-coupling regime, not a proof of this record Hamiltonian. No novelty claim for general convex-potential bounds or Villain gauge theory.

## 1. A photon-transparent magnetic cluster hop is a local coexact record shift

Use the Jan01j variables: real edge a, integer face n, local lifted b=Ca+2πn and magnetic q=Dn, integer gauge (a,n)~(a+2πm,n−Cm), with CB=DC=0. On the cubic torus, x=a_T+2πC^+n is the invariant oscillator coordinate, and Hodge decomposition yields

    H0=U/2||E_T||²+K/2||Cx||²
            +2π²K||(I−CC^+)n||²+μ/2||Dn||² + harmonic electric energy.

A record shift δn changes x by 2πC^+δn. Exact photon-coordinate transparency, meaning zero displacement of every transverse oscillator, is equivalent to

    C^T δn=0.

The crucial local choice is δn=D^T e_c, where c is a dual cube/vertex and e_c a unit cell coordinate. DC=0 ensures exact transparency. Yet q changes:

    δq=DD^T e_c=(+6 at c, −1 on each of six neighboring cubes).

The record update creates a genuinely nonzero magnetic charge configuration without shifting any photon oscillator, and its reverse annihilates it. When adding arbitrary strength local shifts

    V_m=−h_m Σ_c (S_c+S_c†),   S_c:n→n+D^T e_c,

the restricted Hamiltonian factors into the transverse oscillator and record-sector Hamiltonian, exactly, at every finite volume. The magnetic charge sector is dynamical, and neither the factorization nor the oscillator spectrum relies on perturbation theory in h_m. An unbounded record permits arbitrarily large integer changes; for finite volumes the positive quadratic energy plus bounded shift term defines ordinary self-adjoint dynamics. The record shift leaves harmonic n unchanged. In particular the magnetic charge subsystem and oscillator evolve separately, not as reciprocally interacting elementary magnetic particles.

The actual single-cube six-face support has exactly 3 transparent shifts among all 729 possible {-1,0,1} assignments: zero and ±D^T e_c. For two adjacent cells (11 face support), all 177,147 shifts were tested and exactly seven survive, precisely D^T(φ_c e_c+φ_d e_d) with each φ∈{-1,0,1} and |φ_c−φ_d|≤1. Their charge norm squared is 0,42 or60. Direct integer incidence checks on a 5³ torus place these cells away from wrap seams.

For an explicit dynamical control, restrict to two such adjacent cube shifts, integer cube potentials in [-5,5]², 121 record states. Compute full local coexact magnetic energy 2π²K||D^T φ||²+μ||DD^T φ||²/2 and h_m shift hoppings. For K=.05,μ=.1,h_m=5 its ground magnetic charge norm squared is 24.20156, and from initially zero-charge state the probability to have nonzero charge at t=1 is .8636214. This demonstrates actual charge creation in the restricted record system, not elementary dipole motion. Its photon factor is exact independently of this truncation.

## 2. Sharp obstruction: a local elementary monopole pair cannot be transparent

On the infinite cubic lattice, or a finite support contained in a contractible torus region away from period seams, Hodge-dualize δn to an integer dual edge current. C^T δn=0 is the vanishing dual curl. A compactly supported curl-free integer current is a gradient of an integer-valued scalar φ constant outside its support region (choose that constant zero). Thus all compactly supported photon-transparent updates are δn=D^T φ, and

    δq=DD^T φ.

Summation by parts against *any discrete harmonic function* shows that these charge sources have zero harmonic moments, in particular total charge and dipole. A single nearest-neighbor positive/negative unit pair has nonzero dipole and cannot be created by such a local transparent update. On a periodic surface spanning the torus, harmonic winding possibilities require separate treatment; this result concerns bounded support that fits in a contractible patch.

This is stronger than merely requiring the total magnetic charge to remain zero. The Coulomb potential of δq is itself compactly supported (up to additive constant), so these transparent clusters cannot realize the ordinary Coulomb field of an isolated unit dipole. For the single cube, quadrupole tensor is pure trace and all discrete-harmonic polynomial moments vanish. The attraction of this exact factorization comes with a physical price: the allowed charges are specially screened multipoles, not freely propagating elementary monopoles. This explains why the Jan01j elementary dipole shift necessarily displaces the photon and required a second-order calculation. It also gives an exact geometrical no-go for photon-transparent, bounded-support creation of that elementary excitation.

## 3. Nontrivial local photon interaction: all-orders acoustic theorem

The exact free oscillator factor can be made genuinely non-Gaussian with another local shift, δn=C e_l (closed sheet around a primal edge). It changes neither magnetic charge nor harmonic n. By integer gauge equivalence a shift n→n+C e_l at fixed a is a translation of a by 2πe_l. It therefore implements e^(±2π i E_l). Add

    V_c=−2h_c Σ_l cos(2π E_l).

Work in neutral electric Gauss and zero harmonic momentum sector. In transverse momentum coordinates p=E_T, the photon Hamiltonian becomes

    H_ph = −K/2 ∇_p^T L ∇_p + V(p),
    L=C^T C restricted to transverse nonzero modes,
    V(p)=U/2 ||p||²−2h_c Σ_l cos(2π p_l).

The p_l are projections of p onto physical links, not individually independent modes. The full photon interaction is non-Gaussian, coupling modes through the local cosine. It still factors from the coexact magnetic cluster dynamics above for any h_m.

If 8π²|h_c|<U, Hessian of V on this transverse space is bounded between u_−I and u_+I where

    u_±=U±8π²|h_c|.

We now prove the acoustic bound at fixed h_c, U, K and arbitrary volumes, with no expansion in h_c. For real normalized eigenmode f of L, eigenvalue λ>0, standard spectral moments m_j of E_f=p⋅f and its conjugate x_f give

    m1(E_f)=Kλ/2,
    m3(E_f)=K²λ² m1(x_f)≤K²λ² u_+/2.

The first equality follows from the double commutator with the constant kinetic form in p-space; the second from [H,E_f]=iKλ x_f and the bounded second derivative of V. Hölder yields

    Var(E_f)=m0(E_f)≥m1^(3/2)/sqrt(m3)
                         ≥ (1/2) sqrt(Kλ/u_+).

This is the required volume-uniform √λ Fisher lower at fixed coupling, not a finite-volume numerical extrapolation.

For completeness an exact susceptibility upper via convexity is needed. Add a static source −s E_f. Its ground energy e(s) has e''(0)=−2m_-1. Write V(p)=u_−||p||²/2+W(p) with W convex. In the periodic-time Trotter path integral, translate all momenta by s f/u_−. The Gaussian path-difference term is unchanged, the quadratic plus source gives factor exp(βs²/(2u_−)), and the remaining integral contains W(p_t+s f/u_−). This integrand is jointly log-concave in dynamical path variables and s. The Prékopa marginal theorem implies log-concavity of its integral in s, so F_β(s)+s²/(2u_−) is convex for free energy F_β. The Trotter and β→∞ limits preserve this convexity, yielding

    m_-1(E_f)≤1/(2u_−).

The finite-volume confining smooth potential has a simple ground state; the derivative formula holds. Conversely a translated ground-state trial and V''≤u_+ gives e(s)≤e(0)−s< E_f >−s²/(2u_+), hence m_-1≥1/(2u_+). Therefore Cauchy-Schwarz also gives

    (1/2)sqrt(Kλ/u_+) ≤ Var(E_f) ≤ (1/2)sqrt(Kλ/u_−).

This is an exact all-orders acoustic-band theorem for the supplied closed-sheet/coexact update class. The Jan01i moment-band equivalence then certifies O(sqrtλ) weight at ω∼sqrtλ and positive scaled imaginary-frequency susceptibility: choose fixed lower/upper band constants using the displayed bounds. It does not claim an isolated delta-function pole or a universal exact light speed for every h_c.

One can quantify how narrow the energy-weighted spectrum remains. Define a probability measure ν=dμ_E ω/m1, and y=ω²/(UKλ). Then Eν y≤u_+/U, Eν(1/y)≤U/u_−. Since Eν[(y−1)²/y]=Eν y+Eν 1/y−2, for 0<δ<1,

    Prob_ν(|y−1|≥δ) ≤ (1+δ)/δ² [u_+/U+U/u_−−2].

This is uniform in volume and approaches zero as fixed h_c tends to zero. At sufficiently small finite h_c it confines a quantitative fraction of oscillator weight near the bare cone; it does not show the relative bandwidth vanishes as L→∞ at fixed h_c.

Computational controls: 25 single-mode projected Hamiltonian tests through L=64 (24 Fock states), and six interacting two-mode projections at L=4,6,8 (12×12 Fock product). In the two-mode tests, orthogonal x,z Fourier modes share one physical link polarization and are coupled by the actual projected local cosine. All m1,m3,m_-1,variance and spectral concentration inequalities pass. Projection/Fock truncation is a control of the moment algebra, not the basis for the full-volume proof. The theorem holds on the unreduced transverse nonzero-mode Hilbert space for the stated model.

## 4. Reciprocal static electric and transverse metric response, but not complete dressed matter cone

A closed-sheet translation commutes with all integer-charge Wilson link operations e^(iq a_l): the Weyl phase from translating a_l by 2π is e^(2π i q)=1. Thus it respects actual local electric Gauss-coupled matter hopping, even though it alters photon dynamics. In sectors with fixed static electric charge, resolve E=E_T+E_L (plus appropriate harmonic component). Holding harmonic background zero where allowed, E_L=B(B^TB)^+ q. The integer quadrupole source tested has zero total charge and dipole and permits that harmonic choice; scaling it by small real z is only a formal static response derivative, not a claim of freely fractional matter charge.

At h_c=0 the Gaussian neutral electric link variance is

    σ_E²=sqrt(K/U)/(3L³) Σ_(k≠0) sqrtλ(k).

For one normalized photon excitation, its harmonic momentum characteristic function has the Laguerre factor (1−t² Var(p_j)) relative to vacuum. Summing the first-order diagonal energy correction from −2h_c cos(2π E_l) over links and using mode normalization gives

    (δω/ω)_first = (4π² h_c/U)e^(−2π² σ_E²).

This is the transverse velocity shift, positive for h_c>0. The corresponding static *source* correction, subtracting neutral energy, is exactly at first order in h_c

    δE_source = 2h_c e^(−2π² σ_E²) Σ_l[1−cos(2π E_L,l)].

For source zE_L in the linear-response limit z→0, the resulting quadratic Coulomb coefficient shifts by

    δU/U=(8π²h_c/U)e^(−2π²σ_E²)=δ(c_ph²)/c_ph².

Thus the same local record translation locks the linear electrostatic and transverse response renormalization at first order rather than requiring two separate fitted coefficients. At finite integer charges the higher cosine terms modify the source cost. Ten Fourier-response controls (L=4 through64, two couplings) verify the exact static minimum field and convergence to this derivative at z=.001. The neutral quadratic photon speed shift is derived from the same Gaussian variance. This is a common electromagnetic response, not an emergent universal gravitational or matter propagation cone.

The counterexample remains important: a decoupled scalar with matching bare c has no such direct correction, so equal bare metric does not enforce matching dressed matter dispersion. Even though the closed-sheet operator commutes with integer Wilson matter hops, charged-sector dynamics can dress matter indirectly; commuting with a hopping term is not proof of unchanged interacting matter velocity. Determining full charged self-energy and reciprocal magnetic dipole dynamics at nonzero unrestricted hopping remains open.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py > replay.json. All inputs self-contained. The exact all-orders acoustic result is deliberately conditional on the local coexact/closed-sheet update restriction and positive convexity. Ordinary mobile monopoles are not transparent and still need an all-orders interacting treatment. No claim of full compact cosine equivalence, a sharp fixed-h pole, or a complete TOE.
