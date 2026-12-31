# Exact exchange-dependent operator front, with a special information speed

This is a new independent route, motivated by the user's distinction between
the maximal speed of an exchange process and the speed of its information.
It is a controlled random-circuit comparator, not a derivation of physical c.
Take U=cos(theta)I+i sin(theta) SWAP and t=sin²(theta). Independently twirl
each on-site operator space by local Haar unitaries between staggered
nearest-neighbor layers (a unitary 2-design suffices). This destroys off-diagonal
second-moment coherences between the identity and traceless subspaces and
isotropizes the latter. Hence ensemble averaged squared Hilbert-Schmidt
operator amplitudes have an exact stochastic support process on 00,01,10,11:

    00 -> 00
    10 -> 10: (1-t)^2; 01: t^2; 11: 2t(1-t)
    01 -> reflected transition
    11 -> 01 or 10: 2t(1-t)/(d^2-1) each; otherwise 11.

For the local traceless A, the commutator contribution [SWAP,A⊗I] is
orthogonal to both single-site subspaces, and squared norm twice that of A.
This proves the first active rows. Unitarity gives equal summed transition
weight in reversed support blocks (U† differs only by conjugation of the
swap phase; the nontrivial off-diagonal block sums agree also by
row/column normalization and reflection). Their dimensions 1,d²−1,d²−1,
(d²−1)² give the last row. Product Bernoulli occupation q=1−1/d² is invariant.

An exact sharp front is a probability measure with a rightmost active
site R, vacuum on the right, and independent occupation q to the left.
An outward bond 10 advances R one site with probability a=2t−t².
Conditioned on advancing, the site behind the new front is active with
probability 2(1−t)/(2−t). For a nontrivial t>0 this equals q iff

    t*=2/(d²+1).

At that same t*, direct multiplication of the inward bond distribution
(01 with weight 1−q, 11 with weight q) shows retreat probability
b=(1−q)a=t*²; conditioned on staying, the left site again has occupation q.
All other bonds leave the bulk product distribution invariant. Thus this
half-space shock family is exactly closed under the staggered evolution,
including mixtures over the front location. No assumption of rapid
equilibration is required for these prepared initial distributions.

The front has two orientation states O/I (outward/inward). Outward advances
and stays O with probability a, otherwise stays spatially and becomes I.
Inward retreats and stays I with probability b, otherwise stays spatially
and becomes O. With staggered parity this is exact. Its asymptotic mean
displacement per layer is

    v=(a-b)/(2-a-b)=t*.

The tilted 2x2 transfer matrix has rows (a exp(s),1−a) and
(1−b,b exp(−s)); its dominant eigenvalue satisfies
lambda²−(a exp(s)+b exp(−s))lambda+(a+b−1)=0.
Differentiating at zero gives (log lambda)'=t* and
(log lambda)''=t*(1+t*). So the exact asymptotic variance per layer is
t*(1+t*) and the diffusion constant in the convention Var=2Dt is half this.

For qutrits t*=1/5, v=1/5 sites per layer, Var/tick=6/25;
for qubits t*=2/5, v=2/5. The native order-three qutrit swap t=3/4
does NOT satisfy this sharp-front condition: behind a newly advanced
site occupancy is 2/5, rather than equilibrium 8/9.
Thus a generic primitive exchange generates a nontrivial internal front
shape, and exact causal support (one site/layer) is distinct from
this ensemble spreading speed. The theorem uses an already populated
equilibrium half-space, not a single initially local operator or a
fixed coherent circuit without twirls.

Verification: explicit two-site Weyl operator-basis transition matrices
for d=2,3,4 and four strengths (max residual 3e−15), exact rational
one-step closure for d=2,3,4,5,7, propagation of every 12-site support
configuration through four layers (max discrepancy 4.45e−16), full
1000-layer oriented-front distributions. Sources: Nahum, Vijay and Haah
arXiv:1705.08975 and related operator hydrodynamics research. The
particular partial-SWAP sharp shock strength and speed calculation are
the target here, not a claim of discovery of random-circuit spreading.
