# A finite-spacing obstruction to ordinary soft-graviton decoupling

The [shared FCC free cone](2026-11-30_fcc_shared_graviton_cone.md) removes free dispersion differences between the scalar, photon and graviton. The [scalar](2026-11-30_fcc_scalar_killing_closure.md) and [photon](2026-11-30_fcc_maxwell_cone.md) Ward tests give a necessary condition on an interacting charge. Its on-shell covector direction follows the metric-raised dispersion gradient. Here an exact elastic lattice collision has four independent such charge directions although it conserves lattice energy and spatial momentum. This tests the interaction assumptions directly, even if coupling constants or individual external-leg charge normalizations may be chosen freely.

## From a cubic Ward identity to a soft collision condition

In the standard leading soft argument a single soft graviton has external-leg emission poles. Contracting the emission vertex with a pure gauge perturbation uses the cubic Ward identity. On a hard external state the inverse kernel on that state vanishes. The inverse kernel on the adjacent, slightly shifted momentum cancels the external-leg propagator, leaving the constant-displacement charge of the hard leg. Terms regular in the soft momentum give zero at leading order after the contraction. Thus a necessary condition for decoupling, on a nonzero scalar hard amplitude with the usual pole structure, is

$$
\sum_j \eta_j\,\kappa_j\,P(p_j)=0 .
$$

Here $\eta_j$ gives the incoming or outgoing sign, and $\kappa_j$ includes the physical normalization of each charge. The expression assumes asymptotic plane waves, an exact additive lattice translation law, no additional soft singularities, and the existing edge Ward identity. It is the external-pole mechanism of Weinberg's theorem applied as a conditional test. The repo already [checked the continuum universality condition](2026_11_03_spin2_soft_ward_universality.py). This new collision tests the finite-spacing analogue with the actual FCC kernel. [Weinberg, *Photons and Gravitons in S-Matrix Theory*](https://doi.org/10.1103/PhysRev.135.B1049)

## Exactly resonant collision

Use incoming spatial covectors $p_1=\epsilon(2,1,0)$ and $p_2=\epsilon(2,3,4)$. The outgoing covectors are $Rp_1,Rp_2$, where $R(x,y,z)=(z,x,y)$. Their sum is fixed by $R$. The FCC spatial stencil respects $R$, so the outgoing energies are identical to the paired incoming energies on the positive branch. These momenta conserve spatial momentum as real covectors, with no Umklapp. The continuum fixture is nonforward. Its Mandelstam variables in units of $\epsilon^2$ are $s=(\sqrt{385}-1)/2$, $t=-6$, and $u=(13-\sqrt{385})/2$. The ordinary identical massless scalar Einstein exchange factor $su/t+st/u+tu/s$ is strictly positive. This is a continuum target for a hard amplitude, independently of whether any proposed lattice interacting theory has one.

The leading continuum charge is the covector $(\theta,p)$. In the mixed-species assignment where legs 1 and 3 are one species and legs 2 and 4 the other, its conservation implies $\kappa_1=\kappa_2$ for species-constant couplings, since one nonzero transfer is the negative of the other. Equal couplings suffice for this ordinary continuum fixture.

At finite lattice spacing use the representative from the kinetic-gradient Ward choice. Its temporal component is $\sin\theta$ and its spatial part is $g_s\,\partial S_N/2$ with $g_s=I+J$. For a rational unit-circle phase $e^{i\epsilon}=(99+20i)/101$, the exact spatial components and the squared temporal components are rational. Denote the two spatial charge vectors by $a,b$ and their temporal charges by $T_1,T_2>0$. The determinant of the four charge columns factors into the area

$$
\det[{\bf1},Ra-a,Rb-b]
$$

times $T_1\overline b-T_2\overline a$, where $\overline a$ and $\overline b$ are the means of the three spatial components. The area is an exact nonzero rational for improvement orders one, two and three. The second factor is nonzero by an exact comparison of squares. Thus even independent finite rescalings of the four nonzero charge covectors cannot make their signed sum vanish. This witness applies to ordinary external-pole decoupling when the hard scalar amplitude is nonzero. It does not assume a particular photon polarization coupling.

The exact determinant begins at powers $\epsilon^6,\epsilon^8,\epsilon^{10}$ at the three improvement orders. For order three the rational area coefficient at $\epsilon^8$ is $513725471/7864320$. The canonical gradient normalization has a common legwise factor $\sin\theta/\theta$ to leading order in the cone error, so a charge sum in that convention already has a cubic defect. Choosing the energy-normalized representative $(\theta/\sin\theta)P$ removes this lower-order normalization effect. Its equal-coupling charge defect starts at powers $\epsilon^3,\epsilon^5,\epsilon^7$ for the three orders. The rank obstruction is invariant under that rescaling and holds at arbitrarily small nonzero $\epsilon$ in these examples.

## What a further completion must change

The free shared cone and cubic Ward identity constrain the theory independently of the hard reaction. If the hard scalar amplitude tends to the nonzero continuum exchange in the tested directions, continuity of the scaled amplitude gives nonzero scattering at sufficiently small nonzero lattice momenta. The simultaneous assumptions of conventional external-leg soft factorization, no additional soft poles, charge directions fixed by the present edge Ward identity, and standard additive lattice scattering then fail this test. Merely assigning a universal gravitational coupling or improving the dispersion to a higher finite order leaves the demonstrated rank issue for the supplied improved kernels.

One wider route is to change the conservation law along with the Ward charge or to derive diffeomorphism identities after refinement. The alternative all-orders kernel has exact gradient directions near the cone tip, at the price of its spatial tail. The collision test sets a target for either route. It does not rule out infrared emergence of gravity or all theories on discrete substrates. Results on collisional invariants motivate asking which charges can be additive on less restricted elastic collision sets. [Spohn, *Collisional invariants for the phonon Boltzmann equation*](https://arxiv.org/abs/math-ph/0605069)

Run the [replay](toe_20261130_fcc_soft_charge_obstruction.py) to reproduce the [exact-rank certificate](../data/toe_20261130_fcc_soft_charge_obstruction.json).
