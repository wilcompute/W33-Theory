# Exact local HYM smoothing of the family defect and its matter transport

## Context and parallel reconciliation
Master 8ae792a0a23b2d2323a6fe5ff6419dba2522dfb6 (Pass13110). Read Pass13110: supplied elliptic surface candidate has three families plus up partners and Higgs doublets if multisection positivity holds, but coupling is rank one and heavy up partners force a heavy Higgs pair; broader scan still no mirror-free partner monad. The point-formula weights remain freely adjustable. Prior singular-family packet (6602083e...) classified ten genuine singular parameters of the actual quintic monad, giving a flat central elementary modification S with a localized point class, reflexive HYM hull K=Q_z⊕O and two family cohomology classes; the total link has unstable SU(3) Z6 class. Physical family Berry phases remained open. This pass constructs an exact local HYM smoothing and minimizes a corresponding matter lift. We do not solve the compact global HYM PDE or infer a physical particle mass.

## 1. Actual transverse singular model and exact limiting cone

Near any of the ten actual transverse rank-drop points, the total local residual row is holomorphically equivalent to F_epsilon=(z1,z2,z3,epsilon) with z∈C³; its kernel rank3 is locally free when epsilon≠0. Central reflexive hull is Q_z⊕O with Q_z=ker(z:C³→C). On punctured Euclidean C³, induced Q_z metric from trivial C³ has determinant in exact-sequence trivialization proportional to r², r=|z|. Its curvature contraction is scalar −1/r² (using standard convention Chern curvature coefficient in dz∧dbar z). Scaling Q_z metric by r⁻¹ shifts this contraction by +1/r² because Lambda ∂∂bar log r²=2/r². Therefore the rank2 metric r⁻¹ times induced Q_z is determinant-normalized HYM; the separate O line is flat. This singular metric is admissible locally: curvature behaves as r^-2 and ∫r^5 r^-4 dr is finite. The following exact smooth local solution approaches this cone.

## 2. Smooth U(3)-equivariant HYM solution for epsilon≠0

Write e=|epsilon|, s=|z|². Use holomorphic basis s_i=e_i−(z_i/epsilon)e4 for the kernel, so canonical determinant trivialization has basis volume squared e^-2 (because last-row lift is e4/epsilon). Supply a U(3)-invariant positive Hermitian metric
    h=B(s)I+beta(s) bar(z) z^T,
    beta=(A−B)/s,
with perpendicular eigenvalue B of multiplicity2 and parallel eigenvalue A, satisfying determinant AB²=e^-2. The flat Euclidean base is supplied. This is the most general rotationally equivariant Hermitian form.

In this basis the HYM equation is sum_i [∂bar_i ∂_i h − (∂bar_i h)h^-1(∂_i h)]=0. Evaluate at z=(r,0,0) by equivariance. The transverse diagonal equation is
    3B'+sB''+beta−s(B')²/B−s beta²/A=0.
The trace relation from fixed determinant supplies the parallel component. For b=log B, eliminate A=e^-2 B^-2 and obtain the exact scalar ODE
    s b''+3b'+(1−e²B³)/s=0.
Let x=log s and y=−log(e^(2/3)B). Then
    y''+2y'=1−exp(−3y).
This is independent of epsilon: e determines the scale translation. Smooth origin requires A=B=e^-2/3, so y→0 as x→−∞. Linearization about (y,y')=(0,0) has exponents 1,−3. Choose the positive unstable branch y∼c exp(x); standard analytic unstable-manifold theorem gives a regular solution with that local asymptotic, analytic in s by its power series (the positive integer exponents n≥2 are nonresonant with 1,−3). Different c>0 are just x translations.

Existence for all x and large-distance asymptotic follow from elementary phase-plane bounds. For y>0 the velocity v=y' remains positive, and v<1/2 (since v'=1−exp(−3y)−2v). Therefore no finite x blowup. If y had a bounded limit Y>0, then v would approach (1−exp(−3Y))/2>0, contradiction. Hence y→∞ and v→1/2 by comparison with v'+2v tending to 1. Eventually v≥some constant>0, so 1/2−v satisfies a damped linear equation with integrable forcing exp(−3y). Therefore y−x/2 tends a finite constant C0. Translate x to set C0=0 in the dimensionless variable log u, where u=s/e^(4/3). In particular write
    B=e^-2/3 exp(−y(log u)),
    A=e^-2/3 exp(2y(log u)).
Then B~s^-1/2=r^-1 and A~s/e²=r²/e², matching exactly the desired singular hull cone in the holomorphic s_i basis. The parallel direction corresponds asymptotically to the flat e4 line when measured in the physical line frame.

This is a smooth positive determinant-normalized local HYM solution on all C³ for each nonzero epsilon, with controlled asymptotic matching to the rank-drop cone. It is NOT merely the previously supplied uniformly controlled induced metric. The characteristic crossover radius is r∼e^(2/3) rather than e: compare u~1 and s=r². This noninteger smoothing exponent emerges from the HYM determinant constraint and radial equation, not from a fitted parameter. Whether the actual compact HYM solution has this tangent model is not proven; higher-order local geometry and boundary data may alter it.

## 3. Radial matter minimizer in exact HYM metric

To model the point-family cohomology direction locally, fix a lift S of constant target q=1 satisfying FS=1 and canonical pseudoinverse boundary at s=T (supplied finite ball). U(3) averaging reduces the convex squared Dolbeault norm to radial lifts S=(bar z_i a(s),(1−s a(s))/epsilon). Because dbar S lies in kernel, its first three components are precisely its coefficients in basis s_i and the derivative matrix has transverse singular value a and axial a+s a'. Writing h(s)=s a(s), the energy up to fixed positive angular constant C is
    E=C int_0^T [2B h²+s² A (h')²] ds,
    h(0)=0, h(T)=T/(T+e²).
The radial reduction is a true variational minimum for equivariant Dirichlet boundary: averaging cannot increase energy, and a holomorphic difference vanishing on the boundary is zero. The scalar Euler equation in u=s/e^(4/3), put B=e^-2/3 b(u), A=e^-2/3 b(u)^-2, b=exp(−y), is
    (u² b^-2 h')'=2 b h.
Its regular positive solution h∼u at origin follows from the indicial roots 1 and −2; normalize by the boundary value. Set p=d log h/d log u for the regular solution; with y and v=dy/dlog u already solved, the exact log-derivative equation is
    dp/dlog u=2 exp(−3y)−(1+2v)p−p²,
    p→1 as u→0.
p>0 and eventually p→0 by comparison. Since y−(log u)/2→0 and v→1/2, set w=u^(3/2)p; its ODE has forcing →2 and damping coefficient →1/2, plus a nonpositive term −u^-3/2 w². Comparison bounds w and then yields w→4. Thus p~4u^-3/2. Integrating Euler equation by parts yields exact minimum
    E/(C sqrt(T)) = sqrt(U) b(U)^-2 p(U) [T/(T+e²)]²,
    U=T/e^(4/3).
Consequently E→4 C sqrt(T) as epsilon→0. This finite nonzero Gram for the local Dirichlet matter lift differs from the previous induced-metric limit 3 C T^(2/3), but again there is no epsilon^-2/3 blowup that would cancel the pole of the holomorphic cubic residue. The radial solution on an unlimited ball with that matching boundary has energy growing as sqrt(T); it is not by itself a normalizable isolated point family on noncompact C³. Global geometry is essential.

For a radial Hermitian line comparator with Gram E in a holomorphic parameter frame, the Chern parallel phase angle around epsilon is −pi d log E/d log e. Since U=T/e^(4/3), theta=(4pi/3)d log E/d log U. The logarithmic derivative tends 0 by the above exact asymptotics and ODE (p'/p→−3/2). Thus this explicit HYM comparator does NOT yield the algebraic cubic-root phase −2pi/3. We have now checked this under an actual local HYM solution, not simply under the earlier uniformly controlled induced-metric assumption.

RK4 solve of the two ODEs, using steps .005 and .0025, supplies controlled numerical comparisons (not interval certificates). At T=1:

| e | E/(C sqrt T) | Chern angle rad |
|---|---:|---:|
| .1 | 2.72029 | .90481 |
| .03 | 3.40422 | .35798 |
| .01 | 3.71080 | .16219 |
| .001 | 3.93750 | .03323 |
| .0001 | 3.98653 | .007075 |
| .00001 | 3.99710 | .001520 |

Max energy discrepancy between two step runs <2.8e-5. The normalized cone ratio B r tends one. The phase numerically falls roughly as e^(2/3), consistent with the next-order p equation, but only its vanishing and limiting E are proved here. Local Chern phase is not guaranteed to be the actual physical Berry phase of the global mode.

## 4. Physical implications and remaining tests

The previous flat-family defect has exact sheaf index transfer and unstable Z6 link topology. The new construction provides a concrete HYM local smoothing with a controlled fractional crossover radius and a finite matter-lift Gram. It establishes a counterexample to the idea that merely smoothing an SU(3) topological defect and solving local HYM forces a fractional family phase. The unstable clutching class survives inside the local rank-three reduction, but its parameter loop does not dictate transport of this radial matter proxy. A physical mechanism would need the global HYM asymptotic and matching of actual harmonic families, or extra defect degrees of freedom and their Berry/anomaly coupling. The local Dirichlet boundary is a supplied choice; no claim of a compact family vacuum, measured phase, isolated localized zero mode, global spectrum, or TOE derivation.

Relevant standard background: [Chen–Wentworth singular DUY/degeneration](https://www.math.umd.edu/~raw/papers/degeneration.pdf), [arXiv 0805.2875 positive monads](https://arxiv.org/abs/0805.2875), [Cui quotient HYM algorithm](https://arxiv.org/abs/2302.09622) treats a different monad. The ODE and energy calculation here are derived directly from the actual rank-drop normal form, not imported from those papers.

Replay: standalone Node matter.js. Two RK4 resolutions, local HYM phase-plane checks, numerical energy and phase calculations. Analytical limits come from comparison proofs above; numerical values not interval-certified. No full repository CI.