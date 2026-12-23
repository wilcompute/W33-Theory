# Dark-free, spectrally isolated mobile charge band from 57-cell pentagons and reciprocal Weyl shifts

Continuation of the native exceptional N=27360 synchronized charge discriminant and the previous autonomous section-free CRT hopping comparator (dec23ah). Prior result: nearest additive shifts at p=19 gave a rank-two origin-to-bulk coupling, 18 exact dark zero levels, and no protected transport of the full old label fibre. The present pass replaces the radial-axis shift set and supplies a positive line-exchange matrix using actual pentagonal gates. This is an explicit constructed finite discriminant gauge Hamiltonian, not a derivation of microscopic spatial couplings or a completed TOE. Primary context: Bravyi, DiVincenzo and Loss, [Schrieffer–Wolff transformation for quantum many-body systems](https://arxiv.org/abs/1105.0675) (exact and perturbative low-energy decoupling); [Fazza and Sulejmanpasic, Lattice quantum Villain Hamiltonians](https://doi.org/10.1007/JHEP05(2023)017) (actual compact dual variables). All results below rely on the exact finite constraint and supplied Weyl terms, not on assuming a Schrieffer–Wolff series converges for full quantum gauge theory.

## 1. Remove the rank-two dark obstruction with a line-complete shift set

On each constrained CRT factor let p be prime, q=p+1 lines ℓ∈P¹(F_p), t∈F_p² the relative Bell character, with permitted pairs satisfying ℓ·t=0. At t=0 every line label occurs; at each nonzero t exactly one occurs. This is a q·p dimensional constrained register. Let P be its exact Gauss projector. On the label choose a Hermitian positive definite matrix A with constant diagonal κ. We will construct A from actual order-12 pentagonal permutations rather than a supplied label route section. Define K_D=Σ_(δ∈D) X_δ where X_δ adds δ to t on the CRT Weyl registers and D is a sign-symmetric set of nonzero shifts. The autonomous penalized Hamiltonian is

    H = Δ Q_nonzero - h P(A⊗K_D)P.

There are no direct hops between origin labels, since no δ=0. Every allowed offdiagonal term changes the Bell character by a finite CRT Weyl displacement, possibly changes its line, and is projected into the correct target constraint. No external modular transport section or externally chosen sequence of routing gates is used in this fixed Hamiltonian.

At t=0 the origin-to-bulk adjacency block B has, for each δ in D, precisely the column A_{*ℓ'} where ℓ' is δ's perpendicular line. Since A invertible, rank B is EXACTLY the number of distinct lines met by D. Nearest axis shifts met two lines and produced the previous p−1 dark states. To remove this obstruction it suffices and is necessary in this model that the shift set meet all p+1 lines. For odd p and Hermitian sign-symmetry, minimal cardinality is 2(p+1); choose ±(1,i) for i∈F_p plus ±(0,1). For p19 this is only40 signed shifts versus 360 possible nonzero vectors. Then B B†=2 A² exactly. Full shifts D=F_p² minus zero give r=p−1 occurrences per line and B B†=r A². These identities are exact counts of projected couplings, not perturbative guesses.

## 2. Exact nonperturbative spectrum for full shifts

For full D the nonzero-character states for each line are r=p−1 basis states. Bulk adjacency = A⊗J_r−κ I (exclude δ=0). On the uniform nonzero-character state per line, B=√r A and bulk adjacency r A−κ I. All nonuniform within-line character states decouple and have energy Δ+hκ, multiplicity q(r−1). In the origin + uniform bulk space, diagonalize A. For each λ>0 the exact Hamiltonian block is

    H_λ = [[0, −h√r λ], [−h√r λ, Δ+hκ−hrλ]],
    D_λ=Δ+hκ−hrλ, c_λ=h√r λ,
    E_±(λ)=(D_λ±sqrt(D_λ²+4 c_λ²))/2.

Thus exactly q negative levels for every h>0, no dark zero states. If Δ>h(r λ_max−κ), then D_min>0, and an isolated low band of rank q is separated from all upper branches and flat bulk modes by at least min(Δ+hκ,D_min), since all low levels negative. Its exact dressed logical Hamiltonian is the spectral function E_-(A); its eigenbasis is the A eigenbasis. In every normalized low dressed state the bulk probability is bounded uniformly by maxλ (1−D_λ/sqrt(D_λ²+4c_λ²))/2 ≤ c_max²/D_min². Cross terms do not mix different A eigenspaces, so this is a genuine uniform subspace leakage bound, not just one eigenvector.

For D_min>0, exact second-order error inequality follows writing ε=-E_-=c²/(D+ε):

    ||E_-(A)+ (h²r/Δ) A²|| ≤
    c_max²·max|D_λ−Δ|/(Δ D_min) + c_max⁴/D_min³.

This gives a rigorously calibrated tradeoff: increasing Δ isolates the low band and suppresses nonzero relative charge while reducing coherent internal bandwidth as O(h²/Δ).

A simple check using A=J−I would remove dark levels but retain highly degenerate standard representation. Rather than choose a completely symmetric label Hamiltonian, use actual pentagonal gates.

## 3. Actual 57-cell face selection yields exact simple spectrum and connected internal dynamics

From previous explicit 1710 face permutations use four IDs [753,1072,495,318] in deterministic replay order. Their actual based face words are [24,48,3,38,11], [39,15,54,10,12], [17,47,44,42,20], [34,21,33,13,56]. The four permutations themselves already generate A20 (ordered-pair orbits 20,380 and previous certified singleton 3-cycle from product raised to 26). Supply positive integer label matrix

    A=21 I + Σ_{j=1}^4 j (π_j+π_j^{-1}).

Every π_j fixed-point-free order12, so diagonal exactly κ=21 and row sum41. Strict λ_min≥1 by norm bound. Its weighted edge graph connected. Exact characteristic polynomial modulo prime1009 has coefficients in descending order [1,589,196,246,389,376,210,757,955,722,874,209,838,776,267,923,890,400,424,384,460]. Faddeev–LeVerrier and modular gcd(p,p')=1 prove integer characteristic polynomial squarefree, hence all 20 eigenvalues distinct exactly. Numerical Jacobi values 6.460020627 through 41, residual 1.43e−14; exact simplicity implies E_-(A) also simple because E_-(λ) strictly decreases for all λ>0, Δ+hκ>0 (implicit derivative of ε(Δ+hκ−hrλ+ε)=h²rλ²).

Normalize h=1/758, since row sum of full permitted graph maximal p·41−κ=758. The elementary weighted operator row norm is bounded by one. Results at Δ=100: low-band gap to high modes 99.05463445, width .00051856127, maximum relative leakage .000005367228, least internal spacing .0000062067489. At Δ20: gap 19.05691894, width .00269766146, leak .00014498947. At Δ100 the operator-norm error bound above is .0000053264113, while each actual nonzero A-edge has leading effective coupling magnitude at least (h²r/Δ)·2κ=.0000131578031, as A real nonnegative and constant diagonal. Exact BigInt rational inequality proves error < this bound. Thus the exact dressed internal H preserves a connected nonzero coupling graph, not solely a rank-one hopping artifact. A supplied independent set of dressed diagonal phases would give full u(20) Lie closure via double commutators isolating edges of a connected graph. Such phases are not obtained automatically by the fixed Hamiltonian and exact dressed Hamiltonian may itself be long range in label basis. This is a dynamical controllability test with explicit assumptions.

## 4. Sparse line-complete model: avoid dark states with 40 shifts

Use the signed 40-direction p19 set above with the same A. Explicit construction of all380 constrained states: weighted graph connected, exact B B^T=2A², maximum weighted degree175, normalize h=1/175. Bulk block D=ΔI−hA_B is positive for Δ>1. Schur inertia gives EXACTLY 20 negative eigenvalues and 360 positive; no zero modes. The largest negative is still strictly below zero, and high band begins at ≥Δ−1 by interlacing with bulk block. For each negative ε>0, corresponding normalized eigenvector satisfies a nonzero-bulk/origin norm-square ratio ≤h²||B||²/(Δ−1)² (also a uniform bound up to standard subspace perturbation estimates; we only assert the individual-eigenstate ratio here). Eigenvalue brackets follow from Schur equation ε=t² B(D+ε)^−1 B†: if b_j are eigenvalues of BB†, then f(Δ+1,b_j)≤ε_j≤f(Δ−1,b_j), with f(a,b)=(sqrt(a²+4h²b)−a)/2. For Δ20 all high states ≥19, worst individual ratio ≤.000304099. This sparse variant does not have the exact two-block spectrum of full shifts; it establishes robust rank and gap without pretending the sparse bulk is complete. Degree40 line coverage is necessary/sufficient within the stated translation-set class for no dark origin nullspace.

## 5. Protected coherent pair transfer from genuine pentagonal edge

For an explicit autonomous transfer example choose labels 0→1 (one actual transition of the selected first order-12 face gate). Supply A=3 I+(|0><1|+|1><0|), the κ identity and selected pentagon edge only; no direct hop between zero-relative-charge labels. Full additive Weyl shifts again give the exact previous block solution. On these two labels A eigenvalues 2,4, symmetric/antisymmetric. Dressed states |0_tilde>,|1_tilde> have exact perfect transfer under static H at T=π/|E_-(4)-E_-(2)| (relative phase π). Normalize h=1/73. At Δ20, T=1464.838674, worst bulk leakage .00014877993. If start at bare origin |0> instead, its norm distance to dressed |0_tilde> is ≤√(2 leak), likewise target, so triangle inequality plus unitary gives bare target probability ≥(1−4 leak)²=.9988101147. At Δ100, T=7664.851976, leak .000005507933, bare target probability ≥.9999559370. This does demonstrate coherent charge-sector transfer mediated through virtual relative shifts at a fixed Hamiltonian and energy gap, not only an incoherent transition graph. Selecting the particular edge is a supplied control and concatenating different controls changes dressing; exact adiabatic switching or fault tolerance still needs design.

## 6. Entire protected product band of 360 labels and 144 spectator states

Earlier physical Bell coordinates t mod2280 are CRT residues mod8,3,5,19. Split each mod8 coordinate into parity b∈{0,1} and upper u∈Z4. The controlled unitary X P_even+X^-1 P_odd flips parity and preserves u (projectors onto parity; X adds one mod8). Two coordinates yield 16 upper-digit spectator states. The mod3 coordinates give 9 spectators. This is exact factorization of the existing physical space (not extra label count). Use parity-level p2 and ordinary p5,p19 charge-line factors from section1, keeping the 144 spectator labels unchanged. p2 uses A=3I+complete offdiagonal from order3 modular gates, p5 A=6I+complete offdiagonal from its order3 class, p19 actual 4-pentagon weighted A above. Choose full nonzero shifts and normalize each h=1/(p rowSum(A)−κ). The physical dimension remains 3·2 ×6·5 ×20·19 ×144=9,849,600. The product low band has dimension 3·6·20·144=51,840, with 360 mobile charge-label combinations and exact degeneracy from the supplied inert lift spectators. Orthogonal projector onto the band respects reciprocal finite Gauss. Since these are genuine tensor sums, the lowest high-sector state has one excited factor and other factors in their respective minima; compare to maximum low product energy to certify isolated band. Total bare-zero leakage upper is 1−Π(1−maxLeak_p). Executed spectrum yields:

|Δ|Isolated product-band gap|Worst relative-charge leakage|
|---:|---:|---:|
|2|.7583920334|.2346648182|
|5|3.9389100603|.03525115353|
|20|19.0267571833|.001996155805|
|100|99.0487193541|.000077144446|

No direct t=0 transitions anywhere. Thus a spectrally protected mobile label band is possible within the same full finite physical Hilbert, rather than freezing all Bell characters or keeping a unique Laplacian vacuum. The spectator memory survives by construction, not demonstrated fault tolerance under general perturbations or actual spatially local dual gauge matter.

## 7. Replay and limitations

Standalone Node prop.js reconstructs actual PSL2(19)/57-cell faces from previous exact code, verifies four face generators' pair orbits, weighted integer label matrix and its squarefree characteristic polynomial modulo1009, computes all two-block spectra and analytic leakage/gap/transfer bounds, checks exact rational connected-low-band edge inequality at Δ100, builds sparse 380-state graph and checks all BB† entries, and computes three-factor product band. Frozen prop.json emitted by executed V8 verifier. The model uses finite CRT-local permitted Weyl displacements and supplied label interactions, with local-in-CRT but not yet original spatial locality. Physical 3+1D gauge theory, universal time law, autonomy of control selection, higher-band perturbative renormalization and a completed TOE are not claimed.
