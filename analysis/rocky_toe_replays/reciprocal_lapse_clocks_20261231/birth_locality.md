# Exact spatial tail of silent vacuum reconfiguration

Parallel 13159 shows exact quiet Gaussian birth using a list-fixed squeeze of old lengths, with local approximations sometimes noisy. Earlier Life L1257 excludes strictly local exact generic birth. This comparator quantifies how far even a simple local geometric stiffness change necessarily alters the vacuum. Background: [Cramer and Eisert, harmonic correlations](https://arxiv.org/abs/quant-ph/0509167) and [Cramer, Serafini, Eisert, harmonic propagation locality](https://arxiv.org/abs/0803.0890).

Infinite gapped oscillator chain H=(p^T p+q^T K q)/2, K=m²I+J(2I-S-S*), m,J>0. Add positive local pinning g|0><0|. Ground position covariance is Q=K^(-1/2)/2. The resolvent representation Q=(1/pi) integral_0^infty (K+t²)^(-1)dt and Sherman-Morrison give exact diagonal difference

 d_r = (g/pi) integral_0^infty G_r(t)^2/(1+g G_0(t)) dt,
 G_r(t)=exp(-kappa(t)|r|)/(2J sinh kappa(t)),
 cosh kappa(t)=1+(m²+t²)/(2J).

For every finite distance d_r>0. Any deterministic quantum channel localized on sites excluding r, regardless of whether Gaussian, preserves the reduced state at r; hence cannot achieve this new exact vacuum. For r>=1 integrate t<=1/sqrt(r), use kappa(t)<=kappa(0)+t²/[2J sinh kappa(0)], G_0(t)<=G_0(0), to obtain

 d_r >= (g/pi) exp[-2 kappa(0)r-1/(J sinh kappa(0))] /
 [sqrt(r) (2J sinh kappa(1/sqrt(r)))² (1+g/(2J sinh kappa(0)))].

Laplace expansion around t=0 gives d_r~C exp(-2 kappa(0) r)/sqrt(r), with C=(g/pi) G_0(0)^2/(1+g G_0(0)) * sqrt(pi J sinh kappa(0))/2. Measuring |q_r|<=sqrt(v) for original v=Q_rr gives explicit trace-distance lower bound erf(sqrt(v/(2(v-d_r))))-erf(1/sqrt(2)); asymptotically e^(-1/2)d_r/(sqrt(2pi)v). Thus approximate reconfiguration can be local when gapped, but exact reconfiguration needs tails; the length scale diverges as m→0. For m=.2,J=g=1, d_8=.00301894, d_16=9.05636e-5, d_32=1.09603e-7. The 256-site periodic covariance eigen-decomposition differs from infinite calculation by <8.5e-15 in tested cases. 54 integral checks, 36 finite controls.

This is fixed local pinning, not a literal new node or a proof for the parallel dynamically growing world. The tail bound applies to deterministic finite-support maps, not postselected operations or a time evolution with noncompact Lieb-Robinson tails. It does not determine G or the physical vacuum scale. Replay python birth_locality.py.
