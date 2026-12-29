# Replica-dilation dynamics: a controlled quantum route to a conditional Kasner sector

This is a dynamical extension of the preceding oriented Gaussian record work at master 14b83e96, specifically analysis/rocky_toe_replays/oriented_record_momentum_coupling_20261229/gaussian_momentum.md. It goes beyond the paired *expectation* and solves a supplied commuting diagonal replica Hamiltonian. The standard Gaussian symplectic framework is Ohsawa and Leok, https://arxiv.org/abs/1302.1139; see also https://arxiv.org/abs/1504.03963. The new calculation here is finite-copy evolution, signed kinetic constraint concentration, and a calibrated ruler-moment breakdown in this record model.

## Exact finite quantum evolution

Let each of M independently prepared records be a product of three normalized chirped one-coordinate Gaussian states ψ_i(x) proportional to exp[-(A_i+iB_i)x²/2], with A_i>0. Define b_i=B_i/A_i, m_i=b_i/4 (the diagonal entries of PA in the prior Berry chart), and D_i=-i(x_i∂_i+1/2). All three D_i commute strongly; on the two half-lines they are unitarily equivalent to -i∂_y with y=log|x_i|. Put C=I-11ᵀ/2 and choose the symmetric replica Hamiltonian
H_M = [1/(2(M−1))] Σ_(a<b) D_aᵀ C D_b.
It is self-adjoint as a real multiplication polynomial in the common Fourier representation. This is the diagonal truncation of the previous paired momentric kinetic form, with an extensive normalization chosen to match its energy density. It is not claimed to be a dynamically invariant truncation of the full off-diagonal momentric operator, or a geometrically local microscopic physical law. For finite M this is a complete graph in replica index.

The characteristic function of each initial dilation observable is
χ_i(s)=〈ψ_i|exp(−isD_i)|ψ_i〉=(cosh s−i b_i sinh s)^(-1/2).
The branch is continuous at zero. Directly, exp(−isD)ψ(x)=exp(−s/2)ψ(exp(−s)x), so Gaussian integration proves this identity; differentiation gives μ_i=−b_i/2 and Σ_ii=(1+b_i²)/2. All moments are finite. The spectral vector p of one replica has independent components under the product preparation.

All terms of H_M commute. Terms within spectators cancel in their partial trace. With n=M−1 and ̄p the empirical mean of n independent spectator spectral vectors, the reduced state of record 1 is exactly
ρ_1(t)=E_̄p |ψ_u〉〈ψ_u|,  ψ_u=exp[−i D·u]ψ,  u=t C ̄p/2.
This is an exact quantum reduced state, not a stochastic postulate. Its conditional records remain Gaussian; its unconditional mixture generally does not. Replacing the sample mean by μ gives the pure mean-field record ψ_(u0), u0=t C μ/2.

## Exact convergence theorem, finite-copy entanglement

With squared fidelity to that pure target F=〈ψ_u0|ρ_1|ψ_u0〉,
F=E |χ(t C(̄p−μ)/2)|².
Its purity is E |χ(t C(̄p−̄p')/2)|² where the two empirical means are independent. The product characteristic satisfies |χ(v)|²=∏_i [1+(1+b_i²)sinh²v_i]^(-1/2).

Writing |χ(v)|² as E cos[v·(p−p')], and applying 1−cos x≤x²/2 gives the all-time bounds:
1−F ≤ t² Tr(CΣ CΣ)/(4n),
1−Tr ρ_1² ≤ t² Tr(CΣ CΣ)/(2n).
For every t≠0 and finite n the empirical means have continuous nondegenerate density, and the overlap is strictly below one away from zero. Hence the first replica is strictly entangled with the other records (the joint state is pure). The entire Gaussian product approximation is not exactly invariant. By the fourth-order Taylor remainder for cosine and finite fourth moments of the empirical mean, these bounds are asymptotically sharp: n(1−F)→ t² Tr(CΣ CΣ)/4 and n(1−purity)→ t² Tr(CΣ CΣ)/2. Trace distance to the pure mean-field target is at most sqrt(1−F); fixed-time convergence follows without a bounded-operator assumption. A single-record mean-field approximation is supported by the exact quantum model, while all-copy closeness and large-time convergence are not established.

## Signed constraint and the conditional Kasner solution

The limiting energy density is E H_M/M = μᵀCμ/4 = mᵀCm, the previous diagonal DeWitt kinetic expression. In the earlier Berry coordinates, the canonical variables are ln A_i and m_i=P_ii A_i; their equations for this density are d ln A_i/dt=2(Cm)_i, dm_i/dt=0. The exact mixture's pure limit reproduces them because u0=−t Cm and the dilation transforms A_i to exp(−2u0_i)A_i, preserving b_i.

If one identifies A_i=a_i² with the diagonal metric and *supplies* the densitized local lapse choice dτ=v dt (constant units), v=a_1a_2a_3, then the null-energy condition mᵀCm=0 implies a vacuum Bianchi I / Kasner trajectory:
q=Cm, v=v0 exp(t Σ_i q_i); a_i proportional to |τ−τ0|^(q_i/Σ q).
Indeed, C inverse=I−11ᵀ and the null condition becomes Σ q_i²=(Σ q_i)². The Kasner exponents therefore sum to one and their squares sum to one. For b=(0.4,0.4,1.6), the exponents are (2/3,2/3,−1/3). This is conditional on the metric map, trace coefficient, zero-energy constraint, and time conversion. No curvature potential or spatial momentum constraint has been generated, so the model does not derive full nonlinear gravity. The freely chosen kinetic coefficient and proper-time normalization are not predictions of an elementary exchange count.

A sharper constraint obstruction is exact. The energy density is a second-order U statistic of the conserved commuting D momenta. Its variance equals
Var(H_M/M)=μᵀ CΣ C μ/(4M) + Tr(CΣ CΣ)/(8M(M−1)).
It follows by the Hoeffding decomposition into linear terms 2μᵀC(p−μ) and a degenerate centered pair kernel. Even at a null mean kinetic density, this variance is positive at every finite M, and for nonzero μ scales as 1/M. For a real unchirped record the linear term vanishes but the pair variance remains. The common dilation spectral representation is Lebesgue continuous, so the zero locus of the nonzero polynomial H_M is a measure-zero subset. The exact kernel of H_M on this Hilbert space is {0}; a normalizable product or entangled physical solution of the imposed exact zero constraint cannot exist there. A distributional group-averaged state, finite constraint window, or supplied clock/reduced quantization is required. Constraint in expectation and a physical gauge constraint are distinct. Because the polynomial is indefinite and has no lower bound, it cannot serve unchanged as a stable unconstrained matter Hamiltonian.

## A finite replica gravity ruler can diverge despite normalized quantum evolution

The trace-distance estimate does not control unbounded position moments. In the mixture, the exact calibrated position variance is
〈x_i²〉 = (2 A_i0)^(-1) ∏_j (cos λ_ij + b_j sin λ_ij)^(-n/2),
λ_ij=t C_ij/n,
provided every λ_ij lies strictly between −atan2(1,b_j) and π−atan2(1,b_j). It is infinite otherwise. This identity follows from E(exp(2 u_i)) and the analytic continuation χ(iλ). To establish the divergence statement rather than formally continuing, transform to y=log|x|: the even Gaussian has Fourier amplitude proportional to Γ(1/4−ip/2)((A+iB)/2)^(-1/4+ip/2). The squared gamma asymptotic gives density proportional to |p|^-1/2 exp[-π|p|/2−p arg(A+iB)], so the stated moment-generating interval is exact, including divergence at endpoints.

The pure mean-field ruler moment is (2 A_i0)^(-1)exp[t(Cμ)_i]. The log ratio of finite to mean-field ruler is nonnegative by Jensen; at fixed t,
log ratio = t² Σ_j C_ij² Σ_jj/(2n) + O(n^-2).
For b=(0.4,0.4,1.6), the first or second coordinate's moment diverges when t reaches 2n arctan(1/1.6) ≈1.1172 n, though the state remains normalized and the dilation evolution exists. This exact finite-copy effect exposes a limitation of applying macroscopic metric expectations to a quantum record state without controlling observable tails. It does not imply a physical curvature singularity; the identification of a coordinate variance with a ruler is supplied.

## Verification and scope

The stand-alone JS replay computes the finite-M fidelities and purities via FFT quadrature of the exact centered empirical-mean characteristic distribution. Numerical quadrature is a check of the analytically established result, not a rigorous interval certificate. It also evaluates exact moment formulas, constraint variance and the Kasner condition. The finite quantum model uses a supplied diagonal replica interaction and an ordinary external evolution parameter. It does not produce spatial curvature, constraint closure, a stable physical Hamiltonian, matter universality, or a fundamental time selection. A natural next step is a bounded local replica network plus spatially varying metrics and explicit constraints; the constraint obstruction warns that merely measuring expectation energy zero is insufficient.

Refined 256-grid checks at M=16 and M=512 give F=0.9780695549377111 and 0.9993243662575889, and purity=0.9578872504967876 and 0.9986506541421187. The scaled M=512 infidelity is 0.3452488423720649 versus limiting 0.34574400000000016; scaled impurity 0.6895157333773279 versus 0.6914880000000003. The coarse quadrature has a larger clipped negative FFT truncation error at M=8 (about 0.000444), so use the refined endpoints for numerical comparisons. At M=2 and t=1.1, the first and second ruler variances are 6.1176 times mean field; at t=1.12 they diverge. The finite-energy constraint variance at M=512 is 0.0001264230 despite its exact zero mean. Replay with `node gravity.mjs` (ES module, no dependencies).

