# Joint quantum matter and geometry: genuinely fixed-positive kinetic order, and a thermal no-go

This is a continuation of the finite-antitwist Heawood selector in Life 0.212. Previously the static all-cover result survived quantum geometry kinetic only when its coupling tended to zero. Here we prove a fixed, strictly positive quantum coupling works even with **all eight cotree permutations dynamical**. No exact flatness, connectedness, fixed reference cycle or adiabatic projection is required. We also prove exact opposite regimes at high kinetic strength and at insufficiently low temperature. All orbitals and hopping ranges remain finite per sheet. The supplied base graph, flag, local routes and unequal couplings remain modelling choices.

Replays:
```sh
OPENBLAS_NUM_THREADS=1 python intensive_selector.py
OPENBLAS_NUM_THREADS=1 python joint_route.py
```
Both passed. The former checks the actual geometry, exact rational constants, more than 26 million elementary permutation transitions, all eight dynamical records at two sheets, and all three dynamical residual records at three sheets. The latter implements a genuinely coupled CAR matter–geometry Hamiltonian in a 1,848-dimensional space and tests twenty spectra. JSON files carry the numerical results.

## 1. Starting model: no hard geometric projection

The native fixed label graph is the Fano incidence Heawood graph (14 vertices, 21 edges) with a marked flag and its native spanning tree. A configuration P consists of eight independent permutations in S_N on the non-tree edges. Five core registers are denoted g1,...,g5; residual registers r1,r2,r3 are the remaining three. All physical edges are matching maps between their source and target sheet sets.

Use the 175 orbitals per sheet constructed in the preceding finite-selector report: 14 native staggered matter orbitals, 35 signed vertex/edge-midpoint incidence auxiliary orbitals, and fifteen finite route bands totalling 126 orbitals (12 hexagon routes of length six and 3 commutator routes of length eighteen). The native one-particle parent has mass ±1 and hopping .5, giving ground energy -Tr sqrt(I+A²/4)/2. The auxiliary parent has positive vertex and negative edge-midpoint masses ±1 and signed incidence hopping 4; its ground energy is -Tr sqrt(I+16(3I-A))-7N. Each route has alternating ±1 mass, hopping 40 and fixed overall weight 1,500,000. Their monodromies are the permutations on those supplied physical paths.

For any permutation cover, let D be the sum of nonfixed-sheet counts for the fifteen routed relations. In the tree gauge their words are

    (1), (1,4), (-5,4), (3), (3,-2), (4), (-2),
    (-1,3), (4,2), (5,3), (-5,-1), (-4,5,3,-2),
    (6,7,-6,-7), (6,3,-2,8,-6,-8), (7,8,-7,-8).

Let e_* be matter ground energy per sheet in the infinite flat Z³ cover. The preceding finite-antitwist proof gives, for every N and P,

    E(P) - N e_* ≥ 7080 D(P) + L(P),
    L(P)=Σ_{even ℓ≥6} γ_ℓ/ℓ Σ_{W:v(W)≠0} Fix(W(P)) ≥0,     (1)

where W are rooted oriented cyclically nonbacktracking base words and v their residual abelian exponent. The strict loop coefficients satisfy

    γ_ℓ > (7/11)(390/1000)^ℓ - (87/100)(367/1000)^ℓ >0.

Here one auxiliary incidence band replaces the previous infinite antitwisted hierarchy via the Ihara–Bass determinant formula. The routed bands energetically penalize defects by at least 60000 D while missing loops can lower the remaining bands by at most 52920 D. The full proof is in the previous finite selector packet; no additional energy functional is used here.

A trial attaining E(P_N)=N e_*+o(N) exists for every N: use an L³ periodic cubic abelian translation cover on L³ records, L=floor(N^(1/3)), and append the remaining O(N^(2/3)) trivial sheets. Connectedness is not required. All zero-residual words close and finite nonzero residual words become rare. The loop expansion is uniformly absolutely summable. If D/N→0 and L/N→0 in expectation, every fixed-radius rooted neighborhood converges in probability to the infinite selected native cover: zero-residual words miss at most ℓ²D fixed sheets, each nonzero residual word has a strictly positive coefficient in L, and a finite union bound controls every local neighborhood. This is convergence of marked graph geometry, not a proof of continuum Lorentz spacetime.

One obstacle was whether the kinetic term could induce an *extensive* departure from the static minimizers at any fixed J>0. The following estimate resolves it.

## 2. Commutator-defect versus permutation kinetic energy

Let T be any permutation on N letters (not necessarily a cycle or derangement), q(σ)=d_H(σT,Tσ) the unnormalized Hamming commutator defect, and F(T)=Fix(T). Let A act as adjacency of the transposition Cayley graph on σ, obtained by right multiplication by each unordered transposition. We claim the exact quadratic-form inequality

    A ≤ N [10 q + 9 F(T) +19]                       (2)

as operators on ℓ²(S_N), with q understood as multiplication.

Proof. The relation defect counts directed bad links x→Tx where σ(Tx)≠Tσ(x). A transposition swapping domains a,b changes σ only at those two positions. Mark an exceptional set B consisting of all endpoints of bad links and the fixed points of T, so |B|≤2q+F.

If a,b are not adjacent along a T-cycle and one is outside B, the two distinct good links incident at that endpoint both become bad (injectivity of σ and T). The other endpoint can fix at most two old bad links, so the total q cannot decrease. If neither endpoint is in B, q grows. Adjacent transpositions that decrease q must touch an old bad link; each such link can be touched by at most four adjacent transpositions. Consequently

    # decreasing moves ≤ (2q+F)^2/2 +4q ≤2(q+F+1)^2,
    # equal-q moves ≤ (2q+F)N+N.

Every move changes q by at most four. In the level decomposition ψ=Σ_q ψ_q, the rectangular adjacency block from q to q+s for 1≤s≤4 has row/column sums bounded by N²/2 and 2(q+s+F+1)², respectively, and hence operator norm at most N(q+s+F+1) (Schur/Cauchy–Schwarz bound). Its two-way contribution to <ψ,Aψ> is at most N Σ_q(q+s+F+1)(||ψ_q||²+||ψ_{q+s}||²). For normalized ψ this is at most N[2<q>+2F+s+2]. Summing s=1..4 and adding the equal-q blocks gives (2).

For a core permutation g, use q0(g)=d_H(g,id) directly. Decreasing transpositions need both endpoints nonfixed (≤q0²/2), preserving moves need at least one nonfixed endpoint (≤N q0), and changes have size at most two. The same estimate even gives A≤N(3q0+3/2). We will use the looser N(10q0+19).

The exact combinatorial census checks every permutation σ against every anchor conjugacy-class representative T through S8: 26,552,698 transposition transitions. The conjugacy representatives cover all possible anchors by simultaneous relabeling invariance. Separate core checks number 1,246,964. Operator forms are additionally diagonalized through S6. No violations.

The F(T) term is essential for unconditioned dynamics: anchor T=id makes every commutator defect zero, but the adjacency has the uniform eigenvector with eigenvalue N(N−1)/2. The bound A/N≤19 would fail already at N=45 if F were omitted. We do not condition away this counterexample: the physical spectral energy itself penalizes F.

The primary literature on transposition processes includes Diaconis and Shahshahani, *Generating a random permutation with random transpositions* (1981), https://doi.org/10.1007/BF00535487 , and Caputo, Liggett and Richthammer, *Proof of Aldous' spectral gap conjecture* (2010), https://arxiv.org/abs/0906.1238 . The present comparison to a commutator defect potential is not a consequence of their mixing/spectral-gap theorems. Related prior work on almost commuting permutations is Arzhantseva–Păunescu (2015), https://arxiv.org/abs/1410.2626 .

## 3. Remove every frozen register at fixed nonzero J

Apply (2) to each residual generator with a different residual generator as anchor, cyclically r1→r2→r3→r1. This is an operator inequality on all eight registers because each step acts on one register holding the anchor fixed in each direct-sum block; the anchor itself is dynamical under a separate kinetic summand. Define F=Fix(r1)+Fix(r2)+Fix(r3).

The five core distances sum to at most 5D_hex, by the actual singleton words and the two-letter word (-5,4). The three residual commutator defects together are bounded by D: two of the physical routes are pure commutators and the third only includes two core singleton relators, each once. Bi-invariance of Hamming distance proves the comparison. Thus

    Σ_{j=1}^8 A_j ≤ N (60 D + 9 F +152).

The remaining F penalty already lies in the physical loop spectral energy (1). Each residual generator has a six-step fundamental cycle, with the following actual base vertices, and its monodromy exactly the indicated generator:

    (12,5,7,1,10,0) → (6)
    (8,0,10,1,7,3) → (7)
    (8,0,10,1,11,4) → (8).

Each cycle contributes 12 distinct rooted oriented walks whose nonzero residual exponent is ±a coordinate vector. Therefore

    L(P) ≥ c F,
    c = 12[(7/11)(390/1000)^6 - (87/100)(367/1000)^6]/6
      = 124777055102996067/550000000000000000000
      ≈ 0.00022686737291453831.

Now put the intensive kinetic energy on all eight permutation records:

    K(J) = (J/N) Σ_j [(N(N−1)/2)I - A_j] ≥0.

Using L≥L/2+cF/2 in (1) gives the joint lower bound after subtracting the constant diagonal kinetic cost:

    H - N e_* - 4 J(N−1)I
      ≥ (7080-60J) D + (c/2-9J) F + L/2 -152J I.    (3)

Take the same fixed positive J=1/100000 for every N. Both coefficients on the right are strictly positive. No parameter tends to zero. A single-configuration trial as in section 1 pays precisely the kinetic diagonal 4J(N−1) and has matter energy N e_*+o(N). Consequently the exact ground energy is N e_*+4J(N−1)+o(N), and all o(N)-near-ground states satisfy <D>/N→0 and <L>/N→0. Therefore the native rank-three geometry is selected locally in probability.

The theorem holds on the **full matter/geometry Hilbert space**, not just the static spectral potential after discarding matter. Use common Fock orbital labels for every route stage, sheet, edge midpoint and vertex. Let

    H_joint = Σ_P |P><P| ⊗ H_matter(P) + K(J) ⊗ I.

Every conditional matter Hamiltonian H_matter(P) is the actual number-conserving fermion hopping parent and is bounded below by its filled-band ground energy E(P) I. The kinetic quadratic-form inequalities tensor with identity. The same lower bound (3) applies, and the upper trial now uses any conditional filled-band ground state tensor its basis geometry. No Born–Oppenheimer approximation or assumption of unit Slater overlap is needed. One may work on full Fock or fixed particle-number sectors containing the filled bands, since each negative-band count is P-independent. This does not require the actual ground to be a product.

All eight permutation records are quantum variables; the base graph, flag, controlled hopping, and all-pair switch kinetic are still supplied. Each swap changes only two matching edges but can choose any pair of sheets, with 1/N normalization. No assertion of physical finite-range motion in an already emergent metric, no derived J, and no microscopic uniqueness are implied.

## 4. Explicit reciprocal CAR control

The full Fock-space verifier is a two-sheet length-six route with the geometry qubit selecting two individual six-rings versus one twelve-ring. Stage hopping changes only on the common closure edge. For each geometry the one-particle Hamiltonian is 12×12 with alternating masses ±1 and hopping h. Six actual fermions give dimension binomial(12,6)=924 in each geometry, and the coupled Hilbert dimension is 1848. The code implements every hopping with the CAR sign and the geometry-switch term (J/2)(I-X) tensor identity, not just a two-state fit.

For h=1,J=1:
- Slater overlap between conditional minima: 0.8185000114.
- Geometry reduced purity: 0.9008472853, establishing genuine geometry–matter entanglement.
- Exact joint ground energy: -10.0286598673.
- Lower bound using the static band-ground energies with unmodified kinetic: -10.0977814788.
- Upper bound using the two true conditional Slater minima and their overlap: -10.0072611934.

Twenty exact numerical eigensystems (h=.5,1,4,40; five J values) all lie between these two distinct variational bounds. The actual matter feedback is nontrivial, yet bound (3) is unaffected by the projection ambiguity. This is a reduced finite route demonstration, not a full 175N-orbital many-body simulation.

The separate effective-geometry controls diagonalize all 256 eight-register 2-sheet states, and all 216 three-residual 3-sheet states with core fixed; they range over J=1e−5 through 1e10. At the smallest J the flat weight is 1 at the numerical precision, while the large-J controls approach the respective uniform distributions. These finite numerical controls do not prove the thermodynamic theorem; (3) does.

## 5. Strong-kinetic falsifier, and the necessary temperature scaling

At very large J the same model cannot select Z³. The uniform superposition over all eight permutations has zero kinetic energy; tensor it with the fixed Fock basis state occupying all negative-mass orbitals. Every hopping expectation vanishes and its energy per sheet equals exactly -(28+63*1500000). A hypothetical locally Z³ ground sequence would have D/N→0 and F/N→0. The kinetic comparison then forces <A_total>/N²→0 and kinetic energy density →4J. The static energy is at least e_*, for which a uniform bound is

    e_* ≥ -(161+63*1500000*81)

using √(1+9/4)<2, √97<10, √6401<81. At J=2e9, the hypothetical Z³ energy exceeds the uniform trial, contradiction. This proves both a nonempty fixed-positive kinetic ordering regime and a large-kinetic regime where that same local order is impossible; the critical value and number of intervening phases are unknown.

The inverse temperature necessarily grows with system size in this architecture. All matter coefficients and orbital counts per sheet are fixed, and the kinetic is intensive, so the full Hamiltonian spectral width is bounded by C N for some finite C independent of N. For any diagonal configuration event Π of rank fraction p_unif, the Gibbs probability satisfies

    Tr(Π e^(−βH))/Tr(e^(−βH)) ≤ exp(β C N) p_unif.

For a fixed core generator with an actual singleton hexagon word (e.g. generator 1), under independent uniform permutations the fraction of configurations fixing at least k sheets is at most 1/k!: choose k marked sheets and count permutations fixing them. This bound remains identical in full Fock space since the event acts as identity on matter. With k=ceil(εN) and β_N=o(log N), the Gibbs probability tends to zero by Stirling's formula. In particular fixed positive temperature cannot maintain a positive density of closures of this specified native hexagon, much less the local Z³ geometry. Quantum coherence does not defeat the factorial configuration entropy here.

Conversely, if β_N/log N→∞, Gibbs mean energy exceeds the ground energy by at most log(dim)/β_N=o(N), because log(dim) ≤8 log(N!)+175N log2 and the Gibbs variational principle gives E≤E_ground+S/β. Thus all fixed-J ordered ground-limit results extend to this scaling regime. The crossover scale β~log N is proven as an asymptotic bracket, not a sharp critical coefficient or finite-volume phase diagram. For comparison with random lifts, the primary work Linial–Puder, *Word Maps and Spectra of Random Graph Lifts*, https://arxiv.org/abs/0806.1993 studies expected fixed points in word permutations. Our simpler singleton factorial counting bound is enough to destroy ordering for the actual quantum Gibbs ensemble.

## 6. Relationship to parallel work and physical significance

Reviewed master progress through fa00457e / 88735399 (Life 0.212 source and render), b1f9172b (exchange_rank_20270101), and reserved SU(5) Pass13204 (872dcaa7). The parallel full-rank exchange walk derives positive anisotropic gaps for five representation sectors, with six-swap return trace identifying all three active spatial channels. That six-swap trace is a different mathematical object than the physical six-edge fundamental words here. Neither equality of six nor simultaneous three-channel activity establishes an intertwiner. The complementary advance is that the spatial substrate no longer has to be selected only statically or under hard-flat projection: it is an exact local limit of a finite-band quantum matter Hamiltonian with nonzero dynamical geometry coupling. The remaining synthesis would couple the exchange-walk amplitude and mass-sector rule to the same physical parent, without distinguishing spatial from internal interactions by hand.

Top independent follow-ups: (1) remove the supplied flag by promoting its selection to dynamical local variables; (2) replace all-pair rewiring entropy with genuinely locally addressed operations that may permit finite-temperature order; (3) derive exchange-address mass coefficients and geometry selection from one common microscopic interaction; (4) obtain a nonzero finite-volume spectral/mixing estimate without supposing hard-flat transport; (5) prove continuum acoustic/metric behavior in the full joint ground states with controlled gauge response. No observed masses, cosmological constants or complete physical TOE are claimed.

### Numerical scale separation in the weak-J control
The two-sheet diagonal spectral width is above 2.5e8 whereas the weak-J low gap is of order 8e-10. Full-width binary64 diagonalization is backward stable at the scale of the *large* eigenvalues, not accurate for the tiny differences. The replay now calculates the two smallest roots using the energy-dependent Schur complement on diagonal energies below one, with monotone secular roots and reconstruction of the exact high-block amplitude. In the three-sheet control the smallest splitting remains below static binary64 spectral uncertainty. We therefore report the rigorous Rayleigh/Weyl interval there, rather than a solver-dependent nearly-degenerate eigenvector. These numerical controls do not enter the exact kinetic-defect inequality or the thermodynamic theorem.
