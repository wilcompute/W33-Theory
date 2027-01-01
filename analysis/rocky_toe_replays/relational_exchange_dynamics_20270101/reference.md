# Relational gauge references acquire real motion but do not produce a Maxwell photon

This independent continuation of null_exchange_fields_20261231/binary.py (b09908995) adds dynamical reference shifts and magnetic transport. The earlier lock selected fifty binary signs with Lorentzian inertia, yet a bare gauge transformation would identify some of these with Euclidean metrics. Relational charge-one phase registers c_i repair that issue through theta=a-Dc. Here their kinetic terms are included rather than taken infinitely heavy.

## 1. Actual reference shifts, strong-lock projection

Use the edge incidence D of K5 oriented i→j for i<j, with +1 at i, −1 at j. In the physical phase-register isometry from the previous binary packet, an elementary link translation a_e→a_e+1 changes theta_e by one; a reference translation c_i→c_i+1 changes theta by the whole signed star −D_i. Both commute with the underlying vertex gauge action and are distinct physical operations. The triangular coboundary C satisfies CD=0 exactly. Therefore local reference shifts conserve all oriented magnetic fluxes, while single-link shifts need not.

In the four-angle system, use the previous lock energy K times number of odd (offbinary) angles. A single shift of an even angle leaves the binary manifold: the one-edge shift costs K and the reference-star shift flips four angle parities, costing 4K. Suppose the respective microscopic hopping operators are -(eta/2)(V+V†) and -(xi/2)(S+S†). Their two-step effective binary flips are

    J_e = eta²/(2K),   J_v = xi²/(8K).

Each sign comes from two paths through ±pi/2; the return-to-same-sign energy shift equals the offdiagonal amplitude -J per generator. Two *different* generators cannot return to binary at order two because their parity-change masks are distinct. The directed signs of the star no longer matter after two steps. The replay solves 18 isolated exact four-angle cyclic comparators, each with barrier nK for n=1,4, to check the second-order gap 2J=x²/(nK).

For a full bounded potential V (tree and triangle terms), write H=K N_odd+V+T, max norm of V+T bounded by B, and let P be the binary manifold. For low spectral parameter |E|<=B and K>2B, QHQ-E has inverse norm <=1/(K-2B). Feshbach comparison with (K N_odd)^-1 has inverse discrepancy bounded by 2B/[K(K-2B)], yielding effective-operator error <=||T||² 2B/[K(K-2B)]; eigenvector Q/P norm ratio <=||T||/(K-2B). This justifies the stated leading effective operator in a scale-separated limit, not at arbitrary finite kinetic coupling. Higher-order reference-plus-link terms are not included. At fixed eta,xi the binary dynamics vanishes as K→∞; keeping J finite instead requires them to scale as sqrt(K), another physical choice.

All subsequent many-angle ground comparisons in section 2 are on the effective binary Hamiltonian, not an uncontrolled full rotor claim. The tree phase product over unoriented edge labels at generic continuous phases need not respect physical oriented-link vertex permutation relabeling; we exploit S5 only after binary reduction where conjugation has no effect. A genuine orientation-independent continuous completion would require additional definitions.

## 2. Magnetic flux removes nine-tenths of the Lorentz assignments

For the normalized signed tree potential W=T/125 add beta N_f, the number of negative triangle fluxes, beta>0. The exact 1024 binary assignment census gives:

| negative triangle fluxes | Lorentz minima |
|---:|---:|
|0|5|
|3|20|
|7|20|
|10|5|

Since W>=-27/125 globally, the only combined minima for any positive beta are the five full negative stars (cut signs), which are exactly flat. No preselected time label is supplied. This is a mathematically explicit local preference for all-positive magnetic Wilson triangles. The flat sign sector consists of 16 vertex-cut assignments, with count and signed tree score (1,125) Euclidean, (5,-27) Lorentzian, and (10,1) split signature. The magnetic cost is identically zero throughout this sector; consequently it cannot suppress reference-induced visits to split or Euclidean signatures.

The effective physical Hamiltonian on all 1024 signs is

    H_B = diag(T/125+beta N_f) - J_e sum X_e - J_v sum X_star(i).

The reference flips leave flux invariant exactly. Eigh/sparse eigsh simulations at 18 parameter choices find, at beta=.1,J_e=.01,J_v=.01, probability .9734769 on the five simultaneously flat Lorentz signs. Raising J_v=.1 drops it to .4526864 while flat weight remains .9912061. At J_v=.5 the simultaneous weight drops .3301542 while flat weight remains .9896889. Even with beta=1 and J_e=0, J_v=.5 gives flat weight one but Lorentz probability .3335978. Thus **magnetic flatness and Lorentzian signature protection are independent once the physical reference moves**. At J_v≫tree cost and J_e=0 within flat sector the unique star-shift ground is uniform on 16 assignments, so Lorentz probability tends exactly 5/16.

## 3. Autonomous coherent time-label motion with exact leading gap

At J_e=0 flat flux is invariant. Restrict the actual binary reference-shift Hamiltonian to its 16-dimensional block. No matrix elements directly exchange distinct Lorentz stars. They differ by two vertex shifts; there are exactly two intermediate routes between any pair: the all-positive Euclidean vertex-cut, gap 152/125, or the corresponding split two-versus-three sign, gap 28/125. Thus the leading offdiagonal element in the five-state time-label subspace is independent of pair,

    -J_v² [125/152 + 125/28].

S5 makes the diagonal shift common. The low effective Hamiltonian is a complete five-vertex graph: equal-amplitude symmetric ground and standard 4D excited representation, leading gap 5 J_v² (125/152+125/28)=26.4332706767 J_v². Exact 16-dimensional replay through six J_v values verifies the weak-coupling limit (relative gap coefficient error .002262 at J_v=.0001). The split-sector graph allows odd-order histories, so finite J_v modifies that coefficient. This is coherent motion of the *relative sign/time label*, not macroscopic time orientation, Lorentz transformation, or four spacetime coordinates. A unique permutation-invariant finite-volume ground selects no absolute time label. The apparent U(4) of rotations within the degenerate excited space is spectral degeneracy, not a continuous gauge connection.

## 4. The same charge-one reference + strong pair lock gaps its phase fluctuations

For continuous theta near any selected flux-zero binary star, use a magnetic cosine potential beta sum(1-cos C theta) (so the binary negative-face cost is 2 beta in this paragraph). The exact phase Hessian of the tree and triangular terms with sinusoidal pair lock is

    Htheta = 2K I - M^T diag(s_tree) M/125 + beta C^T C,

where M is the 125x10 tree-edge membership matrix. Each row sums to four, each column to fifty, hence the spectral norm of M^TM is 200 and |M^T diag(s_tree) M| <=160/100 in operator norm. Therefore Htheta >= (2K-8/5) I. This holds uniformly for the five selected stars and beta>=0, without a fitted mass. For the microscopic radical pair potential its Hessian at the minima is 2Kmin I, so replace K by Kmin. For a tiled model with at most r identical contributing cells per edge and compatible oriented relative phases, the analogous row-sum estimate is 2K-8rg/5; it requires supplied tiling and positive coupling scale g, not yet derived.

On the gauge-invariant configuration theta, canonical flux momenta p give microscopic electric kinetic energy (U_e/2)||p||²+(U_v/2)||D^T p||² if both link and reference rotors have electric energy. The inverse mass matrix A=U_e I+U_v DD^T>=U_e I at U_e>0. All harmonic squared frequencies eigenvalues of A^(1/2) Htheta A^(1/2) obey

    omega² >= U_e (2K-8/5).

The replay checks 135 exact finite matrix harmonic examples. Thus robust binary locking with the earlier continuous sufficient K>1.6 produces gapped gauge-invariant relative phases, not a Maxwell mode. Reference kinetic contributes only in longitudinal directions; it cannot cancel the positive transverse mass. Even the simpler translationally invariant cubic harmonic comparator with no tree response gives omega_T²=U_e(2K+beta*lambda(k)) for transverse phases, lambda=4 sum sin²(k_i/2). At U_e=.1,beta=1,K=1.61, lowest transverse frequency tends .56745 rather than zero as L→∞; at K=0 it tends zero. These are harmonic/local bounds, not a nonperturbative all-volume compact-gauge confinement theorem. Critical emergent U(1) symmetry in higher-order clock anisotropy is established in other models (e.g. https://arxiv.org/abs/1905.13640 and https://arxiv.org/abs/2009.03249); neither applies automatically to the binary signature order with its explicit twofold lock. Gauge invariance per se is not proof of masslessness, as in the Higgs lattice comparator https://doi.org/10.1103/PhysRevD.19.3682.

The implication for unification is a sharp design constraint: if the same continuous relative phase is required both to select binary metric signature and be a gapless electromagnetic field, this simple ordered mechanism fails. A separate neutral electromagnetic phase, a different collective excitation or a controlled critical limit is needed. We have not derived either from the information cell. The previous relational gauge dressing is preserved exactly, but the price of making the reference dynamical is real phase kinetic competition and loss of signature or massive relative phase excitations; neither time orientation nor the physical Maxwell vacuum follows.

Replay python reference.py. Exact incidence, binary census, path denominators, projection argument and matrix lower bound; full binary sparse ground, 16-state exact eigensolves, single-generator four-angle tests, and harmonic refinement numerically checked.
