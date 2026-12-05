# A gravity closure false positive: exact infrared brackets hide an unavoidable UV defect

This is a spatial-diffeomorphism subalgebra test, not a claim to represent the complete ADM constraint algebra or a substitute for the nonuniform lapse experiment. The latter checks what vector field geometry predicts; this control asks whether agreement on every smooth probe tested diagnoses exact finite-dimensional closure. For physical motivation see [Teitelboim's path-independence argument](https://doi.org/10.1016/0003-4916(73)90096-1).

On the circle let L_f=f∂+(1/2)f' act on half-densities in the standard positive L² norm, so real f gives a skew-adjoint generator. Direct differentiation gives [L_f,L_g]=L_(fg'−gf'). For A=L_sin, B=L_cos, C=L_1 the three commutators are [A,B]=−C, [B,C]=A, [C,A]=B. This is a real noncompact three-generator Lie algebra. For any finite-dimensional skew-Hermitian matrices the real Hilbert–Schmidt inner product is invariant: ⟨[A,B],C⟩=⟨A,[B,C]⟩. Exact closure would give −||C||²=||A||², forcing C=A=B=0. This rules out a nontrivial all-state exact infinitesimal representation of this algebra on one finite positive-norm register. It does not rule out discrete subgroup actions, infinite-dimensional spaces, classical nonlinear phase spaces, or a limit on a growing physical domain.

## Exact sharp error at finite Fourier cutoff

On basis |n>, n=−K,…,K, set C|n>=in|n>. The natural covariant generators obey T+=B+iA and T−=B−iA=−T+†. Exact commutation with C implies T+ can only raise one step. Write T+|n>=i b_n|n+1> (allow phases, using a_n=|b_n|²). The continuum a_n=(n+1/2)². At the endpoints set a_K=a_(−K−1)=0. The other two commutators remain exact for arbitrary weights, and the diagonal residual D=[A,B]+C is
    D|n> = i [n−(a_n−a_(n−1))/2] |n>.
A hard cutoff uses the continuum weights on every internal link. It yields D=0 on every |n|<K, while at ±K the residual magnitude is (K+1/2)²/2. Thus an entire band of apparently successful loop controls coexists with a growing worst-case error.

Demand the exact continuum generator action on all modes |n|≤M (0≤M<K), including the outgoing links to ±(M+1); keep both brackets with C exact universally. The optimal possible operator norm of D in this class is
    d* = max{K, (K+1/2)²/[2(K−M)]}.
The term K is forced since the raising weight at n=K necessarily vanishes, so D_K/i=K+a_(K−1)/2. The total residual on n=M+1,…,K is (K+1/2)²/2 by telescoping and a_M fixed, so its maximum is at least the average. To attain both bounds simultaneously, keep the prescribed a_n for 0≤n≤M, and at n>M set a_n=max(0, a_(n−1)+2(n−d*)). This sequence never increases in the tail and reaches zero at n=K because the available total drop is sufficient. Where positive, the residual is d*; at or after clipping, the residual lies between n and d*. Mirror a_(−n−1)=a_n by symmetry. The construction uses square roots of nonnegative rational squared weights and is a valid skew-adjoint representation of the two exact brackets.

At K=256, M=128, the same infrared test yields zero before and after redesign, but the best all-state defect drops from 32896.125 to 257.0009765625, exactly factor 128. An exact certificate checks the formula using rational arithmetic for every cutoff K≤69 and its every allowed inner band, and verifies larger examples. These are dimensionless errors in fixed circle units; high modes are deliberately outside the convergent physical window. The full benchmark should report both the smooth-sector bracket and which modes the higher-energy error lives on, and not mistake low-mode results for uniform convergence or a C*-algebraic no-go against continuum gravity.

Replay: python uv/closure.py.
