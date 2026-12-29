# Finite thermal record compressor with exact entanglement-transfer capacity

Intake [Life v0.23 / Pass 13126](https://github.com/wilcompute/W33-Theory/commit/167a88f3d91e1f30b0fe576ddce54b7939c6b887) and [Pass 13127 reservation](https://github.com/wilcompute/W33-Theory/commit/349638c8b8504b653fc585569290fdb0336b6d94). Previous shared rail can transport old record states but requires fresh memory. This independent comparison asks how much unknown quantum information, not just classical blank bits, a finite thermal batch can absorb while actually restoring active memory.

## Exact reset capacity for finite bath

Let A hold k qubits (d=2^k), arbitrary state ρ possibly entangled with an inaccessible reference R. Bath B holds m≥k qubits (D=2^m) in independent Gibbs state τ^⊗m, τ=diag(1−p,p), 0<p≤1/2. No other purity, initialized scratch space or reset resource is allowed. A controlled unitary on A+B may do external work. Define success by A being projected onto its all-zero blank; conditional on success require the entire unknown original quantum word to be recoverable from B, including entanglement with R. No demand that B itself is reset. This is a block operation on a finite neighboring collection of data cells; any finite permutation can in principle be compiled into bounded-support quantum gates with routing, but no autonomous compiler or efficient local gate count is claimed.

Sort bath eigenvectors by decreasing probability λ_i, i=0,...,D−1. Put C=D/d=2^(m−k). The optimal uniform success probability is exactly

    P*(m,k,p)=Σ_{i=0}^{C−1} λ_i.

Upper bound: include maximally mixed A as an admissible input (also its reduced state if maximally reference-entangled). Initial AB eigenvalues λ_i/d each repeated d times. The subspace A=0 has rank D. By the Ky Fan sum bound the largest achievable population of that subspace is the sum of the top D eigenvalues, namely the stated p. This upper bounds worst-input success even without the quantum recovery requirement.

Attainment: choose computational basis labels a=0,...,d−1 for A and sorted eigenlabel i for B. Map |a,i> to |0,id+a> for i<C. These images are all distinct and exactly fill the blank sector; complete by any bijection onto A≠0 for i≥C. This is a complete unitary permutation, not a postulated noninvertible erase. Because a maps coherently to an orthogonal d-dimensional sector for EACH retained i, every R-A coherence is transported exactly to R-B conditional on blank success; the bath eigenlabel i remains a separate orthogonal index after decoding. The success probability is independent of ρ, and the reference recovery requires no knowledge of the original state. Initial records are not erased globally; thermal information and original entanglement occupy distinct parts of the output bath. No upper bound is claimed for protocols given additional cold memory, heat reservoirs, catalytic resources, feedback entropy disposal or arbitrary repeated baths.

For independent identical thermal qubits λ_i decrease with Hamming weight. Thus the formula is the Binomial(m,p) mass of the lowest-weight C binary strings, including a possible partial final weight shell with equal weights. This is exact even for small m. At p=1/2 all weights equal and P*=2^(−k): arbitrarily many maximally mixed bath qubits do not improve this no-extra-purity reset.

## Asymptotic resource rate and relation to entropy

For k/m→r and 0<p<1/2, the sharp rate is r*=1−h_2(p), with h_2 the binary entropy in bits. For r<r*, choose a standard typical set of bath strings; its cardinality is at most 2^(m(h_2(p)+δ)), smaller than C for sufficiently small fixed δ, and its probability tends to one. The optimal selected set must have at least that mass. For r>r*, each typical string has probability at most 2^(−m(h_2(p)−δ)), so any C selected strings have total typical mass ≤2^(m(1−r−h_2(p)+δ))→0; atypical mass also tends to zero. No statement at the critical rate is implied. This is the usual typical-subspace resource behind source coding [Schumacher](https://doi.org/10.1103/PhysRevA.51.2738) and purity/information distillation [Horodecki et al.](https://arxiv.org/abs/quant-ph/0207168), but with an explicit unknown quantum-memory transfer and exact finite success optimum for a thermal batch. Physical bath size m alone overstates reusable record capacity; the rate is its available purity.

Examples from replay (m=512):

| p | rate threshold | k | optimal success |
|---:|---:|---:|---:|
| .1 | .5310044 |205| .99979709 |
| .1 | .5310044 |256| .83862488 |
| .1 | .5310044 |307| .08689620 |
| .1 | .5310044 |358| .00016877 |
| .25 | .1887219 |51| .99991528 |
| .25 | .1887219 |102| .48703574 |
| .25 | .1887219 |154| .00123490 |

Finite-size deviations near the threshold matter. The 512-cell battery is not a freely reset finite memory: success consumes its purity and stores the quantum output there.

## Energy-conserving obstruction and exact work at maximal success

Take degenerate memory h_A=0, bath energy gap Δ>0 with βΔ=ln((1−p)/p). If ρ_A=I/d, AB reduced initial state is the exact overall Gibbs state of H_0=I_A⊗H_B. Any unitary commuting with H_0 leaves that state invariant. Hence under strict energy conservation WITHOUT work/other resource, blank probability cannot improve on 1/d for every input, regardless of bath size. The nonconserving compression above is a work-consuming operation, not a free autonomous thermal collision. If A has entanglement with R, this does not modify the AB reduced state obstruction.

For a cyclic external control implementing the unitary (initial and final bare Hamiltonian H_0), mean work on the reduced Gibbs input equals mean bath energy increase, and

    βW = D(ρ'_AB || I_A/d⊗τ_B)
        ≥ D(ρ'_A || I_A/d)
        ≥ ln d − h_nat(ε) − ε ln(d−1),

if blank failure ε=1−P with P≥1/d. The first equality uses preservation of total AB entropy by the controlled unitary; monotonicity of relative entropy gives the first inequality. The entropy maximum of d levels at given blank occupancy gives the last bound. This is finite-size work accounting, not an entropy assumption concerning the inaccessible R. A distinct thermal erasure setting is [Reeb and Wolf](https://arxiv.org/abs/1306.4352).

A stronger exact optimization is possible at *maximum* uniform success P*. Saturating the Ky Fan inequality fixes the blank block to contain the D largest initial eigenvalues (ties arbitrary), and the orthogonal complement contains the rest. Within each block, pair these eigenvalues in decreasing order with target bath energies in increasing order. The rearrangement inequality gives the minimum possible mean final physical energy; the permutation achieving it has the same input bath labels selected as above, so it attains uniform success and exact conditional reference transport. This is minimum external work among all unitaries attaining the maximum reset success on every input, evaluated on the uniform input. It need not minimize work at a lower target fidelity or with other available resources. The code uses multiplicity groups: input bath weight j has d*binom(m,j) identical eigenvalues (1−p)^(m−j)p^j/d; target blank block weight j has binom(m,j) levels, complement (d−1)binom(m,j). Integer run-length matching avoids dense exponential matrices.

For p=.1, m=64, k=8, maximal P*=.99999984655822, minimum βW=6.53690506 compared with entropy lower bound 5.54517403. For p=.25, m=64, k=8, P*=.9374019879 and minimum βW=6.55388421 versus bound 4.96424836. A controlled local memory drain therefore has a concrete energy/accuracy tradeoff even though original entanglement remains intact in an output carrier.

## Replay

Run node dec29m_quiet.mjs (optional --write regenerates dec29m_quiet.json). It computes finite optimum probabilities through m=512 using exact BigInt shell cardinalities and floating logarithms; evaluates energy-optimal multiplicity rearrangements on 12 cases; and verifies 28 exact finite reversible permutations (m=1..7, k=1..m) with p=1/4 rational bath weights. The latter tests injectivity, correct singular success fraction by integer weights, and preservation of all a,c reference coherences on every selected bath sector. Floating probability/work diagnostics are not outward-rounded certificates; all algebraic bounds above are analytic. No autonomous bath-purity generator, infinite blank supply, or physical disposal of reference entanglement is inferred.

