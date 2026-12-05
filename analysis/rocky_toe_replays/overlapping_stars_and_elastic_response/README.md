# Overlapping stabilizer recovery and same-expansion tensor response

Base: [50f0a3e1](https://github.com/wilcompute/W33-Theory/commit/50f0a3e1d5ea8e365d43b1d40b7ac9c8459a110e). Run `python3 replay.py` (standard library only). These are exact code-state results and numerical linear EFT controls, respectively. Neither is a claim of fault-tolerant recovery of an arbitrary logical input, a derived microscopic elastic medium, or a physical TOE.

## 1. Exact thermal recovery over every buffer channel

Let \(\rho_{ABC}\) lie in the algebra spanned by a finite commuting Pauli stabilizer group \(G\), and suppose \(\rho_{AB}=I_{AB}/d_{AB}\). Define recovery fidelity using the **squared** Uhlmann convention. Every possible buffer channel \(B\to BC\) gives \(I_A/d_A\otimes \sigma_{BC}\), and any such state is possible by replacement. Then

\[
M=\operatorname{Tr}_A\sqrt\rho,qquad
F_{\rm opt}=\frac{\operatorname{Tr}M^2}{d_A},\qquad
\sigma_{\rm opt}=\frac{M^2}{\operatorname{Tr}M^2}.
\]

**Proof.** Average over conjugation by the Pauli centralizer of \(G\). The target is fixed, and monotonicity under that average means there is an optimal averaged candidate. The average projects the operator space onto the span of \(G\) by character orthogonality (Pauli symplectic double annihilator); it preserves the \(I_A/d_A\otimes\sigma\) form. The surviving candidate belongs to the commuting algebra, so its root fidelity is \(\operatorname{Tr}(M\sqrt{\sigma})/\sqrt{d_A}\). Hilbert–Schmidt Cauchy–Schwarz gives the bound. The proposed optimizer attains it, since \(M\) contains only stabilizers supported on \(BC\). The argument also applies to prime-dimensional Weyl groups.

**Computable form.** For \(r\) independent qubit checks let \(p_x\) be the probability of joint syndrome \(x\in\mathbb F_2^r\). Define \(h_g=2^{-r/2}\sum_x(-1)^{g\cdot x}\sqrt{p_x}\). Expanding \(\sqrt\rho\) gives coefficients \(h_g/\sqrt{d_{ABC}}\). Partial trace and orthogonality give \(F_{\rm opt}=\sum_{g|_A=I}|h_g|^2\). This is a square-root-syndrome Fourier mass on the kernel of the restriction to \(A\); no diagonalization in the physical Hilbert space is needed. For independent identical parity biases \(t\), it is a weight enumerator of that kernel evaluated at \(a^2=(1+\sqrt{1-t^2})/2\) and \(b^2=1-a^2\). Correlated syndrome probabilities can be used without factorizing them. For one fully crossing parity of bias \(u\), it recovers \((1+\sqrt{1-u^2})/2\), and the uniform replacement in the parallel report is optimal. At zero temperature this agrees with the stabilizer entropy formula below.

### Native pair of point stars: a third check and a reversal

Take two PG(3,3) point stars, each of size 13, intersecting in one line \(\ell\). Their 25-line union supports **three** independent checks, not just the two point \(X\)s: it also supports their symmetric difference as a \(Z\) check. The point-plane pencil proof: the XOR of 13 plane checks incident to a point is its star complement, since a line through the point is counted four times and every other line once. XOR the two pencils; they share four planes, so the result is a product of 18 plane checks. The rank certificate checks all 780 point pairs, with separate elimination of the binary point and plane incidence rows truncated to the complement.

Let \(A\) be one endpoint line, \(B\) a different line in the union, \(C\) the remainder. The selected two-line \(AB\) has no check. When \(A=\ell\), the two point checks restrict to the same \(X\) and the \(Z\) is trivial on \(A\); two independent whole checks are retained on \(BC\). When \(A\ne\ell\), one point check restricts to \(X\), the pencil check to \(Z\), and only the other point check survives on \(BC\). Thus the optimal zero-temperature squared fidelity is respectively **1/2 and 1/4**, even though the entire 25-line target (not just its spectrum) is unchanged. Uniform replacement gives 1/8 for both. The two arrangements also have distinct zero-temperature CMI (1 and 2 bits); this does not assert that CMI misses the distinction.

For equal excitation cost \(\Delta\), group moments for a product of \(j\) checks are \((t^j+t^{40-j})/(1+t^{40})\), \(t=\tanh(\beta\Delta/2)\), from the one all-check dependency in each of the independent X and Z sectors. Use \(j=1,2\) for point checks and product, and \(j=18\) for the pencil check. The **ordering reverses with temperature**: at \(\beta\Delta=2\) the shared and exclusive endpoints give .709983 and .824001; at 4 they give .528697 and .490338. A continuity crossing lies between these two values; no uniqueness is needed. At moderate temperature, the 18-check \(Z\) parity is weak and the coincident endpoint bears two fairly strong point parities. At low temperature, the independent \(Z\) restriction becomes costly for the exclusive endpoint.

Recovery convention: [Seshadreesan and Wilde](https://arxiv.org/abs/1410.1441). Related exact recoverability for flat stabilizer states (more general regions), and thermal toric-code examples: [Hsieh, Kim, Sang and Song, Apps. C–D](https://arxiv.org/abs/2612.00971). The calculation here is the finite-temperature Fourier formula in the maximally mixed AB case and its PG(3,3) specialization.

## 2. Evolving-pressure bound and finite-wave-number contrast

In the supplied single adiabatic isotropic medium coupled to Einstein gravity, assume \(\rho+p>0\). Primes mean \(d/d\ln a\). Conservation gives \(c_a^2=w-w'/[3(1+w)]\), and \(c_L^2=c_a^2+4c_T^2/3\). Since \(m_T^2/H^2=6\Omega_s(1+w)c_T^2\), the exact local minimum allowed by nonnegative squared speeds is
\[
m_T^2/H^2\ge(9/2)\Omega_s(1+w)\max(0,-c_a^2).
\]
If both characteristic speeds must also be at most one, the exact allowed interval for \(c_T^2\) is
\[
\max(0,-3c_a^2/4)\le c_T^2\le\min(1,3(1-c_a^2)/4).
\]
It is nonempty exactly for \(-4/3\le c_a^2\le1\); endpoints with zero speed are marginal, not claims of strict dynamical stability. A stable shear-free trajectory with \(-1<w<-1/3\) obeys \(d\ln[-w/(1+w)]/d\ln a\ge3\), reaching \(w=-0.9\) from \(-2/3\) within \(\ln(4.5)/3=0.501359\) e-fold. The bound is for this single conserved component only.

Concrete equal-background pair: \(\rho_s=.525+.175b^{4/3}\) in units of today's critical density, \(b=a^{-3}\); add separately conserved dust with coefficient .3. Use \(F=-\rho_s-K(b)Q\) with the parallel report's shear invariant \(Q\); set \(K=0\) or \(K=9(\rho_s+p_s)/16\), giving \(c_T^2=0\) or \(1/4\) and \(c_L^2=1/3\) or \(2/3\). The same pressure history has \(w(1)=-2/3, w'(1)=-1\). Both yield identical \(E^2=H^2/H_0^2=.525+.3a^{-3}+.175a^{-4}\). The linear tensor equation in material coordinates is
\[
h''+(3+H'/H)h'+\frac{(k/H_0)^2 a^{-2}+8c_T^2(.175)a^{-4}}{E^2}h=0.
\]
For identical \((h,h')=(1,0)\) today, after one e-fold the fluid/solid amplitudes are 1/.965427477 at \(k=0\), .837489140/.805572303 at \(k/H_0=1\), and .427678008/.402919191 at 2. A single instantaneous strain contrast need not have the same interpretation at every frequency: at 4 both strains are negative, and the solid is larger in absolute amplitude. The replay checks step doubling for both amplitude and derivative. This is a finite-wave-number initial-value discriminator in linear theory, not a fitted cosmological transfer function or observational bound.

Primary references: [Battye and Moss, cosmological elastic perturbations](https://arxiv.org/abs/astro-ph/0703744); [Scherrer, barotropic evolution constraints](https://arxiv.org/abs/astro-ph/0509890).
