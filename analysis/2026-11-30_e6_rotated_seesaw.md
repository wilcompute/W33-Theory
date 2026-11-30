# Rotating the light doublet changes the native E6 neutrino rank test

An explicit renormalizable supersymmetric \(E_6\) branch supplies mass to both sterile singlets. Its GUT-scale doublet rotation changes the test for active masses. In the real two-texture slice below, three heavy sterile pairs coexist with any active rank from zero to three. A massless direction occurs at a specific generalized family eigenvalue and still carries a calculable vectorlike admixture.

## A paired Higgs vacuum

Use \(27+\overline{27}+351'+\overline{351'}\) with the normalized singlets of Bajc and Susič's Table 1. In native notation the Higgs VEVs \(c_1,c_2\) point along \(S,N\), respectively. The \(f_1,f_2,f_3\) couplings are along \(NN,(NS+SN)/\sqrt 2,SS\). The \(f_4\) direction is the \(SU(5)\) adjoint in the \(SO(10)\) \(\mathbf{54}\) and \(f_5\) is the corresponding direction in the \(\mathbf{144}\). These identifications use the representation labels and the \(27^2\overline{351'}\) invariant, together with the native cubic \(-H_u(SH_d+NL)\). [Published E6 conventions and mass matrices, Table 1 and eq. (94)](https://arxiv.org/abs/1311.0775) · [Native Majorana rank test](2026-11-30_native_e6_majorana_rank.md)

Choose real paired superpotential coefficients, with masses \(m,M>0\) for \(27,\ 351'\), a common \(27^2\overline{351'}\) and conjugate coefficient \(\kappa\), and a common \(351'^3\) and conjugate coefficient \(\lambda\). On the real paired slice set \(c_1=d_1=e_2=f_2=e_5=f_5=0\) and \(c_2=d_2=c,\ e_i=f_i\) for \(i=1,3,4\). The four surviving F equations reduce to

\[
m+2\kappa f_1=0,\qquad Mf_1+\kappa c^2=0,\qquad
Mf_3+3\lambda f_4^2=0,\qquad M+6\lambda f_3=0.
\]

For \(m=M=6,\ \kappa=1,\ \lambda=\pm1\), this gives \(c=3\sqrt2,\ f_1=-3,\ f_3=-\lambda,\ f_4=\sqrt2\), in units of the chosen reference mass. The replay differentiates the unreduced singlet superpotential and finds all 14 derivatives zero and a singlet Hessian of rank 10 for each sign. Gauge invariance forces the F terms on SM nonsinglets to vanish at the SM-invariant point. Each representation and its conjugate have paired VEVs, so their D terms cancel generator by generator with canonical kinetic terms. The published branch and its electroweak Higgs problem are prior art. In particular, this minimal breaking sector needs an electroweak completion for doublet–triplet splitting. The rank calculation below keeps the native up-doublet operator and sets other electroweak neutral insertions to zero. This is a controlled matter-sector slice. [Original breaking sector](https://arxiv.org/abs/1311.0775) · [Renormalizable adjoint completion](https://arxiv.org/abs/1504.00904) · [Repo's different isolated Higgs construction](2026-11-16_E6_isolated_SM_Higgs_vacuum.md)

## The active rank is a family matrix polynomial

Let \(Y\) and \(F\) be real symmetric positive definite family matrices for the native cubic and the \(351'\) matter coupling. Take the electroweak up vertex to have texture \(Y\). At zero electroweak VEV the heavy positive-hypercharge doublet couples to \(A L+B H_d\), with \(A=cY,\ B=bF,\ b=-3f_4/(2\sqrt{15})\) in the published lepton convention. The corresponding down-color coefficient is \(b_D=f_4/\sqrt{15}\). The light-doublet embedding and its kinetic metric are

\[
Q=\begin{pmatrix}\mathbf1\\-R\end{pmatrix},\qquad
R=B^{-1}A,\qquad G=Q^\dagger Q=\mathbf1+R^\dagger R .
\]

Couplings to \(N\) and \(S\) are respectively \(uY\) and \(-uR^TY\) in this basis, up to field phases that preserve the displayed mass convention. Put \(C=YF^{-1}Y\). Integrating out the steriles gives the exact zero-momentum tree-level Schur complement

\[
M_{\nu,0}=-u^2\left(\frac{C}{f_1}+\frac{R^TCR}{f_3}\right)
         =-u^2 C\left(\frac{\mathbf1}{f_1}+\frac{R^2}{f_3}\right).
\]

The second equality follows from \(R^T C=CR\). Eliminating the heavy doublet creates no additional \(SS\) term, since only its negative-hypercharge member couples to a sterile at order \(u\) and the relevant diagonal entry in the inverse vectorlike block is zero. The leading canonically normalized coefficient is \(G^{-T/2}M_{\nu,0}G^{-1/2}\). Electroweak heavy admixtures further correct the kinetic operator. Invertible field normalization preserves the exact zero-mode count.

Since \(R\) is similar to a real symmetric definite matrix, it is diagonalizable with real eigenvalues. Equal signs of \(f_1,f_3\) ensure full rank. For opposite signs an eigenvector \(Rv=rv\) lies in the massless subspace precisely when \(r^2=-f_3/f_1\). For the example with \(\lambda=-1\), the positive generalized eigenvalue of \(Yv=zFv\) at cancellation is \(z=1/(6\sqrt5)\). Three noncommuting-family examples and one aligned example traverse all four active ranks, despite exactly six sterile and twelve total heavy states in every example. The replay compares the formula with the direct \(15\times15\) neutral mass matrix over exact algebraic numbers. The earlier \(S\)-aligned chart lacks the second term because its GUT-scale light family is purely \(L\).

## A correlated matter-sector observable

A cancellation eigenvector has \(\|H_d\|^2/\|L\|^2=r^2\) at the heavy threshold. Thus the vectorlike doublet fraction is \(r^2/(1+r^2)\). The corresponding direction in the light down-color subspace has mixing amplitude of magnitude \(3/2\) times as large, and fraction \(9r^2/(4+9r^2)\). For the exact examples these are \(1/4\) and \(3/7\). This statement compares matched family directions before separate charged-lepton and quark mass diagonalization. The exact electroweak massless eigenvector also has nonzero sterile admixture. A vanishing tree-level Majorana mass therefore leaves a nonzero heavy-neutrino mixing on this branch.

The cancellation values follow from chosen superpotential coefficients and generalized family eigenvalues. Their radiative stability, charged-sector compatibility, and selection by the W33 substrate are open. The solvable point supplies a target for the parallel Standard Model candidate and distinguishes exact mass cancellation from physical sterile decoupling.

The zero is linearly sensitive to a relative Yukawa shift. For one family with \(Y=1\) and \(F=6\sqrt5\,t\), holding the vacuum fixed, the leading canonically normalized signed mass divided by \(u^2\) has derivative \(1/(12\sqrt5)\) at \(t=1\) in reference-mass units. The physical light mass starts at the absolute value of this linear term. This quantifies a tuning in the absence of an additional symmetry or spectrum constraint.

Replay with: python analysis/toe_20261130_e6_rotated_seesaw.py
