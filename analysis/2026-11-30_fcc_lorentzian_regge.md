# A Lorentzian Regge evolution on FCC slices has an extra growing scalar

An explicit \(3+1\)-dimensional Regge Hessian has two oscillatory branches with the expected long-wavelength speed. The same gauge quotient also has a scalar that grows exponentially, even at zero spatial momentum. This obstructs using this triangulation as an unrestricted positive-energy gravitational evolution.

## Geometry and Hessian

Use FCC primitive spatial vectors \((0,1,1),(1,0,1),(1,1,0)\) and an orthogonal time vector of squared length \(-u=-\tau^2\). Triangulate each primitive product cell with the 24 Freudenthal four-simplices whose vertices add the four primitive directions in all possible orders. This gives 15 directed edge types per vertex. The spatial vertex lattice is FCC. The primitive-product triangulation uses longer spatial edges and differs from the repo's [cuboctahedral FCC star](2026-11-29_selector_walls_FCC_Regge.md). The time axis, slicing, and triangulation are chosen inputs. This tests a geometric edge action in four dimensions alongside the earlier [linear Fierz–Pauli model on the Levi graph](PASS11313_11319_PORTAL_BARRIERS_RADIATIVE_SCALE_AND_GEOMETRY.md).

For each flat simplex let \(G\) be its Gram matrix, \(F=(-\mathbf1^{T};I_4)\) the barycentric gradient matrix and \(Q=FG^{-1}F^T\). The hinge opposite \(a,b\) has triangle Gram matrix \(T_{ab}\). Jacobi's minor identity on the barycentric gradients gives

\[
Q_{aa}Q_{bb}-Q_{ab}^2=\frac{\det T_{ab}}{\det G}.
\]

The linear angle variation contains a denominator \(\sqrt{Q_{aa}Q_{bb}-Q_{ab}^2}\); the area gradient contains \(1/(4\sqrt{\det T_{ab}})\). Their product in the flat-background Hessian reduces to \(\sqrt{\det G}/4\) times a rational expression. The code assembles \(-\sum_{ab}\partial A_{ab}\,\partial\theta_{ab}\) using this expression, where the minus sign comes from the deficit angle. Dividing out the common continued four-volume factor yields a real rational symbol. This is the flat Regge action expanded to second order by analytic continuation, with nondegenerate local face Grams. The symbol checks are independent of an overall choice of Lorentzian action sign. [Complex continuation of the Regge action](https://arxiv.org/abs/2112.15387) · [Linearized gravity constraints from Regge tent moves](https://arxiv.org/abs/0912.1817)

For a Bloch character \(z\), a vertex displacement \(\xi\) induces \(2(z^e-1)e^Tg\xi\) on squared edge \(e\), where \(g\) is the primitive metric. All coefficients of the Laurent product of the Hessian with this displacement map vanish **exactly**. The full 15-component Hessian has rank 11 at several off-shell characters, saturating the four-direction gauge bound. The reference metric and edge Hessian in this check are both the actual lattice geometry of the chosen four-dimensional mesh.

## Exact oscillatory and unstable roots at nonzero spatial momentum

Take \(u=25\), all three spatial characters \(q=(399+40i)/401\), and temporal character \(t\). For \(t\ne 1\), fixing the four primitive edge perturbations is a valid gauge slice. The determinant of \(t\) times the resulting \(11\times 11\) kernel is exactly proportional to

\[
t^7(t-1)^2
(193443603t^2-350626381t+193443603)^2
(1740992427t^2-9798165529t+1740992427).
\]

The certificate reconstructs the determinant by exact interpolation over the Gaussian rationals with the degree bounded by the matrix polynomial. \(t=0\) is outside the Bloch torus. The full kernel at \(t=1\) has rank 11 at this \(q\), so the factor \((t-1)^2\) is a degeneration of the gauge choice. The first quadratic has two conjugate unit-modulus roots at phase magnitude \(0.436409\). The permutation symmetry of the spatial primitive axes ensures two independent solutions at each wave root. The swap-odd sector carries only copies of the two-dimensional standard representation of \(S_3\), and its determinant contains the wave factor. The algebraic multiplicity bounds the full wave eigenspace by two. The two numerically evaluated on-shell residue slopes have the same sign in the reported normalization. This checks their relative kinetic sign.

The second quadratic has a simple root strictly between 5 and 6 and a reciprocal root strictly inside the unit circle. The growing multiplier is \(5.444239281\). The simple eigenspace is a scalar under \(S_3\), since a one-dimensional sign representation is absent from the spatial subset permutation module. It lies in a valid gauge slice and therefore survives gauge reduction. A strictly positive conserved quadratic energy for this unrestricted linear evolution would bound nonzero data, contradicting this exponential growth. The lower time-step controls also retain the growing root. The two oscillatory phases approach \(\tau|\mathbf k|\) along the tested symmetric direction. A separate published study uses a null-edge Kuhn triangulation with different background data. [Kuhn lattice comparison](https://recognitionphysics.org/publications/linearized-einstein-gravity/LinearizedEinsteinGravityKuhnLattice.pdf)

## The scalar survives the continuous-time limit

At zero spatial momentum, fixing the time edge and the three time-plus-single-spatial edges gives a valid gauge slice for \(t\ne1\). These four edge vectors are independent and all transform with the nonzero factor \(t-1\). In that slice the \(S_3\)-invariant sector has five orbit variables. Its polynomial determinant is exactly

\[
\frac{81}{128u^5}\,t^2(t-1)^4
\left[27t^2-(54+4u)t+27\right].
\]

The certificate derives this determinant symbolically as a function of \(u\). It applies wherever the face Grams in the Regge differentiation are nondegenerate. For every such \(u>0\) the bracket contains a growing root. Writing \(t=\exp(\Gamma\tau)\) gives

\[
\Gamma=\frac{1}{\tau}\operatorname{arcosh}(1+2\tau^2/27)
\ \longrightarrow\ \frac{2}{\sqrt{27}}
\qquad(\tau\to0)
\]

in the chosen spatial units. Reducing the time step at fixed spatial spacing therefore leaves a finite growth rate. This rules out a large time-step explanation for the homogeneous instability.

## A local constraint removes the extra scalar in the tested channels

At zero spatial momentum impose \(s_{123}-3s_{12}+3s_1=0\) in orbit variables. This holds if the spatial edge perturbations come from one constant metric per cell. Projecting the quadratic form to this four-dimensional scalar subspace gives determinant \(9t^2(t-1)^4/(16u^4)\). The growing factor disappears.

The restriction has a local gauge-invariant extension. For the spatial Bloch characters \(z_i\), use the following row on the seven spatial edge types, where \(i,j,k\) are distinct:

\[
C_i=(z_j+z_k)/2,\qquad
C_{ij}=-(1+z_k)/2,\qquad C_{123}=1.
\]

The row vanishes on time-carrying edges. Each coefficient is a polynomial in one-cell translations, so the corresponding real-space constraint is local. For each coordinate \(i\), \(\sum_{e\ni i} C_e(z)(z^e-1)=0\) by expansion, giving exact invariance under all four displacement directions. This is a supplied linear strain constraint. It is implemented with a multiplier, equivalently by restricting the quadratic form to its kernel.

At the nonzero symmetric character used above, the constrained determinant drops exactly the growing quadratic and keeps the squared wave quadratic. The \((t-1)^2\) factor is again absent when using the full gauge system at \(t=1\). At a second, nonsymmetric spatial character \(((-3+4i)/5,-i,(3+4i)/5)\), the constrained nontrivial determinant is reciprocal quartic in \(t\). At \(u=1/4\), one \(t+t^{-1}\) root is below \(-2\), so one branch is still unstable. At \(u=1/64\), both \(t+t^{-1}\) roots are strictly between \(-2\) and \(2\) and the four temporal roots lie on the unit circle. Those exact rational tests separate the extra scalar from a time-step-sensitive instability in the remaining bands. A full stability region over the Brillouin zone, the absolute energy sign, and preservation by nonlinear evolution remain open. The constrained action would also need a reason for the added strain equation to follow from the underlying model.

Replay with python analysis/toe_20261130_fcc_lorentzian_regge.py.
