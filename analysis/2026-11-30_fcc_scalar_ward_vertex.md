# An exact local scalar–gravity Ward vertex on the FCC slab

The [conserved-source exchange test](2026-11-30_fcc_conserved_exchange.md) obtained the Einstein numerator for external conserved stress and found a finite-wavelength Ward defect in the bare metric variation of the affine nodal scalar action. This construction retains that free scalar stencil and adds a real, finite-range metric–scalar–scalar interaction that satisfies the cubic Noether identity exactly. The correction starts at fourth total momentum order. The bare matter transformations still fail the next commutator closure test.

## Ward data fixed by the scalar action

Let $x,y$ be two scalar characters and $z=xy$ their product, so the squared-edge field in the action has character $z^{-1}$. Let $K(x)$ be the free scalar kernel from integrating the squared piecewise-affine gradient on each simplex. It is an even real Laurent polynomial with 31 monomials at the chosen squared time step $u=1/64$. Write $D_i=x_i\partial_{x_i}$ for a logarithmic derivative on symbols. Choose the local linear-in-scalar matter transformation

$$
\delta_\xi\phi=\xi^\nu {\cal D}_\nu\phi,\qquad
{\cal D}_\nu(x)=-\tfrac12 g_{\nu i}D_iK(x).
$$

The sign and factor give the usual derivative at small momentum since $K(x)=-g^{ij}(\log x_i)(\log x_j)+O((\log x)^4)$. With the symmetrized product of two scalar factors, the variation of $\tfrac12\phi K\phi$ at $(x,y)$ has coefficient $-\tfrac14\xi^\nu g_{\nu i}R_i$ with

$$
R_i(x,y)=K(x)D_iK(y)+K(y)D_iK(x).
$$

The exact normalized edge Ward equation is

$$
\sum_e e_i(z^e-1)U_e(x,z)=R_i(x,z/x).
$$

If $V_e=-z^e U_e/8$ multiplies $\ell_e(z^{-1})\phi(x)\phi(y)$ in the action, the edge displacement $\delta\ell_e=2(z^{-e}-1)e^\mu g_{\mu\nu}\xi^\nu$ contributes $+\tfrac14\xi^\nu g_{\nu i}R_i$. The two variations cancel. This treats all scalar characters, including off-shell ones. In particular, when both scalar waves are on shell, the corrected edge source is exactly conserved.

## A local solution of the longitudinal equation

The range of the FCC longitudinal symbol on Laurent polynomials has a simple criterion. A vector must have zero constant term at $z=\mathbf1$, and its matrix of first $z$ derivatives there must be symmetric. Necessity follows by differentiating one edge factor, which produces a multiple of $ee^\top$. For sufficiency write $b_i=z_i-1$. Let $D^{\rm edge}_i=b_i{\bf e}_i$ be the singleton column and let $P_{ij}=(z_i z_j-1)({\bf e}_i+{\bf e}_j)$ be the corresponding two-axis column. With $S_{ij}=b_j{\bf e}_i+b_i{\bf e}_j$, one has

$$
S_{ij}=P_{ij}-z_jD^{\rm edge}_i-z_iD^{\rm edge}_j\quad(i\ne j),
\qquad S_{ii}=2D^{\rm edge}_i.
$$

Every quadratic term in the displacement ideal follows from

$$
2 b_i b_j{\bf e}_k=b_i S_{jk}+b_j S_{ik}-b_k S_{ij}.
$$

Two applications of Laurent divided differences separate the constant, symmetric linear and quadratic remainder exactly. This construction needs only the singleton and two-axis edges. It applies to any coefficient ring containing $1/2$, including Laurent functions of the first scalar character. It introduces no inverse momentum factors. The general failure of a local pointwise product to obey a lattice Leibniz rule concerns the full derivative algebra. Here the identity fixes one cubic action vertex, and the commutator check below detects the remaining algebra problem. [Kato, Sakamoto and So, lattice Leibniz obstruction](https://arxiv.org/abs/0810.2360)

Evenness of $K$ gives $R(x,1/x)=0$. Its first derivative in $z$ at $\mathbf1$ is

$$
K(x)D_iD_jK(x)-D_iK(x)D_jK(x),
$$

which is symmetric. The conventional pointwise centered coordinate difference would give a different jet. At $x=(2,3,1,1)$ the antisymmetric $(1,2)$ entry after raising the matter generator is $181/36$ in zero-based indexing, so it cannot solve this off-shell Ward equation by changing the edge vertex alone. The rational characters test a Laurent identity, which would also have to hold on the unit-character torus.

## The reproducible action and its limit

The implementation reconstructs the bare metric vertex on every simplex and subtracts its Ward divergence from $R$. It lifts only that defect, averages over the two scalar factors, and restores the bare interaction. A second exact coefficient check uses the physical character $z^{-1}$ of the edge directly. The resulting finite stencil has 18,537 nonzero coefficients across the 15 oriented step types. Each scalar site is at most three coordinate steps from the edge anchor in each coordinate. These bounds describe the supplied construction. Minimizing the stencil or imposing further discrete spacetime symmetries can use the kernel of the longitudinal equation.

Every total momentum coefficient of the correction through degree three is zero by exact rational differentiation. A fourth derivative is nonzero. This keeps the leading continuum stress vertex and the free slab spectrum. It also leaves all three fields in the vertex available at finite wavelength without a gauge projection or nonlocal inverse.

## The next closure test fails for the bare generators

The kinetic stencil has temporal exponents only $-1,0,1$. On purely temporal characters the repaired scalar generator is $(r-r^{-1})/2$. The commutator of two time-directed parameter modes with characters $2,3$ contains a nonzero $r^2$ coefficient $-1/4$ on the scalar input. Every linear combination of the available scalar generators at the bracket's output character has scalar temporal degree at most one. Consequently the supplied field-independent action on scalars does not close under any field-independent choice of the bracket acting through those same generators. Metric-dependent terms in the transformation could contribute at the next order. The cubic scalar Ward identity therefore gives an interacting vertex test, with higher Noether identities, common matter coupling, and nonlinear gravitational constraints still to derive.

Run the [Python producer](toe_20261130_fcc_scalar_ward_vertex.py) to reproduce the [certificate](../data/toe_20261130_fcc_scalar_ward_vertex.json). An optional output filename writes the exact rational action stencil as a JSON list with two scalar offsets per term.
