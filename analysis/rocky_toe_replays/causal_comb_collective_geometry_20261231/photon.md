# Collective compact Villain response bounds: a band-density theorem at fixed beta and an all-mode mesoscopic theorem

This pass switches explicitly from Wilson to **pure Villain U(1)** on a four-dimensional periodic cubic complex, V=L^4. The dual closed integer surface ensemble is Gamma=ker(d1*) intersect integer plaquette cochains, with weight exp(-||n||²/(2 beta)). Let P project onto its real span, K=Cov(n). This is the twist Hessian of the Villain partition function, not yet the exchange-model electric susceptibility.

## Exact Poisson collective identity

The lattice Gamma is saturated: its quotient in the full integer plaquette lattice has no torsion, so any integer linear functional on Gamma extends to the full coordinate lattice. Its Euclidean dual Gamma* is therefore P Z^P. Poisson summation with an external source, and two derivatives at zero, give

    K = beta P - 4 pi² beta² Cov(q),
    q in Gamma*, probability proportional to exp(-2 pi² beta ||q||²).

The discrete Gaussian moment generating function is bounded by that of the same centered continuous Gaussian on span Gamma. Completing the square gives the ratio of a shifted Gaussian theta function to its unshifted value; Poisson summation shows the shifted sum is maximal at the unshifted point (positive Fourier coefficients). In particular, q has subGaussian parameter sigma²=1/(4 pi² beta) for each unit vector, K is positive, and 0<=K<=beta P.

The cube defect m=d2 q is integer because d2 P=d2, and the row d2 of an elementary cube has norm squared six. Thus

    Pr(|m_c| >= r) <= 2 exp(-pi² beta r²/3), r>=1.
    E m_c² <= eps(beta) = 2 sum_(r>=1) (2r-1) exp(-pi² beta r²/3).

This is already uniform in the volume. Further, for any distinct set S of N cubes simultaneously nonzero, union over their signs and ||d2*||²<=16 (discrete four-dimensional Hodge symbol) imply

    Pr(m_c != 0 for all c in S) <= [2 exp(-pi² beta/8)]^N.

Proof: any one sign choice must satisfy <s,d2 q> >= N, while ||d2* s||² <= 16 N; apply the subGaussian tail. The cube defects are dual edges; the simple edge adjacency degree is at most 14 (sharing a dual vertex). Therefore the probability of an occupied simple path from a specified dual edge of N edges is at most 14^(N-1) [2 exp(-pi² beta/8)]^N. For beta>8 log(28)/pi², this gives a subcritical exponential tail for diameter of connected magnetic-defect components. No independence of components is assumed. It does not prove decorrelation of their orientations across disjoint components.

## Fixed-coupling near-Gaussian fraction of spatial-temporal modes

On each nonzero Fourier momentum the coexact space (the span of P at that momentum) has rank three and d2*d2=lambda(k) I, lambda=4 sum sin²(k_i/2). Translation invariance block-diagonalizes Cov(q). From the above local estimate,

    Tr Cov(d2 q) <= 4 V eps(beta).
    sum_(k != 0) lambda(k) Tr Cov(q)(k) <= 4 V eps(beta).

Define a bad mode as an eigenvalue of K/ beta less than 1-eta, 0<eta<1. For lambda>=delta, each bad eigenvalue contributes at least delta eta/(4 pi² beta) to the left trace. There are at most 16 pi² beta V eps(beta)/(eta delta) such bad modes. For lambda<delta, write momenta as k_i=2 pi r_i/L with |r_i|<=L/2 and use sin(pi |r|/L)>=2 |r|/L. Their count is at most min(V-1,(2 floor(L sqrt(delta)/4)+1)^4-1), each with three coexact eigenvalues. Thus the fraction of all nonzero-momentum coexact eigenvalues that can be bad is bounded by

    [ 3 min(V-1,(2 floor(L sqrt(delta)/4)+1)^4-1)
      + 16 pi² beta V eps(beta)/(eta delta) ] / [3(V-1)].

This bound is volume-uniform at fixed beta and explicitly optimizable in delta. Its infinite-volume envelope is O((beta eps(beta)/eta)^(2/3)) at large beta, by balancing delta² and beta eps/(eta delta). It is a genuine simultaneous spectral concentration result for the compact twist kernel, arising from the globally overlapping dual surface ensemble and exact integer defects. For example eta=.1, beta=8,L=4096, optimizing the finite-volume bound gives less than 7.42e-6 bad eigenvalue fraction. Crucially: this does NOT guarantee behavior at the first momentum, or any particular shrinking family of infrared momenta. A small spectral fraction can contain an entire low-momentum hole. Nor does it establish a spectral pole in Minkowski time.

## All-mode mesoscopic bound and the scale obstruction

If every defect m vanishes, q is both co-closed and closed, hence harmonic on the torus. It is orthogonal to all nonzero-momentum coexact test vectors. A union bound over 4V cubes yields probability of at least one defect <= D=min(1,8 V exp(-pi² beta/3)). For any unit f in the nonzero-momentum coexact span, X=<q,f> has fourth moment <=16 sigma^4 by integrating the subGaussian tail. Cauchy-Schwarz restricted to the defect event then gives E X²<=4 sigma² sqrt(D). Substitute into the exact Poisson covariance identity:

    K/ beta >= max(0,1-4 sqrt(D)) I

on the entire constrained nonzero-momentum space, not only individual probes. For beta=16, L=4096, this lower bound is 0.999295. For general sequences with beta growing faster than (12/pi²) log L, the normalized twist response converges uniformly to the free coexact projector. The comparison genuinely treats the full compact Villain lattice, but this logarithmic weak-coupling route fails at fixed beta as L grows. Sparse connected-component support at fixed beta does not itself control the long-range sign covariance needed to bridge that gap.

## Numerical exact checks and sources

photon.py verifies the exact Poisson covariance identity and monopole moment/tail bounds on one elementary cube and two adjacent cubes (surface Gram [[6,-1],[-1,6]]) using direct discrete Gaussian lattice sums on both primal and dual lattices at six beta values. The two-cube comparator already has overlapping closed surfaces; no independence approximation. It independently evaluates the large-volume analytic certificates over a coupling/size grid. All tests passed. Scoped repo searches for Poisson+monopole, dual+theta+Villain and band-density yielded no commit matches; no exhaustive novelty claim.

Primary prior work: [Guth's nonconfinement theorem for Villain U(1)](https://doi.org/10.1103/PhysRevD.21.2291) and [Garban-Sepulveda](https://arxiv.org/abs/2107.04021) on quantitative spin-wave/defect corrections, which are more comprehensive treatments of weak-coupling phase behavior. [Driver](https://doi.org/10.1007/BF01212424) gives the renormalized continuum current-sector theorem, not all transverse field-strength tests. [Photon in U(1) lattice gauge theory](https://doi.org/10.1103/PhysRevLett.52.94) provides actual numerical spectrum context. The present result is an explicit finite-dimensional matrix estimate and fixed-beta band-density bound, distinct from a native microscopic exchange derivation, a pure Wilson theorem, or a pointwise normalized acoustic pole proof at fixed coupling.
