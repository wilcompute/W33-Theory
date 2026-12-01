# Hard scalar exchange and the next soft Ward obstruction on the FCC cone

The [smooth shared cone](2026-12-01_fcc_smooth_exact_cone.md) restores the necessary leading charge cancellation for the FCC cyclic collision. Here the actual cubic vertices and free graviton propagator give a nonzero gauge-slice-independent hard amplitude on that collision. The leading external-emission Ward test passes. The present vertex has a finite-momentum anisotropy that shows up in the next soft order and in a collinear tensor residue.

## Hard exchange and leading soft emission

Write all scalar momenta as incoming. The scalar vertex is the symmetric Ward-lifted coefficient in the action, with a factor of two for differentiating the two identical scalar slots. For each of the three pairings, contract the scalar edge sources with the graviton inverse on a gauge complement. The replay compares an orthogonal complement with a coordinate-edge pivot slice. For the original cyclic collision with \(e^{i\epsilon}=(99+20i)/101\), this gives the nonzero exchange

$$
{\cal H}=-0.1089404+0.0034002\,i
$$

in the fixed Fourier anchoring convention. Gauge-slice disagreement is below \(2\times10^{-13}\). The exact cyclic configuration has zero temporal transfer in one channel. The replay uses finite temporal Laurent interpolation to evaluate that removable zero; the nearby noncyclic elastic sequence approaches the same amplitude. In the low-momentum controls the exchange tends to \(-1/4\) times \(su/t+st/u+tu/s\), in the convention of the model quadratic form and supplied scalar vertex. The small imaginary part is consistent with the Fourier reality relation \({\cal H}(-p_i)={\cal H}(p_i)^*\).

Use a nearby elastic family to attach a positive-frequency incoming graviton \(q\), maintaining exact total four-momentum conservation by adjusting one outgoing momentum and solving the energy equation. The four external-leg terms are computed from the same scalar cubic vertex, scalar propagator \(1/K(p_i+q)\), and shifted hard exchange \({\cal H}_i(q)\). Contracting a soft gauge polarization removes the scalar pole through the cubic Ward identity. If \(P_{\rm can}(p_i)=g\,\partial K(p_i)/2\), the contracted external emission is

$$
{\cal F}_{\rm ext}(q)=-i\sum_i A(p_i,-p_i-q)\,P_{\rm can}(p_i)\,{\cal H}_i(q),
\qquad A(p,-p-q)=\tfrac12[a(p_s)+a(p_s+q_s)] .
$$

Inside the exact band \(a P_{\rm can}=p_i\). Thus the leading soft contraction is zero, while the transverse physical emission retains a nonzero leading pole. This is the external-line mechanism in the ordinary soft-graviton theorem. The two gauge choices used for the shifted, off-shell hard subamplitudes both give a Ward norm that decreases linearly with soft momentum. At soft scale \(0.00025\), the norms divided by the hard amplitude magnitude are \(0.00380\) and \(0.000695\). The measured direct cubic-leg contractions agree with their pole-canceled Ward forms to below \(10^{-11}\). The remaining linear terms motivate a test of higher interactions. [Weinberg, *Photons and Gravitons in S-Matrix Theory*](https://doi.org/10.1103/PhysRev.135.B1049) · [Cachazo and Strominger, *Evidence for a New Soft Graviton Theorem*](https://arxiv.org/abs/1404.4091)

## A regular soft completion has a symmetric first derivative

Let \({\cal M}_e(q)\) be a term regular at \(q=0\), multiplying the soft squared-edge perturbation. Its contribution to the raised soft Ward vector is proportional to \(\sum_e e_i(e^{iq\cdot e}-1){\cal M}_e(q)\). Its derivative at \(q=0\) is symmetric in the two spatial indices. Thus antisymmetry in the linear part of the raised external Ward vector cannot be canceled by regular terms alone. This uses the same small-character edge property as the scalar cubic construction.

For the current interaction this antisymmetric spatial part can be expressed without any off-shell ambiguity. Use orthonormal spatial components and write \({\cal H}_i(q)\) as the hard function evaluated with leg \(i\) shifted, on a smoothly varied four-particle configuration. At \(q=0\) the common displacement of the hard configuration contributes the same hard derivative for every leg and cancels after multiplying by \(\sum_i p_i=0\). The derivative of the external momentum sum gives a symmetric identity term. The derivative of \(A(p_i,-p_i-q)/a(p_i)\) gives a symmetric spatial term too, because \(a\) is radial in orthonormal spatial coordinates within the protected band. The remaining antisymmetric derivative is the hard amplitude's derivative under a simultaneous spatial rotation. Infinitesimal rotations stay on the ordinary massless shell and preserve total momentum in that band, so this derivative uses only the gauge-independent hard amplitude.

The replay measures nonzero rotation derivatives of the current exchange. For one plane the hard rotation derivative is approximately \(0.0186452+0.0132922\,i\). An independent finite difference of the pole-canceled soft contraction gives \(0.0186455+0.0132924\,i\) for the corresponding antisymmetric entry. They agree within \(5\times10^{-7}\). Thus regular higher emission terms by themselves cannot complete this specific hard kernel with the supplied cubic couplings. Changing the hard amplitude or the cubic form is a separate possibility.

## The cubic has a finite-spacing collinear tensor residue

There is a further test of what to change. Take two positive-frequency on-shell scalars with collinear spatial momenta in the exact band. Their sum is also exactly on the graviton shell. In linearized continuum gravity the scalar–scalar–tensor coupling on this configuration vanishes: the on-shell tensor polarizations are transverse to the common line. The ordinary rotational argument also requires this vanishing, since the scalar momenta are fixed by rotations around that line while the graviton carries helicity two.

For the FCC Ward lift, the conserved source has nonzero tensor projection on a tested generic line. Its norm is \(5.26\times10^{-4}\) at the largest scale, \(3.32\times10^{-5}\) at half scale and \(2.08\times10^{-6}\) at quarter scale. The factor of about 16 indicates a quartic lattice correction. The edge Ward residual remains at roundoff. Thus matching the free cone and the leading normalized Ward charge leaves a finite-spacing physical cubic residue. As the positive graviton pole can propagate this source, a regular scalar contact term cannot remove that three-point coupling. A new cubic choice in the kernel of the longitudinal Ward equation is needed to test exact rotational invariance at finite spacing.

The [replay](toe_20261201_fcc_hard_scalar_exchange.py) generates the [hard, soft and collinear certificate](../data/toe_20261201_fcc_hard_scalar_exchange.json).
