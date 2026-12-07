# Bare moving-rail stability and tunnelling enhancement

The Gauss basis has \(q_j\in\{0,1\}\), \(a_j\in\{-1,0,1\}\), \(a_0=a_n=0\), and \(F_j=q_j+a_{j-1}-a_j\). The Hamiltonian is \(J\sum_{j<n}[q_j\ne q_{j+1}]+U\sum_{j<n}a_j^2+W\sum_j(F_j-1/2)^2\), with elementary rung flips of strength \(t\) and adjacent rail shifts of strength \(g\). Simultaneous \(q\mapsto1-q,a\mapsto-a\) is an exact symmetry.

## Uniform sector gap with all bare couplings nonzero

Change variables to \(d_j=q_j\oplus q_{j+1}\), \(b_j=(-1)^{q_j}a_j\), and root bit \(q_1\). Simultaneous complement toggles just the root bit. In each parity sector the basis is \(6^{n-1}\) product configurations, with exact diagonal (up to \(nW/4\))
\[
J\sum_j d_j+U\sum_j b_j^2
+W\sum_{j=1}^n \left((-1)^{d_{j-1}}b_{j-1}-b_j\right)^2
+2W\sum_j b_jd_j .
\]
At the ends \(b_0=b_n=0\). Rail hopping has the same adjacency in \(b\) as \(a\). Rung \(j\) flips its incident wall bits, reflects \(b_j\) if present, and multiplies the first rung's matrix element by sector parity. Hence the two blocks differ only at the left end. Introduce independent boundary signs via \(H(l,r)=H_{\rm bulk}-t(lL+rR)\), where \(l,r\in[-1,1]\) and \(L,R\) are the endpoint flips. The physical sectors are \(H(\pm1,1)\). Multiplication by \((-1)^{\sum d_j}\) conjugates \(H(l,r)\) to \(H(-l,-r)\).

At fixed \(U,J>0\), \(H(l,r)\) is a uniformly bounded, finite-range perturbation of the product Hamiltonian \(J\sum d_j+U\sum b_j^2\), whose single-cell gap is \(\min(U,J)\). For sufficiently small local \(t,g,W\), uniform in \(l,r\), Yarotsky's theorem gives each block a unique ground state and a positive gap \(\delta\) independent of \(n\). The open finite-volume setting is discussed in [Henheik–Teufel–Wessel, Section 2 and footnote 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8766402/). Their Theorem 3 also bounds the difference between the ground-state expectations of \(R\) in \(H(1,r)\) and \(H(-1,r)\) by \(Ce^{-\mu(n-2)}\). By Hellmann–Feynman, \(d[E(1,r)-E(-1,r)]/dr=-t(\langle R\rangle_{1,r}-\langle R\rangle_{-1,r})\). The difference vanishes at \(r=0\) by sign conjugacy, so the full-system doublet width is at most \(Ct e^{-\mu(n-2)}\). Its gap to the next level is at least \(\delta\) minus this width once the latter falls below \(\delta\). At \(t,g>0\) the full Gauss-basis matrix is irreducible and stoquastic, making the absolute ground state even. This proves a bare moving-rail doublet for an open weak-local-coupling region, not for the previous strong numerical point. No manufactured unitary conjugacy to a decoupled Hamiltonian was used.

On the separate \(g=0\) slice, integer \(F_j\) makes \(W[(F_j-1/2)^2-1/4]=W F_j(F_j-1)\ge0\) for every \(W\ge0\). Every frozen nonzero rail block raises the spin Hamiltonian by at least \(U\), while \(a=0\) gives precisely the open Ising relay. This slice is uniformly gapped above its doublet for \(0<t<J/2\) at large enough \(n\).

## Exact leading coefficient at arbitrary rail mobility

Suppose \(J>2W\ge0\) and \(g>0\). At \(t=0\) aligned patterns share the rail Hamiltonian \(H_R\), with unique positive normalized vacuum \(\varphi_R\) and energy \(E_R\). For a proper nonempty flipped set \(S\), write \(w(S)\) for its number of wall bonds, and
\[
R_S=(H_R-E_R+Jw(S)+V_S)^{-1},\qquad
V_S=2W\sum_j a_j(q_{j+1}-q_j).
\]
The denominators are strictly positive since \(|V_S|\le2Ww(S)\). The small-\(t\) splitting at fixed \(n\) is \(2t^n A_n+O(t^{n+2})\), with \(A_n=\sum_\pi\langle\varphi_R,R_{S_{n-1}}\cdots R_{S_1}\varphi_R\rangle\) over all \(\pi\) flip permutations. No folded paths enter at the first nonzero order: every rung must flip exactly once. Complement symmetry equates diagonal self-energies. The transformation \((-1)^{\sum q_j}\) sends \(t\mapsto-t\) and multiplies complement parity by \((-1)^n\), yielding the remainder order in the parity-energy difference.

The inverse denominators are entrywise nonnegative (positive definite stoquastic matrices). Comparing the potential entrywise against \(-2Ww(S)\) using the inverse resolvent identity yields \(A_n\le(2/(J-2W))^{n-1}\). The factor \(2^{n-1}\) comes from integrating \(\exp(-\sum_{\{i,j\}}|s_i-s_j|)\) over all flip times after pinning one site time at zero. One partition by flip orders gives the denominator sum; a change of coordinates to edge-time differences on the path gives independent integrals of \(e^{-|s|}\).

More strongly, \(A_n>(2/J)^{n-1}\) for \(W,g>0,n\ge2\). Represent every inverse as the integral of a decaying exponential. Under the positive-ground-state Doob transform of \(H_R-E_R\), the product contraction is a stationary continuous-time Markov path average, with the weight \(\exp(-\int V_{S(\tau)}(a(\tau))\,d\tau)\) and deterministic damping from the \(Jw\) terms. The law is reflection invariant, but each \(V_S\) is reflection odd. Thus the average equals an average of \(\cosh(\int V\,d\tau)\), strictly greater than one on a positive measure of histories with nonzero integrated potential. This enhances the leading coefficient relative to \(W=0\), without changing order \(n\). It is not monotone in mobility: at \(g=0\) the aligned rail vacuum is \(a=0\) and the baseline is exact. As \(g\to\infty\) at fixed \(n\), the rail excited gap grows like \(\sqrt2 g\); the odd potential still has zero rail-vacuum expectation. The Schur complement gives \(R_S=(Jw(S))^{-1}|\varphi_R\rangle\langle\varphi_R|+O(1/g)\) in norm, returning \(A_n\) to baseline. A finite optimal mobility exists for the leading coefficient, but neither this optimum nor the \(t\)-expansion is certified uniform in \(n\).

