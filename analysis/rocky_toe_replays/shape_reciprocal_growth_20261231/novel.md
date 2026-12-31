# Ordered curvature measures mass: nonlinear clock-holonomy composition in 2+1 gravity

## Scope and parallel reconciliation

The newest parallel Pass13158 (478bfd5), `analysis/toe_pass13158_turn.py` and its report, compares the matter proper-time action with geometric light turning, checks the invariant angle and axis of a boosted 2+1 conical defect, and numerically compares the turn of two opposite-moving grains to their special-relativistic total energy. It explicitly does not derive Newton's constant. This independent pass develops the exact composition and calibration consequences of that example at finite curvature. In particular, the conical mass of three ordered grains cannot be reconstructed from their separately measured masses and pairwise relative energies alone: an additional **oriented triple record** is necessary. This connects the previous non-Abelian word-character tomography to Lorentzian curvature and reciprocal clock mass.

The underlying point-particle 2+1 Einstein-gravity model, group-valued momenta and braid action are standard established physics, not new derivations. See Matschull and Welling, [Quantum Mechanics of a Point Particle in 2+1 Dimensional Gravity](https://arxiv.org/abs/gr-qc/9708054); Matschull, [The Phase Space Structure of Multi Particle Models in 2+1 Gravity](https://arxiv.org/abs/gr-qc/0103084); Carlip, [Canonical quantization and braid invariance of (2+1)-dimensional gravity coupled to point particles](https://arxiv.org/abs/hep-th/9305155); Carroll, Farhi, Guth and Olum, [Energy-Momentum Restrictions on the Creation of Gott Time Machines](https://arxiv.org/abs/gr-qc/9404065). We derive explicit trace, orientation and small-curvature formulas and a reconstruction protocol for our operational clock program; we do not claim to derive conical GR from W33. We address the Lorentz holonomy only, not the full Poincare translational/spin/position holonomy or physical realizability of every arbitrary product under global causal/asymptotic constraints.

## 1. Algebraic clock calibration

Use metric eta=diag(-1,1,1) and real 2x2 matrices

    J0 = [[0,1],[-1,0]]
    J1 = [[0,1],[1,0]]
    J2 = [[1,0],[0,-1]].

They satisfy {J_a,J_b}=2 eta_ab I and tr(J_a J_b J_c)/2=epsilon_abc with epsilon_012=+1. For vector u define X(u)=sum u_a J_a. Thus X(u)^2=(eta(u,u))I, half trace of X(u)X(v)=u dot v and of X(u)X(v)X(w)=det[u;v;w]. Timelike future unit vectors u have X(u)^2=-I.

In the supplied conical point-mass model in 2+1 dimensions (c=1), a spinless mass m cuts deficit angle theta=8pi G m. On the double cover its based Lorentz holonomy is

    H(m,u)=cos(gm) I+sin(gm) X(u),    g=4pi G.

It has det=1, is elliptic for theta on the ordinary small-mass branch, and transforms by simultaneous conjugation under change of base frame. This is exactly the group effect computed in the parallel moving-grain control, in a double-cover representation convenient for signed trace products. Use the positive-time and spatial orientation convention throughout. The half-angle is alpha=gm. Recovering it from a trace requires choosing the branch: the full covering-space winding is not fixed by a 2x2 trace alone, just as a sampled unitary does not fix an absolute energy branch. All masses below refer to the branch continued from the identity and staying elliptic, with 0<alpha<pi.

## 2. Two moving grains: exact mass composition and loss of a real conical rest axis

Let c_i=cos(gm_i), s_i=sin(gm_i), gamma=-u_1 dot u_2=cosh(relative rapidity)>=1. The total Lorentz holonomy is the ordered group product H1H2. Its normalized trace is

    C12 = tr(H1H2)/2 = c_1 c_2 - gamma s_1 s_2.

If -1<C12<1 and the product remains on the chosen ordinary elliptic branch, its effective conical mass is M_hol=acos(C12)/g. For common rest axes gamma=1, this gives m1+m2 until the branch boundary. But otherwise M_hol is not the ordinary linear-momentum invariant M_SR=sqrt(m1^2+m2^2+2 gamma m1 m2). Expanding at small g with fixed masses and relative rapidity gives

    M_hol = M_SR + g^2 (gamma^2-1) m1^2 m2^2/(6 M_SR) + O(g^4).

The correction is positive for nonparallel axes. To derive it, expand C12 to fourth order: C12=1-g^2 M_SR^2/2+g^4 B+O(g^6), B=(m1^4+m2^4)/24 + m1^2 m2^2/4 + gamma(m1^3 m2+m1 m2^3)/6. The coefficient M_SR^4/24-B reduces exactly to (gamma^2-1)m1^2m2^2/6. Thus no fitting is involved. Twenty random positive-mass controls, each at three decreasing g in 70-decimal arithmetic, verify the coefficient. We also reproduce the parallel control for opposite velocities +/-0.5 and individual deficits .001,.01,.1,.5, using the exact trace relation.

When 0<alpha1+alpha2<pi, the half trace reaches -1 at
    gamma_*=(1+c1 c2)/(s1 s2).
Above this, |tr(H1H2)|>2 and the product is hyperbolic rather than elliptic, hence has no ordinary timelike conical mass axis. For equal alpha and equal/opposite speeds v this occurs at |v|=cos(alpha). This is the known algebraic Gott threshold, not a novel prediction of time machines. Boundary elements at trace +/-2 may be parabolic or central and require separate treatment. Physical configurations of open causally admissible universes can exclude hyperbolic totals (see Carroll et al. above). The important operational point is the failure of a single additive mass phase even in this otherwise exactly solved conical model.

## 3. Three grains: a genuine oriented curvature record absent from every pair measurement

Expanding the triple product in the same matrices gives the exact invariant

    tr(H1 H2 H3)/2
      = c1 c2 c3
        + c3 s1 s2 (u1 dot u2)
        + c2 s1 s3 (u1 dot u3)
        + c1 s2 s3 (u2 dot u3)
        + s1 s2 s3 det[u1;u2;u3].

Hence the difference of forward and swapped last two paths is

    [tr(H1H2H3)-tr(H1H3H2)]/2
       = 2 s1 s2 s3 det[u1;u2;u3].

The determinant is a signed Lorentzian frame volume. It is invariant under a common proper Lorentz transformation, but invisible to every pair trace. Three given axes and scalar masses, or their reflected axes with all masses/rotation conventions held fixed, have identical pairwise relative rapidities, invariant linear-momentum norm and all individual conical deficits. Nevertheless the triple product traces differ, and if both stay elliptic their total conical masses differ. Why order matters is not a parity violation of Einstein gravity: the comparison fixes the spatial orientation and separately assigned based holonomies, changing the ordered word. Reflecting the entire orientation including rotation sign, or braiding physically while transporting the based loops, is a different operation.

For a concrete counterexample take m=(1,.8,.6), velocities 0,(.6,0),(0,.5) and g=.15. Pairwise Lorentz Gram and ordinary invariant SR mass 2.60216857 are identical under spatial reflection of the axes. The forward/reverse ordered triple half traces are .9253589253 and .9239664530, giving total conical masses 2.59210015 and 2.61647923. This is a signed branch-dependent curvature-energy distinction of .02437909, without changing any separately measured energies or pair traces. At small g, with invariant M0=sqrt(-(sum m_i u_i)^2), the forward minus reverse mass split is

    Delta M_hol = -2 g m1 m2 m3 det[u1;u2;u3]/M0 + O(g^3).

This follows by differentiating the arccosine at C=1-g^2 M0^2/2+O(g^3). The higher terms odd in g survive the reflection difference. The 70-digit check confirms ratio 1.0000000076 to leading term at g=1e-4. A theory attempting to determine multiparticle effective gravitational mass by separately calibrated clock phases and invariant pair measurements is therefore incomplete even in this finite conical comparator. It must include ordered connection data or an equivalent source.

## 4. Exact nonlinear momentum composition and reciprocity

Parametrize a holonomy near identity as H=c I+g X(p). Determinant gives c^2-g^2 p dot p=1; for a conical grain p=sin(gm)u/g. Define the Lorentz cross product C(p,q)=eta^-1(p cross_Euclid q), characterized by C(p,q) dot w=det[p;q;w]. Multiplication gives the exact group-momentum composition law

    c12 = c1 c2 + g^2 p1 dot p2,
    p12 = c1 p2 + c2 p1 + g C(p1,p2).

The resulting energy momentum is nonlinear and noncommuting (while group multiplication itself is associative). In the g->0 branch p approaches ordinary m u, c->1, so conventional addition is recovered. No nontrivial smooth local homomorphism from this group to an ordinary additive vector space can model the full product: the derivative would annihilate every Lie commutator because the target is abelian, and sl(2,R) is generated by its commutators. The derivative is then zero and the local connected homomorphism trivial. This standard Lie algebra observation puts a precise boundary on replacing a finite-curvature reciprocal exchange by any redefined additive scalar/vector clock count.

There is a reversible local exchange that preserves the full ordered joint record: on adjacent holonomies use the Hurwitz move

    (A,B) -> (B, B^-1 A B).

Each individual conjugacy class is retained and the total product is exactly preserved. The moves are invertible and satisfy the braid relation sigma1 sigma2 sigma1=sigma2 sigma1 sigma2 by multiplication; unlike naïve swapping, the transport conjugates the exchanged record. This is the established group-valued particle braid structure in 2+1 gravity. Here it clarifies what a conserving reciprocal network would need to carry alongside the clock labels. The verifier tests all explicit product formulas, exact associativity and braid relation in 500 random triples. None of these kinematical identities derives a native exchange selection law or a propagating 3+1 spin-two field.

## 5. Operational Lorentzian frame reconstruction from scalar traces

Suppose individual noncentral holonomies of known branch have calibrated alpha_i (or inferred from their single-loop traces on the branch). Pair product measurements give the exact future-axis Gram entries

    u_i dot u_j = [tr(H_i H_j)/2-c_i c_j]/(s_i s_j).

The diagonal is -1. Pick up to three independent axes as anchors, testing additional candidates by Gram rank. A span containing a timelike vector is nondegenerate (its orthogonal complement is positive definite), so for rank three the anchor Gram has inertia (-,+,+). Factor it as R eta R^T via signed spectral decomposition. Choose the time orientation future for one timelike anchor; the others then orient future. One spanning ordered triple trace, after subtracting the single and pair terms in Section 3 and dividing by s1 s2 s3, determines the orientation determinant sign. Adjust one spatial axis if necessary. All other axes are recovered by solving the three measured Gram equations with these anchors. The completed array is unique up to a common proper time-orientation-preserving Lorentz transformation. If the span has rank<3 the unused spatial direction(s) can absorb any reflection, so no triple sign is needed. This is the indefinite/Lorentz analogue of our earlier joint SU(2) character reconstruction and is explicitly conditional on calibrated noncentral holonomy and available based composite words. Very small sin(alpha) or ill-conditioned anchors amplify measurement noise.

As for the compact axis comparator, one need not measure all O(n^2) pairs. Three anchor pairs and at most three inner products per additional record suffice, <=3n-6 pairs at rank three (anchor tests can reuse prior dependent-coordinate information). Including n single angles and one triple gives <=4n-5 scalar records. At n=81 (an illustrative size matching W33's incidence-cycle inventory, not a claimed physical collection of 81 conical sources), this is 319 records. A direct simulation of 81 random timelike holonomies recovers their common Lorentz frame to 9.64e-14; 1000 unqueried ordered word traces match to 2.80e-14. Thus the missing triple information has a concrete tomography remedy in this supplied group geometry. Calibrating the value of G would need comparing these geometric angles against independently measured masses/proper-time phases in physical units; no fundamental value is predicted.

## 6. Reproducibility and limits

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python novel.py (NumPy, SymPy, mpmath). Exact real-generator anticommutators, triple traces and small-g polynomial identity verified symbolically. 500 random group checks include classification, product-coordinate associativity, Hurwitz product preservation and braid equation, with finite numerical residuals. Twenty high-precision two-body coefficient controls and one three-body asymptotic control, four parallel two-body turn examples, five hyperbolic thresholds, one explicit reflected-triple counterexample, and 1000 new word traces after the 81-axis reconstruction passed. The algebraic statements and expansions are exact; numerical rank/calibration tests are not experimental or interval-certified. No native G, full Poincare holonomy, new gravitational experiment or four-dimensional Einstein dynamics is inferred.
