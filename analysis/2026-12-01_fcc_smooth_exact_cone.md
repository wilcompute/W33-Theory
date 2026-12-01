# A smooth exact FCC cone and scalar cubic Ward identity

The [finite-range shared free cone](2026-11-30_fcc_shared_graviton_cone.md) matched the scalar, photon and graviton dispersion but failed a necessary [soft-charge test on an elastic collision](2026-11-30_fcc_soft_charge_obstruction.md). Its simplest exact-cone limit used wrapped squared momenta, giving an inverse-square spatial tail. This construction smooths the wrap away from the protected cone, keeps nearest-neighbor free time evolution, and supplies an exact scalar cubic Ward identity with infrared-normalized charges. The previous collision now passes its leading charge cancellation test. The construction changes the spatial locality class. It does not provide the quartic hard amplitude or nonlinear gravitational closure.

## An exact cone inside a smooth Brillouin zone

Let \(x\in[-\pi,\pi]\) be the principal value of one FCC bond momentum. Use an even cutoff \(\chi(x)\) equal to one for \(|x|\le1\), zero for \(|x|\ge2.4\), and monotonically interpolating by the ratio of the two flat functions \(\exp(-1/t)\) and \(\exp[-1/(1-t)]\) in between. Define

$$
F(x)=\chi(x)x^2+[1-\chi(x)]\,4\sin^2(x/2),\qquad
Q(p)=\tfrac14\sum_{b\in{\cal B}} F(b\cdot p).
$$

The symbol is periodic and smooth, including at the folds. It satisfies \(4\sin^2(x/2)\le F(x)\le \pi^2\). Thus \(Q>0\) at every nonzero spatial character and \(Q\le3\pi^2/2\). Use

$$
s(p)=2[1-\cos\sqrt{uQ(p)}],\qquad
K(\theta,p)=\big[s(p)-4\sin^2(\theta/2)\big]/u .
$$

With \(u=1/64\), the upper bound on \(s\) is \(3\pi^2/128<1\). The free time equation has the same positive centered energy as the finite-order construction. The two time roots are on the unit circle and distinct for every nonzero spatial momentum. On the open bond region \(|b\cdot p|<1\), with no wrapping, \(Q\) is exactly the continuum FCC quadratic form. The positive-frequency shell is then precisely \(\theta=\sqrt{uQ(p)}\).

The flat cutoff is of Gevrey order two. Products, composition with analytic functions on the relevant compact intervals, and division by a coordinate factor at a removable zero preserve that order here. Fourier coefficients consequently have stretched-exponential spatial decay of the form \(C\exp(-c|n|^{1/2})\), with constants depending on the band. The order-two bound does not require a fitted decay exponent. The replay compares this smooth symbol with the sharp wrapped version along a primitive axis as an independent numerical check. The exact-cone obstruction for analytic periodic symbols still applies, so neither a finite-range nor an exponentially decaying stencil follows from this repair. [Fourier estimates for Gevrey cutoffs](https://arxiv.org/abs/1402.0992)

For the shared photon and graviton cone, distribute the spatial energy using positive bond weights

$$
\frac{F(b\cdot p)}{4\sin^2(b\cdot p/2)}
\frac{s(p)}{uQ(p)} ,
$$

with both quotients extended at zero. Their electric Hodge matrix before inversion averaging is one quarter of the sum of these weights times \(bb^T\). The resulting \(d^\dagger M d=s/u\) after the same inversion average as in the [Maxwell construction](2026-11-30_fcc_maxwell_cone.md). Its exterior-square magnetic metric and the [centered Fierz–Pauli metric](2026-11-30_fcc_shared_graviton_cone.md) then use the same \(s\) exactly. The free spatial symbols are Gevrey while the temporal support is unchanged.

## A Ward normalization that makes the soft charge additive in the protected band

On shell let \(\theta_s(p)=2\arcsin(\sqrt{s(p)}/2)\) and define the multiplier

$$
a(p)=\theta_s(p)/\sin\theta_s(p),\qquad a(0)=1 .
$$

It is a smooth spatial function and analytic as a function of \(s\) on the stable interval. For the canonical scalar Ward generator the physical charge is \(P=g\,\partial K/2\), where \(g\) is the flat background metric in primitive coordinates. The rescaled on-shell spatial charge obeys

$$
a(p)P_s(p)=\frac{g_s}{2u}\,\partial_p[\theta_s(p)^2],
$$

and its temporal component is \(aP_0=\theta_s\). Thus inside the protected band the full rescaled charge is exactly \((\theta_s,p)\). The exact cyclic collision from the earlier obstruction fits inside that band. For the phase \(e^{i\epsilon}=(99+20i)/101\), the largest bond coordinate magnitude in its four spatial momenta is \(4\epsilon<1\). Its paired energies agree by cyclic symmetry and the spatial covectors sum exactly. The earlier nonzero four-charge determinant obstruction is therefore absent there. The replay finds a charge-sum residual below \(3\times10^{-16}\).

## The normalization lifts to an exact scalar cubic vertex

For two scalar momenta \(p,q\) the unnormalized Ward target is the sum of \(K(p)D_iK(q)\) and \(K(q)D_iK(p)\), with \(D_i=-i\partial_i\) in the Fourier angle. Multiply it by the symmetric factor \(A(p,q)=[a(p_s)+a(q_s)]/2\). This corresponds to using that same factor in the scalar displacement generator with the two scalar-vertex arguments. It agrees with the needed renormalization for zero displacement momentum. Since the original Ward target vanishes at zero total momentum, this multiplication preserves symmetry of its first derivative in total character.

The [edge Ward lift](2026-11-30_fcc_scalar_ward_vertex.md) uses only evaluation at the total character one, two divided differences, and exact relations among the singleton and pair edges. These operations also work on smooth periodic functions. Each division by \(z_i-1\) has a removable zero. Near it the quotient is an average of one derivative times a nonvanishing analytic function, giving the stated Gevrey bound. In the two temporal characters, the inputs are Laurent polynomials because \(a\) is spatial. The temporal divided differences of Laurent polynomials have finite support. Thus the resulting cubic interaction has finite temporal range and stretched-exponential spatial tails.

The implementation subtracts the existing bare scalar stress divergence from the normalized target, lifts the remainder, and adds the bare coupling back. Averages over the scalar ordering give a symmetric action vertex. The Fourier coefficient multiplying \(\ell_e(-p-q)\phi(p)\phi(q)\) has the same normalization \(V_e=-z^e U_e/8\) as in the earlier scalar Ward derivation. The earlier bare Ward defect started at degree five. The new even kinetic kernel differs from the old one at degree four, so the change in the product \(K D_i K\) also starts at degree five. Since \(A-1\) starts at degree two, the new bare defect still starts at degree five. The lift loses a single degree overall, so the vertex correction starts at fourth order. The numerical sequence confirms a factor of about 16 in the correction norm when momenta are halved. Off-shell controls in both the protected and transition regions satisfy the edge Ward identity to roundoff.

The exact low-momentum cone and additive charge remove the earlier necessary-condition obstruction for hard momenta in the protected band. They do not imply that the fully interacting FCC theory obeys the higher Ward identities, that amplitudes outside the band have the same charge conservation, or that the supplied continuum stress normalization fixes every matter coupling.

Run the [replay](toe_20261201_fcc_smooth_exact_cone.py) to regenerate the [certificate](../data/toe_20261201_fcc_smooth_exact_cone.json).
