# Three FCC tensor saddles give an interior real-time tail

The [low edge of the high band](2026-12-01_fcc_high_band_memory.md) controls late Euclidean time. Real time samples the whole Brillouin zone, including three interior saddle points at \(\theta_0=1/4\). Their local density grows logarithmically on both sides of that phase. Each contributes to an oscillatory \(t^{-1}\) tail for the free canonical tensor trace. The saddles give a direct FCC example of how higher-order stationary points change the density of states. [Li et al., three-dimensional higher-order Van Hove classification](https://doi.org/10.1103/3b9b-jjkp)

## The cancellation at the antipodal split

The six FCC bonds are the pairwise differences of four circle phases. Partition them into two antipodal pairs. With the pinned phase zero, choose coordinates
\[
  p=(2u,\pi+s+u+v,\pi+s+u-v).
\]
There are three choices for the phase paired with zero. The two within-pair distances use the exact-square section of the FCC bond function. All four cross-pair distances use the lattice sine section, and the spatial high filter equals one. Consequently \(Q=\tfrac14\sum_bF(b\cdot p)\) satisfies the exact local identity
\[
 Q=u^2+v^2+2+2\cos s\cos u\cos v .
\]
The \(u^2,v^2\) terms cancel at \(s=0\). Under \((u,v,s)\mapsto(\lambda u,\lambda v,\lambda^2s)\),
\[
 Q=4+\lambda^4[P(u,v)-s^2]+O(\lambda^6),\qquad
 P(u,v)=\frac{u^4+v^4}{12}+\frac{u^2v^2}{2}.
\]
Here \(\theta=\sqrt{Q/64}\), so the same weighted expansion for \(\theta-1/4\) has an overall factor \(1/32\). The Hessian has rank one. The two null directions have a strictly positive quartic term.

## Density and Fourier asymptotic

The absolute spatial Jacobian is four. Write \(u=r\cos\phi,\ v=r\sin\phi\) and \(P_\phi=P(\cos\phi,\sin\phi)\). Integrating the two normal roots first gives a factor asymptotic to \([P_\phi r^4-(Q-4)]^{-1/2}\) where the roots exist. Setting \(y=r^2\) leaves an integral with leading term \(\log(1/|Q-4|)/(4\sqrt{P_\phi})\). Including the two tensor residues and the \(Q\)-to-\(\theta\) Jacobian, the combined log coefficient is
\[
 L=\frac{3}{(2\pi)^3}\frac{2\theta_0}{\sin\theta_0}
    \int_0^{2\pi}\frac{d\phi}{\sqrt{P_\phi}}.
\]
The coefficient is 0.4440254340. The certificate checks this slope from each side, using the exact bond energy and two radii in disjoint charts. It integrates over the exact normal roots before the radial and angular integrals. The four finest slope estimates agree with the derived coefficient to within 0.25%.

For the complex time convention \(\exp(-it\theta)\), a smooth momentum window that equals one on all three saddles gives the leading term \(\pi L e^{-it/4}/t\). One way to derive it is to integrate the nondegenerate \(s\) direction by stationary phase. At fixed \(\phi\), the remaining radial phase can be put into the form \(P_\phi R^4/32\) with \(R/r\to1\). The two factors scale as \(t^{-1/2}\) each and carry phases \(+\pi/4\) and \(-\pi/4\). Their product yields the stated real coefficient multiplying \(e^{-it/4}\). The result describes the indicated momentum windows. Establishing the leading full-band response requires a global stationary-set inventory. [NIST DLMF, stationary phase](https://dlmf.nist.gov/2.3)

## Dependence on the high-momentum continuation

The degeneracy uses the exact cancellation between the square near zero and the curvature of the sine section at \(\pi\). For example, add \(\kappa(1+\cos x)\) to the bond energy with a smooth periodic bump supported close to \(\pi\) and equal to one there. This preserves the protected cone and preserves the saddle phase. It adds the quadratic term \(\kappa(s^2+u^2+v^2)/2\) to \(Q-4\), lifting both flat directions for small nonzero \(\kappa\). With a window small enough to isolate the original point, its ordinary stationary-phase contribution then scales as \(t^{-3/2}\). This provides a control when asking which real-time signatures survive a change of the ultraviolet dispersion.

Replay with `python analysis/toe_20261201_fcc_tensor_van_hove.py` and compare the [certificate](../data/toe_20261201_fcc_tensor_van_hove.json).
