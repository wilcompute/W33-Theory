# Autonomous bounded-degree paired geometry preparation: mobile finite work counter and exact colour-sector transport

## Relation to the shared research

Baseline master ce5573c4f1260c6a9de4fc894ca7828d599337a2, parallel Pass13133 and Pass13134 reviewed. Pass13133's record-cone results retain small grid anisotropy; its two guesses about excess mode density were refuted. Pass13134's waves on copied order follow the supplied copied causal cone while a substrate cutoff in the Yukawa loop retains finite anisotropy; copying diaries improve order reconstruction but not full dynamics. This construction is independent of copying and does not imply Lorentz invariance. Earlier [centre preparation](https://github.com/wilcompute/W33-Theory/blob/eceb1691994a9d49cf6250bc62d9152729e9c1a4/analysis/rocky_toe_replays/relational_exchange_foundations_20261229/centre.md) had all-to-all symmetric-component penalties, a Young/Laguerre ladder, and an externally swept chemical bias. It achieved high fidelity but supplied the schedule. Repository targeted search for "determinant prefix pair creator" found only previous claims table/claims JSON, not this construction; no exhaustive historic audit.

The new result is a **time-independent translation-invariant bounded-degree parent on a cycle**, with an internal finite work counter supplying the requisite birth amplitudes. Standard ingredients: [Christandl et al., perfect state transfer in quantum spin networks](https://arxiv.org/abs/quant-ph/0309131) and [Caputo-Liggett-Richthammer's Aldous spectral-gap theorem](https://arxiv.org/abs/0906.1238). The exact mobile-head determinant pairing application and finite-penalty bound are project-specific. We do not claim to invent SU(2) state-transfer chains.

## 1. Microscopic rule, no externally varied bias

Take an oriented cycle of n=N+1 sites. Each site contains two conjugate colour registers, either empty or both occupied in C^N⊗C^N*. There is exactly one mobile head occupying an empty site, with counter m=0..N. Initialise all colours empty and the head at m=0. Its location can be a chosen basis point or a uniform coherent superposition; the Hamiltonian never selects a distinguished vertex. No-head vacuum is a different conserved sector.

Use a constant nearest-neighbour colour penalty:
    H0 = J Σ_neighbor i,j n_i n_j (2I+S^A_ij+S^B_ij),
where S swaps same-layer occupied colours. Each layer term I+S is nonnegative. The genuine on-site Bell-pair creation state is Φ=N^(-1/2)Σ_a |a,a*>. An oriented nearest-neighbour creator acts on current empty head site h and its next empty no-head site, creating Φ at h while moving head to h+1 and incrementing m. Its matrix element is -g(m+1)/N; include its Hermitian conjugate. No transition forward at m=N. No external pulses, scheduling or chemical ramp. The same operator occurs on every oriented edge; the m+1 amplitude can be realised as a product of two synchronized truncated bosonic creation operators (sqrt(m+1) times sqrt(m+1)) on the head, with transition at cutoff N disabled. This is a possible algebraic implementation, not a derivation of a physical mobile-head Hamiltonian from bare matter. The internal labels and normalized coupling are supplied.

Let the head carry remaining work N-m, and an occupied pair cost one unit of bare energy; H_work=ε(Σ n_i+Σ head_i(N-m_i)) commutes with both creator and swap penalties, even outside the reached sector. Every capture transfers one work unit to a pair; inverse refunds one. The initial head/work inventory Nε is explicitly prepared, and cannot create energy from a wholly blank state. Internal counter modes are degenerate labels apart from the stipulated work energy. No fresh resource supply.

## 2. Exact connected prefix and invariant colour spaces

For initial anchor a, accessible occupied patterns are precisely the m consecutive sites a,a+1,...,a+m-1 modulo n, with head h=a+m. Creator and adjoint preserve a=h-m mod n. Simultaneous translations permute these sectors; no hidden position-dependent coupling or time-dependent gate. The occupied graph has exactly m-1 nearest-neighbour edges and is a path, including at m=N since one vacancy remains. The head position/counter enforce the single reversible front, and N itself is a supplied finite register cutoff.

For every m, joint diagonal SU(N) colour symmetry is exact. Under vectorization, its invariant subspace equals the permutation algebra on (C^N)^⊗m. Since m≤N, permutations are independent. Thus the entire reachable colour symmetry sector has dimension Σ_{m=0}^N m!, not merely a compressed column-only ansatz. In N=6 this is 874 (per anchor). Basis e_π = vec(S_π)/N^(m/2) has Gram G_{πσ}=N^(cycles(π^-1σ)-m). The exact penalty uses left and right adjacent transpositions plus diagonal 2J(m-1); appending normalized Φ is e_π→e_(π⊕fixed). Its reverse deletes the last slot of π with coefficient 1 if that slot is fixed and 1/N otherwise (partial trace of the permutation). This yields an exact sparse generator of the entire SU(N)-invariant sector. No postselection or projected simulation used in the finite-J tests.

## 3. First-order perfect transfer of every size

Each m-level zero-penalty subspace consists of the antisymmetrized determinants in both colour layers, uniquely paired into the singlet |D_m>=vec(P_col,m)/sqrt(C(N,m)), where P_col,m=(1/m!)Σ sign(π)S_π. Adjacent swaps generate the whole permutation group on the connected prefix, so no other zero state survives. Its exact normalized creation overlap:
    <D_(m+1)| (|D_m>⊗Φ) = sqrt[C(N,m+1)/(N C(N,m))]
                            = sqrt[(N-m)/(N(m+1))].
The head multiplier (m+1)/N then gives effective offdiagonal
    <D_(m+1)| H_proj |D_m> = -g sqrt[(m+1)(N-m)] / N^(3/2).
This is exactly a spin-N/2 S_x rotation with frequency 2g/N^(3/2). Therefore all N pairs are prepared with unit probability in the infinitely strong constraint limit at
    T = π N^(3/2)/(2g),
without ever choosing a chemical coexistence or its avoided crossing. The phase is i^N, independent of anchor. At m=N, the determinant pair occupies every site except the unique mobile head vacancy. With uniform coherent initial anchor this produces the uniform coherent relational centre record (including the head). The phase under cyclic changes of occupied slot convention squares between layers; no frustrated sign. If the head is discarded its orthogonal location dephases the vacancy, so coherence is physical only with head retained or coherently uncomputed. The completed state can be identified by the internal m=N flag, but not held permanently by this reversible Hamiltonian: the ideal ladder returns to blank after 2T. No autonomous asymptotic relaxation into geometry is claimed.

## 4. Polynomial rigorous finite-penalty fidelity bound

Let P project onto all column-pair ladder states and Q=I-P. H0 is positive on Q. By the Aldous theorem, the sign-twisted adjacent swap penalty Σ(I+S) is an interchange Laplacian with path gap λ_m=2−2cos(π/m). More explicitly, twist the symmetric group representation by its sign: I+S becomes I−(sign·S). The regular representation includes all irreducibles, so the same lower bound applies in every nontrivial sign-twisted irrep. On the diagonal SU(N)-invariant vectorization sector each block has matching permutation irrep λ on left and right; a noncolumn block has both sign-twisted irreps nontrivial, so the energy is ≥2Jλ_m. In the sign⊗standard irrep at m=N both low modes attain λ_N; therefore the exact restricted positive gap is
    Δ=2J(2−2cos(π/N)).
A conservative global bound Δ'=Jλ_N is also valid on the whole reached physical prefix sector. The numerical verifier uses the conservative bound for its reported fidelity intervals.

Let V be the creator plus adjoint, v=||V||≤2g on the reached sector (one isometric append and reverse per occupancy step, amplitude ≤g). Since initial ψ0 belongs to ker H0, the fixed Hamiltonian conserves ||Hψ(t)||=||Vψ0||≤v. Then
    Δ ||Qψ(t)|| ≤ ||H0ψ(t)|| ≤ ||Hψ(t)||+||Vψ(t)|| ≤ 2v.
No adiabatic assumption, perturbative asymptotic expansion or rapidly growing combinatorial prefactor. Projecting Schrödinger's equation onto P and using Duhamel,
    ||Pψ(t)-e^(-itPVP)ψ0|| ≤ 2v² t/Δ.
Thus total state norm error ≤2v(1+vt)/Δ. At T, infidelity ≤ min(1,[2v(1+vT)/Δ]^2). Sufficient J/g=O(N^(7/2)/sqrt(target infidelity)), polynomial at the exactly specified transfer time. The fixed J/g thermodynamic limit is not controlled and is a distinct open problem; increasing J with size is a supplied scale hierarchy, not a derivation of naturally efficient physical matter. The local interaction range and degree remain bounded, local Hilbert dimension and the head work/counter grow with N.

## 5. Executed microscopic tests

The standalone Node verifier uses exact permutation-vector Gram construction and Cholesky orthonormalisation; for N=2..5 diagonalizes the full symmetry sector (4,10,34,154 states) at five couplings J/g=2,10,50,200,1000. All 20 eigensystems residual ≤1.38e-11, Gram Hermiticity defects ≤3.22e-15, column-projection defects ≤1.02e-14, kernel/rank and conservative penalty gap checks pass. Measured positive penalty gaps in units J are 4,2,1.17157287525,.76393202250, exactly double the Aldous path gaps. All 3306 forward/reverse anchor/work guard checks pass.

For actual N=6, propagate the entire 874-dimensional symmetry sector with sparse Chebyshev expansion in the nonorthogonal permutation basis. Spectral enclosure H∈[-2g,4(N−1)J+2g]; set g=1, center 2(N−1)J, radius R=center+2. For x=RT truncate Bessel expansion at K=ceil(x+25 x^(1/3)+100). Cauchy contour radius e^a, a=acosh(K/x), gives coefficient bound |J_k(x)|≤exp(x sinh(a)-ka), hence omitted tail ≤2exp(x sinh(a)-(K+1)a)/(1-e^-a). Coefficients computed by backward recurrence with normalization J_0+2Σ_even>0 J_k=1. Exact formula tail bound and finite precision checks are separate; no interval floating-point enclosure claimed. Sparse method agrees with independent dense N=3,4,5 results within 7.5e-14. All three N6 norm residuals <6.3e-14.

Actual untruncated colour sector N6, gT=23.0858969429:
 J/g   endpoint fidelity       probability outside column subspace
 10    .9741188007641717        .0000531243456027
 50    .9989447653874568        .0000000870411968
 200   .9999339980133577        .0000000003403791
N5, gT=17.5620368276: J/g=50 .9994071070272609; J/g=200 .9999629275199613; J/g=1000 .9999985170581828. Finite propagation at predicted projected transfer time, no optimized time or chemical bias. The numerical high fidelity improves with J, but the conservative analytic bound does not imply all these numerical digits at those J values.

## Conclusion and next test

A single retained finite work counter plus local antecedent guard removes BOTH the old all-to-all parent and its externally timed bias ramp. The exact reachable state graph resolves colour permutations, and its strong-penalty column subspace is a perfect-transfer SU(2) ladder. The primitive remains designed: direction on a cycle, paired colour occupancy, local head/counter, bosonic edge amplitude and finite prepared energy are all supplied. Most interesting next experiment: eliminate the supplied single head by deriving the coherent anchor and finite work counter as a ground-sector relational record of local matter exchange, with stable finite coupling as N grows. Also derive an autonomous retention/latching mechanism that preserves phase without an externally timed stop, or prove a closed-system recurrence obstruction under finite resources.

Replay: node prep.mjs (or the supplied dec29t_prep.mjs name); all bodies executed in V8; frozen JSON included. No hardware or full repository CI claim.

## 6. A Pascal retention obstruction (exact projected dynamics)

The same SU(2) rotation makes the endpoint probability at arbitrary time F_N(t)=sin^(2N)(gt/N^(3/2)). The average over a full projected cycle is exactly C(2N,N)/4^N, the central Pascal coefficient divided by its row sum, asymptotic 1/sqrt(πN). Thus an independently untimed read cannot in general exploit the high-quality transient: perfect formation is not persistent geometry. The halfwidth around each maximum in units of the time-to-peak T for F≥.99 is (2/π) arccos(.99^(1/(2N))) ~ 2sqrt(-ln .99)/(π sqrt(N)). At N6 the mean success is .2255859375 and the fractional halfwidth .0260516; at N1000 the mean is .0178390 and halfwidth .00201823. The verifier checks the exact average against 8192 equally spaced phase samples at each of ten N through 1000. This connects the same positive local preparation to an ordinary Pascal central binomial observable, not numerical matching. More generally any finite-dimensional time-independent unitary with an invariant absorbing subspace cannot carry an orthogonal initial state into it: invariance of that subspace under the Hermitian generator also makes its orthogonal complement invariant. An endpoint latch must therefore retain additional information, be an approximate long-lived sector with a return path, or involve supplied measurement/control; no truly absorbing finite unitary geometry follows from the transfer construction.
