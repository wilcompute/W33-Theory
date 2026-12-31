# Dynamic neutral-loop protection by an independent encoding layer

Packet x showed that even perfect Gauss correction leaves physical Wilson errors at quadratic order. Here we add independent redundancy that can correct such errors without cancelling the intended electromagnetic Wilson dynamics, and calculate the resulting finite-coupling coherent line width. Primary context: [error-transparent evolution](https://doi.org/10.1088/1367-2630/15/5/053002), [continuous subsystem correction](https://arxiv.org/abs/0806.3145), and [experimental continuous repetition correction](https://doi.org/10.1038/s41467-022-29906-0). Repo-scoped commit search "error transparent compact gauge photon recovery linewidth" found no results; this is not proof of absence.

## 1. Exact local transparent compact dynamics

For a cyclic q-state compact flux n (odd q), encode |n>→|n,n,n>. This is independent redundancy, not the Gauss constraint. It corrects physical shift faults on any one copy, but not physical phase errors. Define syndromes s=(x_1−x_0,x_2−x_0)∈Z_q² and choose a minimum-Hamming-weight representative r(s) of that syndrome (ties broken deterministically, as specified in the executable). Every physical triple uniquely factors as x=n(1,1,1)+r(s). Denote the basis identification by W. The logical flux Hamiltonian H and recovery are implemented as

    H_ET = W (H⊗I_s) W†,
    L_s = sqrt(γ) W(I⊗|0><s|)W†, s≠0.

For a single compact plaquette take H=(eN/2)n_centered²−K(X+X†)/2. The logical electric term evaluates the decoded n; logical magnetic X is physically X⊗X⊗X. Recovery commutes exactly with all logical Hamiltonian terms and observables via this tensor factorization, even while a fault is waiting to be corrected. This is stronger than the latency-limited Gauss recovery of packet x.

The same block construction can encode every local original link of any finite Z_q gauge Hamiltonian, with logical Gauss checks and every original link/plaquette term replaced by its block-local logical version; original finite support expands by a factor of three, not by lattice size. A one-link logical shift may still violate Gauss and require the separate layer of packet x. For the numerical instance we instead encode one independent plaquette-cycle flux directly, to test the neutral Wilson errors that Gauss cannot detect. This a supplied controllable code architecture, not a microscopic derivation of those multi-copy interactions or a solution of the constraints among 3D plaquette coordinates.

## 2. Exact continuous open-system dynamics and finite-time upper bound

Let each copy suffer Markov shift faults ±1 at rate κ/2 each. In W coordinates each fault maps (n,s)→(n+d(s,j,a),s'), independently of n. Starting from zero syndrome the density matrix remains block diagonal in s, so the exact master equation on q² syndrome blocks of q×q logical matrices needs only q⁴ entries, despite physical q³ Hilbert dimension. Each fault superoperator transports the source block through X^d, and each recovery returns the same logical block to syndrome zero with rate γ. In the no-fault limit the decoded physical spectrum and every gauge observable are exactly unchanged; the recovery rate and penalty do not appear in H.

A first fault from s=0 has d=0 exactly. A syndrome excursion can change the logical state only if at least two physical faults occur before a reset. The total fault hazard is 3κ and, in a nonzero syndrome, reset hazard is γ. Thus the chance of another fault before the next reset is 3κ/(γ+3κ). Expected number of excursions initiated by time T is at most 3κT; a union bound gives

    Prob(any logical fault by T) ≤ min(1,9κ² T/(γ+3κ)).

This bound is independent of H and unknown logical state. It follows by trajectory coupling, not perturbation theory. All trajectories without logical shifts have exactly the ideal logical unitary at every instant, even before syndrome reset. With M encoded blocks the diamond distance of the decoded channel from ideal is at most 2 min(1,9Mκ² T/(γ+3κ)). (The environment record is traced, and the bound assumes ideal engineered recovery and independent specified Poisson shifts.) Thus exact formal protection of any preexisting propagating mode becomes a concrete arbitrarily accurate finite-time statement at finite coupling. This is a whole-region upper bound, not a local noise threshold or scale-independent infrared result.

## 3. Exact second-order logical generator and line width

For small κ/γ at fixed positive γ, enumerate pairs of faults beginning at s=0; each ordered pair carries (κ/2)² and mean intervening excursion lifetime 1/γ. Let c_d be one quarter the number of ordered pairs whose net decoded logical shift is d; d=0 is harmless. With the chosen translation-invariant syndrome section for q=3, c=(4,2.5,2.5). The slow eigenvalue perturbation around an isolated Bohr eigenoperator O of -i[H,·] is

    δλ = (κ²/γ) Σ_d c_d <O,(Ad(X^d)−I)O>_HS + O(κ³),

with O normalized in Hilbert-Schmidt norm, and the remainder at fixed H,γ for an isolated eigenvalue. To see the coefficient, project the unperturbed syndrome-reset generator onto the s=0 stationary syndrome space via the sum of all blocks. A first fault is a pure syndrome displacement, with no logical action. On the zero-sum syndrome complement its resolvent at that Bohr frequency is exactly 1/γ, since logical H is the same on every syndrome sector. The second fault can return a nontrivial logical shift; the first-order shift vanishes and the projected second-order term is precisely the pair sum above. For degenerate Bohr frequencies the corresponding perturbation matrix must be diagonalized, not evaluated on an arbitrary O.

The real damping coefficient is nonnegative because each Ad(X) is unitary under the Hilbert-Schmidt inner product. At q3 the effective leading logical symmetric shift hazard is 5κ²/γ. For the number-Fourier characteristic without H, its width is 7.5κ²/γ. The exact tilted syndrome matrix is also computed for q=3,5,7 and multiple κ,γ, confirming the pair coefficient. This is an asymptotic statement, not an exact replacement of syndrome dynamics by a memoryless logical channel for finite κ.

The actual compact electric-plus-magnetic rotor uses q3,N4,e1,K=.8. Its electric probe n_centered couples ground to an excited Bohr line at ω=2.5797958971 with nonzero squared matrix element .09175171; the selected line is isolated. The encoded Liouvillian eigenvalue continuously attached to this line has the same limiting frequency, hence a nonzero limiting response residue for a ground-prepared electric correlation; small κ preserves that residue by continuity. Note this is a decay pole of a prepared response, not necessarily a zero-temperature steady-state spectrum under ongoing stochastic shifts, which eventually heat the finite model. The calculated width coefficient is 6.135310363 κ²/γ. In the unencoded comparator neutral shifts ±1 directly act at κ/2.

At κ=.003, γ=1 the encoded width is 5.43032e−5, predicted leading 5.52178e−5, and bare width .00368119. At γ=16 the encoded width is 3.44706e−6 versus predicted 3.45111e−6, while bare width stays .00368119: a suppression factor above 1067. The frequency at γ=16 is 2.57979589702 versus ideal 2.57979589711. The executable calculates all 81 syndrome-resolved Liouvillian eigenvalues, tests twelve pairs of rates, and tests 36 Fourier-characteristic rate pairs across three odd q.

## 4. Infrared implication and limits

Adding physical redundancy can suppress neutral Wilson errors without erasing the Wilson Hamiltonian itself; the distinction is explicit at the operator level and dynamically quantified. This directly addresses the ambiguity of Gauss-only correction. For a supplied mode frequency ω, the conservative finite-time estimate over one oscillation requires 9M κ² (2π/ω)/(γ+3κ)≪1. A fixed correction resource does not thereby certify arbitrarily small ω; a volume-uniform IR pole needs additional information about local mode matrix elements, spatially local fault propagation or growing protection. The finite numerical linewidth reduction is not evidence of a gapless continuum photon. Genuine compact U(1) link dynamics, matter coupling, protection against phase errors, finite-control cost and a physical bath realizing the ideal jumps remain separate tasks. No TOE claim follows.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
