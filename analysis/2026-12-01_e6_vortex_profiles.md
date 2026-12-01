# Smooth E6 neutral-frame vortex profiles and the kinetic sensitivity of their Wilson phases

The [native staged confinement calculation](2026-12-01_e6_staged_monopole_confinement.md) found that the two-vector frame has relative vacuum orbit $U(2)$, with one initial monopole charge ending a unit-winding vortex. With the parent Killing form and a broken-only Cartan flux prescription it found an order-five Wilson phase. Here a supplied two-doublet BPS effective model realizes a smooth unit vortex. Its Wilson phase changes under determinant–hypercharge kinetic mixing. The native cubic gives a separate fermion constraint on the core.

The BPS potential and equal neutral-frame VEV norms below are chosen effective parameters. They are not derived from the earlier native scalar Hessian or from a fully broken $E_6$ action. The calculation resolves the radial diagonal sector of the $U(2)$ vortex after an adjoint-first separation of scales. In the color–flavor symmetric model, simultaneous flavor and gauge rotations generate the usual orientational $\mathbb{CP}^1$ of the single vortex. The radial check concerns one point on that orbit. [Hanany and Tong, *Vortices, Instantons and Branes*](https://arxiv.org/abs/hep-th/0306150) · [Eto et al., *Group Theory of Non-Abelian Vortices*](https://arxiv.org/abs/1009.4794)

## Native charges and the diagonal BPS equations

Restrict the two neutral weights to the six-dimensional $E_6$ Cartan, and divide by four in the native coroot convention. The exact charge Gram in the inherited Killing metric is

$$
C=\frac1{12}\begin{pmatrix}4&1\\1&4\end{pmatrix}.
$$

Its eigenvalues are $5/12$ in the determinant direction and $1/4$ in the traceless direction. Work in the basis where the two neutral frame components have unit charge under their own diagonal gauge fields. Their magnetic term uses $C^{-1}$, and the BPS scalar potential is $\tfrac12(v^2-|\phi|^2)^TC(v^2-|\phi|^2)$ in this sector. These are the diagonal restrictions of the determinant and traceless gauge square completion in the two-doublet model.

Use dimensionless radius in units of the inverse common Higgs scale and normalize Higgs amplitudes to their common VEV. For $\phi_i/v=f_i(r)e^{in_i\varphi}$ and angular connections $A_\varphi^i=a_i(r)$, take $n=(1,0)$. Then

$$
f_i'=\frac{n_i-a_i}{r}f_i,\qquad
a_i'=r\,\big[C(1-f^2)\big]_i .
$$

The origin has $a_i=O(r^2)$, $f_1=O(r)$ and $f_2$ finite. At infinity the amplitudes approach one and $a$ approaches $n$. The exact BPS tension is $2\pi v^2$. Integrating the magnetic equation gives another exact check,

$$
\int_0^\infty r(1-f_i^2)\,dr=(C^{-1}n)_i=(16/5,-4/5)_i.
$$

The negative second component requires an overshoot of the unwound Higgs somewhere. Two boundary-value replays with outer radii 28 and 40 give $f_2(0)=1.0705435634\ldots$ and integrated tension within $10^{-9}$ of $2\pi v^2$. Their magnetic fluxes approach $(1,0)$ in units of $2\pi$. Thus even though it has no phase winding, the second condensate participates in the smooth core.

## Kinetic mixing changes the phase continuously

Let $Y$ be the unbroken hypercharge chart vector and let $D=\ell_\perp+r_h/2$ be the broken determinant direction, with frame windings $(1/2,1/2)$. The root certificate gives $\|D\|/\|Y\|=1/5$ in the native Killing norm. On the corresponding orthonormal two-plane use kinetic matrix

$$
\begin{pmatrix}1&\epsilon\\ \epsilon&1\end{pmatrix},
\qquad |\epsilon|<1 .
$$

With no unbroken magnetic displacement, the physical flux is orthogonal to $Y$ in this kinetic form. The unique adjustment to the previous confined flux is

$$
\ell_\perp(\epsilon)=\ell+\frac{2-\epsilon}{5}Y .
$$

A field with integer hypercharge $q=6Y_{\rm SM}$ then has Wilson phase $\exp[-2\pi i q(2-\epsilon)/10]$. The order is five at $\epsilon=0$, six at $\epsilon=1/3$, and infinite for the example $\epsilon=\sqrt2/10$. The frame winding stays $(1,0)$ throughout. Eliminating the free hypercharge direction by its zero magnetic displacement gives the Schur factor $1-\epsilon^2$ in the determinant kinetic term. With the BPS potential adjusted to this kinetic form, numerical profiles exist for both nonzero examples, with the same tension and changed core condensation. The example tests sensitivity and is not a computation of the actual kinetic mixing in the full model. [Evslin et al., *Non-Abelian Vortices with an Aharonov–Bohm Effect*](https://arxiv.org/abs/1310.1224)

The same native cubic identifies one possible mixing threshold. For a massive vectorlike block selected by either neutral weight, take the raw charge $q_D=w\cdot D/4$. Its heavy color-triplet fields have mixed trace $\sum q q_D=-9/5$, and its heavy weak-doublet fields have $+9/5$. The complete $\mathbf{27}$ has zero mixed trace. Degenerate triplets and doublets therefore cancel in the heavy block. A split gives the mixed logarithmic weight $(9/5)\log(M_{\rm doublet}/M_{\rm triplet})$ before gauge couplings, spin coefficients, basis normalization and the rest of the spectrum. This connects a matter mass splitting to the assumed holonomy without predicting a threshold value.

## The native cubic heavy gap need not close on the vortex axis

Use the actual signed cubic tensors and contract them with the two neutral components to form $M(a,b)=aM_1+bM_2$. Independent conjugate variables give the exact polynomial identity

$$
(M^\dagger M)^2=(|a|^2+|b|^2)M^\dagger M,\qquad
\operatorname{tr}M^\dagger M=10(|a|^2+|b|^2).
$$

For $(a,b)\ne(0,0)$, there are ten equal positive squared singular values and a seventeen-dimensional kernel. For nonzero Yukawa coupling to the nonwinding Higgs, the ten heavy eigenvalues stay separated from zero at the axis even when the winding Higgs vanishes. A heavy mass-gap closing is therefore not forced by the unit vortex. The full $\mathbf{27}$ operator has massless asymptotic sectors, so a gapped determinant winding formula cannot count its complete string zero modes. That calls for a transverse Dirac calculation with the light channels and the fermion gauge holonomy retained.

The [replay](toe_20261201_e6_vortex_profiles.py) generates the [profile and charge certificate](../data/toe_20261201_e6_vortex_profiles.json).
