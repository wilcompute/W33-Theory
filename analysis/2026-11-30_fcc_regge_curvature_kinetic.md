# A curvature kinetic term restores the missing FCC Regge wave

The [constrained FCC Regge update](2026-11-30_fcc_regge_nyquist.md) loses a finite tensor branch at Nyquist, with its neighboring squared frequency diverging as the inverse fourth power of the momentum separation. A local quadratic kinetic term built from the spatial Regge deficits removes this obstruction. The formerly singular momentum line now has a uniform time-step bound, and the two bands can be checked directly at Nyquist. This is an explicit free action with a supplied coupling. Its nonlinear completion and derivation from the substrate remain open.

## The correction preserves linearized displacement symmetry

Let \(J_{\mathrm s}\) act on spatial squared edge perturbations. Its rows are the linearized spatial deficits, each multiplied by its hinge length divided by two in the chosen FCC units. This normalization makes the Laurent coefficients rational. The body-diagonal row is \(-3C\) in the convention of the [cell closure calculation](2026-11-30_fcc_regge_nyquist.md). The other rows include spatial hinges shared by primitive cells. The coefficient calculation checks \(J_{\mathrm s}G=0\) for the full vertex-displacement symbol \(G\).

In the same normalized variables as the earlier Regge Hessian \(H\), use

\[
H_a(t,\mathbf z)=H(t,\mathbf z)+a\,\frac{2-t-t^{-1}}{u}\,J_{\mathrm s}(\mathbf z)^\dagger J_{\mathrm s}(\mathbf z),
\qquad u=\tau^2.
\]

On the real torus the added term is the square of a first time difference of the spatial deficit field, with positive coefficient \(a\). It involves no edges carrying a time component. A direct Taylor test on discretized compatible metric perturbations gives \(J_{\mathrm s}=O(|\mathbf k|^2)\) there. The added symbol therefore starts at \(O(\omega^2|\mathbf k|^4)\) and leaves the leading continuum wave speed unchanged. Retain the spatial compatibility constraint \(C=0\). Mixed time and spatial derivatives also appear in continuum gravity models with a preferred foliation. The present correction uses a spatial Regge curvature and an explicit discrete time difference. [Regge curvature as a discrete elasticity operator](https://arxiv.org/abs/1106.4266) · [Mixed-derivative gravity comparison](https://arxiv.org/abs/1410.6360)

## Exact restoration at Nyquist and a uniform bound on the singular line

At spatial character \((1,-1,-1)\), use the regular temporal gauge slice for \(t\ne1\) and eliminate the body diagonal with \(C=0\). The determinant of \(t\) times the \(10\times10\) reduced symbol is

\[
-\frac{81t^7(t-1)^2}{16u^{10}}
\left[3a(t-1)^2+tu\right]
\left[(80a+3)(t-1)^2+8tu\right].
\]

Thus the squared frequencies in \(\lambda=(2-t-t^{-1})/u\) are \(1/(3a)\) and \(8/(3+80a)\). At \(a=1/20\), they are \(20/3\) and \(8/7\). Both are finite and distinct. At \(u=1/64\) the unprojected system with the compatibility multiplier has rank 12 at \(t=1\), consistent with four gauge directions and zero stationary physical modes there.

Along \((1,z,z^{-1})\), write \(c=(z+z^{-1})/2\). The corrected determinant keeps the prefactor of the previous calculation and replaces its dispersion polynomial by \((A\lambda^2-B\lambda+C_0)/800\), where

\[
\begin{aligned}
A&=288c^5+1536c^4-5184c^3+12416c^2-13664c+7808,\\
B&=-3840c^4-30080c^3+103680c^2-127360c+57600,\\
C_0&=12800(1-c)^2(5-c).
\end{aligned}
\]

Substituting \(c=(1-y)/(1+y)\) and multiplying by the appropriate powers of \(1+y\) gives polynomials with nonnegative coefficients and positive leading terms for \(A,B,C_0,B^2-4AC_0,9A-B\). Hence both roots are real and positive for \(-1<c<1\) and each is less than \(B/A<9\). The exact endpoint has the finite frequencies above. Consequently \(\tau\le2/3\) keeps both wave roots on the unit circle along this line, wherever the underlying local Regge Grams are nondegenerate. This is a bound for the line that previously admitted no positive uniform time step. At a nonzero spatial character the choice of temporal singleton as gauge pivot degenerates at \(t=1\). Replacing it with the time-plus-second-spatial edge changes the pivot factor from \(t-1\) to \(tz-1\), removing the apparent \((t-1)^2\) determinant factor at \(t=1\).

## Three-dimensional spectral controls

The replay also evaluates \(12^3\) and \(17^3\) Fourier grids for \(u=1/64\) and \(a=1/20\), using a valid spatial gauge pivot for each character. It fits the physical quadratic in \(t+t^{-1}\) and checks it against a fourth temporal sample. For repeated roots it checks the dimension of the kernel of the actual reduced symbol. For simple roots it refines the phase against that symbol and tests the on-shell derivative on the kernel. At all 6,639 sampled nonzero characters, there are two oscillatory modes with positive residue slopes in the chosen overall normalization. These grid checks leave the uniform energy norm, boundedness at every character, and nonlinear constraint closure open.

Replay with python analysis/toe_20261130_fcc_regge_curvature_kinetic.py.
