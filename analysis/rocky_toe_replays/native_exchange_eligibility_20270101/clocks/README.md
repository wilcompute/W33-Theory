# Native protected temporal exchange: a shared-seed trit discriminator and a tagged autonomous clock

## Scope and prior work

The preceding packet `reciprocal_vacuum_geometry_20270101/novel` gives a native SU(3)-invariant order-three exchange word V with irrational full-contrast sequence and a Pascal/Sperner finite-total-memory witness. It also explicitly notes the free continuous shared-reference loophole through Toner–Bacon. The companion `clock` packet constructs eight-Cayley-cell codes correcting arbitrary unknown one-cell errors, clock-mediated optical check parents, and a protected subsystem with a coherent reciprocal cooldown-dependent clock rate.

I inspected master 0245cfbc06dada7bf8f091963e338bf71737483e (Life 0.208), including the two accompanying source/renderer commits and the intervening Pass13203 reservation. The targeted repo-grep for error-transparent clocks, random access codes and trit-simulability located the existing exact ET interpolation and twirling methods in `analysis/TOE_20261214_HAMILTONIAN_PASCAL_PROTECTED_CLOCK.md`, the path-clock and transfer-rigidity work in `analysis/TOE_20261216_CLOCK_TESTS.md` and `TOE_20261216_TRANSFER_RIGIDITY.md`, and many later affine/marker ET constructions. Those prior methods and the native Cayley-cell geometry are credited. The present results concern actual optical omission code logical classes (not the earlier qutrit repetition code), a tag-mismatch invariant protecting *programmable* rather than identity-logical propagation, and the actual fixed-contact shared-randomness-resistant temporal witness. No claim of an exhaustive priority audit.

The general precedents are [Knill–Laflamme QEC](https://arxiv.org/abs/quant-ph/9604034), [operator QEC](https://arxiv.org/abs/quant-ph/0412076), [Vy, Wang, Jacobs error-transparent evolution](https://arxiv.org/abs/1210.8007), [Christandl et al. perfect state transfer](https://doi.org/10.1103/PhysRevLett.92.187902), [Gallego et al. dimension witnesses](https://arxiv.org/abs/1010.5064), [Toner–Bacon classical simulation](https://arxiv.org/abs/quant-ph/0304076), and [Renner, Tavakoli, Quintino's qubit communication result](https://arxiv.org/abs/2207.02244). In particular we found the recent primary work [Schlösser and Kleinmann, arXiv:2603.01255](https://arxiv.org/abs/2603.01255), Sec. IV, whose six-state projective-measurement witness certifies that a qubit cannot generally be replaced by a classical trit even with arbitrary shared randomness. Our task is to realize that known abstract witness from the same actual native contacts, without freely aligning a Bloch control angle, and to incorporate a protected autonomous timing mechanism. This gives a stronger operational test than the prior one-dimensional irrational orbit. The rebit-only trit simulation question remains open in that source.

## 1. Fixed-contact native shared-seed witness

On three qutrits define U_ij=(I+S_ij)/2+omega(I-S_ij)/2, omega^3=1. These globally SU(3)-invariant exchanges obey U_ij^3=I. As before, preparation is the normalized rank-eight negative S23 line in the octet multiplicity sector; remove the determinant singlet. The readout is the negative S23 outcome minus the positive S23 outcome. Both commute with global SU(3), and the active multiplicity is a qubit. Instead of using only powers of one word on a single great circle, choose distinct finite words in all three native exchanges.

Use the known integer witness (we multiply the source convention by two)
    
    W = sum_ij C_ij E_ij,    C_ij = x_i . y_j

with x_i the six signed coordinate axes in R^3 and the ten y_j rows

    (1,1,1),(-1,1,1),(1,-1,1),(1,1,-1),
    (1,1,0),(1,0,1),(0,1,1),(1,-1,0),(1,0,-1),(0,1,-1).

The actual experiment does not assume these target Bloch states have been perfectly prepared: these vectors only specify the integer coefficient table. For a classical alphabet of size d, fix any shared seed. The maximal linear score is attained by deterministic message encoding m_i and deterministic readout responses. With that encoding its exact optimized score is

    sum_j sum_(m=1)^d |sum_(i:m_i=m) C_ij|.

Enumerate all d^6 encodings for d=1,...,6, giving exact bounds 0,24,30,36,42,48. These bounds survive arbitrary shared classical randomness by convexity and allow arbitrary inhomogeneous local processing. The ideal abstract qubit score is 12 sqrt(2)+8 sqrt(3)=30.826969... (twice the standard source convention). No prior entanglement between sender and receiver is allowed. In particular this witness excludes *all trit-message protocols even with continuously valued shared seed* if measured W>30. It does not exclude four classical messages with shared randomness.

Generate the reachable Bloch states of the actual 2×2 standard permutation irrep with positive order-three contacts, searching words up to eight contacts on each side. Coordinate ascent over discrete word sets and fixed target integer C produces the following actual rational scores. A setting's shorter sender word is padded at the beginning with U23, which contributes only a common phase on the prepared eigenline. Shorter receiver words are padded at the end with U23, which commutes with the read effect. All timings are therefore identical within each stage, and no pulse length conveys the setting.

| Sender+receiver contacts | Actual twice score | Strict uniform absolute probability error < | Independent multiplicity depolarizing per-contact ceiling |
|---|---:|---:|---:|
| 3+4=7 | 245763/8192 = 30.0003662109 | 0.00000381470 | 0.00000174385 |
| 5+6=11 | 257615775/8388608 = 30.7101935148 | 0.00739784911 | 0.00212476259 |
| 8+8=16 | 33090566355/1073741824 = 30.8179914532 | 0.00852074430 | 0.00167991710 |

The recommended 11-contact setting gives a comparatively large native margin with a short clock. Numbers 0,1,2 below denote chronological U12,U13,U23. Sender words for signed x,y,z rows (+x,-x,+y,-y,+z,-z) are

    10202; 0210; 0201; 10212; 11002; 01101,

and receiver words in the ten-column ordering above are

    220220; 01100; 121220; 02020; 012201;
    01210; 010120; 112101; 21001; 02011.

Each is padded as specified to 5 or 6 contacts. The exact Eisenstein S3 group algebra evaluates every one of the 60 entries, with rational arithmetic including the actual 27-dimensional character trace. The 27D physical matrices independently reproduce each result and the padded/unpadded probabilities agree exactly. This is a particular constructive compilation, not a proof of shortest native realization. The optional `--search` reproduces the bounded search; the default verifier certifies the fixed words, independently of numerical optimization tie-breaking.

The depolarizing limit above assumes an independent isotropic multiplicity-qubit channel after each elementary exchange, with visibility (1-p)^(11), not an actual device threshold. Since sum|C|=48 and a probability error epsilon changes an expectation by at most 2epsilon, the rigorous strict uniform-error threshold is (W-30)/96. For statistical design, choose every sender and receiver input independently uniformly, ignore only the twelve predetermined zero-coefficient entries (not measurement outcomes), and at each other trial score sign(C_ij) times the binary outcome. Its success probability is (1+W/48)/2. A classical trit has success <=0.8125; ideal 11-contact native success is .8198978491. Exact binomial inversion gives a simple IID design: 60,100 nonzero-coefficient trials, at least 49,054 positive scores, false-positive .00996857 and missed-detection .00925495 under the ideal table; expected total uniform trials 75,125. No inference from postselected detection events.

## 2. Exact support/cost of error-transparent native optical Pauli dynamics

The actual prior optical stabilizer space is R in the binary even Majorana masks on eight effective Cayley cells (16 Majoranas). Each allowed edge code encodes one qubit (21 codes) and each theta code two (28 codes), with 25 correctable effective one-cell basis errors

    E={I} union {zeta_i,eta_i,i zeta_i eta_i : i=1,...,8}.

The original physical-cell loss reduction uses local spectator compression; here the finite ET support claims explicitly concern effective Majoranas on the native fixed spectator subspace. The code is nondegenerate for these 25 errors: distinct error products have nonzero syndrome outside the omitted logical set. Thus the 25 error isometries have mutually orthogonal ranges.

For an even logical Pauli mask l, use Hermitian L=i^(|l|(|l|-1)/2) gamma_l. Each representative in its coset is L S_s, s in R, with the stabilizer sign chosen consistently. Seek an exact error-transparent Hermitian operator

    H_l = sum_s a_s L S_s,
    H_l E_e P = E_e L P  for every e in E.

Because conjugating E_e through the even monomial L S_s gives the sign (-1)^((l XOR s).e) (binary intersection pairing), the necessary and sufficient equations within the coset are

    sum_s a_s (-1)^((l XOR s).e) = 1  for all 25 e.

At e=0 this gives sum_s a_s=1. For each cell the three nontrivial error masks plus identity are a Fourier basis of the four local mask patterns. Inverse Fourier transform forces the sum of a_s for any nonzero local pattern to be zero. Summing over cells yields the exact identity

    sum_s a_s cell_weight(l XOR s)=0.

Every logical representative has positive support weight, therefore NO nonnegative mixture of equivalent representatives can be error transparent. If all used weights lie in [w_min,w_max], negative coefficient mass N obeys N >= w_min/(w_max-w_min); hence l1 norm >= (w_max+w_min)/(w_max-w_min). This is an algebraic cost obstruction, not a claim that physical energy is negative or a sign-free no-go for arbitrary models.

For every one of the 483 nonidentity logical Pauli classes across all 49 native codes, enumerate coset representatives by cell support. At increasing max support d solve these sign-linear equations; infeasible d-1 gives an exact rational left-null certificate with nonzero pairing with the target. At the first feasible d solve the minimum l1 linear program and independently certify both rational primal and rational dual objectives and all inequalities. These establish exact minima, not just solver status.

| Geometry | Classes per code | Minimum logical support | Minimum ET max support | Minimum coefficient l1 at that support |
|---|---:|---:|---:|---:|
| edge | 1 | 3 | 4 | 7 |
| edge | 1 | 4 | 6 | 5 |
| edge | 1 | 4 | 6 | 7 |
| theta | 6 | 3 | 6 | 4 |
| theta | 9 | 4 | 6 | 7 |

In particular a single edge-encoded qubit has one unusually accessible ET axis, yet the other two require at least six cells. A theta code has all 15 nontrivial Pauli classes exactly six-cell ET minima. The lower bound extends beyond the coset ansatz to effective-cell Hermitian operators which obey the specified exact ET action: average over stabilizer conjugations to remove syndrome-changing terms, then project with the character of L under logical Pauli conjugation to isolate its coset. These twirls only change signs of Majorana monomials, preserve their maximum cell support, and preserve the desired ET action on each error sector (logical Paulis preserve the code and act there with the corresponding commutation sign). Therefore a smaller-support arbitrary Hermitian solution would give a smaller-support coset solution. The upper construction is actual but generally has multi-cell couplings. It is not a circuit-level threshold or a claim that low-order physical interaction dynamically generates these coefficients.

The Pareto check at every support beyond the minimum certifies the exact optimal coefficient norm there as well. In support order 4,5,6,7,8 the exceptional edge axis costs (7,5,3,5/2,11/5). The two other edge axes cost (5,4,4) and (7,4,4) at 6,7,8. The theta weight-three axes split equally between (4,3,3) and (4,3,5/2); the theta weight-four axes cost (7,4,4). Thus higher-body support can trade for strictly smaller coefficient norm. Explicit rational primal/dual/lower-support documents for one edge code and one theta code are retained in `transparent_examples.json`; this frozen sample is independently verified. The full replay recomputes all 483 exact claims and gives deterministic class summaries rather than requiring platform-identical choice of alternate LP optimizers.

### Actual encoded native exchange

Independently build the 256-dimensional CAR matrices (16 effective Majoranas) and actual signed code projector, one edge example and one theta example. Construct logical Pauli frames from their anticommuting normalizer monomials. For the edge exemplar the native cheap ET axis is Z on mask 774 (max support four), X on mask 43 (max support six). Apply the exact rational coefficients to L S_s as matrices. Verify on every one of the 25 orthogonal error isometries that each H_l acts as the desired logical Pauli tensor syndrome identity (all three edge classes and all 15 theta classes).

The ordinary real standard representation of the swaps S12,S13,S23 uses just X,Z axes. Replace them by their ET counterparts H_X,H_Z. The primitive pulse is

    U_ij,ET = exp[i*pi*(I-S_ij,ET)/3].

On the complete correctable subspace it equals the actual native U_ij tensor syndrome identity, at ALL intermediate times, even where its action on other unprotected states differs. This is necessary: the affine algebraic expression for U_ij need not be unitary outside the protected space, so the direct pulse uses a Hermitian generator.

375 single-cell basis faults at five intermediate times through three such pulses are replayed explicitly; max state residual below 2.1e-16. The complete 60-setting shared-seed witness in the original 256D encoded sector matches the exact rational witness (max expectation residual below 2.3e-15). A further 75 full-word fault insertions (one chosen 11-contact sequence, all 25 monomials, three times, recovery only at the end) pass. These are actual code matrices and ideal error-transparent Hamiltonian terms, not actual hardware. Full physical spectator errors may be incorporated through an exact KL syndrome-isometry extension, which may increase support; the six-cell upper claim itself is for effective-cell errors. No fault tolerance against arbitrary two errors in the same block is claimed.

## 3. A programmable clock needs a record of which gate prefix was executed

Previous protected optical history clocks have identity logical holonomy on their selected subsystem. An arbitrary program has nontrivial prefix rotations U_x. Suppose its clock history uses a factorized tag state t_x:

    V |x,psi> = |x>_clock |t_x>_record U_x |psi>.

For exact subsystem correction of arbitrary clock-only errors, take the matrix unit |x><y| on the clock. Its compression is

    |x><y| tensor (<t_x|t_y> U_x^dag U_y).

By subsystem Knill–Laflamme this must be a clock matrix times logical identity. If U_x^dag U_y is not scalar, <t_x|t_y>=0. The same conclusion for ordinary history-state QEC holds for every supported x,y with nonzero history amplitude. Thus the tag dimension is at least the number of projectively distinct prefixes in this factored-record construction. This theorem does not extend without additional work to arbitrary logical-entangled record encodings.

Exact standard S3 character traces test projective equality of all prefixes by |Tr(U_x^dag U_y)|^2=4. For all six padded sender programs of five contacts every one of the six prefixes is distinct; for all ten six-contact receiver programs all seven prefixes are distinct. For the earlier V^7 21-contact sequence and its inverse, all 22 prefixes are projectively distinct. They therefore need at least 22 orthogonal record states (five binary tag qubits) under the stated architecture if arbitrary clock-register correction is required throughout. No single-bit free clock marker suffices. This is a resource consequence of actual noncommuting geometry rather than a postulated clock capacity.

## 4. The constructive repair: reciprocal clock-record eligibility

Use two one-hot rails: a path clock C and a record/tag rail T. A local hopping interaction moves both tokens from vertex x to x+1 and applies the prescribed native U_x on the protected active qubit:

    J_x c_(x+1)^dag c_x tau_(x+1)^+ tau_x^- tensor U_x + hc.

With one excitation in each rail, this edge is eligible only if both tokens initially occupy the same end. A mismatch is frozen as far as the program motion is concerned. An optional positive local mismatch energy sum_x (n_C,x-n_T,x)^2/2 gives cost one off the matched subspace. A sufficiently large constant shift makes the Hamiltonian positive. Use the well-known finite path transfer weights J_x proportional to sqrt[(x+1)(L-x)], normalized to max J_x=1. The matched path is the spin-L/2 J_x operator; its two endpoints exchange perfectly at time (pi/2) max sqrt[(x+1)(L-x)]. This gives a time-independent finite gate history at fixed readout duration rather than an externally pulsed schedule. The graph and program gates and edge weights remain supplied.

Key exact sector identity: define S on the WHOLE two-rail space by

    S |x,y,psi> = |x,y> U_y |psi>,

where y is the tag, U_y the ordered prefix. Then

    S^dag H_program S = H_two_rail tensor I_logical.

Importantly S depends only on the tag, so it commutes with **arbitrary errors on the complete clock rail**, not only errors that preserve matching. This includes coherent superpositions of clock positions and any number of clock-only Kraus faults during motion. The same property holds if the clock rail is coupled to an independent work/cooldown gauge via a rate which is independent of logical state. A clock fault can reduce the endpoint success to zero (so no deterministic progress guarantee), but cannot make a wrong logical state pass the endpoint test C=T=L. If it temporarily moves the clock to a mismatched vertex and later back, the relation to the record prefix still holds.

For length five and six (actual words of the recommended witness), the full 72- and 98-dimensional clock/tag/active matrices verify the intertwiner residual below 4.6e-16, all 85 clock matrix units commuting with S, perfect uncoupled transfer, and sixty two-clock-fault histories at three pairs of times, with all wrong-accepted norms below 3.4e-16. Fault success may vanish exactly. The proof covers arbitrary clock-only channels, while the numerical examples are finite controls.

Cost: a binary record of length K=6 or7 requires three logical tag qubits; with one active qubit, two two-logical-qubit native theta blocks suffice. For the unary local lock construction K one-hot logical tag bits plus one active qubit can instead be packed into four theta blocks for both lengths (32 Cayley cells). The unary encoding is more resource-intensive but uses only neighboring tag pairs for the hopping terms, with an excitation restriction supplied. ET lift of tag creation/annihilation and active U through the previously certified logical Pauli classes has finite support: for operators on two tag bits in a single block expand in its 15 logical Pauli classes; for distinct blocks multiply the ET lifts. At most two tag blocks and one active block enter one hop, each max six effective cells, so each term can be represented using at most 18 effective cells plus the physical clock pair (and one cooldown condition if coupled), independently of path length. This upper bound is not a minimization and many-body terms and encoding ancillas are supplied.

Since each block's ET operator acts identically on all of its correctable syndrome sectors, the tensor product of these ET lifts implements this programmed rail Hamiltonian through one unknown effective-cell error in each block, even simultaneously with arbitrary clock errors. More generally any number of effective errors on one fixed cell per block still lie in that cell's closed operator algebra and are corrected after ET propagation; faults on two distinct cells within a block need not. Coupling clock and cell faults coherently is allowed within a span of these supported operators. The proof is the direct syndrome isometry: every effective operator on that faulty cell maps the four error vectors of its cell into that same span, independent of logical state; the ET program acts on the logical factors and the clock only, and S depends on the protected tag factor. This is stronger than the prior error union for an unmodified optical loop mediator. It does not assert the original bare mediator dynamics stays error-transparent after such faults; the supplied ET extension is essential.

## 5. Coherently coupled timing and unconditional observation

Use the actual prior cooldown RK chain on legal no-adjacent-occupancy words of n stages with amplitudes q^(sum m f_m/2), and a last-occupancy controlled rate 1+beta f_n of the positive program path kinetic parent. The combined Hamiltonian is

    H_joint = H_RK tensor I + diag(1+beta f_n) tensor H_program.

In the tag gauge it acts trivially on the active logical state. The program path eigenbasis reduces its evaluation to small cooldown blocks H_RK+lambda diag(1+beta f_n). Independent sparse full-matrix evolution reproduces every state (40 finite controls, contacts 5/6, stages 4/6, q=0.8/1, beta=0/.03/.1/.3/1), with numerical discrepancy below 1e-10. The rate is genuinely coherent; the path reduced state becomes mixed. Endpoint success declines as rate uncertainty grows, independent of which actual native gate word is installed.

For six stages, q=.8, beta=.1: sender success .9990017755, receiver .9992335125, calibrated joint success .9982360531, halfway path purities .995589 and .995877. Joint duration is predetermined and fixed within each stage. Under independent fresh local clock initializations, the total witness after fair no-click replacement is W_eff = s_A s_B W = 30.6560223645 > 30. At beta=.3 the same selected family drops below the classical-trit witness; clock protection alone does not guarantee enough throughput. Uncoupled perfect transfer at beta=0 returns W=30.7101935.

**No selection/extra-flag loophole:** if the sender endpoint or syndrome check fails, replace its outgoing *single logical qubit* locally by the maximally mixed qubit, without sending an extra failure flag. If the receiver clock fails its check, output an independent fair local binary bit. With perfect correction on accepted outcomes and setting-independent autonomous rate success, all expectations scale by s_A s_B. This is unconditional. Any rejected trial is counted; sending a separate success flag or conditioning measurement analysis on success could change the resource assumptions and is not used. The success product required for the 11-contact margin is 30/W=.97687434. Under a conservative arbitrary wrong-output model for nonsuccesses with same setting-independent lower bound, it becomes (30+48)/(W+48)=.9909771.

All tags and auxiliary clocks remain local to their stage, initialized and stripped off independently of the other station; the readout uses only the active logical qubit. With physical multi-mode encodings one must certify the logical interface (locally decode/reset/re-encode as needed) or include additional transmitted degrees of freedom in the memory count. No physical claim of a single universal photon, a novel QED correlation, loophole-free laboratory implementation, or a solution of the TOE is made. These are explicit resource and fault bounds for actual short native exchange words with a supplied autonomous record/program architecture.

## Replay

From this directory run:

    python shared_seed_witness.py
    python transparent_optical.py
    python tagged_program.py

NumPy, SciPy, SymPy. `native_exchange.py`, `optical_codes.py` are copied unchanged from Life 0.208 dependencies; `transparent_examples.json` supplies exact representative certificates. The three standalone scripts write their own same-name JSON. Optional `python shared_seed_witness.py --search` repeats the bounded compilation search. The optimization uses numerical LP discovery ONLY followed by exact rational primal/dual equality and left-null impossibility certificates. Complete finite geometry/physical-sector assertions run on each replay, not merely loading frozen summary.
