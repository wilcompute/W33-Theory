# Speed and quenched disorder of the autonomous neutral probe

This extends the 181-transition Heawood probe built by compiling turn, edge and capture rules into stationary single-carrier history layers. The circuit's history action is unchanged here. The test is on actual real nearest-layer hopping strengths, not on externally scheduled pulses. There is no source of noncommuting data dynamics during the clock run.

## Sharp maximum-coupling limit

Let $N$ be the number of links in a zero-diagonal open Jacobi clock, with $N+1$ sites, positive hoppings bounded by $g$, and exact end-to-end transfer at time $T$. Then
$$
gT\ge\begin{cases}
\pi(N+1)/4, & N \text{ odd},\\
\pi\sqrt{N(N+2)}/4, & N \text{ even}.
\end{cases}
$$
These are the known sharp [Yung speed limits](https://arxiv.org/abs/quant-ph/0603179); here is a trace derivation for the zero-diagonal case used in the probe. Exact transfer forces equality of the two endpoints' spectral measures. The three-term recurrence reconstructs a positive Jacobi matrix from one endpoint measure, so this implies reflection symmetry. Each eigenvector's reflection parity alternates with its simple sorted eigenvalue, with the largest eigenvalue even. Perfect transfer consequently requires every adjacent spacing at least $\delta=\pi/T$. For $N+1=2m$, the difference of the even and odd eigenvalue sums is both $\operatorname{tr}(RH)=2j_m$ (reflection $R$, middle bond $j_m$) and at least $m\delta$. For $N+1=2m+1$, particle-hole spectral symmetry makes the positive eigenvalues $x_1<\cdots<x_m$ with $x_i\ge i\delta$. The even minus odd squared sum is $\operatorname{tr}(RH^2)=4j_m^2$. Pair neighboring positive eigenvalues from the top: $x_j^2-x_{j-1}^2\ge (2j-1)\delta^2$, with $x_0=0$ for an unpaired last term. Doubling for negative eigenvalues gives $m(m+1)\delta^2$. Both bounds are attained by the weighted spin-rotation chain $j_l=J\sqrt{(l+1)(N-l)}$ of [Christandl et al.](https://doi.org/10.1103/PhysRevLett.92.187902). In this architecture the 181-link probe requires exactly $gT=91\pi/2\simeq142.94$ if one demands probability one at the terminal layer. It is not a lower bound for approximate output, different topology, or reading a band of finished layers.

## All-case deterministic bound and what heralding preserves

Assume each actual hopping differs from its nominal value by at most a fraction $\varepsilon$, independently or adversarially, with no on-site terms. Entrywise domination of the tridiagonal perturbation gives $\|\Delta H\|\le\varepsilon\|H\|=\varepsilon JN$. The state-angle speed bound applied in the interaction picture therefore gives terminal probability at least
$$
\cos^2(\varepsilon\pi N/2),\qquad \varepsilon\pi N/2\le\pi/2.
$$
For example at $\varepsilon=.001$ and $N=181$ it is at least 0.921. If the undisturbed probability of an unfinished layer is $r$, the disturbed probability of unfinished work is no greater than $\sin^2(\min(\pi/2,\arcsin\sqrt r+\varepsilon JNt))$. Nominal hoppings are scaled to $g/(1+\varepsilon)$ in the replay, ensuring even adverse samples respect the actual strength cap.

- For scalar layer disorder shared across all data branches, history-frame factorization is exact: *only the probability of arriving changes*. Conditioning on a finished layer implements the same coherent logical map.
- For trajectory-dependent real perturbations of the same nonzero hopping pattern, paths are still disjoint in the history frame because each original layer map is a permutation. The endpoint amplitude has the fixed phase $(-i)^N$ times a real number by bipartite parity. If the above lower bound is strictly positive, continuity from the clean chain fixes the sign on every branch. Conditioning on exact arrival thus applies a positive amplitude filter, not an uncontrolled phase. For $c=\cos(\varepsilon\pi N/2)>0$, eigenvalues of the filter lie in $[c,1]$, so conditioned pure-state fidelity (including a reference) is at least $4c/(1+c)^2$. This follows by applying the scalar chord inequality $x^2\le(1+c)x-c$ and minimizing the ratio $(\mathbb E x)^2/\mathbb E x^2$ over $\mathbb E x\in[c,1]$. The bound does not cover new graph edges, control mistakes, or path-dependent diagonal energy.

## Exact calibration control; seeded independent errors

For a single systematic error $j_l\mapsto(1+u)j_l$ all arriving pulses are still binomial. At nominal midpoint the worst unfinished probability over $|u|\le\varepsilon\le1$ is the binomial tail below layer 181, with success parameter $\cos^2(\pi\varepsilon/2)$. Identity padding corrects this timing error without post-fit calibration. More generally with $P=N-181$ pads, common-error failure vanishes to order $2(P+1)$ at small $u$, whereas truly independent bond errors can scatter the packet backward at second order. Both effects are directly distinguished in the results.

The replay also samples 128 seeded, paired independent uniform relative-error draws on each link and reports the mean, fifth percentile, and sample minimum at fixed times .93, 1, 1.07 times each design's nominal transfer time. It includes the exact weak-disorder coefficient found by differentiating the finite matrix exponential (the derivative integral uses the clean spectrum), not inferred from a fit. Rows are in units of the same numerical maximum coupling. Sample minima are not guaranteed bounds and each draw is quenched throughout the evolution.

As a speed control rather than a solution to disorder, a flat interior with end links .35 and .75 (and their mirrors) gives about .953 clean success in .685 of the optimal *perfect* transfer time. Coupling reshaping can therefore buy a shorter approximate runtime. At .05 and .10 iid error its mean terminal success remains lower than the fully engineered chain at its own later completion time. This is not an optimality claim across shaped chains. See [Zwick et al.](https://doi.org/10.1103/PhysRevA.85.012318) for comparisons of modified-boundary and completely engineered transfer.

Run `OPENBLAS_NUM_THREADS=1 python clock_disorder.py > results.json` (NumPy and SciPy). Reported eigenvalue and susceptibility calculations are floating-point; the bounds and common-mode formula are analytic. Detection of clock arrival, inactive carrier reuse, and any persistent output latch are outside this closed unitary evolution model.
