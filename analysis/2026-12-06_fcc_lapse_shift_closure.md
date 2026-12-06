# The FCC lapse bracket and the cost of closing local shifts

The homogeneous proper-time test fixes the scalar's energy response to a lapse, but does not determine its response to a varying lapse. Here I impose the flat-slice commutator of two normal deformations and compare three extensions of the FCC scalar Hamiltonian. A protected-band model gives an exact comparison for selected finite transfers. An odd-ring calculation separately resolves what happens if all higher commutators of local shifts are included. The incoming Wilson slab calculation independently shows why a layer-localized source needs a normal-current term in its charge continuity identity even when mirror mixing is small. That is a charge Ward test and gives a concrete check to retain when constructing the corresponding stress. [Prior FCC lapse test](2026-12-06_fcc_proper_time_matter_charge.md) · [Parallel slab currents](TOE_20261206_NATIVE_EXCHANGE.md) · [Discrete hypersurface deformation algebras](https://arxiv.org/abs/1304.5983)

## Normal deformations select the derivative of the dispersion

Write the quadratic scalar constraint as \(H[N]=(\pi^TA_N\pi+\phi^TB_N\phi)/2\) with canonical real fields and linear dependence on the real lapse \(N\). For a flat, homogeneous background let \(A_1(\mathbf p)=A(\mathbf p)\) and \(B_1(\mathbf p)=B(\mathbf p)\), so the scalar phase energy satisfies \(E^2=AB\) in the common clock units. The mixed \(\pi\phi\) block of \(\{H[N],H[M]\}\) is \(A_M B_N-A_N B_M\).

Take \(N=1\) and \(M=e^{i\boldsymbol\ell\cdot \mathbf x}\) as a complexification of the two independent real lapse smearings. A smooth inversion-symmetric real bilinear insertion is even in \(\boldsymbol\ell\) when expressed at the midpoint of the incoming and outgoing momenta. Its zeroth-order values are \(A(\mathbf p)\) and \(B(\mathbf p)\). Expand the homogeneous factors \(B_1\) at \(\mathbf p-\boldsymbol\ell/2\) and \(A_1\) at \(\mathbf p+\boldsymbol\ell/2\). The bracket to first order is

\[
-\frac12\boldsymbol\ell\cdot\nabla_{\mathbf p}(AB)
=-\boldsymbol\ell\cdot E\nabla_{\mathbf p}E.
\]

In the continuum scalar bracket the shift \(v^i=q^{ij}(N\partial_jM-M\partial_jN)\) multiplies the canonical spatial momentum. Agreement with it requires \(E\nabla_{\mathbf p}E=q^{-1}\mathbf p\), where \(q^{-1}\) is the flat inverse spatial metric. An exact homogeneous phase–lapse match leaves this additional condition. A smooth symmetric higher-gradient lapse vertex with the same uniform action preserves this first-order coefficient. The replay checks a positive sandwich ordering, arithmetic ordering, and an explicit second-derivative lapse correction against the derivative of the actual FCC dispersion. All three extrapolate to it. The mismatch with canonical momentum ranges from \(7.02\times10^{-9}\) at axial character \(0.1\) to \(44.05\%\) at character \(2.4\). The latter is a finite-spacing control at large momentum.

This remains a necessary test for a particular additive coupled canonical ansatz. If \(H=H_g+H_m\), the pure-gravity kinetic derivative with respect to gravitational momentum vanishes on a flat time-symmetric slice, and \(H_m\) has no dependence on gravitational momentum, then the mixed gravitational–matter Poisson terms vanish on that slice. The purely gravitational block has no matter terms. Hence an off-shell closure with the standard total shift still has to pass the scalar test there. This argument leaves room for modified shift generators, dependence on gravitational momentum, noncanonical coupled brackets and discretizations of the hypersurface itself.

### Normalization correction

The positive homogeneous proper-time generator is \(C(s)\operatorname{diag}(s(1-s/4),1)\) per coordinate tick, with \(C(s)=\theta/\sin\theta=F(s)/(1-s/4)\). The prior text mislabeled this matrix multiplier as \(1/F(s)\). The matrix logarithm comparison had already used \(\theta/\sin\theta\) directly. This change corrects the formula and the axial Fourier-tail replay. The phase-response factor \(F\), its finite-stencil error bound and the exact unequal-lapse composition test retain their stated values. [Corrected proper-time report](2026-12-06_fcc_proper_time_matter_charge.md)

## Exact finite-transfer control within the protected band

The existing smooth periodic FCC symbol has exactly \(E^2=q^{11}p^2\) on the axial part of its protected band. Pull back the continuum axial massless scalar by \(\phi=\sqrt A\,\widetilde\phi\), \(\pi=\widetilde\pi/\sqrt A\) mode by mode. For lapse \(N\), the pullback gives \(A_N=\sqrt A\,N\sqrt A\) and \(B_N=q^{11} A^{-1/2}D^\dagger ND A^{-1/2}\), with \(D\) the continuum axial derivative on the protected modes. Shift insertions are pulled back by the same map.

For modes \(k\), \(k+n\), \(k+m\), \(k+n+m\) within the band, the two lapse products cancel the intermediate factors of \(A\). Their difference is \(q^{11}(n-m)k\sqrt{A(k+n+m)/A(k)}\), exactly the pulled-back shift for the geometric structure function. The same similarity preserves the bracket of two continuum shifts. The two checks on 12 finite transfers give absolute residuals below \(1.4\times10^{-16}\). This establishes the axial matter comparator for the tested mode ancestry. Repeated deformations can exit the band; a band projection and a dynamical metric may change its constraint algebra. [Smooth protected FCC cone](2026-12-01_fcc_smooth_exact_cone.md)

## Exact local lapses on an odd ring lead to a much larger shift algebra

For the nearest-neighbor scalar on a periodic ring, use unit site kinetic energy, the average of adjacent lapses on each link, and the oriented difference of \(\phi\) on that link. Define \(s_i=e_i+e_{i+1}\), \(d_i=e_{i+1}-e_i\), and \(L_i=s_i d_i^T/2\). The normal-normal bracket closes **exactly** into the input nearest-link shifts:

\[
\{H[N],H[M]\}=\pi^T\sum_i
(N_i M_{i+1}-M_i N_{i+1})L_i\,\phi .
\]

Each individual \(L_i\) is the bracket from a pair of adjacent site lapses. Yet \([L_i,L_{i+1}]\) has a second-neighbor matrix element \(1/4\). For an odd ring with \(n\ge5\) this is outside the original shift span.

The full Lie closure is computable. The matrix \(S\) with columns \(s_i\) is invertible for odd \(n\), and \(\Omega=(d_0,\ldots,d_{n-1})S^{-1}\) is skew with radical the constant vector. Every generated \(X\) kills the constant vector and satisfies \(X^T\Omega+\Omega X=0\). Adjacent commutators generate \(s_i d_j^T+s_j d_i^T\). A shortest path around the cycle extends that construction to every pair: at each further step the current endpoint pairs with its adjacent successor while the initial endpoint has zero pairing with the successor. With the original diagonal pairs, these span the image of all symmetric matrices multiplied by \(\Omega^T\), since the \(s_i\) form a basis. The kernel of that multiplication on symmetric matrices is the one-dimensional square of the radical. The Lie dimension is therefore \(n(n+1)/2-1\). In a basis splitting off the constant vector the same dimension follows from a free top row and a symplectic quotient of dimension \(n-1\). Exact rational elimination verifies dimensions \(14,27,44,65\) for \(5,7,9,11\) sites.

Declaring this larger algebra to consist entirely of constraints on the scalar alone would remove its generic motion. For nonconstant \(\phi\), \(\Omega^T\phi\ne0\); symmetric matrices can send that nonzero vector to any vector in \(\mathbb R^n\). Thus requiring \(\pi^T X\phi=0\) for all generated \(X\) forces \(\pi=0\) on generic nonconstant configurations. This shows why exact closure of the first bracket is insufficient, and why simply retaining every induced shift can change the physical degrees of freedom. A coupled metric system with its own constraint contributions is a different problem.

[Executable replay](toe_20261206_fcc_lapse_shift_closure.py) · [Certificate](../data/toe_20261206_fcc_lapse_shift_closure.json)
