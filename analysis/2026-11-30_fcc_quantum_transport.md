# Positive quantum transfer and two-path curvature on the FCC lattice

The repaired FCC action has a bounded two-band spectrum on one exact momentum line. This note constructs a finite-range quantum system with those same bands and an explicit positive transfer operator. It also compares two symmetric curvature rules for the future and past Regge paths. A scalar boundary model gives a sharp reflection-positivity test that distinguishes the rules at the first order where their actions can differ.

## A local oscillator transfer with the two FCC bands

On spatial characters \((1,z,z^{-1})\), put \(c=(z+z^{-1})/2\). The [exact repaired determinant](2026-11-30_fcc_regge_curvature_kinetic.md) gives \(A(c)\lambda^2-B(c)\lambda+C(c)=0\) with real positive roots at every nonzero momentum on this line. Its discriminant factors as

\[
B^2-4AC=409600(1-c)^4R(c),\qquad
R(c)=72c^4+792c^3+1405c^2-3664c+3220 .
\]

The substitution \(c=(1-y)/(1+y)\) certifies \(R>0\) on the closed interval. The real reciprocal degree-eight polynomial \(z^4 R((z+z^{-1})/2)\) therefore has no unit-circle roots. Choose the four roots inside the disk, form a real polynomial \(q(z)\), and normalize at \(z=1\). Then \(q(z)q(z^{-1})=R(c)\). This is scalar spectral factorization, with uniqueness up to sign for this specified root choice. Define

\[
g(z)=640(1-c)^2z^{-2}q(z),\qquad
M=2A I_2,\qquad
K=\begin{pmatrix}B&g(z)\\g(z^{-1})&B\end{pmatrix}.
\]

The eigenvalues of \(M^{-1}K\) are the two FCC \(\lambda\)'s exactly. The real-space mass and stiffness have range at most five sites along the one-dimensional lattice conjugate to \(z\). \(M\) is positive definite including at the origin. \(K\) is positive definite at nonzero momentum and zero at constant momentum, which is fixed in the finite-volume Gaussian construction. This is a spectrum-matched realization with two supplied oscillator fields. A local map identifying their observables with the full FCC edge and matter operators remains open. [Spectral factorization theorem](https://uva.theopenscholar.com/files/james-rovnyak/files/p71.pdf) · [FCC dispersion certificate](2026-11-30_fcc_regge_curvature_kinetic.md)

For real field coordinates \(x,x'\) on successive time slices, take the Euclidean transfer kernel

\[
\mathcal T(x',x)=
 e^{-\tau x'^T K x'/4}
 \exp[-(x'-x)^T M(x'-x)/(2\tau)]
 e^{-\tau x^T K x/4},
\]

up to a positive normalization. The middle convolution has a nonnegative Fourier multiplier. The outer factors give the same positive multiplication on both sides, so \(\mathcal T\) is a positive operator. This proves reflection positivity across a time link for the oscillator model. The spectral transfer gap obeys \(\cosh(\tau E)=1+\tau^2\lambda/2\). Its limit is \(\sqrt{\lambda}\) in continuous time. The finite-step real-time Regge update has its original discrete-time dispersion. The replay checks the two Nyquist values and the rank-one reflected covariance Gram matrices of the transfer construction. [Reflection positivity and lattice transfer](https://www.math.caltech.edu/SimonPapers/93.pdf) · [Transfer operators in causal triangulations](https://arxiv.org/abs/hep-th/0002050)

## Two symmetric ways to combine the Regge paths

Let \(U_-,U_+\) be the past and future ambient loop holonomies in the edge-normal Lorentz group. On the identity branch their group midpoint is \(U_m=U_-(U_-^{-1}U_+)^{1/2}\). It is symmetric under exchange and covariant under a common frame conjugation. The two-dimensional spin lift has a direct formula since the square root of a determinant-one \(2\times2\) matrix \(D\) is \((I+D)/\sqrt{2+\operatorname{tr}D}\) on this branch. In the \(SU(1,1)\) matrix convention the rotational phase of a holonomy is \(2\arg\alpha\), where \(\alpha\) is the upper diagonal entry of its spin lift and \(|\alpha|=\sqrt{(1+U_{00})/2}\). For endpoint polar angles \(x,y\) the midpoint angle is

\[
\theta_m=\frac{x+y}{2}
+2\arctan\left(\frac{|\alpha_+|-|\alpha_-|}{|\alpha_+|+|\alpha_-|}
                    \tan\frac{y-x}{4}\right).
\]

The code checks this interpretation against the square root of the length-derived Lorentz transport. Around the planar flat slab, \(y-x=O(\varepsilon^2)\) and each boost modulus differs from one at order \(\varepsilon^2\), so \(\theta_m-(x+y)/2=O(\varepsilon^4)\). Both one-angle symmetric prescriptions agree through cubic order in the **squared** curvature action. The alternative \((x^2+y^2)/2\) includes the path variance \((x-y)^2/4\) and can differ at quartic order. For the [pure future length perturbation](2026-11-30_fcc_regge_curved_gauss.md) the exact quartic coefficient is \(187561947/16000000000000\), and finite transport reproduces it.

## Reflection positivity imposes a minimum path variance in a scalar boundary test

Take \(x,y\) as scalar angle data in separate halves of a reflected slab. Use an orientation that identifies the signed spatial angles under reflection. Consider the kernel

\[
K_{r,s}(x,y)=
\exp\left[-r\left(\frac{x+y}{2}\right)^2
          -s\left(\frac{x-y}{2}\right)^2\right],\qquad r,s\ge0.
\]

Positive definiteness for all angle samples holds exactly when \(s\ge r\). Indeed the factors depending on one endpoint only leave \(\exp[(s-r)xy/2]\), whose power series is a sum of positive rank-one kernels if \(s\ge r\). If \(s<r\), any two distinct samples give a negative determinant. In this scalar model the squared angular mean fails, and the mean of squared angles supplies precisely the minimum allowed variance. The numerical test uses actual angles from the FCC slab with the intrinsic spatial interface held fixed and the future lengths varied. Its mean-only reflection matrix has minimum eigenvalue \(-1.11\times10^{-4}\). This is a test of an angle kernel on its own. A calculation for the full edge-length measure requires a factorization across the spatial interface.

The compact relative-angle option \(\exp[\kappa\cos(x-y)]\) has nonnegative Fourier coefficients \(I_n(\kappa)\). With a constant-mode normalization and \(\kappa=1/\tau\), its transfer gaps approach \(n^2/2\) as \(\tau\to0\). The replay verifies this limit. It supplies a quantum rotor for the normal-relative rotation angle, whose relationship to propagating tensor excitations remains to be derived.

## A smooth central Lorentz weight cannot give the same positive kernel

Suppose \(\phi\) is a conjugation-invariant positive-type function on the connected \(SO^+(2,1)\), normalized at identity and \(C^2\) there. The identity Hessian \(S(X)=-\partial_t^2\Re\phi(e^{tX})|_{0}\) is nonnegative and invariant under adjoint transformations. Under a boost, the Lie-algebra directions \(J+K_y,J-K_y\) are scaled by opposite real exponents. Their norms in \(S\) must vanish. Conjugating by spatial rotations exhausts the Lie algebra, so \(S=0\). On each one-parameter subgroup, Bochner's theorem and the vanishing quadratic coefficient imply that the spectral probability measure is concentrated at zero. The group is generated by the one-parameter subgroups, and the positive-type Gram inequality propagates the identity value to products. Thus \(\phi\) is constant.

There is an explicit small-angle witness for a trace-squared candidate. On spatial rotations its weight is \(f(h)=\exp[-(2\cos h-2)^2]\). On angles \((-h,0,h)\), the vector \((1,-2,1)\) gives the Gram value \(6-8f(h)+2f(2h)=-24h^4+O(h^6)<0\). This locates the obstruction even though the candidate has magnitude at most one. The normal-relative compact rotor evades the central Lorentz assumption by carrying the time-normal data. A covariant quantum version would have to specify how those data transform and enter the gluing measure. [Bochner's theorem](https://www.tropp.caltech.edu/notes/Tro22-Matrix-Analysis-LN.pdf)

Replay with python analysis/toe_20261130_fcc_quantum_transfer.py and python analysis/toe_20261130_fcc_regge_two_sided.py.
