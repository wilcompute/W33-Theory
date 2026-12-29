# Energy-reference cost of accessing an entangled record clock

Intake [Life v0.30](https://github.com/wilcompute/W33-Theory/commit/1bc7e9d169c4d78d052de526e06895aef7e339c6), which makes the path waiting statistic physically operational with growing independent copy counts, and [the entangled local-access obstruction](https://github.com/wilcompute/W33-Theory/commit/12955c4eba92068f364c1dc9433e1cec6f8c6ffc): an m-qubit GHZ phase has a global fidelity rate m²/4 but every proper local marginal is phase-blind. Rather than reinterpret all entanglement as free clock resolution, construct an accessible pointer with an explicitly energy-preserving finite reference battery, and prove a protocol-independent variance lower bound for energy-invariant readout.

## Physical assumptions and phase resource

The m record qubits have levels 0 and Δ>0 and supplied state

    |ψ_u>=(|0^m>+exp(i m u)|1^m>)/sqrt(2).

Global unrestricted quantum Fisher information for the parameter u is m² (four times the infinitesimal squared-fidelity loss convention in the prior work). The parameter is local phase u imparted once per qubit; this is a local-estimation result, not an unambiguous global phase or proper-time readout. Energy-degenerate record implementations instead do not have this same energy superselection restriction. Here any apparatus operations are assumed to preserve total bare energy or, for the measurement upper bound, all POVM effects commute with total energy. The battery is independent of the unknown record parameter and has finite nondegenerate ladder levels Δ n. Any other coherent reference used by an apparatus must be counted as part of the supplied resource. General context is [quantum reference frames](https://arxiv.org/abs/quant-ph/0610030) and [Braunstein-Caves Fisher information](https://doi.org/10.1103/PhysRevLett.72.3439).

## Exact finite energy-preserving extraction into one degenerate qubit

Give a degenerate pointer C two states, initially blank. Copy the first record bit to C by a controlled NOT (leaving the energy-carrying bit unchanged). Then visit each of the m qubits in turn with C and battery, applying the local exact transposition

    |C=1, q=1, n> <-> |C=1, q=0, n+1>

for all allowed n, identity on other states including unpaired endpoints. Every pair of basis vectors in these disjoint swaps has equal total energy. Thus the gate is an exact energy-commuting finite permutation. The ordered controlled circuit can use a mobile battery and pointer meeting one record at a time, but encounter order and control are supplied; no autonomous protocol or superluminal spatial access is implied.

If initial battery |η> is supported on n≤N−1−m in an N-level ladder, all m shifts exist. At completion all original data qubits are blank and C-battery is exactly

    (|0>|η> + exp(i m u)|1>S^m|η>)/sqrt(2),

where S is upward level shift. Define γ=<η|S^m|η>. Tracing battery gives local C equatorial Bloch radius |γ| with azimuth m u plus a known offset. Its Fisher information is exactly m²|γ|²; a suitable local measurement at the estimated phase attains it and is energy-invariant because C is degenerate. The inaccessible GHZ phase has now become a physical conditional/reference-supported observable. It did not arise from the proper marginals alone.

For fixed finite N, max |γ| over all safe-support normalized pure batteries is exactly cos(π/(L+1)), with L=floor((N−1)/m). Proof: compress step-m shift to the safe subspace of N−m consecutive levels. It splits into nilpotent unilateral shifts along residue chains, of maximal length L. Multiplying each chain by a diagonal phase conjugates the shift to any common phase multiple. The largest eigenvalue of its Hermitian part is the largest cosine eigenvalue cos(π/(L+1)) of the path with off-diagonal 1/2; this is exactly the numerical radius, attained by sine amplitudes sqrt(2/(L+1)) sin(π(j+1)/(L+1)) on a longest chain. Hence this particular local extraction has sharp Fisher fraction cos²(π/(L+1)). For near-unit fraction 1−ε and small ε it needs ladder support N of order m/sqrt(ε), rather than a free enhancement by entanglement.

The final global C-battery state is pure. Its entanglement entropy is h_nat((1+|γ|)/2), giving an exact tradeoff with local Fisher fraction r=|γ|². A battery number state yields γ=0: one ebit of pointer-battery entanglement but NO local phase information. A high-coherence battery yields a better local clock and less residual entanglement. The battery marginal is half initial pure state plus half shifted state. Its trace distance from its initial state is exactly (1/2)sqrt(1−|γ|²), while its mean energy increases by mΔ/2 regardless of the overlap. A broad battery can LOOK close to unchanged while absorbing extensive energy; this is not exact catalysis or a cost-free repeated clock reset.

## Protocol-independent energy-invariant readout bound

Permit even a global measurement on all GHZ and battery registers, so this is an upper bound for local protocols satisfying the same energy restriction. Write τ_{n,n'} for the initial battery density matrix in number basis and p_n=τ_{nn}. Effects commuting with total energy see exactly the total-energy dephased joint state. In energy sector e (units Δ), only two record-battery basis vectors are relevant: |0^m,e> and |1^m,e−m>. Its unnormalized matrix is

    (1/2) [[p_e, τ_{e,e−m} exp(−imu)],
           [conjugate, p_{e−m}]].

Missing ladder levels mean zero. The block probabilities (p_e+p_{e−m})/2 are parameter-independent. The normalized two-level block has transverse Bloch radius 2|τ_{e,e−m}|/(p_e+p_{e−m}), rotating at rate m. Add block QFI weighted by their probabilities to obtain the exact energy-invariant accessible QFI

    J_inv = 2m² Σ_e |τ_{e,e−m}|²/(p_e+p_{e−m}).

Zero denominators contribute zero. Because an optimal single-parameter local measurement can be chosen within each energy block, this is the attainable global energy-invariant local Fisher information, not just a lower estimate. An incoherent battery has J_inv=0 for every distribution, even if energy variance is large. Pure batteries saturate positivity |τ_ab|²≤p_a p_b; variance alone is necessary, not sufficient.

A sharp scaling consequence uses a classical independent Bernoulli B for GHZ energy branch and N for the battery energy distribution p_n, total E=mB+N. By positivity,

    J_inv/m² ≤ Σ_e 2 p_e p_{e−m}/(p_e+p_{e−m})
              = 4 E[Var(B|E)].

The optimal mean-square estimator from E performs at least as well as the best affine estimator. Var(B)=1/4, Cov(B,E)=m/4, Var(E)=Var(N)+m²/4, so

    J_inv/m² ≤ Var(N)/(Var(N)+m²/4).

Therefore accessing fraction 1−ε of global GHZ clock Fisher information by ANY energy-invariant measurement in this model requires

    Var(H_battery) ≥ (mΔ)²(1−ε)/(4ε).

This is a finite energy reference requirement not captured by merely counting record qubits or giving the apparatus a large mean energy. Broad approximately Gaussian pure batteries nearly attain the upper bound in the high-precision regime (numerical check below). Conversely the resource bound does not prove all supplied batteries yield that Fisher information, nor that energy symmetry applies to the Gaussian shape pointer in Life without further physical hypotheses.

## Replay

Run node dec29o_quiet.mjs (optional --write regenerates dec29o_quiet.json). It checks 24 finite layouts for m=1..8: all safe initial battery numbers and both GHZ branches of the sequential decode, exact energy conservation and bijectivity of each local controlled ladder transposition. It evaluates the analytic sine-wave optimal overlap for m=2,8,32 and half-dozen finite dimensions, 100 seeded random mixed-coherence probability tests of the variance bound, and broad truncated pure-Gaussian batteries. For m=32,N=1025, L=32, local Fisher fraction .9909643486; joint energy-invariant .9916772064 and variance bound .9930226677. For m=64 and Gaussian standard deviation 4m in ladder levels, observed joint fraction .9846130279 versus variance upper bound .9846153846. Complete ordinary-precision results archived; the formulas and inequalities are analytic.

This adds a quantified resource requirement to the previous local-access obstruction rather than claiming that all GHZ record enhancement is operational. It is distinct from the independent-copy path waiting law in Life and supplies neither nonlinear gravity nor an autonomous record-clock schedule.

