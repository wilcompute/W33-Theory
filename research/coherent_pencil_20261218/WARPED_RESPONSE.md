# Backreaction, current response and what the loop calculation actually induces

December 20, 2026. Companion to [Hopf and wall](HOPF_AND_WALL.md) and [the flat gauge test](GAUGE_PROFILE.md). Four programs and their output files were included in 86abb6954. There are two separate calculations below. The first **assumes five-dimensional Einstein gravity** and constructs a self-consistent classical solution. The second studies the onset of curvature terms on a fixed product background. They are not a quantum derivation of the first model.

## 1. Exact curved continuation

Use the dimensionless inverse width as unit and take a proper-distance metric dy²+exp(2A)ημν dxμ dxν with four flat slices, action density R/(2g)−|∂z|²−V and positive gravitational coupling g. Reuse the graph chirality χ and define

    n=z†z,  q=z†χz,  W=(n−3/2)q−q³/6,
    V=V₀−(2g/3)W²,

where V₀ is the original continuous invariant potential. This is an added interaction. The construction uses the first-order wall method of [DeWolfe et al.](https://arxiv.org/abs/hep-th/9909134) only along the chosen orbit. It requires no assertion that the flat potential globally equals a gradient square.

Take opposite aligned unit endpoints l,r and put t=tanh y. Then

    z=((1−t)l+(1+t)r)/2,    n=(1+t²)/2,    q=−t,
    W=t−t³/3,    ∂W/∂z*=qz+(n−3/2−q²/2)χz=z′,
    A=−g[2 log cosh(y)+t²/2]/9.

The flat equation is z″=∂V₀/∂z*. Since A′=−gW/3, the added term in the gradient exactly supplies 4A′z′. The other identities are

    A″=−g sech⁴(y)/3=−2g|z′|²/3,
    6A′²=g(|z′|²−V).

[warped_wall.py](warped_wall.py) tests the full complex gradient in the graph frame, both gravity equations and the composite h for 81 points at each of four couplings. Maximum residual was below 2.2×10⁻¹⁴. The curvature scalar is −8A″−20A′². The center has R=8g/3 and the tails approach −20(2g/9)². The original gauge weight 2||h||² equals −3A″/g **on this solution**. This identity does not by itself supply a covariant kinetic action off the solution.

The new negative W² term makes the unrestricted polynomial unbounded below along large chiral fields. This is a local effective completion. A positive multiple of max(n−1,0)⁸ would bound the large-field tail without changing this solution or its quadratic fluctuations. No claim of global stability or analysis of all scalar-metric modes is made. The old flat tension bound is for the flat functional.

## 2. Tensor and gauge modes

The transverse traceless tensor equation has Sturm–Liouville pair (p,w)=(exp(4A),exp(2A)). A transverse unbroken gauge field with kinetic factor f has (exp(2A) f,f). In both cases −(p u′)′=m² w u. The constant zero mode is normalizable when ∫w is finite. This gives a tensor norm 5.335378694 at g=1 and gauge norm 4/3 for f=sech⁴ y at all g. The effective four-dimensional Einstein coefficient is proportional to ∫exp(2A)dy/g.

The common conformal coordinate obeys dz_c/dy=exp(−A). The canonical potential is b″/b in this coordinate with b=(pw)^(1/4). With k=2g/9, A≈−k|y|, the tensor b decays as |z_c|^(−3/2), while the gauge b for the original kinetic factor decays as |z_c|^(−1/2−2/k). Both potentials decay to zero. Factorization excludes negative eigenvalues in these channels. **The flat positive continuum threshold is lost at every g>0.** One cannot transfer the old isolated m²=3 state to this background. A resonance would require a scattering calculation.

At g=1 the first positive squared eigenvalue on a Neumann box falls from 0.1742 to 0.00426 for tensors and 1.774 to about 0.0517 for gauge modes as the half-width increases from 4 to 12. A separately chosen f=exp(2A) makes the two equations identical. At g=9, this weight is the original composite times exp(−q²) along the path. This coincidence is parameter-dependent.

### Propagator instead of box counting

[wall_response.py](wall_response.py) computes the center-to-center Euclidean response for momentum P. Put Y=−p u′/u on the decaying right solution, integrate (log Y)′=Y/p−P²w/Y inward and use reflection to obtain G(P;0,0)=1/(2Y(0)), suppressing coupling constants and polarization projectors. A far-tail decaying WKB boundary is checked at two cutoffs. Entries below are 1/(P² G).

| P | Tensor | Gauge | Gauge with floor 0.01 |
|---:|---:|---:|---:|
| 1 | 1.72122 | 1.11162 | 1.13603 |
| 0.01 | 5.32012 | 1.33330 | 1.63368 |
| 0.0001 | 5.33538 | 1.33333 | 2.04619 |
| 0.00000001 | 5.33538 | 1.33333 | 2.87512 |

With a constant floor ε, the low-momentum mode samples the tail out to |y| of order log(k/P)/k. The expected leading slope of the inverse residue against log(1/P) is 2ε/k. For g=1, ε=0.01 this predicts 0.09. The last two numerical scales give 0.090000001. A floor can give a finite-range imitation of a localized field even though the strict massless pole is lost.

## 3. A heat-kernel identity for the wall weight

[Induced profile](induced_profile.py) uses three scalar transverse operators on flat space,

    H_l=−∂²+4−l(l+1)w,   w=sech² y,   l=0,1,2.

Write K_l(s,y) for the diagonal heat kernel. Normalized continuum functions can be generated by applying −∂+j tanh y at j=1,…,l to a unit plane wave, dividing by √(k²+j²) at each step. Expanding the squared norms and adding the localized states gives

    K₁−K₀=(w/2)e^(−3s) erf(√s),
    K₂−K₀=(3w²/4) erf(2√s)+(3/2)w(1−w)e^(−3s) erf(√s).

The continuum contribution is essential. The Gaussian integral with denominator k²+j² supplies the complementary error function. Thus cancellation of the uniform term and the w term fixes the relative coefficients up to scale,

    K₂−3K₁+2K₀=(3/4)sech⁴(y) F(s),
    F=erf(2√s)−2 e^(−3s) erf(√s).

This recovers precisely the normalized wall density at **every** proper time. The diagonal heat kernels were independently computed from finite-difference eigenvectors. Errors decrease approximately fourfold per mesh halving. For a common positive mass m the gauge-type moment is

    ∫₀^∞ e^(−m²s) F(s) ds/s = 2 asinh(2/m)−4 asinh(1/√(m²+3)).

At m=1 this gives 0.96242365. This coefficient is a spectral diagnostic. A local gauge term would require field content realizing the relative weights, the actual spin and charge factors and a controlled derivative expansion. Negative multiplicity cannot be supplied by three ordinary extra identical scalars. Nor can a single localized mode be treated as a local bulk kinetic law. Its two-current kernel is proportional to ρ(y)ρ(y′) with ρ=w/2. For an odd probe tanh y the projected response vanishes, whereas the proposed local weight gives 1/5.

## 4. Curvature and the ultraviolet control

In a fixed four-dimensional curved product with a minimally coupled scalar, the first curvature coefficient carries R/6 times the transverse trace. The corresponding proper-time moment is ∫ds ΔK(s)/s², up to determinant and measure factors. See [Visser on induced gravity](https://arxiv.org/abs/gr-qc/0204062).

The special signed trace above integrates over y to F. Its derivative is 6 exp(−3s) erf(√s), so F starts at order s^(3/2). Integrating by parts gives an exact finite curvature moment

    ∫₀^∞ F(s) ds/s² = 12 asinh(1/√3) = 6 log 3.

The vacuum-energy moment with s⁻³ still diverges. More importantly, the original wall has different field content. [wall_heat.py](wall_heat.py) includes all 32 flat scalar fluctuations at zero alignment coupling. It subtracts the constant asymptotic vacua, pairing reflected channels. The radial difference, nine tangent pairs and six normal pairs have summed potential differences −6w, −36w and −48w, respectively. The other radial channel cancels. Hence

    ΔK_full(s) ~ 180 √s/√(4π).

This gives a linearly cutoff-dependent Einstein coefficient when s starts at Λ⁻². Three grids check the trace and compare the radial block to its analytic result. No finite Newton constant follows from the unmodified 32 scalars. Including vector, spinor, gauge-fixing and ghost sectors requires an explicit complete action.

## Replay

Run the four linked Python scripts from this directory with NumPy and SciPy. Assertions check the control limits. JSON files with the same stems contain all reported numerical data. No measured couplings or physical units are inferred.
