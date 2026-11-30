# The rotated E6 seesaw zero survives supersymmetric thresholds

The [rotated native E6 seesaw](2026-11-30_e6_rotated_seesaw.md) can cancel two type-I contributions while all six sterile fermions remain massive. In the tested sector, split thresholds preserve that zero in the perturbative supersymmetric superpotential. Two distinctions then matter. A single soft mismatch controls the leading mass insertion for aligned flavor spurions. Meanwhile the tree-level lepton-number-violating exchange amplitude remains nonzero away from zero momentum.

## Supersymmetric wavefunction matching preserves the rank

Write \(X_i=L_iH_u\). With sterile chiral fields \(Z\), use \(W=\tfrac12 Z^TMZ+X^TDZ\), so \(W_{\rm eff}=-\tfrac12X^TKX\) and \(K=DM^{-1}D^T\). This describes the heavy-doublet projection followed by the sterile thresholds, without an independent ultraviolet \(X^2\) coefficient. Under \(X=P X'\) and \(Z=QZ'\), the coefficient becomes \(P^TKP\) because the sterile transformation \(Q\) cancels between the two vertices and the inverse mass. The same formula transports a pre-existing \(X^2\) coefficient. Successive tree-level thresholds are successive Schur complements, which agree with integrating out all the massive fields simultaneously. At a perturbative supersymmetric threshold, superpotential matching adds the holomorphic tree exchange and transforms its external legs together with those of the operators already present. An invertible external-leg matrix preserves rank. The exact replay separates the sterile thresholds, changes the light and surviving sterile bases between them, and preserves a two-dimensional active kernel. It checks the algebra underlying this conclusion. The loop matching rule is the published supersymmetric nonrenormalization result. [Antusch and Cazzato, one-loop SUSY seesaw threshold matching](https://arxiv.org/abs/1509.05604)

## Soft breaking measures one relative weight on the zero modes

In the rotated branch, let \(R=B^{-1}A\) and use the up-type Yukawa \(T\). Then \(D_N=T,\ D_S=-R^TT\), and \(K=K_N+K_S\) with \(K_i=D_i M_i^{-1}D_i^T\). Promote the five blocks \(A,B,T,M_N,M_S\) independently to chiral spurions \(J(1+\theta^2w_J)\). Their scalar weights \((a,b,t,n,s)\) carry units of mass. The \(\theta^2\) coefficient is

\[
K_{\rm soft}=(2t-n)K_N+\left[2t+2(a-b)-s\right]K_S .
\]

For columns \(V\) spanning \(\ker K\),

\[
V^TK_{\rm soft}V=-\Delta V^TK_NV,\qquad
\Delta=2(a-b)+n-s .
\]

This restriction transforms as a bilinear on the kernel. A spurionic redefinition of the light fields adds terms \(J^TK+KJ\), which vanish on restriction. In the real definite family slice, \(V^TK_NV\) is definite, so a nonzero mismatch lifts every zero direction at the level of this restricted soft operator. The common up-Yukawa weight cancels from \(\Delta\). Misaligned matrix-valued soft terms have more freedom. Already \(\delta M_N\) contributes \(-J_N^T\delta M_NJ_N\) for \(J_N=M_N^{-1}D_N^TV\). When \(D_N\) is invertible, \(J_N\) has full column rank and a left inverse, so this map reaches every symmetric kernel bilinear. The replay verifies both statements on a rational, noncommuting-family benchmark.

One can compute the effective mismatch for the paired Higgs branch **if** the Higgs superfields follow the holomorphic F-flat solution when the mass parameters and cubic coefficients are promoted to chiral backgrounds. For fractional weights \(w_m,w_M,w_\kappa,w_\lambda,w_Y,w_F\), substitution of \(c^2=mM/(2\kappa^2)\), \(f_4^2=M^2/(18\lambda^2)\), \(f_1=-m/(2\kappa)\), \(f_3=-M/(6\lambda)\) yields

\[
\Delta=2(w_m-w_M)+3(w_\lambda-w_\kappa)+2(w_Y-w_F).
\]

It is the logarithmic response of the relative interference strength. In that continuation, common mass weights and common cubic weights preserve the cancellation. The formula tests a mediation hypothesis. Kähler soft terms, the actual scalar vacuum displacement and the complete Higgs and neutralino spectrum require their own calculation.

This gives a specific test at the repo's Eisenstein flavor point. For a single family or a fixed family channel with scalar textures, write the relative interference ratio as \(\Xi=K_S/K_N\). If a modulus \(\tau\) controls the chiral coefficients, its auxiliary component contributes \(F^\tau\partial_\tau\log\Xi\) to \(\Delta\). If \(\Xi\) is holomorphic, nonzero and residual-invariant near an order-three fixed point, then in a local coordinate with \(z\mapsto\omega z\), its first permitted variation is \(O(z^3)\), so the linear soft mismatch vanishes there. The value constraint \(\Xi(0)=-1\) is independent. Applying this test requires deriving how both E6 exchange paths transform, since the repo's fixed-point hierarchy also constrains which Higgs directions preserve the residual action. [Repo Eisenstein point](PASS11928_EISENSTEIN_POINT.md) · [Joint charge and Higgs constraints](PASS11929_JOINT_RESIDUAL_LOCK.md) · [Moduli-induced soft terms and modular symmetry](https://academic.oup.com/ptep/article/2022/12/123B02/6835416)

## A finite contribution and an independent symmetry check

At leading order in the heavy-mass expansion, the aligned soft term induces a sneutrino lepton-number-violating squared-mass insertion \(b_\nu\) of magnitude \(|u^2 K_{\rm soft}^{\rm can}|\). For one neutral gaugino with mass \(m_g\), a common sneutrino mass \(m_\ell\), and a neutrino–sneutrino–gaugino vertex of magnitude \(g_v\), the single-insertion loop magnitude is

\[
|\delta m_\nu|
=\frac{g_v^2}{16\pi^2}\frac{|m_g b_\nu|}{m_\ell^2}
  \frac{1-r+r\log r}{(1-r)^2},
\qquad r=\frac{m_g^2}{m_\ell^2}.
\]

The kernel is positive for real \(r>0\) and equals \(1/2\) at \(r=1\). It follows by integrating \((1-x)/(1-x+rx)\) from zero to one. At the chosen one-family E6 cancellation point \(K_N^{\rm can}=-Y/(24\sqrt5\,M_{\rm ref})\). With \(Y=0.1,\ M_{\rm ref}=10^{16}\) GeV, \(|\Delta|=m_g=m_\ell=1\) TeV, \(u=174\) GeV and \(g_v=0.46\), the loop is \(3.78\times10^{-9}\) eV. This is an illustrative single-diagram magnitude. Aligned soft terms can set it to zero, and the complete softly broken theory can add further contributions. [Dedes, Haber and Rosiek, sneutrino–neutralino insertion](https://scipp.ucsc.edu/~haber/pubs/JHEP.0711.059.pdf) · [Candia da Silva and Pilaftsis, radiative masses and SUSY screening](https://doi.org/10.1103/PhysRevD.102.095013)

Separately, consider the tree exchange between two light \(LH_u\) sources for one family, with normalized vertices, signed real sterile masses and Euclidean momentum \(p\). It is

\[
K(p^2)=\frac{K_N}{1+p^2/m_N^2}+\frac{K_S}{1+p^2/m_S^2}.
\]

At cancellation \(K_S=-K_N\), so the derivative is \(K_N(m_S^{-2}-m_N^{-2})\). The paired benchmark has \(|m_N|=3|m_S|\) and derivative \(-1/(4860\sqrt5\,Y M_{\rm ref}^3)\), with \(F=6\sqrt5\,Y\). The nonzero amplitude at order \(p^2\) distinguishes this zero from an unbroken lepton number of the light source. It also distinguishes equal-and-opposite residues at distinct poles from a degenerate pair that cancels at every momentum.

The test extends to the full tree kernel for real positive-definite \(Y,F\). There \(RV=r_0V\) with \(r_0^2=-f_3/f_1\), and \(D_S^TV=-r_0D_N^TV\), using the common up vertex \(T=Y\). Thus the two projected exchange terms sample the same \(F\) eigenvectors at sterile pole masses scaled by \(f_1\) and \(f_3\). In the unnormalized light basis the derivative is

\[
V^T K'(0)V
=\frac{f_3^{-2}-f_1^{-2}}{f_1}\, V^T Y F^{-3}Y V .
\]

This restricted derivative has full rank if \(|f_1|\ne |f_3|\), regardless of interfamily degeneracies or noncommuting \(Y,F\). If \(f_1=-f_3\), the exchange between sources in the tree kernel cancels at every momentum. The replay checks both outcomes on a noncommuting-family example with two tree zero modes. This is a statement about the projected exchange. A conserved charge of the full Lagrangian would also need to constrain its other vertices. [Moffat, Pascoli and Weiland, massless neutrinos and lepton number](https://arxiv.org/abs/1712.07611)

Replay with python analysis/toe_20261130_e6_seesaw_soft_thresholds.py.
