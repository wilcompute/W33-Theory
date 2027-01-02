# Heavy-charge compact binary links: induced Wilson action through eighth order, dressed transverse spectral separation

This is the same physical charged doubled-cubic network of [the previous packet](https://github.com/wilcompute/W33-Theory/tree/b7ef5465da5f8c3d48f8f9890086021623c9020a/analysis/rocky_toe_replays/reciprocal_dimer_memory_20270102/gauge). It is **not** the separately weighted charged RK parent used in that packet. Here the question is whether virtual charges restore genuine predominantly neutral gauge dynamics at a fixed microscopic ratio, and whether their high-frequency electric weight can be separated from the low transverse field.

Relevant prior repository searches recovered the actual charged spin-half ring and transverse spectral controls in `clock_arity_light_vacuum_20270102/gauge/README.md` and the charge-Fourier prethermal method in `history_law_20270101/gauge/gauge.md`. Prior ring studies gave Catalan off-diagonal coefficients; the new contribution is the diagonal hierarchy and electric spectral separation for the actual degree-seven, count-three binary charged doubled graph. Established primary background: [Hermele, Fisher and Balents, spin-ice emergent compact U(1) phase](https://arxiv.org/abs/cond-mat/0305401); [Bravyi, DiVincenzo and Loss, Schrieffer-Wolff many-body expansion](https://arxiv.org/abs/1105.0675); [Abanin, De Roeck, Ho and Huveneers, closed-system prethermalization](https://arxiv.org/abs/1509.05386). Those establish mathematical precedents, not a bulk Coulomb-phase proof for the present microscopic graph.

## 1. Bare physical model and exact fourth order

Every link is a binary occupation n_e. Every oriented vertex A or B has a charge register q=-1,0,+1. Physical Gauss requires q_A=degree(A)-k and q_B=k-degree(B), using occupied degree and fixed target k. H0=Delta sum_v q_v², V=-t sum_e W_e, with W_e the local simultaneous link toggle and endpoint charge shift; all Gauss generators commute. The neutral subspace P has all q=0; Q is its complement. This is a supplied bosonic bounded charge shift, not a CAR chiral carrier. The doubled cubic graph has both A_x and B_x at each of N=L³ cells, and link A_x→B_(x+d) for d=0,±e_i. Degree d_v=7, k=3, number of links M=7N. For L≥3 the graph is simple, bipartite. We reserve L≥5 for the contractible-square statements.

One physical toggle from neutral costs 2Delta. On a simple graph any two distinct neutral states differ on at least four links. The second-order neutral Hamiltonian is therefore the scalar -M t²/(2Delta). Odd orders vanish because every neutral state has the same total number of occupied links, and each W changes its parity.

Set Delta=1 temporarily. At fourth order with A the positive adjacency of physical link toggles and R=Q/H0, the effective coefficient is

    H4 = -P A R A R A R A P + (M²/8) P.

The second term is the normalization correction, from product of scalar second-order self-energy M/2 and derivative M/4. For a returning irreducible path the first two edges must be distinct. A disjoint pair of links gives intermediate cost 4, adjacent opposite occupations cost 2, and adjacent identical occupations are forbidden (|q|=2). The four paths for each allowed unordered pair contribute 1/intermediate-cost in B4=P A R A R A R A P, because first and last denominators are 2 each. The number of adjacent pairs and opposite adjacent pairs is sum_v binom(d_v,2) and sum_v k_v(d_v-k_v). Thus

    diag H4 = M/8 + (1/4) sum_v binom(d_v,2) - (1/2) sum_v k_v(d_v-k_v).

Every genuine alternating four-cycle gives off-diagonal -5/2 by the preceding Catalan calculation. These are the only off-diagonals at this order. Restoring Delta:

    H_eff = [-7N t²/(2Delta) -5N t⁴/(8Delta³)] P
            -(5/2)(t⁴/Delta³) sum_squares (flip _ square + adjoint)
            + O(t⁶).

Here the unweighted elementary flip plus adjoint acts once per flippable configuration pair for each simple cycle. No independently supplied RK diagonal potential is present, unlike the RK comparator. This statement concerns formal finite-volume perturbation coefficients.

## 2. A stronger diagonal theorem through sixth order

The diagonal of the canonical Hermitian effective Hamiltonian through order six is exactly scalar for **any** simple regular bipartite graph with the same neutral occupation k at every vertex. Use independent hopping parameters t_e in the formal expansion. A returning history must flip each used edge an even number of times, so an order-six diagonal monomial contains at most three distinct active edges. Setting all other hopping strengths zero, those active edges form a forest: a different neutral configuration is unreachable, since the difference must decompose into cycles. The branch energy in this component is the unique neutral scalar perturbation series. For disjoint components its energy is additive, so mixed support coefficients vanish. The only connected supports of size ≤3 are single edges, adjacent pairs, three-edge stars, and three-edge paths.

For each such support compute all exact bit patterns by finite Rayleigh perturbation:
    psi_0=neutral; psi_j(neutral)=0 for j>0,
    E_j=<neutral|V|psi_(j-1)>,
    psi_j(s)=[sum_{s'~s} psi_(j-1)(s') + sum_(i=1)^(j-1) E_i psi_(j-i)(s)]/cost(s)
for nonneutral allowed s, with V=-A and Delta=1. Inclusion-exclusion of subsets gives the connected support coefficients. A support of m edges contributes first at diagonal order 2m.

Counts of all required occupied/empty bit patterns depend only on (degree, k, vertex count) for the four forest shapes. E.g. the number of degree-three star patterns with r occupied links is V binom(k,r) binom(d-k,3-r); for a length-three path first choose its unoriented middle edge, whose two endpoints each have k-b occupied and d-k-(1-b) empty other choices conditional on middle occupation b. No vertex collision occurs for length-three paths on simple bipartite graphs.

The actual native scalar coefficients per cell are

    E2/N = -7/2,
    E4/N = -5/8,
    E6_diag/N = -199/16

in respective units t²/Delta, t⁴/Delta³, t⁶/Delta⁵. Off-diagonal hexagon and corrected square kinetics at order six are **not** discarded by this scalar diagonal statement. In particular frozen stripes may already connect by virtual hexagons at that order.

`cluster.py` enumerates 16 native periodic graph configurations (L=3,4,5,6; random profiles and actual alternating-square updates), verifies the exact forest sums, and independently computes complete neutral Bloch effective coefficients for K2,2, K3,3, cubic Q3, and K4,4 (16,265,1699,7343 full physical states; respectively 2,6,9,24 neutral states). The direct recurrence modulo 10007 and 10009 verifies the predicted scalar diagonals at orders 2,4,6 and full fourth-order operators, including every off-diagonal. Modular checks are replays of the exact rational analytic argument.

## 3. First configuration-dependent diagonal: dynamically generated eighth-order potential

At eighth order a returning history can use exactly four distinct links. The only connected possibilities are the four-edge tree shapes (star, length-four path, or a T with one extended arm), and a four-cycle. The latter introduces the first configuration-dependent diagonal in the native system. All tree counts in a regular fixed-count graph are scalar except that the nonbacktracking length-four paths can close around a square; subtract those embeddings to avoid double counting. A square has eight oriented closed length-four walks, divided by two after orientation reversal, giving four open-path subtraction patterns.

For an alternating square there are two neutral configurations in the active four-edge cluster (otherwise one). Exact diagonal extraction uses the Bloch wave operator X: with X_j: P→Q, A positive and R=diag(cost_Q^-1),

    X1=R A_QP,
    X_j=R [A_QQ X_(j-1) - sum_(a+b=j-1, a,b>=1) X_a A_PQ X_b],
    B_j=-A_PQ X_(j-1).

The square's two neutral configurations are exchanged by complementing all four bits, which reverses charge defects without changing q². Therefore B_j is a real symmetric two-by-two matrix invariant under exchange. It also commutes with the normalization metric G=I+X†X by the same exchange symmetry; the Hermitian canonical effective Hamiltonian G^(1/2) B G^(-1/2) equals B on this cluster. On larger graphs, B2 and G2 are scalars, lower orders are even by occupation parity, and the first possible difference at order 8 is [G4/2,B4]. Both matrices are real symmetric, so the commutator has zero diagonal (indeed its antisymmetric part removes the corresponding non-Hermitian portion of B8). Thus the diagonal convention is consistent through eighth order.

The eighth-order square correction equals the exact connected four-cycle diagonal coefficient minus the sum of its four rotated open-path connected coefficients. Exact arithmetic yields:

| square word, modulo rotations/reflection | connected cycle | removed closed-path embeddings | residual square correction |
|---|---:|---:|---:|
| 0000,1111 | 21/64 | 3/8 | -3/64 |
| 0001,0111 | 47/128 | 5/8 | -33/128 |
| 0011 | -13/64 | -3/32 | -7/64 |
| 0101 (alternating) | 297/32 | -33/8 | +429/32 |

The remaining regular tree contribution (counting nonbacktracking paths before their square corrections) is -9217/128 per native cell. These quantities multiply t⁸/Delta⁷. In particular the large positive flippable-square diagonal penalty is genuinely generated from the bare charged hops, is not present at fourth or sixth order, and is smaller than the kinetic ring scale by four powers of t/Delta. Other square words differ as well; it is not merely a flippability projector. Full eighth-order direct modular recurrence at both primes agrees on all four finite graphs above. On the cube nine neutral states split into two diagonal values: 1651/32 (3 states) and 763/32 (6 states), an independent nontrivial check. On K4,4 the full neutral diagonal is 3449/32 in all 24 symmetry-related states.

### New exact distinction within the frozen stripe family

Use the prior cyclic stripe profiles s_i(x_(i+1)) with central bit zero and one chosen ±axis link at each vertex. For L≥5 all ordinary length-four cycles are contractible. There are 3N axial/central squares and 6N crossed-axis squares. In the stripe every axial/central square has one occupied edge (the two central bits vanish; opposing axial bits are complementary because the profile is constant along its own axis). For a pair of crossing axes exactly one profile depends on the other's direction coordinate. If that profile does not change across the step, the word is 0011; at a sign transition the words become 0001 or 0111, paired equally over orientation. Define T=sum_i number of sign transitions in the ith cyclic profile. This gives exact word counts

    n_0001=3N+(N/L)T,
    n_0111=(N/L)T,
    n_0011=6N-2(N/L)T,

with no alternating squares. Therefore the eighth-order diagonal coefficient per cell in this native frozen family is

    E8_stripe/N = -1175/16 - (19/64)(T/L).

It distinguishes configurations having *identical zero flippability*. For instance uniform profiles T=0 give -1175/16, balanced block T=6 and L=6 give -4719/64, and checker profiles T=3L give -4757/64. Thirty-two exhaustive square-count checks on selected uniform, block, checker and random balanced profiles through L=12 match the formula. The eighth-order diagonal alone favors maximal cyclic sign alternation. **This is not ground-state selection:** sixth-order off-diagonal hexagon terms, and other eighth-order off-diagonals, can dominate/modify the spectrum. The distinctions are precise tests for a future full effective phase calculation.

## 4. A physical transverse electric probe splits into gapped charge and neutral gauge weight

For a real or complex centered link observable O=sum_e f_e (n_e-1/2), let O_P=P O P. In a finite simple graph the canonical direct rotation into the true low spectral block exists at sufficiently small t/Delta (the unperturbed neutral spectral gap is ≥2Delta and finite-volume perturbation norm is bounded). Distinct one-link descendants of neutral configurations are unique, since two neutral configurations cannot differ on exactly two edges in the simple graph. The leading dressing is X1=R A_QP. Its metric G2=M/(4Delta²) is scalar. Hence the exact perturbative low operator is

    O_eff= O_P + t²[P A R O R A P - (1/2){P A R² A P,O_P}]+...
         =(1-t²/(2Delta²)) O_P + O(t⁴).

Centering removes the scalar shift. The remainder is even by global link-occupation parity, which takes t→-t and acts by one fixed sign on P. The leading high-block component of O|g> is t [O,X1]|g0>; each virtual single-link state has signed observable difference ±f_e and energy 2Delta. Since the descendants do not overlap, for any normalized limiting neutral state the high-block variance and first spectral moment satisfy

    S_high = (t²/(4Delta²)) sum_e |f_e|² + O(t⁴)
    m1_high = (t²/(2Delta)) sum_e |f_e|² + O(t⁴).

The high mean frequency approaches 2Delta. The low first moment starts at order t⁴, given by the actual induced square-ring Hamiltonian and O_P. This precisely separates the leading gapped virtual matter signal from neutral gauge dynamics in finite volume. The formulas do not require an externally tuned RK fugacity.

`spectral.py` solves all low levels and the first upper level of the actual bare H (not the perturbative H) on the four graphs above, at t/Delta=.1,.05,.025,.0125, with a divergence-free transverse square probe. It independently evaluates the exact full f-sum from link matrix elements and the orthogonal high/low spectral components, canonical electric observable dressing, and compares the low spectrum with the order-four ring. At .0125 the high mean on K4,4 is 1.99986877 Delta, high m1 ratio to its leading expression 0.999466, high variance ratio 0.999532, low m1 ratio to the actual order-four ring coefficient 1.000781. The high first moment is 0.0003123331 and the low first moment 0.000000325775, without a fitted subtraction. Finite-sector Ritz residuals are saved. This is finite perturbative separation, not a global exact spectral-band decomposition uniform in spatial volume (extensive perturbation norm precludes that inference).

### Exact transverse f-sum in the induced ring dynamics

For the native periodic graph L≥5 set k along x and f_e=(d_y or d_z) exp[ik(x_x+d_x/2)]/sqrt(N). The norm sum |f_e|² is exactly 2, hence the leading bare high moment is t²/Delta, independent of k. For the pure ring model the electric change around any contractible square cancels at k=0; at general k it is nonzero only on 2N crossed x–y (or x–z) squares. The squared sum is exactly

    sum_squares |Delta O(k)|² = 8 sin²(k/2).

For an actual nonnegative normalized ground state g of the order-four ring block, m1=t4coefficient sum_(undirected flippable pairs) g_x g_y |Delta O|². Each square's allowed flip is an involution, and the sum of g_x g_y over its disjoint pairs is ≤1/2. The low first moment therefore has bound

    m1_low^(4)(k) ≤ 10 (t⁴/Delta³) sin²(k/2).

Twenty-four Fourier checks through L=12 verify both orthogonal polarizations and the zero-momentum cancellation. This identifies the bare f-sum contamination at O(t²) and recovers the required O(k²) neutral bound at kinetic O(t⁴). It does not certify a linear pole: the static low variance S(k) must also be measured. If S(k)≥c|k| then the first moment upper bound forces some weight at acoustic scale or lower; if S(k) stays constant it yields a quadratic mean and excludes finite normalized weight at linear energy. A single sharp photon pole requires a stronger lower-bound/weight control.

## 5. Fixed microscopic coupling: quasi-local prethermal neutral projector, not an exact spectral projector

The static version of [ADHH Theorems 3.1–3.3](https://arxiv.org/abs/1509.05386) applies to the actual tensor product of qutrit charges and spin-half links, with integer onsite N_c=sum q_v² and fixed degree finite-range perturbation. Group vertex and link registers into a fixed finite number per primitive cell; the weighted local interaction norm is O(t) independent of volume. For sufficiently large fixed Delta/t it gives a quasi-local unitary Y such that

    Y H Y† = Delta N_c + D + R,
    [D,N_c]=0,  ||R||_local quasi-exponentially small in Delta/t

(with logarithmic factors in the exponent; see the theorem). The construction uses charge-number averaging and commutators of initial gauge-invariant local operators, and can preserve Gauss invariance termwise. The effective local dynamics approximates true local observables for a quasi-exponentially long time under the theorem's scale conditions. It is not an exact charge-sector spectral separation at infinite time.

In the transformed neutral block P0, N_c is nonnegative and zero precisely when every q_v=0. Average each quasi-local term of D over the charge-number and local Gauss phase groups (which preserve support since the generators are sums of commuting charge/link observables). Any nonzero neutral matrix element of a term supported in a contractible bounded cluster changes link occupancies by a closed directed 1-chain. Thus its uniform displacement electric sum commutes with that neutral term. For a Fourier probe of wavelength 1/k, subtract the constant local phase times this displacement sum from the probe on that support. The remainder has norm at most C |k| diameter(X)|X|/sqrt(N); the double commutator with term D_X is bounded by 4||D_X|| times this norm squared. Sum terms using the exponential local norm; supports with diameter ≥L/2 contribute only a polynomial-in-L factor times an exponentially small norm. In any neutral-block ground state,

    m1_D(k) ≤ C(t,Delta) |k|² + polynomial(L) exp[-c(t,Delta)L]

for the dressed electric probe (Y† O Y in the original frame); one may bound the sum of the two opposite-momentum first moments first, both nonnegative. This is an all-local-orders statement for the prethermal charge-conserving effective Hamiltonian, at sufficiently heavy fixed coupling, unlike an inference based on the growing global norm of the virtual-charge perturbation. The fourth-order coefficient above is explicit; this general bound does not claim all-order coefficient t⁴ exactly.

Thus finite physical charge density/activation and a quasi-local predominantly neutral low-frequency dynamics can coexist for sufficiently heavy charge. The latter is controlled over a long but finite time. The true infinite-wavelength pole, which requires arbitrarily long times and thermodynamic limits, remains unproven; one must still prove stability of a bulk transverse Coulomb phase, obtain its static S(k), and control the exponentially small remainder without taking the wrong order of limits.

## Replay

From this directory, single-thread deterministic execution:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python cluster.py
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python eighth.py
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python spectral.py

NumPy/SciPy and Python exact fractions. Each writes its adjacent JSON; no separate matter fitting or RK chemical potential is used. Native proof assumes simple bipartite graph, fixed occupied degree, the stated capped charge model, and, for no wrapping, L≥5. No claim of experimentally verified electromagnetism, no autonomous fermion or non-Abelian anomaly cancellation, no finished TOE.
