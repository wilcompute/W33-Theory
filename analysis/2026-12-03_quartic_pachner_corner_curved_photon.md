# Quartic closure, scalar Pachner weights, and a sourced Lorentzian tent

This pass follows the [finite-range scaling and flat gluing tests](2026-12-03_local_gravity_scaling_and_gluing.md). It gives an exact obstruction to a restricted quartic completion, separates a scalar Gaussian normalization from a change in its boundary action, and extends the flat Lorentzian subdivision test to a sourced curved configuration. New nonbranching spin-one runs at three volumes test whether the available transverse signal can resolve a linear pole.

## 1. The original field-independent scalar generators fail the quartic consistency test

Restrict the FCC scalar to the time ring, where the spatial normalization polynomial is one. Up to an overall unit and sign, the free form is \(K=2I-T-T^\top\), and the scalar generator at the order already tested is \(D_\xi=\operatorname{diag}(\xi)(T-T^\top)/2\). Write \(B_\xi\) for the linear gravitational gauge leg and \(V_1(B_\xi)=-D_\xi^\top K-KD_\xi\) for its cubic Ward contraction.

Suppose there is a symmetric mixed matter seagull \(V_2\) with field-independent \(D_\xi\) and the original linear displacement law. Interchanging two gauge insertions in its Ward equation requires
\[
 D_\xi^\top V_1(B_\eta)+V_1(B_\eta)D_\xi-
 D_\eta^\top V_1(B_\xi)-V_1(B_\xi)D_\eta=0.
\]
The left side is \([D_\xi,D_\eta]^\top K+K[D_\xi,D_\eta]\). Adjacent site lapses give ten nonzero entries on periods 7, 9 and 13. Even allowing a compensating scalar generator of the same original form fails: adjoining this commutator contraction raises the rank of the span of the old Ward variations by one at each period. Thus a quartic contact alone cannot close this ansatz, even with arbitrarily long range. This concerns a restricted ansatz. A field-dependent scalar transformation, nonlinear gravitational variation, or enlarged bracket can change the integrability condition.

A pure-gauge comparator demonstrates the required type of change. Set \(\phi_{\rm dressed}=e^{-D_\chi}\phi\) on a parameter orbit with \(\delta\chi=\xi\). In the first field-dependent variation of \(\phi\), the term \([D_\chi,D_\xi]\phi/2\) cancels the antisymmetric discrepancy. The expansion of the dressed quadratic form supplies the matching seagull on that orbit. The replay verifies the mixed cancellation exactly. Using \(\chi\) itself, rather than an arbitrary physical length perturbation, means it supplies no local nonlinear gravity action. [Lattice product-rule obstruction](https://arxiv.org/abs/0810.2360)

## 2. Fixed-mesh Gaussian gluing is path independent; a 3↔3 move changes the scalar kernel

First split a four-simplex at two nested interior vertices. Integrate the two scalar values in either order on the same final triangulation. Both paths recover the parent stiffness exactly. The product of scalar Gaussian pivots equals the determinant of the common interior block in both orders. The scalar normalization rule from the single-star calculation therefore composes on this fixed fine mesh.

The result changes for **distinct** 3↔3 triangulations of the same six boundary vertices. Let the vertices be \(0,e_1,e_2,e_3,e_4,(a,b,c,-d)\), with \(a,b,c,d>0\) and \(r_0=a+b+c-d-1>0\). The affine circuit is \(r=(r_0,-a,-b,-c,d,1)\). Omitting one vertex of either sign gives the two three-simplex triangulations with identical boundary. Each stiffness operator agrees when one argument is an affine scalar: its constant gradient converts the bilinear form to a boundary integral. Thus their difference is proportional to \(rr^\top\). Its coefficient is read from the last diagonal entry:
\[
 K_+-K_-=\frac{1}{24}
 \left(\frac4{r_0}+\frac1d-\frac1a-\frac1b-\frac1c\right)rr^\top .
\]
The coefficient can vanish on special geometries. For \((a,b,c,d)=(1,2,3,2)\) it is exactly zero, while for \((1,1,1,1)\) it is \(1/12\). More generally replace the first numerator \(4\) by \(\mathbf1^\top G^{-1}\mathbf1\) and the four other numerators by the appropriate diagonal components of \(G^{-1}\), then multiply by \(\sqrt{\det G}\). The special cancellation can therefore be broken by changing the metric. These are exact rational controls. A field-independent normalization can adjust a determinant. It cannot cancel this field-dependent rank-one boundary kernel. [Related pure Regge measure obstruction](https://arxiv.org/abs/1404.5288)

## 3. The displayed reduced corner block does not change the radiative inverse

The area and angular identification enter the horizontal shear variation in Chandrasekaran's Eq. (A.13) and the mixed boundary term in Eq. (A.14). Write \(z\) for the radiative data, \(q\) for area and angular configuration, and \(p\) for their canonical relative-boost and angular partners. For fixed cuts with no additional \(dp\wedge dz\) coupling, the displayed symplectic form on a nonsingular regulator has block structure
\[
 \Omega=\begin{pmatrix}R&C&0\\-C^\top&D&-I\\0&I&0\end{pmatrix}.
\]
Solving its third row fixes the \(q\) component directly, so \((\Omega^{-1})_{zz}=R^{-1}\), \((\Omega^{-1})_{zq}=0\) and \((\Omega^{-1})_{zp}=-R^{-1}C\). The mixed bracket is nonzero, but no correction to the radiative bracket comes from taking this inverse. In particular this mixing alone cannot cancel the leading shear packet contact. In the replay an added momentum–shear block changes that conclusion. Cap terms, constraints on the corner pairs, and quantum ordering of the field-dependent \(R\) must still be checked in the full coupled operator. [Null symplectic form and cap terms](https://arxiv.org/html/2611.34924v2#A1)

## 4. Sourced curved Lorentzian slab with exact boundary reduction

Perturb all six interior squared lengths of the [flat Lorentzian double tent](2026-12-03_local_gravity_scaling_and_gluing.md), keeping its boundary fixed. The analytic dihedral derivative remains on the branch connected to the flat embedding. Integrate it along the length path to obtain the deficit changes. In the convention with the common imaginary factor of the continued action removed, let the absolute triangle area be \(A_h\) and use the corresponding real signed angle coefficient \(\delta_h\). Prescribe an area source \(-\tau_h A_h\) on the inherited interior hinges, where \(\tau_h=\delta_h\) at the target. The Schläfli identity then makes the deformed configuration stationary in its interior variables. The bare gradient norm is 0.17537, and the maximum prescribed tension is 0.06419 in these normalizations.

The sourced interior Hessian is full rank six, compared with rank two on the flat control. Four original displacement nulls are lifted. After stellar subdivision with the **same** inherited hinge tensions, its stationary gradient is below \(1.8\times10^{-12}\). The added displacement directions provide 32 nulls. Integrating out the non-null directions reproduces the coarse Lorentzian boundary Hessian to \(2.7\times10^{-13}\) relative. Boundary angle variation is measured relative to the same flat boundary term on both sides. The sources are supplied, and the comparison is of a fixed-boundary Hessian. A self-consistent curved vacuum with a propagating tensor pole requires further dynamics. [Lorentzian Pachner action and branches](https://arxiv.org/abs/2303.07367)

## 5. A new nonbranching spin-one run at three volumes

Compile the parallel continuous-time reptation sampler. Run two seeds each at \(L=4,6,8\), with \(\mu=0.02\), 26,000 warmup updates and 12,000 recorded draws per seed. The time separation and the projection length scale as \(1/\hat q\), with projection lengths 5.52, 7.80 and 10.19. Reuse the positive filter
\[
 F=[C(2s/\hat q)-2C(3s/\hat q)+C(4s/\hat q)]/\hat q,\qquad s=0.3,
\]
and the independent first moment \(M\). The same blocks supply both quantities. A nonnegative spectral measure requires \(0\le F\le\max_x b_s(x)\,M\). Separate windows \([0.3,4]\), \([0.6,3.25]\), and \([0.9,2.2]\) give increasingly demanding speed concentration tests.

The two \(L=4\) chains traverse more than three path lengths, but the narrow lower-bound estimators already disagree. At \(L=6,8\) every trajectory traverses less than one full path length by the signed-span diagnostic. One \(L=8\) estimate violates the exact spectral upper budget and its partner gives a negative lower-window estimate. The apparent static \(S_T/\hat q\) values alone cannot decide the dispersion. These new runs fail the projection and mixing controls needed for a narrowing window. [Parallel sampler and calibration](rocky_toe_replays/reptation_native_gap_expanding_recoil/reptation.md) · [Primary reptation method](https://arxiv.org/abs/cond-mat/9808213)

Replays are [exact quartic, Pachner and corner tests](toe_20261203_quartic_pachner_corner.py), [curved sourced tent](toe_20261203_curved_lorentzian_sourced_tent.py), and [spin-one diagnostics](toe_20261203_nonbranching_photon_summary.py). The six trajectory block estimates are in [the raw replay](../data/toe_20261203_nonbranching_photon_replay.txt).
