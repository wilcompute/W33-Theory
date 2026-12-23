# Autonomous reversible collision activation and a sharp activity obstruction

Continuation of [the prior angular-refinement packet](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/polar_fugacity_arithmetic_20261222/grav.md). That report used externally timed deterministic collision bursts to flatten the native collision operator. Repository keyword searches for BGK, collision burst and activation kinetics identify that comparator as the immediate precedent; this pass replaces its macro scheduling. Mathematical background: [Avena and Gaudillière, Random Forests and Networks Analysis, §4 trace-process Schur complement](https://doi.org/10.1007/s10955-018-2124-8) and [Huang, Mandjes, Spreij, fast switching Markov-modulated processes](https://www.sciencedirect.com/science/article/pii/S0167715213004124). We derive a local kinetic reaction mechanism and its exact resource obstruction below; no claim of priority for Schur complements or chemical master equations.

## 1. Autonomous reversible local gate

Each velocity v_i on a native shell carries an additional internal bit, inactive 0 or active 1. Both still stream with the ordinary velocity. A particle changes 0→1 at rate gamma, and 1→0 at rate b, preserving its velocity, number and momentum. Only active pairs collide, using the exact prior integer pair-total condition v_i+v_j=v_k+v_l. All nontrivial pair reactions on one sphere have distinct vertices within the quartet, because two different unordered pairs with the same sum cannot share a vertex and repeated vertices give the strict-extremal sum 2v_i. For an equilibrium angular weight w_i let rho=gamma/(gamma+b). Equilibrium inactive and active weights are (1−rho)w_i and rho w_i. Use standard reversible mass-action propensities for i+j↔k+l, prior rates r0/(w_i w_j) and r0/(w_k w_l), multiplied by nu/rho for active-only collisions. Thus the equilibrium forward and reverse fluxes of each active reaction are rho nu r0. In a cell with finite integer counts the stationary product-Poisson weights, conditioned on total particle number and momentum, are proportional to product over s,i of (pi_s w_i)^(n_si)/(n_si!). These satisfy detailed balance exactly, as multiplying by n_i n_j cancels the two factorial decrements and the weights on both sides. The same cancellation proves gate detailed balance because gamma(1−rho)=b rho. This defines a time-homogeneous local reversible stochastic reaction process, with no externally scheduled burst. It does not derive the supplied rates, stochastic time or a closed-system unitary implementation.

The high-density mass-action kinetic limit about the supplied equilibrium now has a transparent exact linearization. Let C be the covariance-normalized native collision Gram from the previous pass, with gap delta>0 and ker(C)=span sqrt(w_i)(1,vx,vy,vz). In covariance-normalized inactive/active coordinates, at spatial wavevector k, the generator is

 L = [[gamma I, -sqrt(gamma b) I],[-sqrt(gamma b) I,b I+nu C]] + i k·v I_2.

The Hermitian collision part is positive, and its common zero space is exactly four-dimensional: each gate transition enforces proportionality of the inactive and active fluctuation, then C enforces the four native invariants. The full microscopic reaction list conserves number and momentum exactly; on a fixed energy sphere energy is not a fifth invariant.

If one observes only the inactive trace (deleting intervals spent active), collision Schur complement is gamma nu C/(b+nu C); it is equivalent to exponentially distributed activation durations, and differs from the supplied deterministic burst exp(−s C). But physical time must not delete active intervals.

## 2. Exact physical-time response and memory bound

Write s=gamma+b. Rotate the internal basis to total observable r=(sqrt(1−rho),sqrt(rho)) and orthogonal difference r_perp=(-sqrt(rho),sqrt(1−rho)). This gives the collision block

 [[rho nu C,sqrt(rho(1−rho))nu C],
  [sqrt(rho(1−rho))nu C,s I+(1−rho)nu C]].

Let Z=z I+i k·v with Re z=sigma>0. The total (physical density or stress, including both internal species) resolvent is exactly

 R_tot(z,k) = [ Z+C_eff(Z) ]^-1,
 C_eff(Z) = rho nu C −rho(1−rho)nu² C [Z+s I+(1−rho)nu C]^-1 C.

At Z=0 on nonconserved modes this reduces to

 C_eff(0) = gamma nu C/[s+(1−rho)nu C].

Set desired plateau c=gamma/(1−rho), and hence gamma=c(1−rho), b=c(1−rho)^2/rho, s=c(1−rho)/rho. Then

 C_eff(0) = c A C/(c+A C),   A=rho nu,

with error from c(I−P) exactly c/(1+A delta/c). The parameter A is not a free spectral label: it multiplies the stationary equilibrium reaction flux. This exact reduction arises from internal activation, not a chosen macroscopic clock.

For finite k and frequency, let B=s I+(1−rho)nu C. If ||Z||<s, then ||CB^-1||<=1/((1−rho)nu) and ||(B+Z)^-1 C||<=1/[((1−rho)nu)(1−||Z||/s)]. Resolvent identity gives

 ||C_eff(Z)−C_eff(0)|| <= rho/(1−rho) ||Z||/(1−||Z||/s).

Since both the physical full positive collision generator plus skew streaming and the BGK comparator generate contractions, the compressed total resolvent and BGK resolvent norms are <=1/sigma. Thus the full regularized response, for all unit scalar/vector/stress probes, has uniform error bound

 ||R_tot−[Z+c(I−P)]^-1||
 <= [ c/(1+A delta/c) + rho/(1−rho) ||Z||/(1−||Z||/s) ]/sigma².

This combines with the previous degree-D angular quadrature resolvent convergence to control entire regularized response tensors, provided exact complete collision invariants continue along the refinement. No assertion about unsmoothed poles (sigma=0) or nonlinear thermalization follows from this bound.

## 3. General optimality theorem: more reversible gate states do not remove the cost

Consider any finite internal reversible gate with covariance-normalized symmetric K>=0 and simple stationary kernel spanned by positive unit r (components sqrt of equilibrium internal weights). Let V be a nonnegative diagonal operator of relative collision rate multipliers, and assume all gate states use the same native collision C up to those multipliers. Streaming is identical across gates. For collision eigenvalue lambda>0, the zero-frequency total observable stiffness is

 f(lambda) = [r^T(K+lambda V)^-1 r]^-1
           = min_{r·x=1} [ x^T K x + lambda x^T V x ].

It is concave increasing; f(0)=0. If all multipliers vanish there is no relaxation; if all are positive there is no finite saturation. Suppose at least one zero and one positive multiplier, so c=f(infty)>0 is the minimum of x^T K x subject to r·x=1 and V x=0. Such a minimizer x_infty exists; convergence to it follows from compactness on the affine hyperplane where K is coercive away from its kernel. Let A=r^T V r be the stationary mean collision activity multiplier. The trial x=(1−t)r+t x_infty gives exactly t²c+lambda(1−t)²A, since Kr=0 and V x_infty=0. Optimizing in t proves

 f(lambda) <= c lambda A/(c+lambda A).

In particular the relative error at the weakest nonzero native mode is at least

 1−f(delta)/c >= 1/(1+A delta/c).

Thus to achieve relative static flattening xi with respect to one's own terminal plateau, any such reversible gate must have

 A >= (c/delta)(xi^-1−1).

The two-state construction above **saturates** this variational bound at every lambda. It is optimal in this precise class in stationary reaction activity, while avoiding externally timed burst control. This theorem does not exclude different nonproportional collision channels, coherent reversible interactions, externally directed/nonreversible gates, or flatness calibrated over a finite band to a value different from the terminal plateau. The normalization is the prior mean-nonzero-eigenvalue-one C.

If physical time is assumed to count every microscopic exchange rather than the supplied continuous kinetic time, this is a genuine tradeoff. At a fixed shell and fixed c, isotropy-flattening xi→0 drives equilibrium collision event activity to infinity. In units where streaming makes O(1) exchange attempts per comparator time, its fraction of counted ticks tends to zero. Thus the autonomous reversible gate cannot freely make relaxation isotropic AND keep propagation speed fixed in total exchange-count time. To evade the obstruction one must derive another event normalization, collision structure, or coherent mechanism; no claim that every possible IS update suffers the same bound.

## 4. Replay and measured numerical controls

The standalone script reconstructs sphere velocities and rational weights from the previous exact design certificate (embedded unchanged), all pair-total classes, the same collision Grams and gaps. It evaluates full two-internal-state response directly by eliminating a diagonal inactive block and solves the remaining active block, avoiding large-term cancellation. Probes are normalized density, transverse momentum, plus and cross stress; k=.5,1, Re z=.2, Im z=.3,1.1, two axes. The comparison is to BGK on each same finite stencil. Equilibrium bidirectional reaction activity base A0 =2*r0*(number of physical reactions), where mean nonzero collision eigenvalue normalized 1; actual activity equals A0*A in the nondimensional mass-action density-per-volume comparator.

At rho=xi=.001 the outcomes:

|shell radius|design degree|delta|A0|actual stationary reaction activity|max total response error|max rotation discrepancy|
|---|---:|---:|---:|---:|---:|---:|
|9|8|.0783932|.345886|4407.78|4.0523e−4|6.2517e−5|
|27|10|.0675582|.357530|5286.88|4.0506e−4|3.2735e−5|
|45|14|.0637736|.384362|6020.95|4.0607e−4|5.5461e−6|
|63|18|.0584103|.369106|6312.88|4.0611e−4|3.3783e−6|

The high-radius stencil's original BGK rotation discrepancy was order 10^-8 at k=1, demonstrating that finite gate activity now adds a separate anisotropy limitation. Smaller xi,rho give stronger agreement but more activity. The full outputs also test rho=.05, xi=.1 and rho=.01, xi=.01. Every computed full-response error was beneath the proved bound. Exact rational detailed-balance spot/census checks and general finite reversible gate numerical inequalities are included in the replay. Neither a full many-body stochastic spatial simulation nor quantum Langevin/gravitational constraints are claimed. This is a controlled kinetic route plus an obstruction to deriving free isotropy solely from internal reversible activation.
