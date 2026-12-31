# Gauge protection is not photon protection: exact local recovery and an extensive residual-loop bound

Sources: [Knill–Laflamme](https://arxiv.org/abs/quant-ph/9604034), [gauge protection using single-body terms](https://doi.org/10.1103/PRXQuantum.2.040311), and [quantum error correction with gauge symmetries](https://doi.org/10.1038/s41534-023-00706-8), the latter explicitly adds separate phase-flip protection. Scoped repo commit search "contractible loop syndrome recovery" found no matches; this does not establish novelty.

## 1. Actual compact field is an exact dark subsystem of local syndrome repair

On a simple directed graph take compact U(1) integer fluxes E_l and physical Gauss sector GE=0 (or specified matter charge). The finite benchmark uses cyclic Z_q electric fluxes, q odd, shift X_l and centered representative E_l in {−(q−1)/2,...,(q−1)/2}; it is a discrete gauge comparator, not assumed identical to U(1) at finite q. A local Gauss penalty ΔΣ_v(1−P_(G_v=0)) gives any isolated ±1 link shift syndrome energy 2Δ, while vanishing identically on every physical state. Any supplied gauge-preserving Hamiltonian H commutes with each vertex syndrome. Its physical spectrum is completely unchanged by the penalty.

For a single isolated link error X_l^a (a=±1), syndrome has opposite charges at its two endpoints. Since the graph is simple, its endpoints and orientation identify the unique link error. Define local recovery jump

    L_(l,a)=sqrt(γ) X_l^(−a) P_(G_tail=a,G_head=−a).

The projector is on the two local vertex stars, and these jumps annihilate the entire physical sector. For a single error in otherwise physical states, exactly the right link jump is enabled. Since H preserves all G_v, the sector cannot drift into another syndrome before recovery. The waiting time is exactly Exp(γ), independent of the unknown physical state. On the whole physical sector every dissipator is identically zero: LρL†=L†Lρ=ρL†L=0. Thus every physical Hamiltonian transition and time-correlation, including any actual infrared transverse pole if H supports it, survives exactly in the absence of further errors. This is an exact dark-subsystem construction, not generation of a photon by syndrome measurements, nor a stochastic process that repairs arbitrarily dense syndromes with the same local rule.

For one error and finite latency, set H'=X_l^(−a) H X_l^a after identification with the physical sector. The ideal recovered state at time s is exp(−iHs)ψ; the actual is exp(−iH's)ψ. Duhamel gives vector norm difference ≤s ||H'−H||, hence squared overlap loss ≤s²||H'−H||². Averaging the exponential waiting time gives

    average infidelity ≤ min(1,2||H'−H||²/γ²).

At large γ the exact leading coefficient is 2 Var_ψ(H'−H)/γ² on a finite-dimensional system. For the actual compact electric Hamiltonian (unbounded rotor) H'−H=e(aE_l+1/2), because magnetic plaquette shifts commute with link shifts. This is the same operator work cost identified in packet w, and is unbounded in U(1); a uniform norm bound therefore needs a finite local energy cutoff, or state-dependent moment control. For centered cyclic finite q one uses the exact wrapped electric difference, not an unbounded approximation.

A neutral single-square Z_q physical rotor and an isolated erroneous sector are constructed explicitly, including compact magnetic shifts. The full two-sector Lindblad generator's physical block is exactly unitary to zero residual. For q=5,e=1,K=.8, physical first Bohr gap 2.12536 and ||H'−H||=1.5; these are finite model values, not photon masses. At γ=4,16,64, average latency infidelities .0960181,.00735472,.000462595; bounds .28125,.0175781,.00109863. The γ²-scaled loss tends to 1.89215=2Var(ΔH); numerical final 1.89479. Four q values and seven recovery rates verify the bound.

## 2. Fundamental logical ambiguity: two local corrections can produce a photon-sector excitation

Gauss-only codes protect against isolated shifts of known syndrome, but not all local errors. A local electric phase Z_l preserves Gauss and acts nontrivially on cycle flux n. Thus P Z_l P is generally nonscalar and violates the Knill–Laflamme condition for {I,Z_l}. Likewise if two shifts x,y have the same syndrome then P X_x† X_y P is a cycle shift. A single plaquette already admits two length-two errors with the same endpoint divergence and difference equal to its Wilson loop. This loop is a physical operator, not a gauge redundancy. Any correction of both cannot preserve arbitrary loop states.

The exact quantitative version uses independent link shifts: error 0 with probability 1−p, +1 or −1 each p/2. For odd q≥3 these are distinct. Let s=Gx mod q. For each syndrome, the conditional error channel on the physical sector is a mixture of distinct cycle shifts after a chosen syndrome section. These are trace-orthogonal logical unitaries: on full physical cycle basis Z_q^(E−V+1), a nonzero translation has trace zero. For maximally entangled input of the whole physical sector, the maximum entanglement fidelity over arbitrary recovery is exactly

    F_opt = Σ_s max_(x:Gx=s) Prob(x).

Proof: for a conditional recovery with Kraus R_a, its fidelity on each shift is d^−2 Σ_a |Tr(R_a U_x)|². Orthogonality of the U_x and Bessel's inequality bound the sum of these fidelities over the distinct errors by d^−1 Σ_a Tr(R_a†R_a)=1. Multiplying by the largest probability gives the upper bound, attained by inversion of the most likely shift. Syndrome sectors are orthogonal, so no joint operation can improve the sum. This establishes an optimal quantum recovery result, not merely a classical decoding heuristic.

For p<2/3 the most probable error in each syndrome is a minimum-Hamming-weight error. On a square, among the twelve weight-two configurations with both nonzero entries of the same sign in a consistent cycle orientation, each is paired with the complementary opposite-sign choice. This creates six ties; each contributes one uncorrectable weight-two term (p/2)^2(1−p)^2. No lower-weight error is ambiguous, so

    1−F_opt = (3/2)p² + O(p³).

For q=3 the full exact polynomial is (3/2)p²+p³−(3/2)p⁴, from weight residual counts 6,32,16. For q≥5 the leading coefficient is unchanged. On two adjoining squares the coefficient is 3; on a simple six- or eight-cycle it first appears at weight three or four, respectively. Nine cycle and three strip censuses explicitly enumerate every ±1/zero shift. At p=.01 q3 square loss .000150985, strip .00030196154. Perfect final Gauss does not eliminate these actual Wilson-loop errors.

## 3. Volume-extensive lower bound even with an optimal decoder and an oracle

Take M edge-disjoint elementary squares in a larger connected lattice. Give the decoder an oracle revealing every error outside these squares and each square's individual syndrome separately, which is strictly at least as much information as the actual total syndrome. Conditioned on these data, unknown error shifts factor independently across squares. Their ambiguous cycle shifts are independent: a nontrivial sum cannot vanish because their edge supports are disjoint. They are therefore trace-orthogonal logical translations on the full physical flux Hilbert space. The same maximum-probability recovery proof applies to the product conditional distribution, and averaging gives

    F_opt(full gauge sector) ≤ [F_opt(single square)]^M
       ≤ [1−(3/2)p²(1−p)²]^M.

The last inequality only uses the six equal-weight ambiguous pairs and holds for 0≤p<2/3. This is a volume-scaling bound for entanglement fidelity of the *entire* physical Hilbert space, not a proof of failure of all local observables or of loss of an IR pole. For instance independent discrete correction intervals with p≈κδt leave a leading local loop error rate proportional to κ²δt. At fixed error and correction rate the local residual is nonzero. Whether these logical loop faults give finite photon linewidth, diffusion, or can be further protected depends on actual dynamics and additional redundancy. Measuring and removing all local loop shifts in the same Gauss-only encoding would remove legitimate gauge excitations.

## 4. What is genuinely achieved and what remains open

There are exactly gapped isolated Gauss defects (penalty 2Δ), exact local repair hazard γ, a dark physical sector retaining its entire coherent response, and a quantitative latency tradeoff linked to local electromagnetic work. The first unavoidable neutral ambiguity occurs at two errors on a square, with an extensive global fidelity cost under iid shifts even for optimal recovery. The general theorem separates correction of violations of a conservation law from protection of the physical propagating information that obeys that law.

No actual 3+1 gapless compact photon or tensor mode is derived: the finite demonstration uses discrete compact gauge links and has finite Bohr gaps. Dark-sector inheritance is conditional on the underlying model's coherent spectrum. Further work requires an independent encoding layer or low-energy protected observable algebra beyond Gauss alone, with an actual scaling of its residual neutral noise relative to IR frequencies. An exact gauge penalty and perfect syndrome are not sufficient.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
