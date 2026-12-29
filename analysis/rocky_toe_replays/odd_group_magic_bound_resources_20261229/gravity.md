# Lift accidental Regge null by flat skew geometry; Lorentzian rational continuation

Baseline 349638c8b8504b653fc585569290fdb0336b6d94 (Pass13127 reserved; Life v0.23). Previous Freudenthal Hessian gave four exact flat displacement nulls plus a fifth accidental orthogonal body-diagonal mode. That extra mode is known in linearized Regge literature (Hamber review https://aeneas.ps.uci.edu/lesh_scan.pdf). Here eliminate the accidental null geometrically, without adding a non-geometric penalty, and test analytic continuation of the same simplicial Hessian. Primary literature: https://arxiv.org/abs/1411.5672 (linearized Regge local flat symmetry), https://arxiv.org/abs/0912.1817 (nonlinear symmetry caveat); complex signed-length Regge action https://doi.org/10.1007/JHEP10(2024)150. No native microscopic matter-action or quantum constraint construction claimed.

## 1. General flat Gram and rational Hessian

On the same 24 simplices per four-dimensional Freudenthal cell, use a constant nondegenerate Gram Q on coordinate unit axes, so squared edge length is d^T Q d. A skew positive Q describes an actual flat parallelepiped, not curved background or explicit gauge breaking. Every simplex has Gram G with determinant detQ (unimodular chain). Previous dihedral formula combines with 4 detG (Cii Cjj−Cij²)=q2, where q2=2ab+2bc+2ca−a²−b²−c² for squared triangle sides. Consequently normalized curvature Hessian H/sqrt(detQ) has local rational terms
 (a+b+c−2s) [dCij−Cij/2 (dCii/Cii+dCjj/Cjj)]/(2 q2)
for s a triangle squared side. This identity follows by cancelling square roots in area and angle derivatives. It holds on nonsingular branches by analytic continuation; null hinges/faces excluded. Numerical evaluation and independent finite-field arithmetic use only this rational form. The physical overall volume factor and Lorentzian action sign/phase must be reinstated for physical normalization.

Four tested metrics:
- I4 (original orthogonal Euclidean).
- Q_E=tridiagonal with diagonal2 and adjacent offdiagonal1 (positive definite).
- Q_L=diag(1,1,1,−5).
- Q_LS=Q_E with last diagonal replaced by −5 (one negative direction).
The last two use normalized rational analytic continuation; they are not a demonstrated causal Lorentzian path integral, and no claim about nonlinear continuation through degenerate faces is made.

## 2. Exact Ward identities survive while body diagonal lifts

The true flat displacement maps are δs_d=2 d^T Q ξ (z^d−1). For invertible Q, their span is independent of Q, and equals the previous vertex gauge span. Flat geometry gives deficit-zero stationary solutions under small vertex displacements, hence action Hessian annihilates this span. The rational analytic identity extends to nonsingular continued Gram. Replay also independently verifies 720 Laurent coefficients vanish mod101 in each of four cases. This modular check is not itself proof over rationals; the flat-displacement argument and rational continuation give the analytic identity.

Exact rank mod101 across all 256 fourth-root momentum choices:
orthogonal Euclidean: rank4 at zero; rank10 at all 255 nonzero.
skew Euclidean: rank5 at zero; rank11 at 253 nonzero; rank10 at two nonzero.
orthogonal Lorentz: rank4 at zero; rank10 at all 255 nonzero.
skew Lorentz: rank5 at zero; rank11 at 250 nonzero; rank10 at five nonzero.
Thus generic characteristic-zero rank11 for both skew Gram cases: the modular witness gives rank at least11 of rational Laurent matrix, analytic four gauge directions give rank at most11. Special modular rank reductions need not hold over characteristic zero. Three sampled real momenta in each skew case all rank11 (numerical thresholds), with normalized gauge residual below 1e−15. Body-diagonal row norm around .49–.56 in skew Euclidean, .106–.121 in skew Lorentz, versus exactly zero in orthogonal cases. Geometric reason: previous right-triangle area derivative vanishes on the hypotenuse; skew angles make the same derivative nonzero. No imposed ad hoc penalty. This repairs accidental linear degeneracy, but does not prove nonlinear first-class constraints.

Important negative result: sampled skew Euclidean Hessian has two or three negative off-shell directions, versus one for prior orthogonal background. Lifting an accidental null is not automatically a stable regulator, and an indefinite Euclidean Hessian is not a direct physical Lorentzian ghost count. Need integrate auxiliary non-metric degrees and study physical propagator/poles before claiming viability.

## 3. Rational Lorentzian continuation: projected TT and signed source

For diagonal Q_L use k=(x,0,0,r x). Both transverse spatial strains h_11=−h_22=1 and h_12=h_21=1 lifted by straight-edge integrals as prior pass. The normalized quadratic forms divided by x² approach (1−r²/5)/2. For x=.0625, at r=0: .4998373,.4998915; r=1: .3998481,.3999132; r=sqrt5: .000542145,.000433774; r=3: −.3977241,−.3983522, versus continuum .5,.4,0,−.4. At x=.5, null-ratio residual .0331574,.0267551. Thus both TT projections possess the expected small-momentum Lorentzian sign change, with coordinate null ratio sqrt5 matching Q_L inverse metric. These are projected stiffness tests, not a proof of exact physical roots of the full constrained system or positive residues. Orthogonal Lorentz case still has the accidental body null; the skew case lifts it but physical mode reduction not completed.

For k=(x,0,0,0), exact conserved signed static shear source J remains +1/2 on e3+e1, −1/2 on e3 and e1: annihilates gauge and body null, probes metric h31. Solving normalized rational continued Hessian with gauge/body fixed gives x²χ=−10.2109636,−10.0522465,−10.0130310,−10.0032558 at x=.5,.25,.125,.0625. Its sign and coefficient match metric time component −5 times earlier Euclidean response +2 in normalized convention. The response is linear and reverses under source sign. This is a kinematic conserved static load, not a self-consistent moving scalar source or derived gravitational coupling; no exact Lorentzian source polynomial identity checked in this pass.

## 4. Relation to exact embedded deformations and next gate

The prior exact embedded normal-normal bracket acts on flat coordinates. Generic skew Gram has precisely four generic displacement nulls in the independent-edge curvature Hessian; this gives the right linear gauge dimension to match that embedding sector without accidental fifth null. Embedding-only constraints still eliminate all local phase-space motion, whereas independent edge fluctuations carry curvature. Their identification beyond linearization is unproved. Exact flat Ward identities do not constrain nonlinear deficits away from that background; known Regge diffeomorphism symmetry breaking cautions against extrapolation. Next: construct physical Schur complement eliminating nonmetric lattice directions, analyze both Lorentzian poles and residues on skew geometry, and couple dynamical conserved matter while checking cubic Ward identities. The present packet does not complete those tasks or derive the TOE.

Standalone Node replay computes rational normalized local Regge Hessian, real symbol ranks, modular Laurent Ward and rank certificates, projected Lorentzian TT response and signed vector response. All run assertions passed.

