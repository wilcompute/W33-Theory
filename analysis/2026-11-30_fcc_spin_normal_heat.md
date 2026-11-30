# Spin-2 heat and edge Landau states in FCC normal space

This builds on the [FCC helicity/Bianchi check](2026-11-30_fcc_helicity_bianchi_gluing.md) and the [edge-plane magnetic kernels](2026-11-30_fcc_normal_magnetic_spectrum.md). The base $H^3$ parametrizes future unit time normals in a Lorentz frame, with sectional curvature $-1$. The fiber is the complexification of the five-dimensional rest-frame STF tensor space. Heat time is dimensionless in these units. A simultaneous proper orthochronous Lorentz transformation moves the base points and changes rest frames by the Wigner rotation already used in the FCC geometry.

## One geodesic per pair fails as a transfer

Let $U(x,y)$ carry a spin tensor from $y$ to $x$ by Levi-Civita transport along their geodesic. It is the action of the Lorentz plane boost from $y$ to $x$, restricted to the rest frames. For a tangent vector $v\perp y$, the ambient formula is $v+\langle x,v\rangle(x+y)/(1-\langle x,y\rangle)$ in the $(-+++)$ convention. Consider the dressed scalar kernel $Q_t(x,y)=p_t(d(x,y))U(x,y)$, with $p_t(d)=e^{-t}(4\pi t)^{-3/2}(d/\sinh d)e^{-d^2/(4t)}$.

In a totally geodesic $H^2$, spin charge $m$ sees the oriented triangle holonomy $e^{im\Omega}$ by Gauss–Bonnet. For an equilateral triangle of side $d$, the normalized scalar off-diagonal modulus is $a=(d/\sinh d)e^{-d^2/(4t)}$. Gauge redistribution of the loop phase makes the three-point charge block circulant. Its eigenvalues are $1+2a\cos((m\Omega+2\pi k)/3)$ for $k=0,1,2$. The hyperbolic angle formula gives $\Omega=\sqrt{3}d^2/4+O(d^4)$. Hence the smallest charge-block eigenvalue for small $d$ is

\[
\lambda_{\min}=\left(\frac16+\frac1{4t}-\frac{|m|}{4}\right)d^2+O(d^4).
\]

For $m$ of magnitude two and every $t>3/4$, a sufficiently small triangle gives a negative Gram eigenvalue. For example at $t=0.8$ and side about $0.026$, the independently constructed real $15\times15$ Gram matrix gives $-1.3961\times10^{-5}$. The bound is a necessary test for positivity.

There is a separate gluing obstruction for every pair of positive times. The dressed convolution between distinct endpoints is $p_{s+t}(d)$ times an average of orthogonal transports over the scalar bridge measure, whose density is positive throughout $H^3$. If this average carried any unit vector to a unit vector, strict convexity would require every composed transport in its support to give the same vector. By continuity the direct geodesic supplies the common image. Varying the intermediate point in a geodesic plane through the endpoints then requires the input to be fixed by a continuous family of triangle holonomies around that plane's perpendicular axis. A second plane through the same geodesic supplies an independent axis. These two rotation subgroups generate $SO(3)$, whose spin-2 representation has zero invariant subspace. Thus the operator norm of the dressed convolution is strictly less than $p_{s+t}(d)$ off the diagonal. Retaining only direct transport loses the path-dependent interference needed to compose heat steps.

## Positive composition and the continuum spectrum

The rough Laplacian $L=\nabla^*\nabla$ defines $e^{-tL}$ on the homogeneous STF bundle. It is a positive operator with exact kernel gluing. Its pointwise block Gram matrices are positive semidefinite by the half-time factorization over $H^3$. This establishes positivity for the heat kernel on normal space. A spacetime reflection-positivity statement also requires the full slab measure, constraints, and interface pairing.

For a finite normal graph, put $D_{ij}f=\sqrt{w_{ij}}(f_i-U_{ij}f_j)$ on each unoriented link, using positive distance weights in the replay. Then $D^\dagger D$ has the same positivity and composes through matrix exponentials. On the explicit four-node test, a single loop has a one-dimensional zero-mode space. The second loop rotates about an independent axis and removes this space. The lowest eigenvalue is $0.0040499$, with Lorentz covariance and gluing residuals below $8\times10^{-16}$. This graph tests transport and composition. Its spacing and boundary conditions are supplied for the fixture.

The additional continuum check uses the full STF bundle. The principal series indexed by $s\in\{-2,-1,0,1,2\}$, $p\geq0$, contains the spin-2 fiber type once. For the two complex Casimirs write $2j_\pm=-1+ip\pm s$. Their sum in the scalar curvature-radius convention is $2\sum j_\pm(j_\pm+1)=s^2-p^2-1$. Subtracting the fiber Casimir gives $L=p^2+7-s^2$. The principal-series density per signed branch is $(p^2+s^2)/(2\pi^2)$, normalized by the scalar $s=0$ kernel. The divergence-free branches are $s=\pm2$. The branching and Plancherel inputs come from Camporesi, §4 and Example 4.3, and the Casimir parameters and scalar heat convention from David, Gaberdiel and Gopakumar, §5. [Camporesi, *The spherical transform for homogeneous vector bundles*](https://www.heldermann-verlag.de/jlt/jlt07/CAMPOLAT.PDF) · [David, Gaberdiel and Gopakumar, *The Heat Kernel on AdS₃ and its Applications*](https://arxiv.org/abs/0911.5085)

The resulting local traced density is

\[
\operatorname{tr} K_t(n,n)=\frac{e^{-7t}+2(1+2t)e^{-6t}+2(1+8t)e^{-3t}}{(4\pi t)^{3/2}}.
\]

It begins with the coefficients $5,-5,-5/2$ after removing the universal factor. The replay integrates the principal densities independently to recover the formula. The local trace fraction of the divergence-free branches is $96.04\%$ at $t=3/4$ and $99.65\%$ at $t=3/2$. These are heat-trace fractions in normal space. A selection of physical spacetime modes requires the bulk gravitational constraints and a propagator calculation.

## Exact lift of the edge magnetic ground state

For a fixed FCC spacelike direction $e$, the subspace $n\cdot e=0$ is a totally geodesic $H^2$. In signed normal coordinate $r$, the ambient metric is $dr^2+\cosh^2r\,h_{H^2}$. Radially parallel frames separate the intrinsic plane connection from the bend. For a unit base direction $X$, the derivative along its lifted, ambient unit tangent is $\operatorname{sech}r\,\bar\nabla_X+\tanh r\,dD(J_X)$, where $J_X e_3=X$ and $J_XY=-\langle X,Y\rangle e_3$ on the plane. At $r=0$, the spin-2 bundle splits into the five intrinsic magnetic charge lines of the edge calculation.

Here is a normalizable edge subspace where separation also holds at finite $r$. Write the plane metric in the upper half-plane $z=x+iy$ and take a holomorphic quadratic differential $T=f(z)dz^2$ in $L^2(H^2)$. Its orthonormal tensor components are $y^2f(z)uu^T$ with $u=(1,i,0)$. If $D_1,D_2$ are intrinsic derivatives in the $y\partial_x,y\partial_y$ frame, the Cauchy–Riemann equation gives $(D_1+iD_2)T=0$. The commutator curvature gives $L_{H^2}T=2T$, the same lowest Landau eigenvalue as in the magnetic calculation. The sum $\sum_a dD(J_a)D_aT$ vanishes by the same first-order equation. In this charge sector, $-\sum_a dD$J_a$^2$ acts by $6-2^2=2$. The code checks all three identities symbolically for three holomorphic profiles, including an $L^2$ profile. The conjugate charge satisfies the conjugate equations.

As a result, the full tangential heat energy on this subspace is $2\operatorname{sech}^2r+2\tanh^2r=2$. Conjugating the radial operator $-\partial_r^2-2\tanh r\,\partial_r$ by the unitary density factor $\cosh r$ adds $+1$. On fields $g(r)T/\cosh r$ the full operator therefore acts as

\[
L\big[g(r)T/\cosh r\big]=(-g''(r)+3g(r))T/\cosh r .
\]

The plane Landau level lifts into a continuum starting at $3$. The exact kernel on this separated subspace is the edge Landau projector times one-dimensional free heat with factor $e^{-3t}/(\cosh r\cosh r')$, using ambient Riemannian volume in the integral. On a Dirichlet slab of half-width $b$, the same subspace instead has exact energies $3+(n\pi/(2b))^2$, $n\geq1$. These are levels in the separated subspace. In particular the discrete edge level arises with intrinsic plane dynamics, while a continuous radial mode accounts for its lift in unconfined normal space.

For comparison, compress any charge to the even lowest radial Dirichlet profile. Let $A_b$ be its expectation of $\operatorname{sech}^2r$. The mixed term averages to zero by oddness and the compressed operator in charge $m$ is

\[
\left(1+\frac{\pi^2}{4b^2}\right)I+A_b L_{H^2}^{(m)}+(1-A_b)(6-m^2)I .
\]

For charge magnitude one its lowest compressed energy, after removing the radial constant, rises above the intrinsic Landau level by $4(1-A_b)$. For charge magnitude two the corresponding shift vanishes and the holomorphic subspace gives the exact uncompressed result above. The plane split is a geometric reduction with a fixed spacelike direction, which transforms with the rest of the data. Bulk Regge gluing of several such planes through mixed constraints remains open.

Replay with `python analysis/toe_20261130_fcc_spin_normal_heat.py`. The output is [the committed certificate](../data/toe_20261130_fcc_spin_normal_heat.json).
