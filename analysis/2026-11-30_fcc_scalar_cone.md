# Stable finite-range approximations to the FCC scalar light cone

The [scalar Killing test](2026-11-30_fcc_scalar_killing_closure.md) showed that the affine nodal kinetic stencil gives direction-dependent Ward translation charges on its physical dispersion surface. Its first correction removed the fourth-order defect. This calculation supplies a new free scalar stencil with arbitrary finite order of infrared improvement, nearest-neighbor time coupling, and a stability bound across the full spatial Brillouin zone. It also proves that exact null Ward charges near zero momentum are incompatible with a globally analytic periodic single scalar symbol in this geometry.

This construction uses the continuum FCC quadratic form and the time spacing of the repaired slab. It is a redesign of the matter kernel. Symanzik improvement also matches continuum expansions order by order, while perfect scalar actions address blocking and spectral recovery in a broader setting. The analytic obstruction below assumes one globally analytic real-time periodic kinetic symbol. [Bietenholz, *Perfect Scalars on the Lattice*](https://arxiv.org/abs/hep-lat/9911015) · [Bahr and Dittrich, *Improved and Perfect Actions in Discrete Gravity*](https://arxiv.org/abs/0907.4323)

## Short spatial support with a two-step time update

Write $p$ for the spatial covector in primitive coordinates and $\theta$ for the temporal phase. Put

$$
{\cal B}=\{e_1,e_2,e_3,e_1-e_2,e_1-e_3,e_2-e_3\},\qquad
q(p)=\tfrac14\sum_{b\in{\cal B}}(b\cdot p)^2.
$$

The exact spatial inverse metric on the FCC slab is $I-J/4$, which equals this bond quadratic form. Define $x_b=\sin^2(b\cdot p/2)$ and

$$
c_j=\frac{2^{2j-1}}{j^2\binom{2j}{j}},\qquad
Q_N=\sum_{b\in{\cal B}}\sum_{j=1}^N c_j x_b^j .
$$

The $c_j$ are the positive coefficients of $\arcsin^2 z$. Thus $Q_N=q(p)+O(|p|^{2N+2})$. Let $[\,\cdot\,]_{\le N}$ discard monomials of total degree greater than $N$ in the variables $x_b$. At squared time step $u=1/64$, use

$$
s_N(p)=2\sum_{r=1}^N\frac{(-1)^{r+1}u^r}{(2r)!}
[Q_N^r]_{\le N},\qquad
K_N(\theta,p)=\frac{s_N(p)-2+2\cos\theta}{u}.
$$

The total-degree truncation keeps the support inside the radius-$N$ FCC bond neighborhood. Each $x_b$ contributes at most one FCC bond step. For $N=1,2,3$ the exact spatial kernels have respectively 13, 55, and 147 nonzero coefficients. In particular the order-three kernel removes the sixth-order on-shell charge defect while using a radius-three spatial stencil. It has only the two nearest temporal shifts and the constant-time spatial term.

Because $x_b=O(|p|^2)$, the truncation retains all continuum matching terms through degree $2N$. One obtains

$$
s_N(p)=2[1-\cos(\sqrt{u\,q(p)})]+O(|p|^{2N+2}).
$$

The scalar wave frequency at nonzero small $p$ differs from $\sqrt{u\,q(p)}$ by $O(|p|^{2N+1})$. The continuum line factor also gives
$K_N=(q-\theta^2/u)F(\theta,p)+O(|p,\theta|^{2N+2})$ with $F(0)=1$ and regular even $F$. The [Ward translation charge](2026-11-30_fcc_scalar_killing_closure.md) proportional to the kinetic gradient consequently has charge norm of order at least $2N+2$ on the scalar shell. The same symmetric first derivative criterion used in the cubic Ward construction applies to $K_N$ and its own kinetic derivative. Each finite order therefore admits a local cubic vertex in that algebraic construction, with higher identities still open.

## Stability for the whole Brillouin zone

Positivity can be checked before evaluating any grid. Write $T_r=[Q_N^r]_{\le N}$. All its coefficients in the $x_b$ are nonnegative. For $x_b\in[0,1]$ one has $T_{r+1}\le Q_N T_r$. Also $Q_N\le 6(\pi/2)^2=3\pi^2/2$. Hence each successive absolute term of $s_N$ is smaller by a factor bounded by $uQ_N/[(2r+1)(2r+2)]$. Since the first term is strictly positive at every nonzero spatial character, the alternating sum obeys

$$
0<s_N(p)\le uQ_N\le 3\pi^2/128<1 .
$$

The two temporal phases satisfy $\cos\theta=1-s_N/2$. They give distinct unit-modulus characteristic roots for every nonzero spatial momentum and every finite $N$. The homogeneous zero mode has the usual double characteristic root at one.

The real-time recurrence $f_{n+1}=(2-s_N)f_n-f_{n-1}$ conserves the positive energy

$$
E=(1-s_N/4)|f_{n+1}-f_n|^2
  +s_N\left|\frac{f_{n+1}+f_n}{2}\right|^2 .
$$

It follows by expanding the recurrence or by multiplying the equation of motion by the centered time difference. The energy positivity is uniform in the difference variable and controls the field average weighted by $s_N$. The free scalar proof and the replay do not impose nonlinear constraints in the coupled Regge theory.

## Exact cone locality obstruction and the limiting stencil

Consider a real-analytic periodic lattice kernel with leading continuum symbol $q(p)-\theta^2/u$. The cubic Ward jet forces the translation charge on the physical shell to be parallel to the metric gradient of that symbol. If its norm is exactly null in a regular neighborhood of the cone tip, the positive-frequency shell graph obeys the eikonal equation $|\nabla f|=1$ after converting to orthonormal physical covectors. Its leading graph is $f(r,\hat n)=r+O(r^2)$. Substituting the first possible higher radial term $a_m(\hat n)r^m$ into the eikonal equation gives the coefficient $2m a_m(\hat n)$ at order $r^{m-1}$. It vanishes. Analyticity of the kernel gives a convergent radial expansion of the shell by the implicit-function theorem for $f/r$ at $r=0$. Thus the exact graph in that neighborhood is the ordinary continuum cone.

Restrict now to $p=(x,0,0)$, giving $\theta=(\sqrt3/16)x$ along that cone. The one-variable restriction of the globally analytic periodic kernel vanishes near $x=0$, hence along the entire real line. The slope $\sqrt3/16$ is irrational in the primitive periodic coordinates, so the line is dense in the torus formed by $\theta$ and $p_1$. By continuity the kernel would vanish on the entire two-torus. This contradicts its nonzero quadratic Taylor coefficient there. In particular finite range and exponential decay, which give analytic Fourier symbols on this torus, cannot yield an exact ordinary null Ward charge cone in the assumed class.

The sequence also identifies a concrete limiting object. Put

$$
Q_\infty(p)=\tfrac14\sum_{b\in{\cal B}}\operatorname{dist}(b\cdot p,2\pi\mathbb Z)^2,
\qquad s_\infty(p)=2[1-\cos(\sqrt{uQ_\infty(p)})].
$$

The coefficient series for $Q_\infty$ is uniformly convergent because it has positive coefficients summable even at $x_b=1$. The factorial bounds on the temporal polynomial show that the total-degree cut in $s_N$ converges uniformly to $s_\infty$ as well. The limiting kernel remains nearest-neighbor in time and obeys the same all-zone temporal stability bound. It reproduces the ordinary continuum cone inside the central bond cell, where there are no wrapped arguments. First derivatives can jump across the cell boundaries.

For example, restricting the spatial symbol $s_\infty/u$ to $p=(x,0,0)$ gives $128[1-\cos(\alpha x)]$ on $-\pi\le x\le\pi$, where $\alpha=\sqrt3/16$. Its periodic Fourier coefficients for nonzero integer $n$ are

$$
-\frac{128(-1)^n\alpha\sin(\pi\alpha)}{\pi(\alpha^2-n^2)} .
$$

These are the spatial coefficients summed over transverse offsets, with a nonzero inverse-square tail in $n$. The all-orders limit pays for the exact local cone with spatial nonlocality. This is a free dispersion construction. The Ward vertex and nonlinear constraint family for its nonanalytic limit require separate work.

The [replay](toe_20261130_fcc_scalar_cone.py) checks exact stencil moments, symbol agreement, real-time energy conservation, and the asymptotic Fourier coefficients. The [certificate](../data/toe_20261130_fcc_scalar_cone.json) includes the order-three exact spatial action.
