# Conjugate exceptional compensation: actual renormalizable F/D-flat rank-two branch, CP obstruction and a soft-gauge hierarchy

Direct extension of [e6351](https://github.com/wilcompute/W33-Theory/tree/f435ca815120f639d6452bec75cf2d33db3998d0/analysis/rocky_toe_replays/reciprocal_volume_witness_20270101). The earlier actual 78-generator moment identity showed that a standalone SM-singlet 351' scalar is D-flat only when its neutral matrix has rank one; separately supplied trace quartics can restore rank but do not obey zero moment and require tuned hierarchy. Here we use the *actual renormalizable conjugate-pair superpotential*, not an arbitrary two-source energy. The relevant established model and invariant singlet sector, including an analytic SM-breaking branch, are known: [Bajc & Susič, JHEP 02 (2014) 058, sections 4.1–4.5 and Appendix B](https://arxiv.org/abs/1311.0775). The contributions here are a direct native integer-tensor replay and a short full-rank orbit classification, real-vacuum proof and quantitative exact sterile/gauge hierarchy link. The 2014 model has a notorious doublet-triplet splitting obstruction; [the later adjoint-augmented model](https://arxiv.org/abs/1504.00904) addresses it. Not a claim that this standalone Higgs sector solves the observed spectrum, supersymmetry breaking, or the physical vacuum.

Reconciled with recent parallel Passes 13181–13186 (master e40153ca): the force identity of 13181 uses the previous pair Casimir; its two-height staircase, subsequent circle holonomy and unification calculations depend on independently selected couplings/height scales. 13186 reports an aligned Wilson turn with heavy doublet/triplet ratio 2, not the ratio 3/2 for a 351' singlet's *local mass tensor*: these are distinct mass mechanisms. Neither establishes a parameter-free radiative mass relation. Its single Hesse family cubic failed a CKM fit, and the following result shows why adding a conjugate pair by itself still does not create an independent family/CP selector.

## 1. Actual SM singlet invariants and F equations

The prior normalized basis H in the symmetric traceless pair of 27, with transformation H -> U H U^T, has a symmetric neutral species matrix S and vectorlike two-vector a. In the embedded species U(2), S transforms as U* S U† and a as U a. Let the true conjugate scalar Hbar have independent conjugate-type coordinates R,c (not imposed to equal S*,a*). Add a 27 and conjugate 27 whose neutral coordinates d,b transform as U* d and U b. The canonical kinetic normalization is ||S||_F²+||a||², similarly for R,c; off-diagonal S_12 is normalized by sqrt(2) in the complex coordinates. The pair basis is reconstructed with integer tensor coefficients, and the actual determinant cubic contraction gives J351=3 a^T S a (24 independent complex tests). The neutral 27 cubics and their gradients vanish on two neutral 27 directions because their pair lies entirely in the traceless 351' channel.

The most general renormalizable invariants relevant to this SM-singlet sector (the two neutral 27 cubics vanish) give

    W=m tr(SR)+m a^T c + μ b^T d
      + A a^T S a + A' c^T R c + B b^T S b + B' d^T R d.

Here A=3λ_1, A'=3λ_2 and B,B' are the mixed 27²351' coefficients with pair normalization. These are six supplied couplings, not empirical masses secretly substituted into W. Full rank SM-preserving F-flatness means all holomorphic derivatives vanish. The derivatives on all nonsinglet directions vanish automatically at an SM-invariant field, because the superpotential is invariant and the derivative has no nonzero invariant vector in the nonsinglet part. Thus the fourteen restricted F equations are exact checks for this superpotential at this type of vacuum.

The symmetric-matrix equations are

    m R + A aa^T + B bb^T = 0,
    m S + A' cc^T + B' dd^T = 0.

The four vector equations are

    m c + 2 A S a = 0,      μ d + 2 B S b = 0,
    m a + 2 A' R c = 0,     μ b + 2 B' R d = 0.

Assume all six coefficients are positive real and rank S=2. Then c,d are independent by the second matrix equation, and a,b independent by the vector equations. Substitute S in the first pair of vector equations and compare their independent c,d coefficients to find

    a^T c = m²/(2AA') =: I,
    b^T d = m μ/(2BB') =: J,
    a^T d = b^T c = 0.

This is particularly important: the actual F equations force the complementary directions rather than a hand-supplied penalty against alignment. The result does not require distinct eigenvalues. The earlier free quadratic two-source alignment obstruction is evaded because here all sources obey coupled F equations, not independent fixed-norm minimization.

When the 27 and conjugate 27 are absent (b=d=0), rank S≤1 is immediate from the second matrix equation. Thus conjugation alone does not repair the earlier standalone rank obstruction; the second invariant source is indispensable in this simple renormalizable completion.

## 2. General asymmetric positive couplings: D-flat solution without equating couplings

The four vectors in the full-rank branch satisfy C^T A=diag(I,J) where A=[a b], C=[c d]. Consequently every solution is in one GL(2,C) orbit: use a species complex gauge transformation to send a,b to coordinate axes and c,d to the dual axes with products I,J.

The combined actual E6 moment restricted to these fields is

    Q = aa† + bb† − 2 S* S^T − c* c^T − d* d^T + 2 RR†,
    sum_(gauge a=1)^78 D_a² = tr(Q²)/2 + (tr Q)²/6.

This follows from the preceding 351' polynomial identity plus the 27 and conjugate 27 transformation in the same embedded U(2). The verifier independently contracts all 78 actual normalized generators for random complex full-rank fields; equation residual <2e−12.

Choose real positive a=(x,0), c=(I/x,0), b=(0,y), d=(0,J/y). The two matrix F equations determine S,R diagonally. Let t=x², u=I²/t. The corresponding D-flat condition becomes

    t − u + 2(A t/m)² − 2(A' u/m)² = 0.

Its derivative for t>0 is strictly positive (u=I²/t), and its limits as t→0 and t→∞ have opposite signs. It has exactly one positive root. The second D-flat entry independently uses B,B',J in place of A,A',I. Thus a real D-flat representative exists without requiring A=A' or B=B'. Two asymmetric examples are independently replayed. The classical supersymmetric potential V=||∂W||²+(g²/2)||D||² is nonnegative, and this configuration is an exact zero-energy branch. It does not select its dimensionful scale or distinguish it energetically from other supersymmetric F/D-flat phases.

A real representative for every such orbit also yields a constructive CP result. The polar decomposition of any complexified species gauge transform consists of unitary and positive parts. Along a one-parameter subgroup exp(tK), K Hermitian, the norm of the field tuple is convex and its derivative is the corresponding gauge moment; if both endpoints are D-flat then its derivative is zero at both ends. Its second derivative is a nonnegative norm square, so the positive part acts trivially on this vector. Therefore D-flat representatives on the orbit differ only by unitary gauge. Since the canonical solution is real, **the entire full-rank SM-singlet branch with positive real couplings does not spontaneously break CP**. This does not rule out other representations, soft terms, complex coupling invariants, family spurions or other branches. Forty-eight actual complexified species transforms verify F covariance and invariant W, while unitary transforms preserve zero moment.

## 3. Mass normalization and exact soft gauge hierarchy

For symmetric positive couplings A=A', B=B', the solution simplifies exactly to

    S=R=diag(-m/(2A),-μ/(2B)),
    a=c=(m/(sqrt(2)A),0),
    b=d=(0,sqrt(m μ)/(sqrt(2) B)).

The two nonzero neutral Takagi values are m/(2A), μ/(2B). With a full-rank supplied three-family Yukawa Y their direct sterile mass matrix S ⊗ Y has rank six. However the ratio μ A/(m B) is a supplied coupling and mass ratio: not an exchange-derived 1/16, 1/256, or an absolute neutrino mass. Multiple physical Yukawas and active-heavy mixing remain unresolved.

There is a useful additional physical tradeoff. Using the actual integer-root E6 generators with tr(T_a T_b)=3 δ_ab, form the full 78×78 gauge metric Gram

    G_ab = Re sum_fields <R_a φ, R_b φ>,

where R_a H=T_a H+H T_a^T for the pair representation, the conjugate action for Hbar, and the usual fundamental/conjugate action for the two 27s. With canonical complex-scalar kinetic normalization the physical vector mass squares are 2g² times the eigenvalues of G. Each of six actual SM-preserving cases has 66 massive directions and 12 null generators; the actual singlet F Hessian has rank ten and four holomorphic null directions from complexified broken species gauge. Singlet F gap values are conditional on the superpotential mass normalization, not the full Higgs spectrum.

Take the family of symmetric coefficients m=μ=A=A'=1, B=B'=k. The sterile ratio is ε=1/k; as ε→0, the neutral second source and the second singular value vanish. The gauge metric at ε=0 has rank57, so 21 unbroken generators (the known Pati-Salam limit). In fact eight of the gauge modes are **exact integer-certified eigenvectors** of the full 78×78 Gram for all ε, with

    G eigenvalue = ε²/2,
    vector mass squared = g² ε².

The certificate uses four actual root pairs which annihilate both integer tensor pieces of the ε=0 VEV. Their linear cross Gram with the ε source vanishes separately for each old tensor piece. Their ε² Gram rows are integer-orthogonal to all other root and Cartan generators and each has normalized squared coefficient 1/2. This is not a numerical fitted power law. At k=16 and 256 the smallest gauge Gram eigenvalues are .001953125 and .00000762939453125 respectively, whereas the nonzero singlet F-Hessian gap stays close to 1. There are nine additional unbroken generators at ε=0, but only eight claimed exact ε²/2 eigenvalues. Thus the simple hierarchy repair can trade sterile mass hierarchy against light additional gauge vectors; it does not provide a fixed GUT gap or eliminate the need for the separate Wilson-line/adjoint analysis. The result is for this specific matched-scale family and does not prove that every more general Higgs sector must exhibit this scaling.

Replay: python compensatinghiggs.py (NumPy/SciPy/SymPy, no imported repo helper). JSON contains all six parameter sets, complete 78-vector Gram spectra, F Hessian singular spectra, exact root soft-mode checks, and moment/orbit residuals. The 2014 model already supplies an SM-breaking renormalizable vacuum branch; the explicit native derivation, all-positive-coupling full-rank CP classification and soft-gauge tradeoff make the direct comparison with the project's height mechanism sharp.
