# Dimension-six and dimension-seven exchange on the native E6 massless subspace

The same heavy sterile states that cancel the tree-level neutrino mass leave two different low-energy imprints. In the real positive-definite family slice with a common native up Yukawa, the dimension-six kinetic correction is universal when restricted to the massless subspace. The dimension-seven lepton-number-violating amplitude in that subspace measures a compression of the inverse Majorana family texture. Complete cancellation makes this relation particularly simple. The first correction is proportional to the identity, while the second is proportional to the inverse native Yukawa matrix.

## Gauge-invariant matching through dimension seven

Use the source \(X_i=\epsilon_{ab}L_i^aH_u^b\), which is a gauge-singlet left-handed spinor. Below the heavy vectorlike doublet mass, let \(D=(D_N,D_S)\) be its couplings to the two sterile families, and \(M=\mathrm{diag}(f_1F,f_3F)\) their real symmetric signed mass matrix. In Minkowski signature the chirality-changing and chirality-preserving exchange functions, after removing the usual external spinor factors, are \(D M(M^2-p^2)^{-1}D^T\) and \(D(M^2-p^2)^{-1}D^\dagger\). Expanding about \(p^2=0\) gives the coefficients

\[
K_5=DM^{-1}D^T,\qquad C_6=DM^{-2}D^\dagger,\qquad K_7=DM^{-3}D^T .
\]

Choose the overall operator sign so the chirality-changing amputated kernel is \(K_5+p^2K_7+\cdots\). Then the gauge-invariant operators can be represented as \(\tfrac12 X^TK_5 X+\mathrm{h.c.}\), \(X^\dagger C_6 i\bar\sigma^\mu\partial_\mu X\), and \(\tfrac12 X^TK_7(-\square)X+\mathrm{h.c.}\), with Weyl spinor indices contracted. Signs used for the Majorana mass in other Lagrangian conventions can differ from this kernel sign. Ordinary derivatives act on the singlet product, so \(\square X=\epsilon[(D^2L)H_u+2(D_\mu L)(D^\mu H_u)+L D^2H_u]\). This matches one redundant gauge-invariant operator combination. A full nonredundant SMEFT table would also require light-Higgs projection and equations of motion in the chosen electroweak completion.

The physical four-point check avoids that basis choice. Take two all-incoming left-handed leptons with opposite weak components and two all-incoming Higgs fields with opposite weak components. Choose the routing that pairs each lepton with the opposite Higgs component. The crossed weak contractions then vanish because each contracts equal doublet indices. The coefficient of the Weyl spinor contraction in the surviving routing has a term \(s K_7\), where \(s\) is the paired lepton–Higgs invariant. It survives for massless external legs. In the broken effective theory \(C_6\) contributes to the neutrino kinetic operator after the Higgs takes a VEV and hence to charged-current nonunitarity after normalization. These statements concern the contribution from sterile exchange. Other heavy multiplets in an electroweak completion can generate further operators. [Broncano, Gavela and Jenkins, dimension-six seesaw EFT](https://arxiv.org/abs/hep-ph/0210271) · [Zhang, dimension-seven Green and physical bases](https://arxiv.org/abs/2306.03008) · [Dimension-seven contributions to neutrino mass](https://doi.org/10.1103/PhysRevD.104.035002)

## Two relations on the massless subspace

In the [rotated E6 slice](2026-11-30_e6_rotated_seesaw.md), set \(J=F^{-1}Y\), \(R=qJ\), \(q=c/b\) with \(b\) the vectorlike lepton Clebsch coefficient, and \(G=I+R^TR\) the light kinetic metric. The vertices are \(D_N=Y,\ D_S=-R^TY\). For a basis \(V\) of the tree kernel, \(JV=zV\) with a common positive \(z\) and \(r=qz\) satisfying \(r^2=-f_3/f_1\). In the real positive-definite slice this follows because \(J\) is similar to a positive symmetric matrix and the zero condition is quadratic in \(J\). The sterile admixture vectors satisfy

\[
F^{-1}D_N^TV=zV,\qquad F^{-1}D_S^TV=-rzV .
\]

Define \(G_V=V^TGV=(1+r^2)V^TV\), and put

\[
\gamma=\frac{z^2(f_1^{-2}+r^2 f_3^{-2})}{1+r^2},\qquad
\rho=f_1^{-1}+f_3^{-1}.
\]

Then \(V^TC_6V=\gamma G_V\). Choose \(W\) with orthonormal columns spanning the same subspace in the original Euclidean family coordinates. The canonically normalized dimension-seven coefficient on the kernel is

\[
\widehat K_7=\gamma\rho\, W^T F^{-1}W .
\]

The ratio follows by substituting \(r^2=-f_3/f_1\) into \((f_1^{-3}+r^2 f_3^{-3})/(f_1^{-2}+r^2 f_3^{-2})=\rho\). Thus each eigenvalue of \(|\widehat K_7|/\gamma\) lies in \([|\rho|/\lambda_{\max}(F),|\rho|/\lambda_{\min}(F)]\). The equal-magnitude opposite-sign limit gives \(\rho=0\). The absorptive and renormalization corrections beyond the tree exchange are separate from this bound.

Universality of the restriction still allows transitions to the massive active complement. The exact condition for their absence at dimension six is that \(F\) preserve the tree kernel. To see this, apply \(C_6-\gamma G\) to \(V\). The result is \(P(J^T)V\) with

\[
P(t)=\frac{z}{f_1^2}\,t+\frac{q^2z^2}{f_3^2}\,t^2-\gamma(1+q^2zt).
\]

One root is \(z\), and the other is negative since the leading coefficient is positive and the constant coefficient is negative. The spectrum of \(J^T\) is positive. Thus \((C_6-\gamma G)V=0\) precisely when \(J^TV=zV\). The left eigenspace is \(F\,\mathrm{im}(V)\) because \(J^T=FJF^{-1}\). The replay exhibits one exact noncommuting-family example with a transition to the complement and a commuting control without it. Both have two tree zero modes and a full-rank dimension-seven restriction.

For the paired vacuum \(f_1=-3M_{\rm ref}\), \(f_3=M_{\rm ref}\), complete cancellation requires \(F=6\sqrt5\,Y\). The entire light space then has canonical coefficients

\[
\widehat K_5=0,\qquad
\widehat C_6=\frac{I}{540 M_{\rm ref}^2},\qquad
\widehat K_7=\frac{Y^{-1}}{4860\sqrt5\,M_{\rm ref}^3}.
\]

If the same \(Y\) sets the up-type masses, the leading lepton-number-violating amplitude in this slice weights their inverse hierarchy, whereas the dimension-six restriction has no family splitting. Consequently the dimension-six restriction by itself cannot distinguish unitary flavor actions on the degenerate subspace at the repo's [Eisenstein point](PASS11928_EISENSTEIN_POINT.md). The orientation of the dimension-seven tensor relative to the charged mass matrices can. The relation between the charged mass eigenvectors and those residual charges remains open.

## A dimension-eight saturation test

The next chirality-preserving momentum moment is \(C_8=DM^{-4}D^\dagger\). On the normalized kernel it is \(\widehat C_8=\gamma\eta W^TF^{-2}W\) with \(\eta=f_1^{-2}+(f_1f_3)^{-1}+f_3^{-2}>0\). For \(\rho\ne0\) this yields

\[
\widehat C_8-\frac{\eta}{\rho^2}
   \widehat K_7\,\widehat C_6^{-1}\widehat K_7
=\gamma\eta\,W^TF^{-1}(I-WW^T)F^{-1}W\succeq0 .
\]

The excess measures the part of \(F^{-1}W\) outside the kernel. It vanishes precisely under the condition that removes the dimension-six transitions to the active complement. The complete-cancellation benchmark saturates this relation with \(\eta/\rho^2=7/4\); the rational partial-cancellation examples verify both saturation and a nonzero excess of rank one.

Replay with python analysis/toe_20261130_e6_seesaw_eft_moments.py.
