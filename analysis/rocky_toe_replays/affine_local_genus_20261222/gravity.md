# Exact reciprocal expanding cosmology of scale mediator and winding triplet

Supplied Einstein gravity and two-derivative positive sigma target, in reduced Planck units: L=−(∂s)^2/2−exp(2gs)Σ_I(∂φ^I)^2/2−V0 exp(−λs). Extend the earlier auxiliary scalar to three winding fields, with internal O(3), φ^I=A x^I locally on spatially flat FRW (periodic target scalars allow oriented windings on the spatial torus). The exact construction is a continuum benchmark, not a derivation from exchange or a fit to observational cosmology. Repository tip checked 02ecb2a2; compare [assisted coupled quintessence](https://arxiv.org/abs/1407.2156) for a different coupled model.

The winding energy is ρ_w=3 A²exp(2gs)/(2a²) and p_w=−ρ_w/3. Each winding field solves its Euler–Lagrange equation on FRW. Its physical energy exchanges with s: ρ̇_w+2Hρ_w=2g ṡρ_w and s̈+3H ṡ+V′+2gρ_w=0. This is reciprocal stress coupling, not a basis effect. Including Einstein equations 3H²=ṡ²/2+V+ρ_w, −Ḣ=ṡ²/2+ρ_w/3 gives exact scaling solution for t>0:
    s=k ln t, a=t^p, k=2/λ, p=1+gk,
    ρ_w=W/t², W=3p−3k²/2, A²=2W/3,
    V=V0/t², V0=3p²−3p+k².
For λ,g>0 and W>0 it is accelerating with positive exponential amplitude. Choosing these amplitudes is part of selecting the model/background; the exponents are constrained, not phenomenological fit parameters floating independently. The common principal cones and boost Ward identity follow as in dec22o/dec22m.

Homogeneous isotropic stability with fixed winding amplitude follows using e-fold variables x=ṡ/(√6 H), z=√ρ_w/(√3 H) and y²=1−x²−z². Derivatives with respect to ln a:
x′=−3x+√(3/2)λ y²−√6 g z²+x(3x²+z²);
z′=z[−1+√6 g x+3x²+z²].
At the scaling point x=k/(√6 p), z²=W/(3p²), the Jacobian trace is 1/p−3 and determinant 2z²(2+3λpg), giving strictly negative real parts for the above branch. Moreover take homogeneous trace-free Bianchi-I metric variation a_i=a expβ_i. Its linear anisotropic stress is π_i=−4ρ_w β_i/3, hence β̈_i+3Hβ̇_i+(4ρ_w/3)β_i=0. The roots in t of the trace-free modes are s²+(3p−1)s+4W/3=0, both with negative real parts on this branch. These do not prove full inhomogeneous stability or absence of strong coupling.

Example λ=2,g=1 has p=2,W=4.5,V0=7, e-fold eigenvalues −5/4±i√143/4, and shear decays as t^−2,t^−3. Replay gravity.js checks 23 positive-W cases, four independent background equations at three times each, and both analytic Jacobian invariants. Maximum relative background residual 1.90e−15. Exact identities are analytic. No repository changes.