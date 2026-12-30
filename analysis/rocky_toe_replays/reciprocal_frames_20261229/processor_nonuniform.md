# Nonuniform rank extension and exact rank-two cap dynamics

This independent supplement removes the maximally mixed assumption in the fundamental bounded-memory delay estimate from processor.md. For an unknown rank-d rho supported on W with smallest positive eigenvalue p_min, the same cap instrument is exact even if an overflow leaves a nonuniform old-memory state (which indeed happens). All CG projectors preserve the W tensor-support category, the inverse child isometry and partial trace preserve support on V_lambda(W), and the determinant leg at any successful d-row child lies in the one-dimensional Lambda^d W. Thus each herald has the exact intended pure output independent of the conditional memory state.

For arbitrary conditional old memory density tau supported on V_lambda(W), let P_newrow be the projection onto the child formed by adding a new row. Since rho≥p_min I_W,

Pr(new row | tau)=Tr[P_newrow(tau⊗rho)]≥p_min Tr[P_newrow(tau⊗I_W)]
=p_min dim V_mu(W)/dim V_lambda(W)
≥p_min(d−ell)/(ell+1).

The partial trace of P_newrow over W is scalar by U(W) covariance and irreducibility, fixing its scalar by trace. This establishes a worst conditional hazard independent of history. Hence for ANY fixed cap M≥1,

Σ_i 1/p_i ≤ E T_M ≤ A=( (d+1)H_d−d )/p_min,

0 ≤ E T_M−Σ_i 1/p_i ≤ A Pr(T_opt>M).

Here previous optimal T_opt=sum independent Geom(p_i), and exact cap and optimum prefixes coincide to tick M. Thus the exponentially accurate finite-memory interpolation and O(log log(1/epsilon)) fixed-(D,d) coherent memory bound extend to any fixed positive spectrum, without needing to know that spectrum to execute the cap protocol; the constants depend on p_min. This solves a larger part of the exact sample-memory interpolation than the uniform Markov proof. It does not imply the uniform scalar state probabilities or entropy formulas in the nonuniform case.

Rank two gives a tractable exact nonuniform example. Until the determinant first occurs the Young shape is a row of length m. In an eigenbasis of rho, represent symmetric memory by number a of first eigenvector occurrences (conditional states remain diagonal in occupation). Fresh first/second eigenvector probability p, q=1−p. Symmetric branch probabilities x=p(a+1)/(m+1), y=q(m−a+1)/(m+1); complement heralds exact determinant. For overflow m=M, deleting a leg from symmetric m+1 has standard hypergeometric weights:

F_{a→a+1}=p(a+1)(M−a)/(M+1)^2,
F_{a→a−1}=q(M−a+1)a/(M+1)^2,
F_{a→a}=[p(a+1)^2+q(M−a+1)^2]/(M+1)^2.

The substochastic transfer is irreducible for p,q>0. Its Perron eigenvalue is the exact survival exponent, bounded above by 1−min(p,q) M/(M+1) by row sums and below by max(p,q) from optimum survival dominance. M=1 gives closed root [5+sqrt(9−32pq)]/8. For p=q=1/2 the scalar model is exact and the mean simplifies to

E T_M=4+2^{1−M}/M.

Proof: survive to reach memory size M with probability (M+1)/2^M (success hazards m/[2(m+1)]). Bounded remaining mean 2(M+1)/M; unbounded remaining mean Σ_{n≥0}(M+n+1)/[(M+1)2^n]=2+2/(M+1). Their difference times reaching probability gives 2^{1−M}/M. This exponential memory-delay relation is exact.

Rank-two script tests all 15 cap/spectrum pairs p=.1,.25,.5,M=1,2,4,8,12 by exact rational occupation transfers/mean matrix solve and all success prefixes to 50, with Perron roots computed numerically and analytic bounds checked. For p=.1, optimum mean11.11111, cap M=1 mean15.66667 root .934233, M=4 mean11.82981 root .911435, M=12 mean11.18734 root .904118 (optimum root .9). For p=.25,M=12 mean5.33577 vs optimum5.33333. Nonuniform flag entropy not claimed; these are exact ideal extraction/retention dynamics, not a new physical scheduling law.
