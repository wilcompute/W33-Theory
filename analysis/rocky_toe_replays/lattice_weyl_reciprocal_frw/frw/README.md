# Covariant FRW embedding of the compression–shear control

This is a designer covariant effective theory, not a derived constitutive law. It gives an exact expanding background and a strictly causal local principal-symbol window. It does **not** derive exact nondispersive branches at finite H nor establish cosmological perturbation stability on horizon scales. The familiar material-scalar construction is described in [Endlich, Nicolis and Wang](https://arxiv.org/abs/1210.0569).

Use metric signature (−,+,+,+). Take three material scalars φ^I, B^{IJ}=∂φ^I·∂φ^J, b=√det B, and their future unit flow u (orthogonal to ∂φ^I). The orthonormal frame e_I^μ=∂^μφ^J(B^−1/2)_{JI} defines D_I. Set x=ln b, S=½ log(b^(−2/3)B), a traceless material strain. Couple to a scalar σ and a symmetric traceless material tensor X_IJ, which has five internal components. Use GR plus the matter Lagrangian

    −E(b,σ) − W(b) μ₀ S:S − λ(b) X:S − ½ Δ² X:X
    + ½ (u·∂σ)² − ½ c_Y² (Dσ)²
    + ½ (u·∂X)² − ½ A (DX)² − ½ B₀ (D_J X_IJ)²
    − m D_I σ D_J X_IJ.

Material indices use the Euclidean material metric, and every term is a spacetime scalar. B₀ is a constant gradient coefficient, distinct from the matrix B. The intended flat constitutive control has μ₀=19/20, λ=Δ√(3W/10), A=99/100, B₀=−19/50. The longitudinal gradient matrix for the normalized helicity-zero tensor and scalar is v P + κ(I−P) with v=7/60, κ=1477/1500, P projector onto (1,√(5/2)). Set c_Y² to its second diagonal and m to its off diagonal divided by √(2/3); the first diagonal then equals A+2B₀/3=221/300. The negative B₀ does not imply a negative Fourier stiffness; the helicity matrices have positive eigenvalues.

## Exact homogeneous solution

Choose γ=1/20 and a positive constant Δ. Define H(b)=H_* b^(γ/2) as a design function (not the expansion operator off shell), W=3γM_Pl²H², and D=−√(3γ/2)M_Pl/Δ. Put
    f=2DH/γ, J=9(1−γ)DH³, F=3M_Pl²H²−(9/2)D²H⁴,
    E(b,σ)=F+J(σ−f)+½ Δ²(σ−f)².

On flat FRW set φ^I=x^I, b=a^−3, σ=f(b), X=0, and ȧ/a=H(b). Then ḟ=−3DH² and f̈=9γDH³, so the homogeneous scalar equation f̈+3Hḟ+E_σ=0 holds. All projected gradients and shear vanish, so the stress identities are exactly ρ=E+ḟ²/2 and ρ+p=E_x|σ+ḟ². The explicit functions give ρ=3M_Pl²H² and ρ+p=W: the terms proportional to H⁴ cancel in both. Thus p/ρ=−19/20 exactly and the two Friedmann equations agree with the prescribed expansion. The spatial material equations vanish by FRW homogeneity and isotropy: their spatial currents are homogeneous, and there is no temporal material current on this background. No additional dynamical clock or separate fluid was needed. The nonzero J compensates Hubble acceleration/friction; setting J=0 while assuming σ=f(b) would not solve the scalar equation.

## Local causal window and flat limit

For ε=H/Δ, the scalar background derivative obeys ḟ/√W=3ε/√2. Relative to W, the frozen compression gradient coefficient is
    (E_xx−E_x)/W = −9/20 + (9/2)(1−γ/2)(1−3γ) ε².
Indeed the Δ² f_x² term adds W/2 while the contributions from F and J produce the displayed O(ε²) correction. The mixed compressional strain coupling is E_xσ/√W=(J_x−Δ² f_x)/√W=Δ/√2+O(Δε²), with the sign set by D<0. Thus as ε→0 the locally frozen model recovers both target acoustic slopes 4/5 and 7/60 and the exact flat determinant factors; at finite expansion the curvature/time dependence and couplings need not maintain those factors. The comparison of frequencies is a local subhorizon or short-time calibration, not a statement of a global FRW dispersion relation.

For the principal symbol choose a local orthonormal rest frame and phonon U=√W π, where φ points in the displaced material direction π, so u^i=−π̇_i at first order. Projecting the homogeneous scalar derivative introduces D_Iσ=∂_Iδσ−ḟ π̇_I; the flow derivative contributes both ḟ²π̇²/2 and −ḟ π̇·∇δσ at quadratic order. Together with the b part of the potential, the phonon mass entry is 1−c_Y² ḟ²/W, bounded within (9/2) ε² of one. Its spatial principal correction is the frozen compression shift above, of size at most (9/2) ε². The other principal changes are space–time mixed pairings proportional to ḟ/√W from the projected σ gradient and the σ–X gradient term. In any unit spatial direction the two mixed coefficients are bounded in magnitude by ḟ/√W times 1 and |m|√(2/3)<1, respectively. The corresponding Hermitian coefficient of the term linear in phase speed has norm at most 6ε (conservative triangle bound).

At ε=0 the kinetic matrix is identity, and every directional spatial stiffness eigenvalue is positive and ≤.99. For |c|≥1 the characteristic matrix divided by c² has lower bound .01−6ε−9ε² on its quadratic form. This is strictly positive at ε≤10^−3; the kinetic and spatial quadratic forms remain positive. Reality of characteristic roots also follows directly: on a putative complex root, contraction by its nonzero eigenvector gives a scalar quadratic with positive kinetic and stiffness coefficients and real mixed coefficient, whose two roots are real. The directional gradient energy is strictly positive modulo a divergence in a local frozen-coefficient patch; hence this is a causal principal-symbol control, not an inference from group speed. At principal order Einstein gravity adds the metric light cone: the matter stress has only first derivatives and the material Euler–Lagrange equations only first derivatives of metric, in harmonic gauge. Lower-frequency mixing, growth, and observational predictions remain open.

The replay verifies exact background and frozen-coefficient polynomial identities, the flat matching, and the conservative speed-one light-cone margin using rational arithmetic.
