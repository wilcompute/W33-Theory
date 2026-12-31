# Positive mixed Whitney oscillator and a volume-uniform compact magnetic lower bound

Scope: continues actual Császár/Szilassi shear construction from Jan01g toroid.py and the finite-graph Coulomb comparison in Jan01g field.py. Earlier Jan01d/e packets established reciprocal Wilson path transport and Gauss-correct protected matter; earlier compact photon packets derived the Ward moment identities and Fisher pole discriminator. Repo commit searches "Whitney reciprocal", "magnetic susceptibility lower", "plaquette packing" returned no directly relevant matching title (the latter found older toric-code/monodromy work); this is not an exhaustive priority claim. Literature: [Gillette–Bajaj, Dual Formulations of Mixed Finite Element Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3185384/) explicitly notes dense Whitney inverse and alternative dual bases; [Arnold–Falk–Winther, Finite Element Exterior Calculus](https://arxiv.org/abs/0906.4325); [Guth, existence proof of a nonconfining phase in four-dimensional U(1)](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.21.2291) concerns Euclidean Villain measure, not the Hamiltonian cosine pole (which remains open).

## 1. Local, positive, gauge-reciprocal parent in the same actual torus

Write B for edge-vertex gradient, C for face-edge curl, CB=0, and M for positive edge Whitney mass on the actual 7/21/14 Császár triangulation, with fixed-area shear b. The dense dual stiffness found previously is K_D=C M^{-1} C^T. A local enlarged field action is

    E = dot a − B a0,      phi = C a
    L = (1/2) E^T M E − (1/2) phi^T phi + j^T a + rho^T a0.

Here a is an edge potential, a0 vertex scalar potential, and rho,j are supplied source densities obeying dot rho=B^T j. M is assembled from triangle-local positive Gram matrices. The gauge change a→a+Bχ, a0→a0+dotχ affects the action only by a boundary term with this source continuity equation. The derived local implicit equations are

    p = M E, B^T p = rho, dot p = −C^T phi + j,
    dot phi = C E.

In the neutral sector this implies ddot phi=−C M^{-1} C^T phi, exactly the previous positive reciprocal oscillator. The energy is (E^T M E+phi^T phi)/2, positive, and its derivative is E^T j. This is genuine reciprocal source work (not a pair of independently assigned primal/dual frequencies). These variables are redundant: Gauss and the constitutive relation are constraints, not extra freely propagating particles. Canonical Hamiltonian in p remains dense; the local implicit system does not by itself prove a strictly causal one-tick cellular automaton.

On the actual mesh, generalized Maxwell spectrum C^T C u=ω² M u has eight zero directions (six gauge, two harmonic), and exactly thirteen nonzero eigenvalues, identical to C M^{-1} C^T on mean-zero faces. At b=0 (former diagonal-star singular seam), the positive dual gap in squared frequency remains 2.1746709954. Eight shears covering b=-.9 through .99 match the complete nonzero spectrum. With a constant edge current and initially zero fields, implicit midpoint evolves 100 steps preserving the prescribed Gauss charge rho(t)=t B^T j to numerical precision; total face flux remains zero. This test uses a specified external source, not dynamical matter or compact quantization.

There is a useful exact source/metric identity. With static neutral integer density q, minimizing 1/2 p^T M^{-1}p subject to B^T p=q gives

    v=(B^T M B)^+ q, p=M B v,
    E_source=(1/2) q^T (B^T M B)^+ q.

Thus the same local M generates positive primal scalar Coulomb response and reciprocal oscillation. Under a metric variation δM at fixed q,
δE_source=−(Bv)^T δM (Bv)/2. For a fixed face probe J,
δ(J^T K_D J)=−w^T δM w, w=M^{-1}C^T J. Both responses follow from one variational metric, not two inserted shear coefficients; neither enforces a universal Lorentz coupling by itself. The eight cases verify these derivatives by finite differences.

## 2. Constructive finite-range positive approximation with a spectral certificate

A strictly local algebraic operation can approximate M^{-1} without solving the dense constitutive equation in a single tick. If m_min,m_max bound M's spectrum, take α=2/(m_min+m_max), r=(m_max−m_min)/(m_max+m_min)<1, and define

    P_N=α Σ_(j=0)^N (I−α M)^j.

The auxiliary iterative equation v_{j+1}=(I−αM)v_j+αp, initialized at zero, uses just triangle-edge neighbors per iteration. Its exact solution after N+1 steps is P_N p. By functional calculus
x P_N(x)=1−(1−αx)^(N+1)>0 and

    (1−r^(N+1)) M^{-1} ≤ P_N ≤ (1+r^(N+1)) M^{-1}.

Hence the strictly finite-range, supplied Hamiltonian H_N=(p^T P_N p+||Ca||²)/2 stays positive and exactly gauge invariant, preserving B^T p=rho for conserved currents. All nonzero eigenvalues of C P_N C^T lie within relative r^(N+1) of the exact dual spectrum by min-max. The approximation range increases by at most one mass-neighbor step per polynomial degree. These statements are independent of graph size if the condition number is uniformly bounded (shape regularity needed). They do not equate one relaxation iteration with physical Hamiltonian time or assert that exact continuous evolution has a strict light cone. The verifier checks eight shear metrics and eight retained degrees with explicit support and spectral inequalities. Strongly distorted triangles degrade convergence; a geometric shape bound is an additional physical assumption.

## 3. Fixed-coupling compact U(1): constructive volume-uniform lower bound

Now separately consider the *actual compact* untruncated Hamiltonian on periodic cubic spatial L^3 (L≥3), electric coupling U>0 and K>0,

    H=(U/2) Σ_l E_l² − K Σ_p cos B_p

in neutral Gauss sector. This is not a compactification of the non-diagonal Whitney mass above. At most twelve other elementary plaquettes share an edge with a given plaquette: four edges, each with three other incident plaquettes. A greedy packing gives at least P/13 mutually edge-disjoint plaquettes from P=3L³. On each selected square independently use real positive trial amplitudes on |0>, |+loop>, |-loop>, where each oriented loop has four unit electric fluxes and electric energy 2U. The symmetric two-dimensional restriction has matrix

    [[0, −K/√2], [−K/√2, 2U]]

and lowest energy U−sqrt(U²+K²/2). The product over disjoint plaquettes satisfies Gauss exactly; electric energies add, and all unselected cosine expectations are nonnegative because the electric-basis trial amplitudes and shift entries are nonnegative. Thus E_g ≤ −(P/13)(sqrt(U²+K²/2)−U). Since kinetic energy is nonnegative, E_g ≥ −KP c with c the common plaquette cosine expectation (cubic translation/rotation symmetry, or the symmetric ground ensemble). Equivalently

    c ≥ c_* = (sqrt(U²+K²/2)−U)/(13 K) > 0.

The ground on the finite full cycle-angle torus is unique by positivity improvement of the elliptic heat semigroup, with real smooth wavefunction; equivalently the symmetry average suffices for the estimate. The result applies at every volume and every positive fixed coupling, with no exclusion of wrapped monopoles. Packing check L=3,4,5,6,8 confirms degree twelve and the constructive packing sizes 14,44,69,138,312 respectively.

For real normalized transverse link mode f, g=Cf, λ=||g||²>0, write S_g=Σ_p g_p sin B_p and m_j(O)=Σ_(n>0) ω_n^j |<n|O|0>|². The compact Ward commutator and double commutator give

    m_1(E_f) = (K/2) c λ;
    m_-1(S_g) = m_1(E_f)/K² ≥ c_* λ/(2K).

Hence for normalized magnetic mode g/sqrt(λ) the static inverse susceptibility has strictly positive volume-uniform lower bound c_*/(2K), finally independent of finite-volume localization or weak-field cutoff. For U=K=1 this is approximately .008643. This alone is **not** a photon-pole proof.

A further lower bound concerns electric equal-time spectral weight. Since m3(E_f)=K² m1(S_g) and the magnetic potential commutes with S_g in the untruncated rotor, the kinetic double commutator yields

    m1(S_g) = (U/2) < || C^T diag(cos B)g ||² >
             ≤ (U/2)||C||² λ.

Hölder gives m0(E_f)≥ m1(E_f)^(3/2)/sqrt(m3(E_f)), thus

    Var(E_f) ≥ [sqrt(K/U) c_*^(3/2)/(2||C||)] λ.

On the cubic lattice ||C||≤sqrt(12) (Fourier curl norm). This is a second volume-uniform positive fixed-coupling bound, but only of order λ, not the desired acoustic √λ. A static moment cannot determine where spectral weight lies. The analytical lower bounds use the untruncated compact model; numerical cube controls below do not assume diamond-exact identities involving cutoff magnetic commutators.

## 4. Why the stronger scaling cannot follow from positivity alone

For each finite periodic lattice, perturb about K=0 in the neutral electric vacuum. Each unit elementary plaquette loop has energy 2U and is reached by −K/2, so first-order ground amplitude on either oriented loop is K/(4U). The loops are distinct and orthogonal (L≥3). For any normalized link f,

    Var(E_f) = (K/U)^2 λ/8 + O((K/U)^3);
    c = K/(2U)+O((K/U)^2).

At this order all the electric spectral weight is at 2U, not O(sqrt λ). This is a fixed-volume perturbative statement, without a volume-uniform remainder; therefore it does not establish a confining thermodynamic phase at any particular nonzero coupling. It nevertheless identifies exactly why the leading lower bound above is compatible with massive excitations. A genuinely acoustic result requires a new estimate of order sqrt(λ) or a quantitative low-energy spectral projection.

Nine compact open-cutoff cube simulations (3125 flux states, M=2, K from .0025 to 2) reproduce the Ward m1 identity and the lower moment inequality. At K=.0025 the electric variance divided by its leading perturbative value approaches one; mean spectral frequency approaches 2. At K=2 cos~.66082, mean electric frequency~2.71618 rather than softening to zero on this finite cube. This comparator is an open spatial cube, not a thermodynamic photon claim. Exact Ward bound holds analytically without rotor cutoff; cube results have finite truncation.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py > replay.json. All inputs self-contained. The two rigorous volume-uniform bounds close weaker compact response questions but leave the pole/Fisher scaling, native origin of couplings, interacting charged continuum and TOE unresolved.
