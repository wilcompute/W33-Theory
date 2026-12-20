# A common transverse operator and the cost of the cancellation

20 December 2026. Follow-up to [Wall limits](WALL_LIMITS.md) and [Warped response](WARPED_RESPONSE.md). See [the orbit and flavor analysis](HEXAGON_CHANNELS.md) for the discrete operator C. Units set the inverse scalar wall width to one.

## 1. Matching a chiral fermion to the tensor and gauge modes

Use the previously reconstructed kink in proper distance y. Write t=tanh y, q=z†χz=−t, n=z†z=(1+t²)/2, h_j=zᵀC_jz. The scalar function W=(n−3/2)q−q³/6 equals t−t³/3 on the solution. The warp exponent obeys A_y=−gW/3. Choose

    g=9N,  N a positive integer,
    f=[2||h||² exp(−q²)]^N,       Y=g W/2.

Here f is the gauge kinetic factor, Y the mass in the first-order Dirac operator. These are explicit new coupling choices. In particular the unit-strength tanh ansatz of the previous obstruction is changed. Both functions are smooth in the graph scalar variables. On the aligned path, f=sech^(4N)(y) exp(−N t²)=exp(2A), and Y=−3A_y/2.

There is also a necessity result for exact matching. Near either endpoint use u=1−|t| on the straight line extending the scalar solution through the vacuum. A nonnegative smooth function of the scalar fields on a neighborhood, restricted to that line, must have an even first nonzero Taylor order if that order is finite. The required weight exp(2A) is a nonzero smooth factor times u^(2g/9). Flat vanishing to every order is impossible for this power. Thus for positive g the exact match requires g=9N under these smoothness and neighborhood assumptions. This is a constraint in the chosen dimensionless potential, not quantization of a measured Newton constant.

In conformal distance r with dr=exp(−A)dy the tensor and gauge canonical factors are exp(3A/2) and exp(A/2)√f. Both equal b=exp(3A/2). The first-order fermion operator is Q=∂_r+exp(A)Y=∂_r−b′/b. Therefore

    Q†Q=−∂_r²+b″/b.

One fermion chirality, the transverse gauge field and the transverse traceless metric perturbation have the same differential operator. This statement also applies to the continuum with matching boundary conditions. Their normalized zero density per unit y is exp(2A)/∫exp(2A)dy. The other chirality has reciprocal zero profile, hence no normalizable zero. Matching linear operators does not establish equal interaction strengths or supersymmetry. Vanishing f still raises the earlier bulk strong-coupling problem.

[common_zero.py](common_zero.py) checks the identities and integrates the norms 1.114703574, 0.755042422 and 0.607722128 at N=1,2,3. For a constant shift δ the rescaled zero profile acquires exp(−δy), so localization is exactly |δ|<k with k=2g/9. The trial matrix shift k(C−2I) retains only the +2 eigenspace, nine components or three copies of T. The shift is a model assumption. This gives neither a particle assignment nor a gauge-anomaly calculation.

## 2. Outgoing modes

[contour_poles.py](contour_poles.py) continues the earlier real-axis calculation to complex m with time convention exp(−imt). For canonical wave u solve

    u_yy + A_y u_y + (m² exp(−2A) − U) u = 0.

U is the conformal potential divided by exp(2A). The code uses the scalar metric partner from WALL_LIMITS, the tensor potential, and the **original** gauge kinetic factor sech⁴ y as a comparison. In the asymptotic region x=m exp(−A)/k the outgoing solution is √x H_ν^(1)(x). Its logarithmic derivative starts the inward integration. The Hankel order is 2 for the tensor, 1+2/k for the original gauge and scalar partners. The upper half y contour rotates the outgoing wave into a decaying sector, with log cosh analytically continued from positive real y. Even solutions require u_y(0)=0, odd solutions u(0)=0. Two independent angle and cutoff settings give the following estimates of m=M−iΓ/2.

| Channel | g | Parity | M | Γ |
|---|---:|---|---:|---:|
| Original gauge | 0.5 | Odd | 1.64079 | 0.05725 |
| Original gauge | 1 | Odd | 1.57689 | 0.18535 |
| Original gauge | 2 | Odd | 1.50594 | 0.44477 |
| Original gauge | 9 | Odd | 1.48233 | 1.67245 |
| Scalar metric partner | 0.5 | Even | 1.75965 | 0.06978 |
| Scalar metric partner | 1 | Even | 1.81075 | 0.23739 |
| Scalar metric partner | 9 | Even | 3.34851 | 1.64676 |
| Tensor and matched fields | 9 | Odd | 1.81231 | 1.66805 |

These are selected numerical outgoing roots, not an exhaustive spectrum or a proof of observational accessibility. All checked root shifts were below 10⁻⁶. Odd modes decouple from exactly centered even sources. The scalar metric partner alone is not the full coupled matter response. For background see [fermion resonances on thick branes](https://doi.org/10.1103/PhysRevD.83.045006).

## 3. Correcting the flat heat-trace count

[paired_trace.py](paired_trace.py) revisits the formal combination K₂−3K₁+2K₀ in the **flat** factorized model. A five-dimensional gauge tower also carries a scalar partner. With b=√f and a=∂_y log b the transverse pair has potentials a²±a′. For a=−2 tanh y these are H₂ and H₁. The first count in WALL_LIMITS did not enforce this relation.

In units of a minimal real scalar, with a common group index and dimension, take rows β, curvature, vacuum and columns minimal scalar, conformal scalar, Weyl, gauge including ghosts.

    [1  1   4  −22]
    [1  0   1   −4]
    [1  1  −2    2]

The linear combination −β+6 curvature+vacuum counts six times the number of minimal scalars. If all three rows sum to zero across blocks, any mandatory minimal scalar needs compensation beyond these four types. Furthermore for target weights z=(1,−3,2), β=curvature=z, vacuum=−5z, the Weyl count must be 4V+z. With no H₁ vectors it becomes negative in that block.

A formal repair includes reciprocal profiles a=+2 tanh y and constant a=2. They yield H₁/H₂ and H₀/H₀. Extra real scalar curvature couplings ξ contribute 1−6ξ to the curvature weight. The lightest paired solution within this ansatz is

| Block | Vectors | Weyl | Mandatory scalars | Additional scalars | Additional ξ |
|---|---:|---:|---:|---:|---:|
| H₂ | 1 | 5 | 2 | 1 | 1/2 |
| H₁ | 2 | 5 | 1 | 20 | 7/40 |
| H₀ | 2 | 10 | 2 | 4 | 1/4 |

[ten_dimensional_count.py](ten_dimensional_count.py) checks minimality. Equal H₂,H₁ Weyl counts require V₁=V₂+1. Total scalar counts are 6V−3z, while mandatory counts are (V₁,V₂,V₀). Nonnegativity forces V₂≥1 and V₀≥2. Thus five is the minimum. Totals are 5 vectors, 20 Weyl and 30 real scalars, exactly five times the familiar reduced ten-dimensional gauge multiplet count. The total ratio already follows by summing the moment equations. See [dimensional reduction](https://arxiv.org/abs/1003.4214) and [gauge heat kernels](https://arxiv.org/abs/1209.2677).

The spectra differ from five unbroken multiplets. Five kink Dirac and five constant Dirac fields cannot each be grouped exclusively in pairs with identical profiles. The reciprocal and exponential gauge weights grow without bound at one or both ends, the curvature terms require independent choices, and equal representation indices remain assumed. The vacuum moment remains divergent. A consistent interacting completion has not been established.

## 4. Pre-plasma light

[Pass 13020](../../analysis/PASS13020_ROUND.md) correctly separates a Hermitian mass determinant from a possible additional parity-odd singlet. [pulse_helicity.py](pulse_helicity.py) tests a finite step in θ=φ/f before the conducting phase. For s=η/τ, x=kτ and b=α Δθ/π, the two circular modes solve

    u″+[x²∓xb sech²(s)/2]u=0.

The outgoing occupation of the lower-frequency branch is cos²(π√(1/4−xb/2))/sinh²(πx), with cosh continuation. The other branch has −b. Direct integration checks 28 cases. We use the dephased particle helicity integral ∫x²(n₊−n₋) dx/(2π²); this excludes interference phases. For α=1/90 a single turn gives 2.22×10⁻⁸ in inverse pulse-width cubed units. Halving it reduces the result by about eight.

[pulse_window.py](pulse_window.py) uses the parallel benchmark τ⁻¹=m, H at production equal to m, matter-like dilution to reheating at 3×10⁵ GeV, target h/s=4.62×10⁻⁷ and a hard diffusion cut at reheating. Required dimensionless helicity is 4(h/s) M_P²/(T_R m), with M_P reduced. The energy integrates over produced modes whether or not they survive.

| m in GeV | Equivalent turns | Produced energy / background |
|---:|---:|---:|
| 10⁵ | 2579 | 1.65×10⁻⁶ |
| 10⁷ | 2329 | 1.51×10⁻⁴ |
| 10⁹ | 2081 | 0.01365 |
| 10¹³ | 1886 | 3.29×10⁴ |

The last case violates energy conservation within the trial linear model. The energy-equality point is about 8.13×10¹⁰ GeV in this specific scan. This is not a universal cosmological upper bound. At large fractions the calculation must include backreaction. The test omits singlet kinetic energy, charged particle production, reheating dynamics, turbulence and the detailed electroweak conversion. See [wash-in after axion inflation](https://arxiv.org/abs/2210.06412).

A second control addresses the purely topological proposal. Embed the unit spinor (z₁,z₂) on spatial S³ into S⁷ as (cos u z₁,cos u z₂,sin u,0). At fixed u the Berry one-form scales by cos²u, hence its normalized Abelian helicity scales by cos⁴u from one to zero. Thus that particular Hopf texture can unwind when the other color directions open. The Yang monopole's second Chern class on S⁴ does not by itself protect this Abelian projection. No identification of the Berry connection with physical hypercharge has been assumed.

Run each linked new script from this directory with Python, NumPy and SciPy, redirecting stdout to the same stem with .json. Run pulse_helicity before pulse_window. These are mathematical and numerical tests of the stated models.
