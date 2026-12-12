# Cartan-covariant occupation clock: exact recovery through the first collision

Baseline 0632180991fb8ff88824ea6d1b46d39586b899c4. 1000 commits enumerated for the seven-day range; latest 200 subject lines and targeted prior work examined, full patch export initiated but not individually reviewed. The primary checkout had pre-existing changes; no reset, stash, or forced update. Related prior: analysis/2026-11-30_protected_generator_locality.md (exact generator obstruction), recent covariant H27 erasure recovery and clock Fisher work. This is an independently constructed comparator, not a novelty or TOE priority claim.

## Code and loss law
For q>=2, m>=0, s>=1, N=qm+s, encode |a> in the normalized symmetric occupation vector n_a=m*1+s*e_a. For any traceless diagonal h, sum_j h_j V = V s h (h_j acts on site j), hence exact continuous Cartan covariance. This is not full SU(q) covariance. A known erasure of t sites, without the erased internal state, has Kraus branches indexed by occupations k of the erased sites, with |k|=t and
p_a(k)=prod_i binom(n_ai,k_i)/binom(N,t),
K_k|a>=sqrt(p_a(k))|n_a-k>. This follows by symmetric-state Schmidt decomposition; impossible occupations have probability zero. Exchangeability removes dependence on the erased site labels.

## Exact recovery for t<s
A collision n_a-k=n_b-l for a!=b implies k-l=s(e_a-e_b), requiring t>=s. For t<s the survivor occupations identify the pair (a,k) without measuring a: a decoding isometry maps them to |a>|k>. The induced logical channel is dephasing, with common off-diagonal multiplier c=sum_k sqrt(p_0(k)p_1(k)). Thus optimal maximally mixed entanglement fidelity F_e=(1+(q-1)c)/q. This is also optimal worst-input entanglement fidelity: for the constructed channel F_e(rho)=c+(1-c)sum_a rho_aa^2, minimized at uniform diagonal, and no channel can outperform the maximally mixed upper bound.

For any recovery with Kraus R_j, the vectors r_(a,k)=(<a|R_j|n_a-k>)_j have norm <=1 by trace preservation. The triangle inequality bounds the contribution of each loss k to q^2 F_e by (sum_a sqrt(p_a(k)))^2, attained by the isometry. This proves optimality, not merely a decoder simulation.

For t=1, c=((q-2)m+2 sqrt(m(m+s)))/N. The pairwise trace distance of the erased site states is s/N. In fact this saturates a universal worst-site distinguishability lower bound for any encoding of two logical states having total occupation-charge expectations differing by s: sum_j delta_j=s for local projectors, hence some site has trace distance >=s/N. This is not a universal fidelity bound.

For fixed s,t<s and m tending to infinity, 1-c=q t s^2/(4N^2)+O(N^-3), using the leading multinomial score at p_i=1/q (hypergeometric finite population corrections are O(N^-1) in that score coefficient). Hence 1-F_e=(q-1)t s^2/(4N^2)+O(N^-3). At t=1 this also follows directly from the exact square-root formula. The t>1 asymptotic is checked numerically; no uniform-in-t claim.

A uniform coherent logical state under traceless h has ideal QFI 4 Var(sh). The recovered state has eigenvalues (1+(q-1)c)/q and (1-c)/q with multiplicity q-1. Its QFI fraction is q c^2/(2+(q-2)c), from the spectral SLD expression. Same factor for the Cartan multiparameter QFI matrix. Nonzero variance assumed.

## Exact first collision t=s
The only shared survivor occupation is m*1, obtained from each a by erasing k_a=s*e_a. All other survivor occupations uniquely specify (a,k). Define p_h=binom(m+s,s)/binom(N,s) and p_l=binom(m,s)/binom(N,s), the latter zero when m<s. Let F_genie=(1+(q-1)c)/q, the hypothetical known-internal-loss-occupation upper bound. For the common survivor v, put x_a=norm((<a|R_j|v>)_j). Then sum_a x_a^2<=1. In each exceptional branch k_a, q^2 F_e contribution <= (sqrt(p_h)x_a+(q-1)sqrt(p_l))^2. Summing, using Cauchy-Schwarz, this is maximized at x_a=1/sqrt(q). The maximum is achieved by a recovery isometry taking v to q^-1/2 sum_a |a>|k_a>, and all unique survivors to their original |a>|k>. These outputs are mutually orthogonal. Therefore
F_opt = F_genie - [(sqrt(p_h)+(q-1)sqrt(p_l))^2 - (sqrt(p_h/q)+(q-1)sqrt(p_l))^2]/q.
This is exact optimal maximally mixed entanglement fidelity at t=s, not a worst-case claim. For t>s the general collision graph requires a different optimization; genie upper bound only.

## Evidence and limits
The standard-library verifier and frozen JSON cover 204 parameter cases on TheHeavyCrown, q=2,3,4, m=0,1,4,16, s=1..4 and t through min(s+1,N). Probabilities are exact rational; fidelity evaluations use floating point square roots. The server independently computed selected hypergeometric cases and asymptotic scaling. Example q=3,m=4,s=3,N=15: F_opt at t=1,2,3 is 0.9814668997, 0.9605204146, 0.9048903771; genie at t=3 is 0.9366389262. For t=4 there are three ambiguous survivors, only genie bound reported. For N=3075,t=2,s=3, F_opt=0.9999990483. This is conditioned on known erasure count and location, not a complete loss-rate or preparation cost model. Physical carriers are N distinguishable q-level systems or a suitable symmetric-particle loss model; not a single photon with N independent subsystems. No emergent spacetime, GR, Standard Model parameters, or continuous non-Abelian gauge dynamics derived.

Related established work: Faist et al., Continuous Symmetries and Approximate Quantum Error Correction, https://doi.org/10.1103/PhysRevX.10.041018 ; Zhou, Liu, Jiang, https://doi.org/10.22331/q-2021-08-09-521 ; Lin et al., Covariant Quantum Error-Correcting Codes with Metrological Entanglement Advantage, https://doi.org/10.1103/dttc-ksdn . Symmetric occupation codes belong to the thermodynamic/Dicke-code family; no priority claimed for that construction. The explicit q-ary first-collision decoder and formula are the focus of this pass.
