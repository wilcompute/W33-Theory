# Entirely finite U(1) gauge links: rigorous rotor comparison and joint Maxwell refinement

## Scope, prior art and repository reconciliation

The preceding finite-qutrit polarization theorem still supplied a continuous transverse photon coordinate. Here every physical electric link is finite-dimensional and every Wilson operator is a product of genuine spin raising/lowering matrices. The quantum-link construction itself is established: [Chandrasekharan and Wiese, 1997](https://arxiv.org/abs/hep-lat/9609042); [Brower, Chandrasekharan and Wiese, 1999](https://arxiv.org/abs/hep-lat/9809084) discusses the large-spin rotor limit and evidence for a Coulomb regime. The present contribution is a direct finite-volume quadratic-form certificate, a quantitative growth requirement for spectral comparisons and a joint weak-coupling/large-spin/refinement construction. We do **not** establish a fixed-spin Coulomb phase.

Repository searches for "quantum link rotor", "spin-1 quantum link", "Coulomb photon", and "finite spin" yielded, among others, Pass12783 finite cubic spin-1 quantum-link diagonalization, Pass12784 quantum-link Monte Carlo, Pass12794 Coulomb calculations and the previous finite-polarization report in causal_exchange_and_quantum_records_20261231. The earlier Pass12785 generalized RK model gave a quadratic soft mode, not a linear photon. The new theorem replaces that mechanism by a quantitative spin-link to Wilson-rotor comparison; it is independent of the hybrid polarization's Gaussian domination argument.

## 1. Relative form theorem, not simply a matrix-element limit

On any finite oriented lattice with simple plaquette boundaries, take integer spin S >= 1 on every link. Let E have eigenvalues -S,...,S and L_+=S^+/sqrt(S(S+1)); then [E,L_+]=L_+. Thus the electric divergence Gauss operators commute exactly with oriented plaquette products W_p=product L_(sign) and the Hamiltonian

    H_S = (U/2) sum_l E_l^2 + K sum_p (1-Re W_p), U,K>0.

Each W_p is a contraction, so H_S >= its electric energy, without a perturbative assumption. Use the infinite integer-flux Hilbert space only as a mathematical comparator; the rotor H_R uses unit shifts instead of the spin link. Extend the finite shifts by zero amplitude whenever either endpoint lies outside [-S,S]. Both Hamiltonians act on the same Gauss sector, and the extension preserves the finite box as an invariant subspace. Outside the box, each connected component has at least one permanently exterior link, so energy >= U(S+1)^2/2 because the plaquette terms remain positive. The rotor has compact resolvent in every finite graph sector by the confining sum of E_l^2 and bounded Wilson shifts.

For an allowed oriented shift of one link by sigma=+/-1 from e, the spin amplitude is

    a_sigma(e)=sqrt[1-e(e+sigma)/(S(S+1))].

The integer property ensures e(e+sigma)>=0. The elementary inequality 1-sqrt(1-x)<=x and telescoping products imply the plaquette deficit

    0 <= 1-w_p(e) <= sum_(l in p) e_l(e_l+sigma_l)/[S(S+1)].

This remains true when the transition amplitude vanishes outside the physical spin box: an invalid endpoint on at least one link already has e_l(e_l+sigma_l)>=S(S+1). The opposite-oriented outgoing deficit has the same bound with sigma reversed. Applying 2|psi(e)psi(e+c_p)|<=|psi(e)|^2+|psi(e+c_p)|^2 to every transition, and summing the forward and backward deficits, proves the exact quadratic-form estimate

    |<psi,(H_S-H_R)psi>| <= K/[S(S+1)] sum_p sum_(l in p) <E_l^2>
                          <= eta <psi,H_R psi>,
    eta = 2 K d_max/[U S(S+1)],

where d_max is maximum plaquette incidence per link (4 on the ordinary cubic torus). The same electric energy is bounded by H_S too. No matrix dimension or number of paths appears in eta. This is a form estimate, not a uniform operator-norm statement on the entire rotor Hilbert space.

By minmax, for eta<1, indexed shifted low eigenvalues satisfy (1-eta) E_j(R)<= E_j(S_ext)<= (1+eta) E_j(R). Whenever the upper bound lies below U(S+1)^2/2 the finite spin sector actually contains that eigenvalue. For gaps,

    |Delta_j(S)-Delta_j(R)| <= eta (E_j(R)+E_0(R)).

Do not mistake relative control of total extensive energies for volume-uniform control of the gap: if the comparator has extensive ground energy O(L^3) and gap O(1/L), this bound alone requires eta=o(L^-4). At fixed coupling the sufficient spin condition is S >> L^2, not a result for fixed S. In addition to this finite-volume gap estimate, compactness and convergence of forms yield convergence of low-energy eigenspaces as S grows at each fixed finite volume. Explicitly, bounded-energy spin states have uniformly bounded electric second moment, hence a norm-convergent subsequence in the finite-graph rotor space. Bounded Wilson shifts converge strongly; the limiting variational eigenvectors belong to the corresponding rotor eigenspaces. Electric energy converges because both total eigenvalues and Wilson expectations converge. Norm convergence of E_f acting on convergent normalized ground states follows from weak convergence and convergence of all electric squared norms. Thus finite-dimensional spectral measures for electric probes converge on isolated rotor spectral windows, including degenerate windows. Claims about individual basis vectors in a degenerate eigenspace are not needed.

## 2. Joint finite-link Maxwell limit

For each fixed periodic cubic lattice, restrict to zero integral electric winding flux. The continuous gauge and harmonic transformations can be quotiented in the angle representation because the electric Hilbert sector consists of boundary cycles. The lattice first homology is torsion free; this is a compact torus of coexact angles. The classical nonnegative potential sum_p(1-cos(Cx)_p) has a single minimum modulo those identifications: a flat connection has only its gauge and harmonic holonomies left. The Hessian is C^T C, strictly positive on the coexact space.

Fix the light-speed normalization U=epsilon, K=1/epsilon. At each finite lattice, rescaling x=sqrt(epsilon)y gives the harmonic oscillator

    H_harm = (1/2)(-Delta_y + y^T C^T C y).

This is the usual finite-dimensional semiclassical harmonic approximation; it is controlled at fixed volume: smooth localization to a neighborhood of the unique minimum leaves the complement with energy diverging as 1/epsilon; inside, Taylor remainder is O(epsilon ||y||^4) on bounded y, rescaled domains grow, and the minmax principle with localized oscillator eigenfunctions and confining quadratic lower bounds yields convergence of each low eigenvalue and associated spectral projector. The rescaled electric operator sqrt(epsilon) E_f=-i d/dy_f has ground-state spectral measure converging as well, by convergence of kinetic energies and weak derivatives. Every normalized real transverse Laplacian eigenmode f has a single oscillator transition at omega=sqrt(lambda) with weight sqrt(lambda)/2 for the rescaled probe. At a nonzero lattice momentum, the coexact space has two transverse directions and lambda=4 sum sin^2(k_i/2).

Choose a sequence of finite tori L increasing. For each L choose epsilon_L sufficiently small to approximate the target oscillator windows and their electric weights to any prescribed positive tolerance; then choose finite integer S_L sufficiently large using the relative-form and compactness results above. Taking tolerances smaller than the minimum acoustic frequency and its corresponding spectral weight gives a diagonal sequence of **fully finite link Hilbert spaces** whose scaled electric spectral measures approach sharp transverse photon poles, with lattice cone omega~|k|. The elementary gauge symmetry is exact at each L and S. This construction allows the required spin dimension and inverse coupling to grow (no explicit uniform epsilon_L rate is claimed). It fixes the microscopic harmonic speed sqrt(UK)=1 along the sequence but does not prove existence of the fixed-coupling, fixed-qutrit photon, an interacting Coulomb phase, a native matter common cone or any physical value of c. This order of limits is an essential distinction.

## 3. New obstruction and numerical controls

The limits cannot generally be exchanged. Already for one plaquette with all four links constrained by Gauss law, the spin Hamiltonian is a finite tridiagonal matrix with diagonal 2Ue^2+K, off-diagonal -K[1-e(e+1)/(S(S+1))]^2/2. At fixed S this magnetic matrix has an irreducible path and strictly positive first spectral gap. With U=epsilon, K=1/epsilon its nonzero gap diverges like 1/epsilon as epsilon tends to zero. The corresponding harmonic photon gap is instead 2. Thus finite-dimensionality alone does not permit the ordinary Gaussian weak-coupling argument at fixed spin. This single-loop obstruction does not exclude a thermodynamic deconfinement transition at finite parameters.

The seven 3D open-cube controls enumerate the whole zero-Gauss sector for S up to 4 (13,653 states), using the five independent face cycles, with exact gauge and curl spectrum checks (face curl spectrum 0,4,4,4,6,6). The discrete row sums of the spin-vs-cutoff-rotor difference obey the claimed squared-electric form bound in every case. For U=.5,K=2,S=3 the lowest gap is 1.9741153, with ~99.38% of the chosen lambda=4 probe norm in the lowest triplet. For U=.2,K=5,S=4 the gap has shifted to 3.042758 despite 99.98% in the lowest triplet; a nearly single pole is not sufficient to claim correct Maxwell speed. For U=K=1 the chosen lambda=4 probe has zero lowest-gap weight in these finite-cube controls; the lowest global gap is not automatically the selected electromagnetic pole.

Twenty-four single-plaquette exact dense tridiagonal controls run through S=128:

| epsilon | S | spin gap | same-cutoff rotor gap | scaled E-probe weight | lowest pole fraction |
|---|---:|---:|---:|---:|---:|
| .05 | 1 | 14.192224 | 14.192224 | .099646 | 1 |
| .05 | 16 | 2.983072 | 1.974677 | .630870 | .999980 |
| .05 | 128 | 1.996977 | 1.974677 | .975514 | .999941 |

The harmonic reference is gap 2 and scaled weight 1. All eigenvalues of every same-cutoff loop matrix with eta<1 passed the two-sided minmax inequalities. These finite numerical controls do not by themselves certify a sharp thermodynamic pole. The distinction between finite truncation, true rotor and diagonal scaling is provided by the preceding analytical theorem.

Replay: python finite.py > finite.json (NumPy/SciPy). The entire physical 3D cubic torus has not been exactly diagonalized. No external continuous gauge links occur in H_S itself; the infinite rotor is used only in the comparison proof. Larger spin costs on the order of log(2S+1) qubits per link, and implementing the noncyclic spin ladders in a fault-tolerant qutrit fabric remains an engineering task.
