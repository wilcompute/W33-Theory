# A missing composition law: hidden complex-orientation correlation and exchange cost

The project has a real distributed complex phase reference and a history made of local exchanges. Those ideas have an underexplored **preparation/composition** constraint. One world with a shared reference is not automatically equivalent to many independently prepared subsystems. This result does not assume W33, preassigned spacetime dimension, a particle spectrum, or a gravity model.

## Literature and repo distinction

The known distributed realification uses a shared real phase plane (McKague, Mosca & Gisin, [PRL 102 020505 (2009)](https://doi.org/10.1103/PhysRevLett.102.020505)). Renou et al. [Nature 600, 625–629 (2021)](https://doi.org/10.1038/s41586-021-04160-4) show inequivalence under conventional real tensor products and independent product states at network sources. A 2026 counterpoint [arXiv:2603.19208](https://arxiv.org/abs/2603.19208) argues for empirical equivalence when independence is only operational (unobservable underlying correlations allowed); see the [2026 comment](https://arxiv.org/abs/2604.07425) for compositional/fermionic consistency concerns. These are different independence assumptions; one must not describe a product-source witness as a proof against every real formulation.

Repo searches for Renou, McKague, realification, local tomography, real quantum, rebit uncovered the prior 9 December information consistency packet and 5 December native relational dynamics, variational bridge, and holonomy response. In particular `analysis/TOE_20261205_NATIVE_RELATIONAL_DYNAMICS.md` already gives commuting phase-alignment projectors and a two-dimensional real reference code; `analysis/TOE_20261205_NATIVE_HOLONOMY_RESPONSE.md` studies its protection, explicitly without independent-source preparation. We do NOT claim the present code or local tomography mismatch as new. The added results are exact hidden **correlation, gate-count and causal-depth costs** of preparing it, including a sharp imperfect-alignment tradeoff, while operational independence remains perfect for a whole family of correlated states.

## 1. Alignment is a nonseparable real resource invisible to local real operations

Let k source blocks have even real dimensions d_i and independently represented complex structures J_i, real skew orthogonal with J_i^2=-I. One can take each source block to be an already internally aligned collection of physical phase planes, with J_i acting on its logical real two-plane. Write

    S_ij = -J_i J_j,   P = product_(j=2..k) (I + S_1j)/2.

The S are commuting real symmetric involutions. Their product stabilizes an exactly common complex structure, since on P, J_i=J_j as operators on vectors. There are M=2^(k-1) independent syndrome sectors P_s, each rank D/M, D=product d_i. Proof: expand P_s in even products of distinct skew J_i; all nonidentity terms have trace zero. Orthogonal syndrome projections partition the identity.

For ANY product of real physical density matrices rho_i, every nonidentity product has expectation zero because Tr(rho_i J_i)=0. Thus

    Tr(P tensor_i rho_i) = 2^(1-k).

This does not require that a source is maximally mixed, pure, or a single plane. The same equality holds for arbitrary convex mixtures of real product states. Therefore even arbitrary classical shared randomness and real LOCC cannot generate an aligned state from real-separable initial data. An alignment-verification test using P must either physically couple source blocks, use a nonseparable shared real resource, or fail with the stated probability. If internal alignments are not initially guaranteed, the probability for all nodes is 2^(1-k) times the product of internal alignment probabilities; projecting each independent source's internal constraints first preserves the product form and real symmetry.

Yet the family of uniform syndrome states rho_s=P_s/(D/M) is perfectly operationally independent at the source split for every product of local real symmetric POVM effects. Expand:

    rho_s = (I + sum nontrivial even J products with syndrome signs)/D.

Each nontrivial product vanishes against a tensor of real symmetric effects. Hence every product effect has exactly the probability it would have in the uncorrelated maximally mixed state I/D. This suffices for arbitrary adaptive real LOCC as well: every fixed classical transcript corresponds to a product of real positive effects on the initial source split, in each branch (or sums thereof), and the argument applies termwise. This is NOT independence against joint measurements involving physical quantum interactions between source blocks. P itself distinguishes the states. In conventional complex theory the syndrome states are diagonal mixtures of product eigenvectors of local J, x=+i and -i, so complex separable. The resource is specific to the real tensor-product model.

## 2. Exactly k−1 bits of otherwise hidden source correlation are necessary

Let total correlation of a real density operator be the usual quantum relative entropy in bits,

    T(rho) = D_2(rho || tensor_i rho_i) = sum S_2(rho_i) - S_2(rho).

All marginals are themselves real density matrices. Measure P as a binary effect. Its probability under the tensor of marginals is a=1/M. Data processing under this measurement (the finite-dimensional relative entropy monotonicity theorem) yields the sharp inequality

    T(rho) >= d_2(p||a)
            = p log2(p M) + (1-p) log2((1-p)M/(M-1)),
    p = Tr(P rho).

In particular p=1 requires T>=k-1, even when all local operational probabilities factor. For p>a, this is a quantitatively increasing lower bound, not an entropy analogy. Equality is attained for every p in [0,1] by

    rho(p)=p rho_+ + (1-p)/(M-1) sum_(s != +) rho_s.

Indeed its source marginals are maximally mixed and its entropy is log2(D/M)+h_2(p)+(1-p)log2(M-1). It also remains exactly operationally independent under arbitrary real product measurements for every p.

Perfect alignment therefore uses exactly k−1 hidden bits if the mixed aligned reference is chosen. A pure state in the aligned real code can have additional information/correlation; the lower bound is on all states, not a claim all pure states saturate. The ordinary thermodynamic erasure work of operations is not determined by this dimensionless entropy theorem without a physical bath and Hamiltonian model.

A sharp entanglement resource diagnostic follows too: generalized robustness over real separable states is at least max(0, M p−1). If (rho+t sigma)/(1+t) is real-separable, its alignment probability is a, while p_sigma>=0, so t>=Mp−1. This bound is attained by the above rho(p) for p>=a by mixing with the uniform wrong-syndrome mixture, producing the maximally mixed separable state. For p=1 the robustness is M−1. No conjectural dynamics or continuum expansion is needed for these resource quantities.

## 3. Exact gate-count price and constructive exchange

Consider k independently initialized phase blocks, and a circuit of m pair interactions between blocks, with arbitrary local real operations. Ignore operations that do not join blocks. The interaction-support graph has c>=max(1,k-m) components. Without communication or common quantum resources between components, their output states still factor (or are real-separable if only shared classical randomness is used). Perform a single inter-component alignment condition per representative; global P implies them all. Therefore

    p_global <= 2^(1-c) <= min(1, 2^(1-k+m)).

In particular perfect shared complex orientation requires at least k-1 inter-block interactions. This is sharp. For two reference planes start child in |0>; take the fixed real orthogonal gate

    U = exp(-pi J_parent tensor X_child /4)
      = (I - J_parent tensor X_child)/sqrt(2),

where X is the real Pauli bit-flip. It commutes with the parent's J, and maps

    |00> -> (|00>-|11>)/sqrt(2),
    |10> -> (|10>+|01>)/sqrt(2).

These are orthonormal and S_parent,child=+1. Any parent already aligned with others retains their relation because U commutes with its J. Child is aligned for any parent state, including entangled data. On a forest of m edges, use the gate away from one root in each component, with each root maximally mixed. Each component becomes the maximally mixed aligned code (a two-dimensional code, not a cloned arbitrary state). Across independent components alignment has p=2^(1-c), attaining the upper bound. For a tree with m=k-1 this produces precisely rho_+, deterministically. Its correlations are invisible to local measurements as above, yet cost physical connectivity to prepare.

## 4. Causal packing law: no finite-depth reference creation over extensive space

For a local circuit on graph G from a tensor product of real states and local ancillas, each depth layer involves gates along disjoint edges (or finite radius gates with the corresponding cone radius); no instantaneous nonlocal feedback. If r selected vertices are pairwise at graph distance greater than 2t, their depth-t backward light cones are disjoint. Equivalently, conjugating any product of their local observables yields a product with disjoint supports, and product initial state factorizes. Their reduced state is therefore product. It is real, so the alignment restriction to these r vertices has probability 2^(1-r). Since global alignment implies alignment on every chosen subset,

    p_global(t) <= 2^(1-r),
    r = maximum packing size with pair distances > 2t.

This also holds for local real CPTP circuit gates with independent ancillary inputs: use real Stinespring dilations retaining ancillas in the local cones. If arbitrary nonlocal classical feedback controls are supplied, the assumed causal locality must be reconsidered; the bound is not on postselected experiments.

For a path of N vertices one can take r=ceil(N/(2t+1)); at fixed t, acceptance decreases exponentially with N. For d-dimensional box graphs fixed-depth packing also grows extensively, e.g. by spacing each coordinate by 2t+1. If t<diam(G)/2, choose two distant vertices and get p<=1/2. In particular deterministic alignment requires depth at least ceil(diam(G)/2). The constructive forest gate can spread reference correlations at a finite causal speed, e.g. nearly saturating the path lower bound by growing from its center. This distinguishes the abstract alignment Hamiltonian's already-selected common J from a physically local preparation of J.

## 5. Implication and falsification boundary

A candidate exchange-only TOE must distinguish product-source independence, operational independence, independent causal preparation, and merely observing factorized single-source marginals. This cannot be settled by more exceptional representations: the common reference needed to interpret complex Hamiltonian phases is a compositional resource with a preparation cost. Its hidden correlations are exactly the kind that scalar probabilities miss. A universal single-process ontology can supply them, but then must explain when and how effective independent sources and local causal preparation arise. If it asserts local independent real sources plus instantaneous absolute phase synchronization, the above gate-count/packing bound falsifies this explicit architecture. If it uses ordinary complex tensor composition, a genuinely pre-shared global orientation, or another nonfactorizing composition postulate, this no-go does not apply in the same form.

This is not an inferred modification of ordinary QED, a Bell-network inequality device-independent of the reference architecture, or a new observed force. It identifies a missing physical law with verifiable finite-model costs, using a code the project already studied and directly engages the recent independence controversy.

## Replay

`OPENBLAS_NUM_THREADS=1 python composition.py` (NumPy) writes frozen `composition.json`. Tested k=2..8 exact projector identities and constructive preparation, all 1089 real product-Pauli basis effects through k=6, 144 integer product-density trace checks including unequal source dimensions (2,4,6), exact numerical entropy equality at five p values per k, and 192 random real nearest-neighbor path circuits through 12 sites and depth three. Integer matrix checks exact; orthogonal gate, entropy and random circuits floating point with explicit tolerances. No external or repo data required.
