# Composition cannot be repaired after unknown complex data are attached

## Executive theorem

For independent realifications of arbitrary unknown pure complex systems, universal exact state-preserving fusion into a **single aligned complex reference** succeeds with probability at most

    p_exact = 2^(1-k)

for k source systems of complex dimensions d_i >= 2. This holds even for arbitrary joint real completely positive maps, unlimited fixed ancillas and heralding. The alignment projection attains it exactly.

For deterministic fusion the optimal average **and worst-case** pure-data fidelity is

    F_opt = 2^(-k) sum_(s in {+,-}^k) max_(o=+,-)
                       product_(i: s_i != o) [2/(d_i+1)].

For homogeneous dimension d this is

    F_opt = 2^(-k) sum_l binom(k,l) [2/(d+1)]^min(l,k-l).

A sector-conditioned transpose approximation attains the bound using real Kraus operators; its performance is state-independent. With qutrit data, two independent sources have deterministic optimum **3/4**, three sources **5/8**, despite the fact that bare reference planes can be aligned deterministically by the earlier voter/forest protocols. A source phase mismatch cannot in general be corrected without altering its previously attached unknown complex matter. This is a compositional no-go, not a dynamical or geometric fit.

## Prior work and scope

The prior `analysis/rocky_toe_replays/composition_foundations_20270101/outside/composition.md` investigation (Life v0.199; 1 Jan packet) established exact bare-reference alignment probability, hidden source correlation and gate-count/causal-depth preparation costs. Prior `coherent_growth_20261231/alignment.md` gives a quantum voter protocol that aligns blank/coherently initialized reference signs using local dissipative feedback; it explicitly distinguishes the sign register and logical trit. The current result concerns **already attached independently encoded arbitrary complex data**, and is stronger than a claim about cost of creating a reference from blanks. Search of repo for realification, orientation, universal transposition and fusion found extensive prior phase-reference and conjugation work, but not this exact state-composition theorem. No priority claim for universal transpose approximation itself.

Primary antecedents: distributed realification [McKague, Mosca & Gisin 2009](https://doi.org/10.1103/PhysRevLett.102.020505); independent-product-source restriction of [Renou et al. 2021](https://doi.org/10.1038/s41586-021-04160-4) and alternative operational-independence reading [arXiv:2603.19208](https://arxiv.org/abs/2603.19208); [Buscemi, D'Ariano & Perinotti, Optimal realization of the transposition maps](https://arxiv.org/abs/quant-ph/0304175). The theorem below is a concrete architecture-specific resource result, not a resolution of the full philosophical debate or a device-independent no-go against arbitrary real formulations.

## 1. Define physical independent preparation and the desired merger

Let rho be a complex density operator of dimension d. Its realified physical density operator in dimension 2d is

    R(rho) = (I_2 tensor Re rho + J tensor Im rho)/2,

with J=[[0,-1],[1,0]]. This is real symmetric PSD with trace one. We explicitly use the density-level encoding, invariant under arbitrary global phase of a pure-state representative. Complexify the real Hilbert space solely to compute; the orthonormal eigenvectors |+>,|-> of J have eigenvalues +i,-i and are conjugate. In this basis

    R(rho) = ( |+><+| tensor rho + |-><-| tensor rho* )/2.

This block decomposition does not permit reading the absolute signs by local real measurement. It allows reading relative sign equality, using the real symmetric projector built from -J_i J_j.

A product of k independently prepared real densities is a uniform incoherent mixture across 2^k sign sectors, with data in sector s equal to tensor_i rho_i^{(s_i)} where upper + is rho and lower - is rho*. We require output in a common orientation realification of the actual product,

    R(tensor_i rho_i),

with real dimension 2 product d_i, or any fixed real isometric embedding of it as an aligned distributed reference code. An existing common reference used during preparation would instead produce correlated sign sectors; this is precisely the different physical assumption tested. The model does not regard uncorrelated realified states as a coherent shared clock with further uncounted information about the arbitrary state vectors.

Quantum operations on real systems are real Kraus maps with sum K^T K<=I or =I, equivalently bounded real instruments after discarding ancillas. We may upper-bound their power by allowing arbitrary complex CP maps, since real maps are a subset. Arbitrary inaccessible output garbage can be traced out. An output-dependent flag can be included as part of the instrument; postselected verification still counts its success probability.

For pure independent unknowns rho_i=|a_i><a_i|, the target support projector is

    W(a)= |+><+| tensor tensor_i rho_i
         + |-><-| tensor tensor_i rho_i*.

The correctness score of normalized output is Tr(W(a) output), in [0,1]. Score one alone would require support in the desired two-dimensional orientation span, a deliberately weak necessary condition for exact fusion. Our attaining channel is stronger: it produces the correct realified state whenever heralded exact success occurs, and otherwise a standard covariant approximation.

## 2. Haar-moment dual certificate

For fixed input sign sector s and output orientation o, project the CP operation onto the o output block. This defines a CP subchannel on the complex data, possibly many joint Kraus operators. Positivity of its Choi matrix C means that averaged score equals Tr(C Q), where Q is the product of local Haar quadratic moments. (A fixed permutation of Choi tensor factors is understood.)

For a uniform pure state rho in dimension d,

    E[rho tensor rho] = (I+SWAP)/(d(d+1)),
    E[rho^T tensor rho] = (I+|I_vec><I_vec|)/(d(d+1)).

The second formula follows by partial transpose. The independent averaging density of the input is I/D, D=product d_i. A preserved local sign uses the latter moment, whose largest eigenvalue is 1/d. A changed sign uses the former (or its conjugate), largest eigenvalue 2/(d(d+1)). Consequently, in every sector the exact operator bound is

    Q_(s,o) <= f_(s,o) I_(D^2)/D,
    f_(s,o) = product_(i:s_i!=o) 2/(d_i+1).

Therefore average score numerator from that subchannel is <= f_(s,o) times its average success probability, for *any* global joint CP operation, not necessarily tensor products. If a sign sector is mixed, both f_(s,+) and f_(s,-) are strictly less than one (d_i>=2). If universal heralded exact fusion succeeds on that sector with any positive average probability it must have score equal to success in every pure-product input; positivity of all sector contributions then contradicts the strict dual bound. The subchannel success must vanish almost everywhere, hence everywhere by continuity. Only the two uniform sectors can contribute to universal exact fusion. Their combined prior probability is 2^(1-k). Projection onto equality of all signs preserves the data there, giving the exact optimum. This is stronger than a ban on copying or on any single local recovery: it covers all joint processing and postselection.

A deterministic fusion has total sector success exactly one. Thus the sectorwise score is at most max_o f_(s,o). Taking the uniform average proves the executive formula. The same bound applies to worst-case score because it bounds the Haar mean.

For unequal dimensions the optimal orientation maximizes a weighted majority: reversing source i costs log((d_i+1)/2). It may be preferable to preserve the larger complex source rather than preserve more small sources.

## 3. Explicit physically real repair — but with unavoidable finite fidelity loss

The familiar universal transpose approximation in dimension d has

    T(X) = (Tr(X) I + X^T)/(d+1).

Its Choi operator is (I+SWAP)/(d+1); it is CP and trace-preserving. Real Kraus matrices are sqrt(2/(d+1)) E_ii and (E_ij+E_ji)/sqrt(d+1) for i<j. On pure unknown conjugated input rho*, the target rho fidelity is precisely 2/(d+1), uniformly in rho.

For each relative sector choose orientation o maximizing f_(s,o), preserve data whose signs already match, approximate-transpose the others. Choose ties by the first source sign; under global sign inversion, o also inverts. This construction might sound as though it requires measuring unobservable absolute signs: it does not. In the sign basis combine every sector s with its global conjugate -s, using Kraus blocks

    L = |o><s| tensor K + |-o><-s| tensor conjugate(K),

where K is one tensor product of the selected identity/transpose Kraus choices. Such L is invariant under the conjugation that swaps all signs. Transforming back to the physical real bases produces a strictly real Kraus matrix. Cross terms in L†L vanish because the two outputs have orthogonal signs; the complete instrument preserves trace. No external absolute orientation or sign observation is needed. The real output is block diagonal, and for every pure-product input its score is exactly F_opt. Therefore the worst-case and average optima coincide.

This is a supplied joint synthesis, not a claim it is an efficient local autonomous Hamiltonian. It certifies that no better local implementation exists in the stipulated data encoding.

## 4. The full sharp success–quality frontier

For each relative sector let f_s=max_o f_(s,o). If any heralding is allowed at average success p, let x_s be sectorwise average success. Each 0<=x_s<=1, and sum x_s/2^k=p. The averaged correctness numerator is at most sum f_s x_s/2^k. This linear program is solved by accepting the highest-quality sectors first: sort f_s descending and fill sector weights until total p is reached, possibly with a fraction of a tied sector. Since f_s=f_(-s), acceptance can be arranged conjugation symmetric. The real Kraus repair with input-independent retention probabilities realizes this bound exactly, for every input individually as well as on average. Thus the upper frontier for conditional fidelity is the piecewise-linear correctness numerator divided by p.

For two qutrit sources:
- p<=1/2: exact fusion is possible.
- p>=1/2: optimal correctness numerator is 1/2+(p-1/2)/2, conditional fidelity 1/2+1/(4p).
- p=1 gives fidelity 3/4.

For homogeneous k the sorted scores are powers of 2/(d+1), determined by minority count. Perfect fusion therefore becomes exponentially rare in k; even deterministic approximate fusion decays exponentially for fixed d>1 (e.g. split the binomial distribution into exponentially rare unbalanced tails and central counts of at least k/4).

If the source signs are instead pre-correlated with any data-independent conjugation-symmetric distribution, use that distribution as the sector prior. Exact success is at most the already uniformly aligned weight; one can likewise substitute the weighted fidelity sum. For p=1 without unknown-state damage, the common orientation resource must be present **before** local data creation. This is the causal sequencing problem the previous hidden-correlation theorem exposes, not an obstruction to ordinary complex tensor composition.

## 5. Finite qutrit test directly tied to an observable

The bound uses only second moments. A complete finite mutually unbiased basis design reproduces them, so one need not use a continuum of pure states or infer arbitrary geometry. For an odd prime d, the d chirp bases

    |a,b> = d^(-1/2) sum_x exp(2 pi i (a x^2 + b x)/d)|x>

plus the computational basis form an exact projective 2-design. For d=2 use the three Pauli eigenbases. The qutrit test therefore uses 12 local states and 144 independent state pairs. The same inequality bounds the average target-support score on these pairs, under a common unknown-data channel. A heralded success record plus average score above the frontier falsifies this specific independent-realification architecture, not every real theory. Uniformly communicating the chosen states classically to the merger would invalidate the unknown-data assumption; postselection rates must be counted.

## Replay and limitations

`OPENBLAS_NUM_THREADS=1 python fusion.py` (NumPy) produces `fusion.json`. Eight integer moment/Choi certificates cover dimensions 2..9. Seven explicit real Kraus families through four sources (including mixed dimensions) test trace preservation, exact fusion probability and approximate fidelity on 84 random pure-product inputs. Exact rational frontiers for 18 homogeneous cases through twelve sources verify the closed binomial formula. Four finite design second moments (dimensions 2,3,5,7), complete 36 qubit and 144 qutrit product-state tests replay the optimum. All assertions passed. Matrix spectra and Kraus tests floating point with explicit tolerances; inequalities and rational formulas proved analytically.

No geometry, gauge spectrum or physical fields are derived. In particular, the no-go assumes standard independent **mixed density** realification of arbitrary unknown complex states; real-only state alphabets (where conjugation does nothing), extra copies or preparer-supplied state descriptions, nonfactorizing composition, correlated orientations generated before data creation, and ordinary complex tensor-product physics are different assumptions. A vector realification retaining the original arbitrary global phase is also a different physical encoding/resource. The point is to expose precisely which preparation/physical composition law is missing.
