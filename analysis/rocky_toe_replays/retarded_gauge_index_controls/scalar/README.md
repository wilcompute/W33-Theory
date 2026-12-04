# Dynamical scalar dressing splits otherwise universal soft charges

The earlier matter-threshold test held the scalar and metric fixed. Here the scalar itself fluctuates. Use two stable, separately number-conserved Dirac species in the same tree-level Jordan metric A(χ)^2 g, with A=exp(aχ) and constant Jordan masses m_i. In a flat Einstein-frame control the canonically normalized fermion masses are M_i(χ)=A(χ)m_i. The scalar is canonical in this frame, with a positive mass μ independent of the background, and χ is held at a prescribed constant value by a source. There are no graviton loops here. The conformal normalization gives the Yukawa vertex g_i=M_i'=aM_i and the seagull M_i''=a²M_i. Compare μ≪M_i, and a sufficiently weak aM_i for perturbation theory.

## Observable and matched coefficient

Use the static, zero-external-momentum scalar charge difference

    Δα = ∂χ log(M_1^pole / M_2^pole).

It is the difference in the coefficients of a slowly varying, canonically normalized scalar gradient in the point-probe acceleration. Defining it as the derivative of the pole condition includes the fermion residue automatically; it is not the bare scalar vertex. For μ>0, this is a response to an externally sourced static background, not the limit of a freely propagating on-shell massive scalar. The probe includes its virtual scalar cloud, so the spatial variation must be much slower than μ^{-1}. Under a conformal change of units both pole masses acquire the same factor and cancel in their ratio. A scalar coordinate change rescales the derivative and gradient oppositely; physical comparison uses the same normalized scalar for both species. Common scalar two-point normalization cannot multiply a tree-level difference into existence.

At second order in the scalar coupling, the heavy-particle self-energy is the static energy of a Gaussian field with a linear source. In a common ultraviolet prescription its μ-dependent infrared difference is

    δM_i(μ) − δM_i(0)
      = −g_i²/2 ∫ d³k/(2π)³ [(k²+μ²)^{-1} − k^{-2}]
      = +g_i² μ/(8π).

The integral is convergent after subtraction, and the positive sign means a massive field reduces the magnitude of the negative static self-energy. With a hard cutoff Λ the last term is multiplied by (2/π) atan(Λ/μ), giving the same leading term.

Independently, the relativistic on-shell, two-Yukawa-vertex graph gives the finite μ=0 subtraction

    δM_i(μ) − δM_i(0)
      = g_i² M_i/(16π²) ∫₀¹ (2−x) log[1+(1−x)(μ/M_i)²/x²] dx.

The internal fermion Feynman parameter is x; the on-shell denominator at μ=0 is x² M_i², and the numerator projected on the spinor is (2−x)M_i. Setting x=(μ/M_i)t and integrating the leading integrand 2 log(1+t^{-2}) gives 2π and reproduces the static limit. No assumption of a sharp μ=0 fermion residue is needed; that subtraction only defines a finite graph difference. The scalar seagull tadpole is proportional to M_i''; at fixed μ its normalized shift is common, so it cancels in the ratio. Tadpole matching fixes the external background. Higher orders of the two-vertex graph begin at order μ² log μ in the mass expansion.

Hence the leading nonanalytic one-loop term is

    [Δα]_(linear in μ) = a³ μ(M_1−M_2)/(8π).

In an EFT with hard matching coefficients analytic in the light mass squared, this term is not removable by changing a hard subtraction scheme. Analytic terms in the full charge can depend on UV matching; no definite full splitting at a single fixed μ is asserted without those inputs. The coefficient is robust when the small scalar mass is varied while holding the microscopic coupling pattern and the class of analytic hard matching fixed. No claim is made about the strictly massless limit, other mediator sectors, a UV completion, or W33. In particular, the static contribution can also be understood as classical self-field energy; the relativistic one-loop check shows where the same contribution sits in the elementary-particle pole. It is not a failure of test-particle geodesics for objects whose own fields are neglected.

## Replay

Run `python soft_scalar.py` (mpmath, SymPy). For a=.1, M_1=2, M_2=1, μ=.01, the subtracted two-vertex graph gives Δα=3.978801449104e−7; the leading coefficient predicts 3.978873577297e−7. The agreement improves as μ decreases, and normalization and sign are cross-checked against the static cutoff calculation.

Primary context: [Nitti & Piazza, scalar-tensor metricity and matter radiative corrections](https://arxiv.org/abs/1202.2105) distinguish fixed-background matter loops from scalar/graviton loops. [Donoghue, leading nonanalytic terms in gravitational EFT](https://arxiv.org/abs/gr-qc/9405057) motivates using light-propagation terms as infrared discriminators rather than trying to infer finite UV counterterms. The formula above is the explicit scalar control, not a graviton result from either paper.
