# Fixed qutrit carriers, sparse collective Wilson exchange, and a locality obstruction

## Scope and literature

The preceding finite-link comparison constructed Maxwell poles along a diagonal sequence of weak coupling, increasing spin, and increasing volume. This pass replaces each increasing spin with a collection of **fixed three-level carriers**, then asks whether the required Wilson dynamics must couple every constituent or can be reduced to sparse interactions. Searches in the repo for collective spin quantum links, D-theory, and RK photons identified the native gauge collective report (2026-12-06), Pass12782–84 and the finite-spin guided/RK investigations. Related established approaches include [D-theory](https://arxiv.org/abs/hep-lat/9709120), [U(1) fields from qubits](https://doi.org/10.1103/PhysRevD.110.014506), and [quantum spin ice and its adjoining RK point](https://doi.org/10.1103/PhysRevB.69.064404). We do not claim priority for enlarging representation using smaller spins; the specific contribution is a sparse matching projection with a uniform leakage theorem and an explicit obstruction to simulating the full electric bandwidth with bounded local terms.

## 1. Collective flux on exactly gauge-invariant bundles

Replace each geometric link by n parallel edges connecting the same two endpoints. Each edge carries an integer spin-1, an exact qutrit. Define

    E_l = sum_a s^z_(l,a),   T_l^+ = sum_a s^+_(l,a).

The physical vertex Gauss operator is the signed sum of E_l. Each s^+ changes the link's electric flux by one, so an elementary directed plaquette product of four chosen qutrit ladders commutes exactly with every Gauss operator, regardless of constituent choices around the plaquette. No cyclic wrap or gauge violation is introduced.

At each link choose the maximal spin-n subspace P_l of dimension 2n+1. It is contained in the space symmetric under all n constituent permutations, and the total spin generators preserve it. The product P of these projectors gives an exact collective-spin gauge model under the Hamiltonian with L_l^+ = T_l^+/sqrt(n(n+1)). Its plaquette terms directly reproduce the finite-spin rotor comparator of the previous pass. An expansion of one collective Wilson term has n^4 microscopic quartic terms. We now reduce that count to n.

## 2. Sparse matched plaquette exchange, exact projected normalization

Define A_a=s_a^+/sqrt(2) (use the adjoint for reversed link orientation), so ||A_a||=1, and bar(A)=(sum A_a)/n. Maximal spin permutation symmetry gives P_l A_a P_l=bar(A)P_l.

Use only corresponding constituent indices around a plaquette:

    M_p = (1/n) sum_a A_1a A_2a A_3a A_4a.

Every individual term is a valid local gauge exchange. Then exactly

    P M_p P = product_(l in p) bar(A)_l P.

Multiplying M_p by

    c_n = 4 n^2/(n+1)^2

makes this exactly the previous normalized spin-n Wilson operator on P. The number of elementary quartic terms reduces from n^4 to n, a factor n^3. A constituent participates in just one matching operation per adjacent geometric plaquette, so the Wilson part has bounded microscopic interaction degree when the geometric lattice does. The per-term coefficient is c_n K/n, at most 4K/n.

## 3. Leakage theorem valid for arbitrary collective inputs

The matching operator is not an exact invariant-subspace operation. The leakage is controlled, not ignored. Put D_a=A_a-bar(A). For a maximum-spin input, P_l D_a P_l=0, and sum D_a=0. Define R=P_l D_a^dagger D_a P_l, independent of a, with 0<=R<=P_l because R=P_l A_a^dagger A_a P_l-P_l bar(A)^dagger bar(A)P_l.

By permutation symmetry P_l D_a^dagger D_b P_l=-R/(n-1) for a != b. Expand the matched four-link exchange in products of bar(A) and D_a. Terms with exactly one D vanish by summation; terms with different nonempty sets of D links have mutually orthogonal output spaces, since the D maps the maximum-spin subspace into its orthogonal complement and bar(A) preserves it.

For a chosen subset of k>=2 D links, the squared operator norm of the averaged product on P is bounded by

    [1+(-1)^k/(n-1)^(k-1)]/n.

Indeed its product Gram matrix sums n diagonal terms and n(n-1) equal cross terms with the indicated sign. Each R and remaining bar(A)^dagger bar(A) is a contraction. Summing the 6 two-link, 4 three-link and 1 four-link subsets gives, for n>=2,

    ||(I-P) M_p P||^2 <= [11+6/(n-1)-4/(n-1)^2+1/(n-1)^3]/n.

For n=1 there is no leakage. This proof applies to arbitrary entanglement between collective links and any ancillas, and in particular to the many-body Gauss-constrained sector. The scaled Wilson leakage norm is O(n^-1/2). A global conservative bound for K sum_p c_n Re M_p follows by summing the individual plaquette bounds; no volume-uniform leakage estimate at fixed n is supplied.

## 4. Exact constrained loop checks and local ferromagnetic parent

On an oriented loop of four bundled links, the zero-charge collective configuration has equal flux m on all four links. There is one such state per m=-n,...,n. Real maximum-spin amplitudes in constituent spin basis x_i in {-1,0,1}, sum x_i=m, are

    amplitude(x) = sqrt(2^(# zeros) / binomial(2n,n+m)).

For A=s^+/sqrt(2), exact loop quantities are

    B = <bar(A)^dagger bar(A)> = (n-m)(n+m+1)/(2n^2),
    R = 1-(n+m)(n+m-1)/(2n(2n-1))-B.

The matched shift projected amplitude is B^2. Its exact leakage squared on that state is

    sum_(k=2)^4 binomial(4,k) B^(4-k) R^k
                     [1+(-1)^k/(n-1)^(k-1)]/n.

Different m inputs have orthogonal total-flux outputs, so the maximum across m is the operator norm on this full loop Gauss subspace. Twenty brute-force microscopic basis tests for n=1..4 verify both the normalization and leakage identities, testing Gauss conservation on every generated configuration. Exact formula evaluation extends to n=1024.

| n | matching terms | dense terms | exact worst scaled leakage norm |
|---:|---:|---:|---:|
| 8 | 8 | 4096 | 1.116312 |
| 32 | 32 | 1048576 | .664891 |
| 128 | 128 | 268435456 | .348093 |
| 1024 | 1024 | 1099511627776 | .124756 |

The limit sqrt(n) times this exact loop norm approaches 4 (e.g. n=1024 gives 3.9922). Small n is not automatically a good substitute for the dense collective operator.

A bounded-degree SU(2)-invariant ferromagnetic chain parent within each bundle is

    H_F = J sum_(a=1)^(n-1) [1-s_a dot s_(a+1)].

Its kernel is the maximum-spin-n subspace. To prove a gap, write each spin-1 as a symmetrized pair of spin halves. Then the parent is J/2 times the sum of I-SWAP over the doubled-path graph, joining each half-spin in one pair to both half-spins in the next pair. The graph is connected; the unrestricted kernel is the fully symmetric 2n-spin space, whose restriction to constituent triplets is exactly spin n. By the [Aldous interchange spectral-gap theorem](https://arxiv.org/abs/0906.1238), the gap of its interchange generator on any nontrivial permutation representation is at least the weighted graph Laplacian gap. The doubled-path Laplacian separates into pair-symmetric 2 times the path Laplacian and pair-antisymmetric eigenvalues 2 or 4. Therefore

    gap(H_F) >= J min(1,2[1-cos(pi/n)]).

The one-magnon sector of the physical spin-1 chain has the ordinary path Laplacian, attaining 2J[1-cos(pi/n)]; for n>=3 this saturates the bound. For n=2, direct spin addition gives gap 2J. Exact diagonalization of all spins n=2..6 confirms degeneracy 2n+1 and the claimed gap.

The parent is gauge invariant because s_a dot s_(a+1) preserves total bundle electric flux. It reveals an essential dynamical price: the nearest-neighbor parent gap vanishes as J pi^2/n^2. A positive but vanishing gap does not, by itself, protect a growing Wilson bundle against perturbations. Taking J large at each fixed size justifies projected dynamics via ordinary finite-dimensional Schrieffer-Wolff/Feshbach arguments, but not a bounded-strength thermodynamic implementation. A full dense collective Hamiltonian commutes with every total spin square, so the exact projected evolution needs no such dynamical elimination; the sparse one does.

## 5. Electric-energy bandwidth obstruction

Sparse Wilson terms alone do not solve locality. The required collective electric term (U/2)E_l^2 has exact spectral bandwidth U n^2/2 in the maximum-spin sector. Any Hamiltonian on n qutrits with fixed microscopic local degree, uniformly bounded term norm and fixed interaction arity has O(n) terms and O(n) spectral bandwidth. Projection cannot increase the bandwidth. Therefore no such Hamiltonian can realize the collective electric term exactly on its entire spin-n space when U n tends to infinity. This elementary bandwidth obstruction also applies with a bounded number of ancillary carriers per constituent.

The previous relative-form photon argument takes U=epsilon, K=1/epsilon and needs n epsilon→infinity for its conservative controlled rotor comparison. In that regime the obstruction applies. Microscopic nearest-neighbor electric interactions also admit an exact projected expression: permutation symmetry gives

    P [sum_a (s_a^z)^2 + n sum_a s_a^z s_(a+1)^z] P = E_l^2 P,

where the second sum is open-chain. This saves the number of interactions but requires coefficient U n/2 in the Hamiltonian, diverging in the specified limit, and can leak out of the collective sector.

A low-energy-only or screened electric approximation might evade this bandwidth obstruction, as might a fixed-spin deconfined phase not based on the previous conservative large-spin criterion. Neither is established here. It is important that the result is fixed **constituent dimension**, not fixed total representation dimension per geometric link, and that the parallel-edge geometry gives increasing endpoint valence.

## 6. RK response discriminator: static correlations constrain the dynamical exponent

For a finite-spin gauge plaquette Hamiltonian of the preceding type, take a normalized real transverse test profile f and E_f=sum f_l E_l. Since [E_f,W_p]=(C f)_p W_p,

    m_1(E_f) = (1/2)<[E_f,[H,E_f]]>
             = (K/2) sum_p (C f)_p^2 <Re W_p>
             <= (K/2) ||C f||^2.

Diagonal electric and arbitrary diagonal RK potential energies make no contribution. The same upper bound for the projected spin Wilson part holds up to the matching normalization c_n when using constituent-summed electric flux (the ferromagnetic chain parent commutes with that flux). Let m_0 be the connected variance of E_f. Positivity of the spectral measure implies for any frequency threshold w>0,

    spectral fraction at frequencies >=w <= K ||C f||^2/(2 w m_0).

For a momentum q with ||C f||^2=O(|q|^2), if m_0 has a positive lower limit (as in a Coulombic *classical* static ice ensemble with unsuppressed transverse flux), then all but O(|q|) of its spectral weight is **below** any fixed positive linear threshold v|q|. A sharp finite-residue linear photon cannot dominate that normalized flux spectrum. In particular the variational energy mean is O(q^2); this is the general RK obstruction already suggested by the prior soft-mode controls, not proof that every RK dispersion is exactly quadratic. A Maxwell mode instead has m_0 proportional to |q|, compatible with the double-commutator budget. The quantum transition that suppresses the static variance from constant to a linear cusp is thus a necessary target, beyond merely finding a soft mode or matching the classical Gauss constraint.

Replay: python photonfixed.py > photonfixed.json. These tests validate exact algebra and constrained finite systems, not a thermodynamic fixed-spin Coulomb phase. No experimentally measured photon speed or native coupling is derived.
