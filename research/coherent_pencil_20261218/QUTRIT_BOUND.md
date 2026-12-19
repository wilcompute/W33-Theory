# The one-click-port qutrit bound

This is a state preparation result with **threefold postselection**. A click at the auxiliary output alone cannot certify one photon in each data block. The [exchange protocol](EXCHANGE_CLOCK.md) prepares the same target in another encoding. The resource counts for a gate and a source differ drastically.

## Claim

Inject three indistinguishable single photons into distinct inputs of any passive interferometer with vacuum elsewhere. Fix two disjoint triples of data rails and one auxiliary output mode. Accept one photon in each triple and one in that mode. If the conditional pure state on the two triples is maximally entangled, the acceptance probability is at most **1/8**. Seven modes attain it.

This scope excludes summing over different auxiliary outputs, additional nonvacuum resources and adaptive networks. For context see [Tichy et al. on postselected entanglement](https://pure.au.dk/ws/portalfiles/portal/68374321/pdf). No priority claim is made.

## Proof

Restrict the interferometer to its three occupied columns. Call the data rows A and B and the auxiliary row $c^T=(a,b,d)$. Input phases make c real and nonnegative without changing probabilities. Put $r=c^Tc$. The coefficient matrix of accepted amplitudes, by expanding the three-photon permanent, is

$$X=A M B^T,\qquad M=\begin{pmatrix}0&d&b\\d&0&a\\b&a&0\end{pmatrix}.$$

Suppose $X=\sigma W$ for a unitary W and $\sigma>0$. Absorb W in A. Then $p=3\sigma^2$. The columns satisfy $A^\dagger A+B^\dagger B\le I-cc^T=D^2$, so $r<1$ and $abd>0$ by invertibility. Write $A=U D$, $B=V D$, $N=D M D$. Now $U^\dagger U+V^\dagger V\le I$ and

$$\sigma N^{-1}=V^T U.$$

For a real unit eigenvector x of N with least absolute eigenvalue m, $\sigma/m=|(Vx)^T Ux|\le(\|Vx\|^2+\|Ux\|^2)/2\le1/2$. Thus it suffices to show $m^2\le1/6$.

By congruence N has eigenvalues $-u,-v,w$ with u,v,w positive. Its trace and determinant give

$$u+v-w=6abd,\qquad uvw=2abd(1-r).$$

* For $r\le1/2$, $m^3\le 2(r/3)^{3/2}(1-r)$ by AM–GM. The right side increases up to $r=3/5$, so here it is at most $(1/6)^{3/2}$.
* For $r\ge1/2$, dividing gives $3/(1-r)=(1/u+1/v)/w-1/(uv)$. Replacing w by m bounds this above by $1/m^2-(1/m-1/u)(1/m-1/v)\le1/m^2$. Again $m^2\le1/6$.

Consequently $p\le3m^2/4\le1/8$. Equality requires $a=b=d=1/\sqrt6$. With J the all-ones matrix divided by three and $K=I-J$, choose

$$A=K/\sqrt2+J/2,\qquad B=-K/\sqrt2+J/2.$$

The stacked columns are orthonormal and $X=I/(2\sqrt6)$. With only two independent single photons, the accepted matrix is a sum of two outer products and cannot reach rank three.

## Circuit and checks

optical_exchange.py completes the isometry by QR. Apply the diagonal signs first, then the inverse of each listed elimination rotation in reverse order. All 21 angles and signs are in optical_exchange.json. Zero angles may be skipped in ideal operation. For the noise test each of the 21 rotations is followed by an independent Gaussian phase on its first rail. With 512 trials at 0.05 rad RMS, the acceptance-weighted fidelity is about 0.9934. Uniform independent transmission 0.90 and detection efficiency 0.85 give a zero-noise recorded probability of $(0.90\cdot0.85)^3/8=0.05596214$. This assumes no dark counts, multiphoton emission or distinguishability. The apparent stability of acceptance under phase noise cannot certify fidelity.

optical_bound.py checks the identities on 12000 row choices, optimizes the bound and tests 3000 random complex nine-mode isometries. For an unequal Schmidt spectrum, a local contraction can reduce each singular value to the smallest, so the filtered rate obeys the same upper bound.

## Implementing the whole gate

For comparison, use one photon per four-rail block, ideal number resolving ancillary heralds and independent [nonlinear sign gates](https://arxiv.org/abs/quant-ph/0006088). The three-port in the JSON has heralded amplitudes $(1,1,-1)/2$ on occupations 0,1,2 by explicit permanents. Interfere two rails on a balanced splitter, apply one such gate per arm and undo the splitter. Bunching of the two-photon input gives the controlled minus sign with amplitude 1/4 for every successful computational input.

Change each block into the two commuting Pauli factors. The Bell transform diagonalizes the exchange. The bitwise controlled phase needs six negative rail pairs after parity cancellation. Two Bell transforms cost twelve controlled signs per pulse. Each of two angle-dependent conditional phases uses two CNOTs costing four signs each, via the identity $2xy=x+y-(x\oplus y)$. Two pulses therefore cost 56 controlled signs, with ideal joint herald probability $16^{-56}$. This direct compilation is impractical. It assumes ideal heralding throughout and does not model false heralds in a lossy cascade. The efficient circuit above only prepares the target and postselects on the data outputs.
