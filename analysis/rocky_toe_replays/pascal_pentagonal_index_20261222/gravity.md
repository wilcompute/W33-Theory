# Functional universal-cone no-go for determinant-only scalar couplings

Extends previous packet gravity report's individual λD² counterexample. Latest master checked 32932ee8. Consider supplied 3+1 Einstein–Hilbert with two scalars, L=−[(∂φ)^2+(∂χ)^2]/2+F(D), D=(∂φ)^2(∂χ)^2−(∂φ·∂χ)^2, F twice continuously differentiable on a neighborhood of zero. Local Lorentz boost identity ensures exact standard ADM bracket as before; we ask which F can pass both a homogeneous metric-cone test and an inhomogeneous subluminality test on the regular positive-kinetic weak-gradient branch. Sub- or superluminality here is relative to the same local metric frame, not a UV claim. Background: [Adams et al. on superluminal effective-field backgrounds](https://arxiv.org/abs/hep-th/0602178).

## Functional theorem

On φ=A t, χ=constant, χ fluctuations have D=−A²|∇χ|² at quadratic order. Their squared speed is 1+2A²F′(0). Common metric cones for all homogeneous rolls therefore require F′(0)=0. Conversely F′(0)=0 leaves homogeneous principal symbols canonical, since homogeneous gradients are collinear.

On orthogonal spacelike gradients φ=A x, χ=B y with D=A²B²>0 and probe wavevector along y, put f=F′(D), g=F″(D). Expanding D gives linear term 2A²B δχ_y and quadratic terms A²(δχ_y²−δχ_t²)−B²δφ_t²; no quadratic mixed term in the action. Thus
cφ²=1/(1−2B²f), cχ²=(1−2A²f−4A⁴B²g)/(1−2A²f).
Positive denominators are assured near weak gradients from continuous F; each weak orthogonal D can be tested with A=B=D^(1/4). Requiring cφ²≤1 forces f≤0. Requiring cχ²≤1 forces g≥0. Consequently f is nondecreasing on the positive interval from f(0)=0 and also is nonpositive there: f=0, so F is constant there. Analyticity, if separately assumed, then forces the same constant in a whole neighborhood of zero. No analyticity is needed for the positive-D theorem. No restriction derived here for other independent invariants, or for negative D without analyticity. These are necessary cone tests; passing this pair away from homogeneous luminality is not sufficient for full hyperbolicity/causality.

## An observable differential relation

With balanced A=B=D^(1/4) define U(D)=1/cφ²=1−2√D F′(D). Eliminating F yields cχ²/cφ²=1+2D U′(D). Thus two directional branch measurements across a controlled scan of gradient magnitudes can rule out the entire determinant-only class without fitting F. A single common background spectrum cannot. Requiring cφ²≤1 corresponds to U≥1; cχ²≤1 then requires 2D U′≤U−1. The direct F derivative proof is strongest with the prescribed homogeneous condition.

Replay gravity.js finite differences 450 Hessian entries for five polynomial coupling controls and weak gradients, max error 2.28e−8. Both signs of quadratic and cubic F share the homogeneous metric cones but fail orthogonal causality in opposite branches. The control F=−D+D² can be subluminal in both tested directions at weak orthogonal fields but fails the homogeneous luminality requirement; for A=B=.5 the squared speeds are .69565 and .91304 versus homogeneous χ .5. These are not measured predictions, and arbitrary small extrapolation errors do not replace the exact inequality proof. No repo writes.