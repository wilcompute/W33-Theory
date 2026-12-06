# Exact infrared response of a recursively weighted comb

The earlier weak-bond comb showed only two-sided exponent bounds. Here we obtain the exact normalized trace prefactor, the universal acoustic correction, and robustness conditions. This is a scalar graph model, not a gravitational Hamiltonian or a derivation of constitutive energy.

## A strictly positive recursive bond sequence

Write each positive integer n in binary, and let u_n be its binary radical inverse (reverse its bits after the binary point). The recursion u_(2n)=u_n/2 and u_(2n+1)=(1+u_n)/2 is dyadic splitting with equal weights. Set t_n=u_n^13 and attach a single leaf to each site of a unit-weight backbone path with strength t_n. All edges are positive, but with infimum zero. Each successive dyadic block samples the uniform distribution of u up to one endpoint swap, so the cumulative leaf-bond law is F(E)=E^(1/13) on [0,1]. Equivalently the two branches on t are t→t/2^13 and t→[(1+t^(1/13))/2]^13. The exponent 13 in this bond observable is supplied. Binary splitting fixes a uniform latent coordinate, not the mapping from that coordinate to physical conductance.

The thermodynamic normalized trace exists: the first k reversed digits are periodic with period 2^k and approximate the conductance uniformly to O(2^-k), by Lipschitz continuity of u^13. The corresponding finite-volume graph Laplacians differ by O(2^-k) in operator norm (each conductance perturbation is in a separate pendant block). Periodic approximants have a limiting density of states by trace moments, as fixed-size neighborhoods away from either boundary repeat; the uniform approximation then proves convergence of the original bounded spectral measures.

## Exact density-of-states coefficient

For any leaf law F(E)∼C E^a with 0<a<1/2, normalize the comb eigenvalue counting function by its 2N vertices. At an energy E different from the finite leaf values, the leaf block of L−EI is D=diag(t_i−E). Its Schur complement is S_−=A−2EI−diag(E²/(t_i−E)), where A is the backbone Laplacian. Block elimination is a congruence, so the number of negative eigenvalues is the number of t_i<E plus n_−(S_−), by [Haynsworth inertia additivity](https://doi.org/10.1016/0024-3795(68)90050-5). The diagonal correction is positive for t_i<E and bounded below by −E/epsilon for t_i>(1+epsilon)E. The remaining outliers affect at most one eigenvalue per resonant site by the rank bound. In any bulk limit,
```
(1/2) F(E) ≤ N_comb(E)
             ≤ (1/2) F((1+epsilon)E) + O(sqrt(E/epsilon)), 0<epsilon<1.
```
The backbone term uses its explicit path spectrum; the inequality at an exceptional threshold follows by limits. First let E tend to zero at fixed epsilon, then epsilon tend to zero: N_comb(E)∼(C/2)E^a. For the exact pure power F(E)=E^a, choosing epsilon=E^((1−2a)/3) gives N_comb(E)=(1/2)E^a+O(E^((1+a)/3)); at a=1/13 the correction exponent is 14/39.

## Exact response and universal acoustic correction

For X>0, instead eliminate leaves from L+XI:
```
S=A+2XI−diag(W_i),   W_i=X²/(t_i+X),   f_i=X/(t_i+X).
R_N(X) = X/(2N) Tr(L+XI)^(-1)
       = (1/2) mean(f_i) + X/(2N) Tr[S^(-1) S′],
S′=2I−diag[f_i(2−f_i)].
```
This follows by differentiating the log determinant factorization. No assumption of localization of eigenvectors enters. Put G=(A+2XI)^(-1), H=(A+XI)^(-1); then G≤S^(-1)≤H. To estimate normalized traces one can first close the backbone into a cycle: a rank-one edge change does not change the bulk spectral measure. At fixed X, its diagonal H_ii tends to 1/sqrt(X(X+4)) and G_ii tends to 1/sqrt(2X(2X+4)). For the diagonal derivative correction,
`Tr[S^(-1) diag(f(2−f))] ≤ 2 max_i H_ii ∑f_i`.
For the Green correction, use `S^(-1)−G=S^(-1) W G`, plus
`|(G S^(-1))_ii|≤||Ge_i|| ||S^(-1)e_i||≤C X^-3/2`.
The latter follows from the diagonal Green estimates and G²≤||G||G, S^(-2)≤||S^(-1)||S^(-1). Since W_i=X f_i, both normalized corrections to R are O(sqrt(X) mean(f)). In the unit-backbone bulk this gives
```
R(X) = (1/2) ∫ X/(t+X) dF(t) + X/sqrt(2X(2X+4))
       + O(sqrt(X) ∫ X/(t+X) dF(t)).
```
In particular for F(E)=E^a on [0,1], 0<a<1/2, the beta integral gives the sharper expansion
```
R(X) = [π a/(2 sin(π a))] X^a + sqrt(X)/(2 sqrt(2))
       + O(X^(a+1/2)).
```
The response coefficient is approximately 0.5049000325 at a=1/13. The derivative exponent tends to a by rescaling the Stieltjes measure whose CDF satisfies N_comb(E)∼(1/2)E^a. The kernel for X R′(X) is s/(1+s)^2 at s=t/X, and the rescaled measure tends to (a/2)s^(a−1)ds, with uniformly controlled infrared and ultraviolet tails. Its weighted integral is a times the corresponding integral with kernel 1/(1+s). The derivative result is not inferred by informally differentiating a big-O remainder.

## Perturbation stability and crossover

A monotone perturbation of the bonds with t_new=λ t+o(t) as t→0, λ>0, multiplies the leading coefficient by λ^(-a) and preserves the exponent, provided no additional near-zero branch is introduced. Uniform positive changes in the backbone retain the O(sqrt(X)) acoustic bound by comparison, so they cannot change the leading rare-leaf coefficient.

Adding a fixed small floor eta>0 is arbitrarily small in microscopic operator norm but destroys the X^a law asymptotically: the leaf response is O(X/eta), the acoustic correction is unchanged, and R∼sqrt(X)/(2 sqrt(2)) on a unit backbone. In the crossover eta/X→s≥0, the shifted leaf contribution is exactly X/(X+eta) times the unshifted response integral at X+eta. The remaining term is O(sqrt(X)), so R/X^a tends to [πa/(2 sin(πa))](1+s)^(a−1). Thus a symmetry or a mechanism protecting arbitrarily weak links is essential; the power is not robust to arbitrary small additive perturbations. A larger than relative small-t reshaping, for example t_new∼λt^b for 0<b<1, changes the shallow exponent to a/b if a/b<1/2.

## Replay

Run node replay.js. It builds the genuine nested positive dyadic sequence and evaluates normalized traces by tridiagonal pivot recursion and analytic log-determinant differentiation, without diagonalizing the 524,288-dimensional finite matrix. A constant-t case is independently compared with its exact infinite two-band Fourier trace. The variable-bond replay checks the base, a relative perturbation, a fixed positive floor, and the predicted crossover at eta=3X. At N=262,144 backbone sites and X=10^-9 the normalized base response is 0.504961, versus predicted 0.504900; the scaled-floor value is 0.140488, versus predicted 0.140429. Finite-path zero mode and end effects visibly affect very small-X estimates of the smaller acoustic contribution, so the proof takes volume to infinity first. All floating-point assertions passed.

## Local falsifier: no one fixed vertex sees the shallow exponent

In the infinite volume, each fixed backbone vertex i has local response X(S^(-1))_ii. The same order inequalities G≤S^(-1)≤H imply this is Θ(sqrt(X)), since both translation-invariant path Green diagonals have that order after multiplication by X. For the fixed leaf attached to i, the exact inverse block gives the local response
```
X/(t_i+X) + (t_i/(t_i+X))^2 X(S^(-1))_ii.
```
Each t_i is positive, so this is also Θ(sqrt(X)). A finite-support probe has at least the upper bound O(sqrt(X)) by Cauchy–Schwarz for the positive resolvent; its lower exponent can depend on cancellations. Thus the X^(1/13) escape is **strictly an extensive trace effect** for this comb, carried by probes on leaves whose already tiny t_i moves toward zero with X. It is not a shallow infrared divergence at any one fixed local position.
