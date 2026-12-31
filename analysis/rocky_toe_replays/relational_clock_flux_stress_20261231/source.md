# Causal vacuum adjustment with reciprocal energy recoil, universal external redshift, and a self-lapse collapse obstruction

Earlier parallel quiet-birth constructions supplied a global vacuum squeeze; the preceding local-pinning result showed that generic exact Gaussian vacuum reconfiguration has nonzero spatial tails. This pass tests an actual local dynamical attachment rather than imposing the target covariance. The new oscillator initially exists as a decoupled vacuum degree of freedom, and an autonomous classical geometry coordinate joins it to the chain through a spring. This is effective growth by making a previously dormant degree of freedom accessible, not literal creation of Hilbert-space dimension. The model also tests the response of total *relative* energy, including geometry, to an external lapse and exposes an obstruction if that same lapse redshifts its own stiffness.

Primary context: [Cramer, Serafini and Eisert, locality of harmonic quantum dynamics](https://arxiv.org/abs/0803.0890) gives harmonic Lieb–Robinson bounds; [Deffner and Lutz, nonequilibrium work of driven harmonic oscillator](https://arxiv.org/abs/0711.3914) treats oscillator nonadiabatic work. The project-specific contribution is the autonomous reciprocal local attachment and its exact energy budget/threshold plus the external versus self-lapse distinction. The prior birth_locality and source packet are explicitly extended, not repeated.

## 1. Autonomous attachment with quantum-vacuum backreaction

Take n−1 old oscillators with nearest-neighbor harmonic springs J and positive onsite frequency m; append one oscillator of the same positive onsite frequency but no initial joining spring. Let b=e_new−e_end, B=b b^T, and the supplied canonical geometry coordinate x have momentum p_x and inertia I>0. The total hybrid Hamiltonian is

    H_total = p_x²/(2I) + H_b(x),
    H_b(x) = (p^T p+q^T K(x)q)/2,
    K(x)=K0+x² B.

There is no supplied global squeeze or external ramp. Geometry evolves dynamically:

    xdot=p_x/I,
    p_xdot=−x Tr[B Q],

where Q=<qq^T> is the actual quantum covariance. Matter evolves under H_b(x), with Gaussian covariance matrices Q,R=<pp^T>, C=<{q,p}^T>/2 in component notation C_ij=<{q_i,p_j}>/2:

    Qdot=C+C^T,
    Rdot=−K C−C^T K,
    Cdot=R−QK.

For a prescribed classical x(t) these are exact quadratic quantum equations; combined with the expectation-value geometry force they define a self-consistent semiclassical Hamiltonian comparator. This does not quantize the geometry coordinate or derive its inertia. Initially x=0, p_x chosen positive; Q,R chosen as the *decoupled* ground state of K0, C=0. No preparation of the final steady state is supplied.

The total expectation energy p_x²/(2I)+Tr[R+KQ]/2 is exactly conserved (the work term x xdot Tr[BQ] cancels). The pure Gaussian identity Cov Ω Cov=Ω/4 is preserved by the harmonic symplectic flow. Energy exchange also has an exact **local** continuity identity. Define onsite matter energy h_j= (R_jj+m²Q_jj)/2 plus a half share of each adjacent spring energy, strengths g_j=J except the final link g=x². Then

    J_(j,j+1)=−g_j/2 <(q_(j+1)−q_j)(p_j+p_(j+1))>_sym,
    hdot_j+J_(j,j+1)−J_(j−1,j)
       = Σ_(incident b) gdot_b <(q_right−q_left)²>/4.

The geometry energy derivative is minus the sum of the two link work terms. Thus the backreaction is a true local energy accounting at the growing edge; it does not merely postselect a covariance with lower energy. The matter propagation is continuous-time finite-range harmonic, with approximate locality rather than an *exact* zero Lieb–Robinson tail.

## 2. Exact birth threshold and recoil/heat partition

The instantaneous vacuum E_vac(x)=Tr sqrt(K(x))/2 increases strictly with x², because B positive rank one and K>0. Its derivative (for x>0) is x Tr[B Q_vac(x)]>0. Excitation energy of any actual state above instantaneous vacuum is nonnegative:

    E_exc(x)=<H_b(x)>−E_vac(x)>=0.

Let starting geometry kinetic budget be W0=p_x(0)²/(2I). At the first crossing x=1 one must have

    W0 = [E_vac(1)−E_vac(0)] + E_exc(1) + p_x(1)²/(2I).

Consequently W0≥ΔE_vac is necessary even for arbitrarily slow geometry motion. An actual new bond costs vacuum energy, apart from the oscillator's already supplied initial onsite vacuum energy. Excitations compete directly with continued geometry motion. At a turning point the same exact budget with the turning x holds and kinetic energy is zero. This is an autonomous recoil constraint, not a process that always completes by applying an engineered squeeze.

Tested chains n=14 with J=1, two matter onsite frequencies, five geometry inertias and budget 2.5 times threshold. For m=.3, I=.05→500 raises crossing time .18885→15.45566 and reduces E_exc/ΔE_vac from 1.326297 to .0113903. For m=.7 the same change reduces the ratio .487421→.00015404. Both additional subthreshold (.8 times ΔE_vac) drives turn before x=1, at x=.666946 and .850963 respectively. The pure-state symplectic covariance condition and local energy continuity are also checked.

The slower growth improves adiabatic vacuum following, but does not make finite-time exact quiet adjustment automatic. In rescaled time τ=t/√I, x(τ) and its first two derivatives remain bounded for fixed W0, x≤1, m>0 by the conserved positive energy and the force above. The harmonic frequency gap stays at least m. This is the ordinary gapped slow-control regime; the tests demonstrate convergence in this setting, not an all-volume or gapless adiabatic theorem. Retaining the initially decoupled extra oscillator is essential; actual dimensional growth or populating a long birth sequence was not demonstrated.

### Locality control without exact finite support

For a prescribed post-quench harmonic block A=[[0,I],[-K,0]], the site-block matrix connects only neighboring sites. Therefore (A^r)_ij=0 when r<d(i,j); Taylor expansion bounds the magnitude of any propagator block by exp(||A||t)(||A||t)^d/d!. The same argument with a Dyson series gives the time-dependent bound with ||A|| replaced by sup over the interval. This is a conservative factorial tail outside the local propagation scale, not exact causal support in a Minkowski cone. The verifier independently checks 18 finite-distance commutator/propagator blocks after attachment. The previous static birth tail result is compatible: distant covariance changes cannot be completed by operations with finite support, but can be progressively transported by a local Hamiltonian with decaying tails.

## 3. External lapse of the entire relative energy

The preceding SSH source demonstrated a universal bare matter gap response but a mismatch for the dressed energy when geometry field energy was not redshifted. In the present oscillator comparator, impose independent *external* site lapses N_i=e^{Phi_i}. Choose local onsite terms (p_i²+m²q_i²)/2 weighted by N_i, each spring energy by sqrt(N_i N_j), and the classical geometry energy attached to the joining end by its external lapse. This is a supplied local calibration, consistent with the previous geometric-mean bond rule. Uniform shift Phi_i→Phi_i+s multiplies all terms by e^s.

The ground oscillator energy for a chosen x is Tr sqrt(sqrt(N) K_N sqrt(N))/2 because its kinetic matrix is N and its potential matrix is K_N. Each absolute local source derivative is a positive local energy expectation (onsite plus half each redshifted incident spring). However a *relative* birth energy subtracts the reference decoupled vacuum evaluated with the same lapse. Write

    E_rel(Phi)=E_vac(1,Phi)−E_vac(0,Phi)+N_end E_geom,

for a fixed supplied classical geometry-energy contribution. Then exactly

    Σ_i partial E_rel/partial Phi_i = E_rel.

This restores the normalized sum only because the geometry term and reference are also redshifted. It gives a concrete local bookkeeping structure with no global uniform multiplier trick in the local definition. In the six nonuniform external-lapse tests, the sum of independently differenced derivatives equals E_rel to within 6.1e−10; matter-only fractions lie about .848–.881. Importantly some **vacuum-subtracted local source components are negative**, as low as −.01065 although the integrated relative energy is positive. Positive absolute oscillator energy density is not equivalent to a positive relative vacuum-subtracted gravitational source. That distinction matters for any emergent metric law involving vacuum reference subtraction. No spacetime Ward or actual equivalence principle follows solely from this external calibration.

## 4. Naive universal self-redshift collapses the scalar geometry

Can one simply interpret the previous screened scalar geometry coordinate Phi as its own external lapse and redshift its previously omitted geometry binding energy by the same local rule? Consider the positive candidate

    H_geo(Phi,Pi)=Σ_i e^Phi_i [Pi_i²/(2I)+kappa Phi_i²/(2G)]
       +Σ_(i,j) e^((Phi_i+Phi_j)/2)(Phi_i−Phi_j)²/(2G)

with a positive branch matter gap m(Phi) under geometric-mean lapse. Include Dirichlet boundaries Phi=0 via ordinary joining bonds. For an interior uniform negative shift Phi_i=−R, Pi=0, the matter energy scales as e^(-R)m0 by the exact lapse theorem; onsite scalar cost scales L R² e^(-R); internal gradient energy is zero; the two boundary bonds contribute R² e^(-R/2)/G.

Therefore all positive terms tend to zero as R→infinity, despite nonzero gradient cost in the unredshifted model. H>=0, but no finite configuration has H=0 if m(Phi)>0. Thus infimum zero is not attained. The supplied positive self-redshifted scalar geometry has **no global equilibrium** and can evade energy storage by arbitrarily large lapse collapse, even with the boundary held fixed. This conclusion does not assert absence of all local metastable extrema, and it is not a claim that actual ADM gravity suffers this issue: lapse in GR imposes constraints, rather than being an unconstrained self-clock with independently redshifted positive stiffness. A stabilizing term not redshifted may avoid this particular runaway but would reintroduce the prior external-energy response bookkeeping problem unless accounted for by a derived full action. The comparison makes clear why imposing universal external response does not by itself produce a self-consistent gravitational dynamics.

## 5. Replay

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. Tests include 12 full local Gaussian+canonical geometry trajectories (including two subthreshold failures), local energy balances and purity checks, 18 retarded harmonic propagator controls, six nonuniform external lapse derivative-sum checks including the reference subtraction, and 16 exact lapse-collapse evaluations. Actual dynamics, Gaussian purity, positive excitation/recoil and the threshold are checked independently. No actual creation of Hilbert-space dimension, quantization of the coupled geometry, massless photon, cosmological vacuum force, or full Einstein constraints claimed.
