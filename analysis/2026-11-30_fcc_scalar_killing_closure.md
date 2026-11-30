# Flat Killing closure and an improved FCC scalar dispersion

The [local scalar Ward vertex](2026-11-30_fcc_scalar_ward_vertex.md) repairs the cubic Noether identity while retaining the affine nodal scalar stencil. Its bare scalar commutator fails for generic lattice displacement parameters. The test here uses affine Killing displacements, which leave every flat squared edge length fixed. No metric-dependent term evaluated through a first-order change of the flat edge lengths can repair their commutator. This yields an obstruction on the physical scalar mass shell as well as off shell. It also identifies a concrete change to the scalar kinetic stencil that removes the leading infrared error in the translation charges.

## Which displacement parameters survive on the flat background

Use the covariantized displacement parameter $v=g\xi$. The condition that all flat edges stay fixed includes the coordinate singleton and two-coordinate edges. In the Laurent notation of the previous calculation, those equations yield the symmetric differences $b_i v_j+b_j v_i=0$, with $b_i$ the forward difference. Commuting differences gives

$$
2b_i b_jv_k=b_i(b_jv_k+b_kv_j)+b_j(b_iv_k+b_kv_i)-b_k(b_iv_j+b_jv_i)=0 .
$$

All second differences vanish. On the infinite primitive lattice the background Killing parameters are therefore precisely $\xi(n)=\eta+An$ with $A^Tg+gA=0$. The local result uses an infinite-lattice patch or the corresponding affine jets of the Fourier symbols. It does not require affine parameters to be periodic on a finite torus.

Regge vertex displacements are an exact gauge symmetry of the linearized flat theory. Their extension away from flatness is a separate constraint problem, and perfect actions provide one established line of attack. [Dittrich and Höhn, *From covariant to canonical formulations of discrete gravity*](https://arxiv.org/abs/0912.1817) · [Bahr and Dittrich, *Improved and Perfect Actions in Discrete Gravity*](https://arxiv.org/abs/0907.4323)

## Translations and Lorentz generators fail closure on shell

Let $D_i=x_i\partial_{x_i}$ and $d=-gDK/2$ as in the local Ward vertex. On an exponential scalar mode $x^n$ a translation by parameter $\eta$ multiplies by $\eta^Td(x)$. The affine part $A$ multiplies by $n^TA^Td(x)$. Their commutator instead multiplies by

$$
C_{A,\eta}(x)=-\sum_j(A^T d(x))_j D_j(\eta^Td(x)).
$$

The affine generator annihilates the scalar kinetic symbol as a momentum vector field, since $(DK)^T A^Tg DK=0$. It also defines a symmetry of the free quadratic action: the vector field has zero divergence because the contraction of a symmetric Hessian with $A^Tg$ vanishes. The closure question concerns whether its commutator with a translation is another allowed Killing transformation.

Every repaired scalar generator at a fixed affine parameter must have the same coefficient of the linear term in $n$ if it keeps the constant-translation stencil $d$. Indeed, any finite translation-invariant smearing linear in the parameter and scalar evaluates the affine parameter at shifted anchors. Those shifts add only a Fourier multiplier to the rotation. That multiplier commutes with the existing translations, so $C_{A,\eta}$ is unaffected. Metric-dependent terms whose flat metric value is zero also drop out because both input parameters fix the background. If a bracket closes on shell, its displacement parameter must again be Killing at zero scalar field, by closure in the edge sector. Any affine part of its scalar action would give a term linear in $n$. The translation symbols $d$ span four components on the tested mass shell, so an affine bracket with no such term must be a translation there.

The replay tests all six rotations with four translation inputs each. It allows arbitrary translation coefficients for each input translation, giving 16 independent candidate columns. Appending the six columns of commutators raises the rank from 16 to 22. Thus no nonzero Lorentz combination can be added to all four translations within this class. An explicit boost–translation commutator has coefficient $171/128$ at the lattice shift $(2,1,0,0)$, outside the support of every translation generator. The ordinary continuum bracket agrees through first momentum order, with a resolved cubic deviation.

The same rank test is performed modulo the scalar wave equation. For eight rational spatial characters the code reduces every temporal Laurent symbol modulo its quadratic shell polynomial, including inverse-time powers by polynomial inversion. An independent exact test chooses eight sets of spatial characters on the unit circle via rational Cayley transforms. At each point the shell polynomial has conjugate constant and leading coefficients and real middle coefficient. Its two simple roots are on the unit circle, certified by a strict inequality between those coefficients. Exact linear algebra over the Gaussian rationals again gives ranks 16 and 22. The obstruction therefore survives on physical plane waves and on quotienting by the free scalar equation.

## A necessary constraint on a different Ward-compatible generator

The first derivative of an edge Ward source at total character $z=\mathbf1$ must be symmetric, because each edge factor supplies $ee^\top$. Now allow an arbitrary regular local scalar variation linear in a displacement and scalar, with Fourier symbol $L_\nu(k,q)$ for parameter momentum $k$ and scalar momentum $q$. In the variation of the free scalar action, the two terms are proportional to $K(x)$ and $K(z/x)$. At a regular scalar shell point $K(x)=0$ and $z=\mathbf1$, a first $z$ derivative kills every term except the derivative of $K(z/x)$ times the constant-parameter generator. Symmetry forces $g^{-1}L(0,x)$ to be parallel to $DK(x)$. Thus the constant translation charge covector on shell is proportional to $g\,\partial_p K(p)$ in real Fourier variables $x=e^{ip}$. This constraint follows from the same edge Ward identity even when the generator depends on derivatives of its parameter.

Write the physical scalar symbol as $K(p)=p^2+K_4(p)+O(p^6)$ and normalize its kinetic-gradient charge to $P=g\partial_p K/2$. Then near the physical scalar shell,

$$
P^Tg^{-1}P=p^2+4K_4(p)+O(p^6)=3K_4(p)+O(p^6).
$$

In two unit-energy background null directions, with covectors $(1/8,1,1,0)$ and $(1/8,1/\sqrt2,-1/\sqrt2,0)$, the order-four coefficients of the charge invariant are respectively $73/128$ and $-63/512$. On-shell numerical continuation confirms both coefficients. A regular proportionality factor tending to one at small momenta cannot remove either coefficient. In particular, the same scalar action and Ward geometry cannot have its physical scalar shell represented by an ordinary null Lorentz orbit of these translation charges. Even a nonzero invariant would have to be constant on any regular open three-dimensional orbit of ordinary Lorentz transformations; here it varies with momentum magnitude. This leaves deformed actions on charges and changes to the kinetic or displacement symbols as distinct possibilities.

## A finite-range kinetic improvement removes the leading invariant

Divide $K_4(p)$ by the continuum quadratic polynomial $p^2$ in the temporal covector variable. Write $K_4=Q_2p^2+R_4$, with $R_4$ of temporal degree at most one. Subtract $R_4(\sin p_0,\ldots,\sin p_3)$ from the kinetic symbol. The result is a real, even Laurent stencil whose temporal powers are still $-1,0,1$. Its order-four term is exactly $Q_2p^2$, so the charge invariant on shell now starts at order six. The calculation checks the two null directions explicitly and proves the cancellation for every direction by the polynomial identity. A $17^3$ spatial grid tests that every sampled nonzero spatial momentum has two distinct temporal roots on the unit circle. This is a finite-grid test of the improved free scalar kernel. It does not decide closure at higher orders or stability for the coupled nonlinear slab.

The new kernel meets the same first-jet criterion for a local cubic vertex if its own kinetic derivative is used in the Ward generator. The quartic improvement removes the leading charge obstruction. Exact closure would require controlling the higher-order invariants and the symmetry of the coupled gravity and matter system.

Run the [Python replay](toe_20261130_fcc_scalar_killing_closure.py) to regenerate the [certificate](../data/toe_20261130_fcc_scalar_killing_closure.json).
