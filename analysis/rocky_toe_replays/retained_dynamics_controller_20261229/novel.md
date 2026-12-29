# Universal reversible-information law under infinitesimal adaptive measurements

Baseline fbef3e6e318dca4767204ace06c4d00fff05b679. Read [Pass13135](https://github.com/wilcompute/W33-Theory/blob/fbef3e6e318dca4767204ace06c4d00fff05b679/analysis/PASS13135_ROUND.md): independently approaches Wigner spin rotation from event counts, with numerical count errors and small angle range. The prior hyperbolic measurement packet established discrete Born-vs-fair history likelihood, mean concurrence, and exact three-step noncollinear reversal optimum. This continuation proves a qualitatively different result: all adaptive geometry/strength scheduling advantage disappears in a controlled infinitesimal refinement at fixed total quadratic measurement budget. Repo search for adaptive quantum measurement reversal/Brownian concurrence found no exact prior counterpart. The comparator remains efficient monitored qubit information, not physical spacetime.

Primary precedents: [Korotkov and Jordan, Undoing a weak quantum measurement of a solid-state qubit](https://arxiv.org/abs/cond-mat/0606713); [Jordan and Korotkov, Uncollapsing the wavefunction by undoing quantum measurements](https://arxiv.org/abs/0906.3468) (arbitrary inverse Kraus and success probability); [Jacobs, How to project qubits faster using quantum feedback](https://arxiv.org/abs/quant-ph/0301056) (purification is different objective from final recoverability); [Katz et al., uncollapsing experiment](https://arxiv.org/abs/0806.3547). These establish general uncollapse methods and continuous feedback; the present contribution is a sharp uniform optimal-recovery law for the specified adaptive record-instrument family, with explicit finite-step error and variable strength histories, rather than asserting general measurement-feedback novelty.

## 1. Controlled hyperbolic record dynamics

Use the prior symmetric two-outcome efficient qubit instrument K_±=exp(±η n·σ/2)/sqrt(2 coshη), with retained classical outcome. For a path of specified axes and strengths η_j, let g be the product of the determinant-one boosts, and r≥0 the rapidity defined by cosh r=Tr(g†g)/2. The initial carrier is arbitrary, and the objective is exact heralded identity restoration of any unknown input, including entangled input. The fair outcome process Q uses 1/2,1/2 conditional branch probabilities, and the actual optimal success probability is
  P_rec=E_Q[e^{-r}/M], M=Π_j coshη_j.
This follows because the branch operator is g/sqrt(2^m M); the largest possible scalar identity correction is set by its smallest singular value. Even with adaptive strengths and variable finite stopping-tree depth, each branch uses its own scalar, so the E_Q formula holds. It assumes records retained and final arbitrary inverse filter supplied. It is not an optimality claim for arbitrary coherent ancilla strategies.

At each step with strength η, x=cosh r and u the absolute radial direction cosine (0≤u≤1), the fair next rapidities are
  x_±=coshη x ± sinhη sqrt(x²−1)u.
This is exact hyperbolic geometry for all adaptive Pauli axes. On the collinear choice u=1, r_±=|r±η|. Thus all control is in one scalar u. For fixed equal strengths the previous three-step theorem found noncollinear optimal second cosine coshη/(1+coshη). We now prove what happens when each strength tends uniformly to zero.

## 2. Heat evolution of the inverse-success payoff is convex in hyperbolic position

Define v(t,r)=E[e^{-|r+W_t|}], W_t normal centered variance t. It is even in r and solves the heat equation, with initial Lipschitz profile f(r)=exp(-|r|). Direct Gaussian integration gives
  v=e^{t/2}[e^{-r}Φ((r−t)/sqrt t)+e^r Φ((-r−t)/sqrt t)].
Differentiation for t>0 yields v_r=e^{t/2}[−e^{-r}Φ((r−t)/sqrt t)+e^r Φ((-r−t)/sqrt t)], since the two boundary density terms cancel. Also v_rr=v−2φ_t(r), where φ_t is the centered variance-t Gaussian density. For r>0 put w(t,x)=v(t,arcosh x). Then
  sinh²r w_xx = v_rr−coth r v_r
               = [∫_{−r}^{r} e^y φ_t(y)dy]/sinh r −2φ_t(r) >=0.
The inequality follows from φ_t(y)≥φ_t(r) on |y|≤r and ∫ e^y dy=2sinh r. By continuity convexity extends to x=1; t=0 follows either as a limit or directly from f(arcosh x)=x−sqrt(x²−1). This is the key analytic mechanism.

For each t, the average [w(t,x_+)+w(t,x_-)]/2 is maximized at the largest symmetric spread, u=1, by convexity. Thus the continuation value v(t,.) after an arbitrary hyperbolic step is bounded above exactly by the collinear symmetric translation average [v(t,r+η)+v(t,r−η)]/2. This is an exact inequality at finite η for the smoothed payoff; it is not a claim that the unsmoothed finite-horizon optimal value is globally convex (indeed three-step noncollinear improvement falsifies that).

## 3. Universal weak-step optimality, even with adaptive strengths and variable finite horizon

Theorem. Consider any finite retained-history tree of the above instruments and arbitrary adaptive axes/strengths, with 0<η_j≤δ and pathwise exact quadratic budget Σ_j η_j²=T. As δ→0, the supremum of P_rec converges to
  P_rec,weak(T)=2Φ(−sqrt T)=erfc(sqrt(T/2)).
No continuous stochastic differential equation or regularity of the feedback policy is assumed. Equal infinitesimal collinear measurements attain the limit. This is an actual uniform discrete bound.

Proof. Let Δ=η². For any t>0, Taylor expansion of the even Rademacher and Gaussian increments to third order gives
 |[v(t,r+η)+v(t,r−η)]/2−v(t+η²,r)|≤(η⁴/6)||v_rrrr(t,.)||∞.
They agree through second moment and have equal vanishing odd moments; fourth-moment sum is 1+3. Since f is 1-Lipschitz, v_rrrr=f' * φ_t''' as a distributional derivative. The L1 norm of φ_t''' is t^{-3/2} E|Z³−3Z|≤sqrt6 t^{-3/2} by Gaussian Hermite variance. Thus per-step discrepancy ≤(sqrt6/6)Δ² t^{-3/2}.

For a given arbitrary adaptive tree, define remaining budget before/after a step, and evaluate the continuation test v(remaining+δ²,r). Conditional on prior history, Δ is fixed; the convexity result makes this a supermartingale up to the above Taylor discrepancy with t=remaining-after+δ². As Δ≤δ²≤t, the pathwise sum of Δ² t^{-3/2} is bounded by δ² ∑ Δ t^{-3/2} ≤2^(3/2)δ²∫_{δ²}^{T+δ²} y^{-3/2}dy≤2^(5/2)δ. The integral bound follows comparing each left endpoint t to all y in [t,t+Δ]≤2t. Initial/terminal Gaussian smoothing discrepancies are each ≤E|W_(δ²)|=sqrt(2/π)δ, by the 1-Lipschitz terminal payoff. Combining yields the explicit bound
  sup_adaptive E_Q e^{-r} ≤ v(T,0)+4δ,
where sqrt6·2^(5/2)/6+2sqrt(2/π)<4. For a collinear schedule the smoothed one-step comparison is equality before Taylor error: equal-strength collinear gives the matching lower v(T,0)−4δ. One can take m=ceil(T/δ²), strength sqrt(T/m), to realize exact T. No restriction to Markov feedback is needed.

For every history, 0≤η²/2−log coshη≤η⁴/12: integrate tanhη between η−η³/3 and η, using x²−tanh²x≥0 to prove the lower tangent inequality. Therefore exp(T/2−δ²T/12)≤M≤exp(T/2), uniformly even if M is history dependent. Hence the actual recovery bound is
  sup P_rec ≤ exp(−T/2+δ²T/12)[v(T,0)+4δ],
with constructive collinear lower ≥exp(−T/2)[v(T,0)−4δ]. Taking δ→0 gives e^{-T/2}v(T,0)=2Φ(−sqrt T). This proves that finite-step geometric correction gains do not survive an infinitesimal refinement at the same measurement budget. It does not say geometry is irrelevant at finite η, nor that this is a universal thermodynamic law.

For the earlier Bell tester, average concurrence is E_Born C=E_Q(1/M); thus at fixed T in this limit it becomes e^{-T/2}, independent even of adaptive strengths. Consequently maximum exact recovery divided by mean concurrence is erfc(sqrt(T/2))e^{T/2}~sqrt(2/(πT)) at large T. Entanglement and exactly reversible usable information are different quantities. Recoverability is smaller by a specific universal prefactor, not a new physical constant.

## 4. Finite collinear protocol and classical record discrimination

For m equal η, the collinear restoration probability is the exact finite binomial sum
  (1/(2 coshη)^m) Σ_{k=0}^m binom(m,k)e^{-η|2k−m|}.
Alternatively this is 1−TV(P_+^m,P_-^m), where P_± is the classical binary outcome distribution for the respective opposite eigenstates of the measured axis, with p_±=e^±η/(2coshη). Proof: sum min of the two branch likelihoods. For the collinear protocol optimal heralded identity restoration has success equal to twice equal-prior classical Bayesian classification error of the opposite eigenstates. This does not identify an arbitrary noncollinear measurement with just one pair of hypotheses.

## 5. Executed tests

The standalone Node verifier novel.mjs ran all assertions. 10,000 random heat continuation/Taylor comparisons, radial and angular Lipschitz checks: no positive violations within tolerance. 24 approximate Bellman lattice schedules (T=.25,1,4,9; m=4,8,16,32,64,128) searched 81 angles per radial grid node, with four independent refinements. Every even-horizon numerical optimum from r=0 equals the collinear result to floating arithmetic; no *finite even-horizon theorem* is claimed from these approximate grids. The finite-horizon result prior for m=3 has noncollinear gain. Grid method uses the exact outer-region Bellman value e^{-r}cosh^kη for r≥kη, following by induction as all branches stay in the outer region and convex terminal f(x) maximized by collinear. For r grid spacing dr, optimal value is 1-Lipschitz in r, because derivative of r' satisfies |dr'/dr|≤1 (x'^2−(∂_r x')²=c²−s²u²≥1). Angle error Lipschitz ≤sinhη from the hyperbolic circle arc length. Thus loose finite grid absolute error bound m[dr/2+sinhη π/(4A)]/M (A angular intervals); no claim interval-certified near collinear optimum. 52 direct collinear binomial calculations through 8192 steps (both parities in lower counts), verifying convergence. At T=1, m=8192 recovery .3173301992 vs continuum .3173105079; at T=4, .04551564277 vs .04550026390; at T=9, .002703043066 vs .002699796063. The erfc approximation in script is about 10^-7 relative accurate; exact limit is defined by the integral. 

Variable-strength test: branch counts total 69,270 over 12 trees, T=.25,1,4 with path-dependent step costs k∈1..4 out of integer budget B=12,18,24,30. All fair/Born probabilities normalize and every M satisfies uniform product bounds. These are supplied adaptive controls with exact finite budget, not optimized variable-strength policies or autonomously chosen physics.

Proof boundaries: the exact theorem is for final, heralded reversal of an arbitrary carrier state after the specified monitored qubit instruments, classical full outcome access and supplied arbitrary CP inverse filter. Weak refinement is a mathematical control limit with fixed quadratic budget, not an experimentally measured time metric or an explanation of Lorentz symmetry, gravity, spin statistics, or the TOE. Contrast with [continuous purification feedback](https://arxiv.org/abs/quant-ph/0301056): faster extraction of information about a state is a different objective from preserving the ability to reverse an unknown state's complete record. The project-specific result gives a quantitative universality condition under which arbitrary hyperbolic steering cannot improve exact restoration. No hardware/CI.
