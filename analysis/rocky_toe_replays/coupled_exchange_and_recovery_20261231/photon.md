# Record-lifted compact photons with reciprocal monopole hopping: second-order mass obstruction

## Scope and parallel comparison

Jan01i established a volume-uniform strong-electric-coupling gap for the ordinary compact cosine Hamiltonian and a dynamic Ritz acoustic-band criterion. The weak-coupling cosine pole remains open. Here we pursue a genuinely different local integer-record completion. This relates to the established modified Villain formulation described in [Gattringer et al., Self-dual U(1) lattice field theory with a θ-term](https://link.springer.com/article/10.1007/JHEP04%282022%29120) and [Noninvertible duality defects in 3+1 dimensions](https://scoap3-prod-backend.s3.cern.ch/media/files/70856/10.1103/PhysRevD.105.125016.pdf). The following Hamiltonian and coherent-resolvent calculation are a specific proposed comparator, not a priority claim concerning Villain gauge theory.

Repo searches for "modified Villain", "monopole record", "monopole hopping", "integer plaquette" found earlier relevant commit ec52e834a349ecc9759a71a0e6e4c1d0a59744e0: positive scalar-hop determinants cannot generate all Fourier signs needed for a ternary monopole penalty. Our core penalty below is therefore supplied, not claimed to emerge from prior positive hopping.

Parallel commit 7ea9958 (PASS13165_WHOSE) uses finite Euclidean Wilson Monte Carlo on 8³×16 spacetime. It reports energy 0.761(.012), .769(.015), .747(.014) at β=1.05,1.10,1.20, consistent with a massless free lattice value .748; at β=.98 it is 2.04(.09). This is encouraging ordinary compact weak-coupling evidence, complementary to our exact strong-coupling Hamiltonian gap and below's analytic result for a different record-lifted Hamiltonian. A one-volume Euclidean energy fit does not establish a thermodynamic pole or identify the continuous-time Hamiltonian. Our model does not substitute for that experiment, and its coupling h is not the Euclidean β. We preserve the distinction.

## 1. Local record sector yields exact photons even with static magnetic charges

Let B,C,D be the vertex-edge, edge-face, face-cell differentials on a spatial cubic L³ torus, CB=DC=0. B denotes gradient, not magnetic field. Take real edge angles a and integer face records n, with equivalences

    (a,n) ~ (a+2πm,n−Cm), m integer edge cochain,
    a ~ a+Bχ, χ real vertex cochain.

The invariant lifted magnetic field and monopole source satisfy

    b=Ca+2πn, q=Dn, Db=2πq.

Consider the local positive Hamiltonian at h=0,

    H0=U/2 ||E||²+K/2 ||Ca+2πn||²+μ/2 ||Dn||².

E generates translations of a, with electric Gauss constraints. This is a compact-holonomy, unbounded-integer-record model. Link observables e^{ia_l} are unchanged by integer gauge transformations, but the pair (a,n) permits a real transverse coordinate. Its transverse momentum is not an integer rotor spectrum; this is not the previous ordinary compact cosine system. The infinite local record and core μ are supplied, not derived from finite qutrit exchange.

Fix a record class [n] modulo integral exact 2-cochains. Cubic torus H² is torsion-free, so for each class select a representative n and use real transverse a plus harmonic compact coordinates. Hodge-decompose n=P n+n_⊥, P=C C^+ the orthogonal projector onto im C. Shifting x=a_T+2π C^+n yields

    H0 = [U/2 ||E_T||²+K/2 ||C x||²]
              +2π²K ||n_⊥||²+μ/2 ||Dn||²+harmonic electric energy.

Every fixed static record sector, including nonzero magnetic charge q of total zero, has the same transverse oscillator, independent of background charge. Closed n=0 is one permitted sector; nonzero charges are finite-energy sectors, not discarded configurations. Their kinetic creation/hopping is absent at h=0.

At λ(k)=4Σ_i sin²(k_i/2), each nonzero k has two transverse modes,

    ω(k)=sqrt(UK) sqrtλ,
    Var(E_f)=(1/2)sqrt(K/U) sqrtλ

for normalized real transverse f. Fisher/ sqrtλ is exactly 2sqrt(K/U). This establishes fixed-coupling acoustic spectral support in the enlarged record model, including static monopole backgrounds. The quadratic metric analogue with positive Hodge pairing is also an oscillator under its metric-orthogonal decomposition; cubic formulas here use Euclidean lattice metric.

An exact compact Wilson-readout bound follows too. In a fixed known record sector compensate each local loop expectation by its static phase e^(−i b_cl,p), b_cl=2π n_⊥. For cubic face variance σ², the first Gaussian Wick component of e^(i(b−b_cl)) is i e^(−σ²/2)(b−b_cl). Thus the normalized transverse Fourier Wilson probe has one-photon weight

    μ_W({ω})=e^(−σ²) Uλ/(2ω),
    σ²=sqrt(U/K)/(3 L³) Σ_(k≠0) sqrt(λ(k)).

σ²≤sqrt(12 U/K)/3 uniformly. The coefficient of sqrtλ is positive for every fixed ratio. Higher Wick terms contribute nonnegative spectral weights; scaled imaginary-frequency susceptibility therefore has a nonzero volume-uniform lower bound without fitting a pole. Phase compensation uses known static background; uncontrolled random backgrounds need not yield the same coherent Wilson sum. The electric pole needs no such compensation.

## 2. Local reciprocal monopole hopping and finite vacuum overlap

Add a bounded local operator

    V=−h Σ_p (T_p+T_p†),    T_p: n→n+e_p at fixed a.

Each hop commutes with integer gauge equivalence and electric gauge symmetry but changes q at the two neighboring cubes (one unit positive, one negative). It generates local magnetic charge current: [b_p,T_r]=2π δ_pr T_r and the divergence of the record current equals 2π dot q. Geometry, magnetic charge and quantum field change jointly. Pair creation and annihilation are genuinely present at h≠0. Ordinary integer-charged matter can also be coupled by local e^(ia_l) hopping, changing E_l by matching charge and conserving electric Gauss. It is compatible with the n record. No fully interacting charged continuum has been simulated.

For one local hop from n=0 to n=e_p, the oscillator shift is δx_p=2π C^+e_p. The static magnetic pair energy above the zero-charge vacuum is

    Δ_L=2π²K||(I−P)e_p||²+μ
       =2π²K(L³+2)/(3L³)+μ.

The projector diagonal follows from cubic symmetry and rank 2(L³−1) among 3L³ faces. The magnetic source contribution also has exact Coulomb form: n_⊥=D^T(DD^T)^+q+n_h and ||n_⊥||²=q^T(DD^T)^+q+||n_h||². For a single local hop these pieces are respectively (V−1)/(3V) and 1/V, V=L³, verified directly by Hodge projection on L=3,4. Harmonic contribution is kept. Distinct oriented single hops have distinct charge signatures on L≥3; L=3,4 tests enumerate 162 and 384 signatures.

Set α_(p,j)=sqrt(ω_j/(2U))(δx_p)_j. Vacuum overlap is

    O_p=exp(−Σ_j |α_(p,j)|²/2)
       =exp[−(2π²/3)sqrt(K/U)L^(−3) Σ_(k≠0)1/sqrtλ(k)].

This is nonzero uniformly in volume. With minimal integer momentum reps and r=||n||_∞≥1, sqrtλ≥4r/L; r-shell size≤24r²+2≤26r². Consequently

    L^(−3) Σ_(k≠0)1/sqrtλ ≤ 13R(R+1)/(4L²), R=floor(L/2).

The overlap lower bound is its exponential substitution, with uniform positive lower for fixed K/U. This is finite local monopole oscillator dressing, not a statement that isolated monopoles are massless or confined. U=K=μ=1 at L=64 gives overlap .05002070 and Δ≈7.57979.

## 3. Actual dynamical pair creation: exact second-order photon frequency correction

Parity Σ_p n_p mod2 is invariant under integer gauge (each edge curl column has four nonzero entries) and each single hop changes it. Conjugating by parity takes h→−h, so diagonal spectral branches do not acquire odd orders when the analytic branch is simple or corresponding symmetry-preserving degenerate perturbation analysis is used.

At fixed finite L, h=0 vacuum is separated from one-record pair states by Δ_L. Consider a one-photon mode ω<Δ_L in the zero static sector and fixed harmonic electric momentum zero. Single-hop intermediate sectors are distinct. Within the degenerate one-photon eigenspace the sum below is diagonal: all plaquettes have the same Δ and displacement spectral measure by cubic symmetry, and for normalized transverse eigenvectors u_i,u_j of equal λ,

    Σ_p(Cu_i)_p(Cu_j)_p=λ δ_ij.

The first acoustic shell has no degenerate multiphoton state in the same record/harmonic sector since every nonzero photon costs at least ω_min. Other static/winding sectors can be energetically close but cannot be mixed by two distinct signed hops returning to q=0 for L≥3: canceling the two-charge signature requires the inverse same hop. No blanket higher-order degeneracy or analytic-radius claim.

For a single pair hop, vacuum Euclidean amplitude of displaced oscillator after subtraction of its oscillator ground energy is

    F_L(t)=exp[−Σ_j |α_(p,j)|²(1−e^(−ω_j t))].

For normalized one-photon excitation j the corresponding diagonal matrix element is

    F_L(t)[e^(−ω_j t)+|α_(p,j)|²(1−e^(−ω_j t))²].

This follows by displacement algebra in oscillator Fock space. Represent denominators via Laplace transform, subtract the vacuum correction, and multiply by e^(ω_j t) from the initial one-photon energy. The positive combination is e^(ω_j t)(1−e^(−ω_j t))²=2(cosh(ω_j t)−1). Summing both hop directions and all plaquettes gives the exact h² coefficient for photon energy minus vacuum in the indicated block:

    δω^(2)/h²=−(4π²sqrt(K/U)/sqrtλ) I_L(ω),
    I_L(ω)=∫_0^∞ e^(−Δ_L t) F_L(t) 2(cosh(ωt)−1) dt.

This is reciprocal magnetic pair creation through intermediate Gaussian excitations, not a prescribed static trajectory.

Crucially, total intermediate squared displacement for soft photon grows as 1/sqrtλ, but subtracting vacuum supplies two powers of soft frequency. Because F_L∈(0,1], ω<Δ_L,

    I_L(ω)≤ω² ∫ t² e^(−(Δ_L−ω)t)dt
          =2ω²/(Δ_L−ω)³,

and

    |δω^(2)|/(h²ω)≤8π²K/(Δ_L−ω)³.

This is volume-uniform at sufficiently infrared momenta since Δ_L≥2π²K/3+μ>0. The monopole pair process **cannot produce an O(h²) photon mass**: its correction scales as acoustic energy rather than O(1) gap. Sign lowers velocity. In the infrared limit the relative coefficient tends to the finite

    4π²K ∫ t² e^(−Δ_∞t) F_∞(t) dt,

where F_∞ exists by dominated convergence/Riemann sums with integrable k=0 singularity. Exact second-order coefficient only; the bounded perturbation has extensive norm, no all-orders volume-uniform convergence or finite-h acoustic theorem is established. It does not settle ordinary compact cosine photons.

Thirty Fourier-volume/coupling controls through L=64 (262144 cells) evaluate the coherent integral and bound. At U=K=μ=1 the relative speed-reduction coefficient is .01458405 at L=3 and .01450494 at L=64; small-ω coefficient at L=64 is .01450422. Bound at L=64 is .18853734. Three independent literal two-oscillator Fock product matrices (dimension324, two one-photon controls each) validate resolvent difference with residual ≤6e−16. These test actual perturbative coefficients, not numerical diagonalization of the full interacting L³ lattice.

## 4. Dressed matter cone remains a separate microscopic consistency test

In the static quadratic record limit a neutral canonical scalar on the same cubic cells with chosen kinetic/hopping product UK has bare dispersion sqrt(UKλ). One may also construct charged gauge-covariant scalar hopping with same link transporter. Matching scalar speed in this comparator is supplied, not forced by record eligibility.

The monopole hopping above modifies photon speed at order h² while a neutral decoupled scalar retains its bare cone. Equal geometry and bare coefficients therefore do not guarantee equal dressed cones. Universal-cone mechanism would need reciprocal coupling or symmetry that renormalizes matter and light identically; assigning both the same Whitney metric is insufficient. The computed photon velocity correction supplies a concrete coefficient against which a charged or clock-matter sector can be checked. Charged-scalar self-energy and universal Ward equality remain open.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py > replay.json. All inputs self-contained. Integer local records permit exact physical photons and magnetic pair transitions give a genuine joint update; their vacuum-subtracted displacement structure protects acoustic scaling at second order. Whether these follow from finite native exchange, whether all orders at fixed nonzero h stay acoustic, whether cosine model shares this infrared universality class, and whether charged matter shares renormalized cone remain central barriers.
