# Quiet birth is necessarily nonlocal in a harmonic comparison geometry

Baseline: d9f6bf877 (complete spatial lifts/local hull routing), e9f643710 (Pass13155). The latter corrected long-wave excitation estimates, found that deaf births partly repair excess and explicitly left a birth quiet for all waves and an ending retaining its record unresolved. Its 24 squeezed reference probes lose about 0.07–0.09 total bits per ending. This packet supplies an exact, independent oscillator comparator for both questions, not a replay of those random spherical floors.

## 1. A strict obstruction to locally quiet creation

Let a connected finite weighted graph have old oscillator stiffness K=mu^2 I + L with mu>0, L the positive weighted graph Laplacian. Append one initially independent new oscillator of frequency omega>0. Let K0=diag(K,omega^2). A local birth attaches it to old vertex 0 with a positive spring kappa:
K1=K0+kappa uu^T, u=e_0-e_new.
Use oscillator Hamiltonian (p^T p + q^T K q)/2, hbar=1. The old and desired new ground-state position covariances are Q0=K0^(-1/2)/2 and Q1=K1^(-1/2)/2.

For every old vertex j, the integral representation of inverse square roots and the Sherman–Morrison rank-one formula give the exact identity

(Q0-Q1)_{jj} = kappa/(2 pi) integral_0^infty s^(-1/2) [(K+sI)^(-1)_{j0}]^2 / [1+kappa((K+sI)^(-1)_{00}+1/(omega^2+s))] ds.

The resolvent (K+sI)^(-1) is entrywise strictly positive: its Laplace integral is the killed continuous-time random-walk transition kernel, positive for every pair on a connected graph. Hence the variance decreases *strictly at every old vertex*, no matter how far away. The argument requires positive masses for a normalizable finite vacuum. It applies to any weights and to any spatial dimension. It does not require weak spring coupling.

Any trace-preserving quantum channel supported only on the new oscillator and a proper subset of the old sites leaves the marginal of every untouched site exactly unchanged, even if the input is entangled or the channel uses ancillas. Thus such a local channel cannot prepare the full newly coupled ground state exactly. The same reasoning proves a reverse obstruction: a local ending cannot return the whole remaining old world to its old vacuum while preserving the untouched marginals. A conditional/postselected preparation can steer distant marginals and is not covered. Neither is coordinated global action on all sites. This is a no-go for instantaneous local exact quiet birth, not a claim of superluminal propagation, nor a general no-go for approximate birth.

The error is quantifiable. Any output preserving an untouched position marginal of variance v0 has squared fidelity to the desired vacuum at most the classical squared fidelity between centered Gaussian distributions of variances v0 and v1, namely 2 sqrt(v0*v1)/(v0+v1)<1 (monotonicity of fidelity under measurement). For small variance defect delta=v0-v1, infidelity is at least delta^2/(8 v0^2)+O(delta^3). This provides a direct test rather than merely inspecting the first ten long waves.

## 2. Exact locality tail on the infinite massive chain

For nearest-neighbor unit springs, K(k)=mu^2+2-2 cos k. Set D(s)=sqrt((mu^2+s)(mu^2+s+4)) and eta(s)=arcosh(1+(mu^2+s)/2). The infinite-line resolvent is G_s(j,0)=exp(-eta(s)|j|)/D(s). Substituting into the variance difference and using Laplace asymptotics at s=0, where eta'(0)=1/D(0)>0, yields

Delta v_r ~ C exp(-2 eta(0) r)/sqrt(r),
C = kappa/[2 sqrt(2 pi) D(0)^(3/2) (1+kappa(1/D(0)+1/omega^2))].

For fixed positive mass and frequencies, this is an exact leading asymptotic. The finite-support fidelity obstruction then has an exponential-square tail, proportional to exp(-4 eta(0) r)/r. As mu approaches zero, eta(0) approaches mu, so this control is not uniform in the massless limit. No gapless infinite-line ground state is assumed here. A local birth followed by physical propagation may approximate a global vacuum; the formula distinguishes that approximation from exact readiness.

## 3. A coherent quiet comparator preserving all information

There is an exact global Gaussian repair. Set A=K1^(-1/4) K0^(1/4) and B=A^(-T). The block transformation S=diag(A,B) is symplectic. Direct multiplication gives AQ0 A^T=Q1 and BP0 B^T=P1 for P_i=K_i^(1/2)/2. Thus a Gaussian unitary sends the full old vacuum (including the decoupled newborn) exactly to the desired vacuum, while giving an invertible map for *arbitrary* old quantum states. All reference entanglement is conserved because the full transformation is unitary. To undo it, apply S^-1 and keep the newborn oscillator as a detached coherent record. This is not a local autonomous birth law: the canonical transformation is generally dense, necessarily disturbs the outside marginals, and is supplied. A useful next construction is a quasi-local time-dependent quadratic generator formed from A(s)=K(s)^(-1/4)K0^(1/4), L(s)=A'(s)A(s)^-1. Its Hamiltonian (p^T L q+q^T L^T p)/2 generates dq/ds=Lq, dp/ds=-L^T p. A gap controls the resolvent tails, but an exact fixed-range gate implementation is not shown.

In the inverse process, one cannot universally replace the detached oscillator by a purely classical record. Restrict its arbitrary states to an M-dimensional code and entangle it maximally with an untouched reference, with all other modes factored. If the ending transfers the removed state's information only to a D-dimensional record and leaves other modes fixed, exact entanglement recovery requires D>=M by Schmidt rank. A classical record alone is entanglement breaking (without a separate coherent memory or entanglement resource), and its overlap with the intended maximally entangled state is at most 1/M. Thus arbitrary quantum information in a removed wave requires a coherent record, not only the measured value of the terminating condition. This test says nothing about energy-constrained compression or information already encoded elsewhere.

## 4. Why a long wave loses little: exact entanglement-loss law for a homodyne ending

Use a complementary comparator with N world oscillators, W of them individually entangled with reference probes by equal two-mode squeezing r, and the rest vacuum. Define v=cosh(2r)/2, c=sinh(2r)/2. Let y be a unit real linear combination of all world q,p quadratures measured by ideal homodyne, then discard that measured canonical mode. Let f be the squared Euclidean weight of y on the witnessed modes (sum of squared q and p coefficients). Its variance is a=1/2+(v-1/2)f. Conditional reference covariance is vI - dd^T/a with ||d||^2=c^2 f. Passive symplectic rotations of the equally squeezed references rotate d to a single quadrature. Exactly one symplectic eigenvalue changes, to nu=sqrt(v(v-c^2 f/a)); all W-1 others retain v. Since the ideal conditional world and references remain pure, the total reference/world entanglement loss is exactly

Delta S = g(v)-g(sqrt(v(v-c^2 f/[1/2+(v-1/2)f]))),
g(x)=(x+1/2) log2(x+1/2)-(x-1/2) log2(x-1/2).

It is zero for f=0 and g(v) for f=1; it is monotone and linear to leading order in small f. As a controlled numerical illustration, at r=1, losses of 0.07, 0.08, 0.09 bits correspond to f=0.02780,0.03188,0.03600. This makes it possible for a fixed local end to cost little entanglement simply because most of its support lies outside the protected probes. It is NOT an extraction of f from Pass13155: evolved covariances and unequal mode occupations require the general Schur complement. In that general setting the change in conditional reference entropy is the classical-outcome Holevo information when outcomes are averaged; keeping a classical outcome cannot undo a projective reduction, whereas a coherent dilation can preserve quantum information. The measured conditional entropy is not itself proof of irreversible global loss.

## Reproduction and references

extra.py checks 12 finite graph/spring configurations (cycles up to 31 vertices and square tori up to 49), including the canonical transport and the exact resolvent integral. Direct covariance integral agreement is numerically checked; the extremely tiny tails are analytically positive even if direct floating-point subtraction is below precision. The chain calculation uses stable ratio integrals through distance 4096 for three positive masses, with relative asymptotic errors all below 0.00022. The witness law is checked on 108 random homodyne directions across three mode sizes and squeezing values. Ground-state covariance, symplectic transport and Gaussian conditional covariance follow established Gaussian quantum information (Weedbrook et al., https://doi.org/10.1103/RevModPhys.84.621; Williamson and symplectic measurement formulas). The rank-one graph resolvent obstruction, asymptotic and the quiet-birth/end diagnostics are the specific new controls here. The harmonic graph, added spring, oscillator clock and applied symplectic transport are supplied. No microscopic information law, actual gravitational dynamics or cosmological spectrum has been derived.
