# Mixed FCC metric brackets and a moving-slice scalar control

The preceding FCC test found that the matter lapse bracket measures \(E\nabla E\), while the standard shift uses the canonical spatial momentum. This pass tests the missing mixed gravity–matter term. It also constructs a moving-embedding benchmark to separate canonical closure, retained physical degrees of freedom, and spacelike locality. [Previous lapse and shift test](2026-12-06_fcc_lapse_shift_closure.md) · [Constraint algebra and related matter dispersion](https://arxiv.org/abs/1112.1899)

## Regular metric-momentum couplings cannot supply the leading soft deficit in this ansatz

Use canonical ADM geometry \((g_{ij},\pi_g^{ij})\), add a matter Hamiltonian \(H_m[N]\), and now allow \(H_m\) to depend on \(\pi_g\). Evaluate the bracket off shell on a flat, time-symmetric slice. Assume the pure gravitational constraint is stationary for unit lapse on that background, its momentum derivative vanishes for every lapse there, and the linearized spatial-curvature variation has the Einstein soft symbol. These properties hold for the ordinary zero-cosmological-constant ADM background with \(\pi_g=0\). Pure gravitational terms independent of matter cannot cancel the bilinear matter discrepancy.

With \(N=1\) and \(M=e^{i\boldsymbol\ell\cdot\mathbf x}\), the only relevant mixed term is

\[
-\frac{\delta H_m[1]}{\delta \pi_g^{ij}}
 \frac{\delta H_g[M]}{\delta g_{ij}} .
\]

After removing the overall gravitational normalization and choosing the Fourier sign, the second factor is \(L_{ij}=\ell_i\ell_j-\delta_{ij}|\boldsymbol\ell|^2\) to leading order. This follows by varying the linearized scalar curvature \(\partial_i\partial_j h_{ij}-\Delta\,{\rm tr}\,h\) and integrating against the lapse. A momentum vertex regular at \(\ell=0\) therefore contributes \(O(|\ell|^2)\). The missing matter shift is \(\ell_i \Delta^i\), where \(\Delta=q^{-1}p-E\nabla E\) at fixed hard momentum, and is generally \(O(|\ell|)\). The two orders differ. This extends the previous obstruction beyond \(\pi_g\)-independent couplings under the stated assumptions. Terms linear in gravitational momentum in the **pure** gravity Hamiltonian, noncanonical mixed symplectic structure, a deformed shift, intrinsically moving geometry, or a nonregular matter vertex remain separate cases.

One can quantify the minimum singularity in this class. For the transverse curvature tensor \(L=\ell\ell^T-|\ell|^2 I\) in an orthonormal spatial frame, \(\|L\|_{\mathrm F}=\sqrt{d-1}\,|\ell|^2\) in \(d\) spatial dimensions. A vertex \(V\) that achieves \(L:V=\ell\cdot\Delta\) must have

\[
\|V\|_{\mathrm F}\ \ge\
\frac{|\widehat\ell\cdot\Delta|}{\sqrt{d-1}\,|\ell|}.
\]

The aligned choice attains the bound exactly. The replay uses the order-three FCC scalar mismatch in a normalized axial fixture and confirms that the minimal required norm doubles on each halving of the soft momentum. A fixed screening scale in the denominator multiplies the repaired fraction by \( |\ell|^2/(|\ell|^2+\mu^2)\), so the fraction vanishes at zero soft momentum. This is a necessary soft scaling for that ansatz, not a derivation of an inverse-derivative microscopic interaction. [Discrete gravitational deformation constraints](https://arxiv.org/abs/1304.5983)

## A moving embedding can keep all the scalar modes

As a separate comparator, solve a real massless scalar exactly in a \(1+1\) flat cylinder and retain the constant mode and the cosine and sine modes through order \(K\). The Fourier solution coefficients are canonical physical coordinates. The space and time embedding functions are separate gauge coordinates, with their own conjugate momenta. In this solution-coordinate chart the embedding constraints just set those conjugate momenta to zero. They change the slice used to read the same solution and retain all \(2K+1\) scalar canonical pairs. This is a parametrized field construction with supplied flat spacetime, rather than an additional gravitational field equation. [Parametrized field theory](https://arxiv.org/abs/gr-qc/0607068)

For a spacelike embedding \(u\mapsto (T(u),X(u))\), the scalar data are \(\phi(T,X)\) and the normal momentum density \(P=X'\partial_t\phi+T'\partial_x\phi\). The integrated symplectic form \(\int du\,\delta\phi\wedge\delta P\) is independent of the spacelike slice by conservation of the free Klein–Gordon symplectic current. The replay samples these rows on warped periodic embeddings, verifies that the matrix has full column rank and that its weighted symplectic form agrees with the reference form, then reconstructs the canonical coefficients from each slice separately. With 65 retained modes the maximum symplectic defect is \(4.85\times10^{-14}\). Direct transport and transport through a third slice agree to \(3.58\times10^{-13}\). The redundant sample coordinates describe the image of this map; they do not supply additional local oscillators.

On the embedding set \(q=X'^2-T'^2>0\), the future unit normal is \(n=(X',T')/\sqrt q\). For a fixed-coordinate lapse \(N\), \(\delta_N (T,X)=N n\) and orthogonality gives \(\delta_N n=(N'/q)(T',X')\). Consequently \([\delta_N,\delta_M](T,X)=(M N'-N M')(T',X')/q\) in the order \(\delta_N\delta_M-\delta_M\delta_N\). Direct differentiation of the warped normal agrees with this tangential deformation to \(2.04\times10^{-11}\). This algebra acts on the embedding and so avoids the generic scalar-momentum loss found when promoting all fixed-ring shifts to scalar-only constraints. It uses the continuum embedding coordinates explicitly.

## Exact embedding deformations leave a separate locality test

The truncated covariant field Poisson bracket in the order \(\{\phi(0,0),\phi(t,x)\}\) is

\[
\Delta_K(t,x)=\frac{t}{2\pi}+\frac1\pi\sum_{n=1}^K
\frac{\sin(nt)\cos(nx)}{n}.
\]

The replay obtains this independently from the canonical coefficient brackets, including the zero mode. For a fixed spacelike pair with \(0<t<x\) and \(t+x<2\pi\), the infinite sum gives zero. The finite sum need not vanish. Abel summation bounds its absolute value by

\[
\frac1{2\pi(K+1)}
\left(\frac1{|\sin((t+x)/2)|}+\frac1{|\sin((t-x)/2)|}\right).
\]

The bound is nonuniform at the cone. At \(x=t+b/K\) with \(b>0\) fixed, the first sine series tends to its interior sawtooth limit while the second becomes a Riemann sum for \(-\int_0^b (\sin y)/y\,dy\). Thus \(\Delta_K\to 1/4-\operatorname{Si}(b)/(2\pi)\), which is generically nonzero. At \(b=1\) the \(K=2048\) result is \(0.099279\), approaching the analytic value \(0.099426\). The replay checks four offsets. The same loss of strict microcausality follows abstractly because a nonzero finite Fourier sum is analytic in \(x\) and cannot vanish on an open spacelike interval at fixed \(t\). This result concerns spectral truncation of point fields at shrinking separation. It provides a near-front benchmark for any moving-mesh replacement.

[Executable replay](toe_20261206_fcc_mixed_bracket_moving_scalar.py) · [Numerical certificate](../data/toe_20261206_fcc_mixed_bracket_moving_scalar.json)
