# Gapless recoil, universal gravity, and a nonradiative tidal pole

Goal: keep the physical gapless FCC recoil that repaired the exact shift-current Ward while asking if it can be invisible in *all* gauge-invariant tidal data. This is a test against supplied weak linearized Einstein gravity, not a claim to derive gravity from fixed FCC links. Perturbations of the medium are used as conserved external stresses in the weak-gravity probe limit; a self-consistent curved medium background and full gravitoelastic backreaction were not solved. Primary physical context: https://arxiv.org/abs/1912.08221 (linear stress of relativistic elasticity), https://arxiv.org/abs/astro-ph/0703744 (elastic vector/scalar perturbations).

## Exact transverse channel

Take layers perpendicular to z, an x-polarized physical recoil u_x, and a transverse hard matter momentum source Q. For FCC layers set s=2 sin(k/2), L_FCC(k e_z)=4s²; use s=k in the continuum. The earlier un-gauged recoil gives R= M dot u, P=Q+R, and P/Q=−c_T²s²/[(ω+i0)²−c_T²s²] with c_T²=4C/M. Mechanical force is the divergence of elastic stress, not a scalar contact. Define symmetric trace-free conserved stress with T₀x=−P and T_zx=−(ω/s)T₀x; every other independent component vanishes in this transverse linearized channel. The source is transverse, so total energy density perturbation is not required by the linear conservation law. In the FCC axial control the same centered symbol s arises from staggered link differences; the gravity piece below is a supplied linear metric probe using that symbol, not a lattice derivation of the Einstein action.

Use mostly-plus eta, momentum q_μ=(-ω,0,0,s), h=κ_g T/(s²−ω²), and R_{a b c d}=(h_{a d,b c}+h_{b c,a d}−h_{a c,b d}−h_{b d,a c})/2. Source conservation is ω T₀x+s T_zx=0. This implies
R₀x₀z=(ω s h₀x+ω²h_zx)/2=κ_g ω T₀x/(2s),
R_xz=κ_g T_zx/2,
C₀x₀z=R₀x₀z+R_xz/2=R₀x₀z/2.
Thus the metric light-cone propagator cancels, but the material recoil pole survives in the gauge-invariant electric Weyl tide:
C₀x₀z/Q=κ_g ω c_T² s/[4((ω+i0)²−c_T²s²)].
At positive acoustic frequency c_T|s| for k>0 its residue is κ_g c_T² s/8; exactly nonzero for finite k. The wave's usual TT projection in the plane transverse to z vanishes. This distinguishes "not an additional tensor-helicity mode" from the much stronger, false claim "not visible in tidal observables." The leading soft scaling ω=αs gives κ_g α c_T²/[4(α²−c_T²)], demonstrating a direction-dependent nonanalytic joint limit. An analytic local metric contact cannot cancel a finite-k recoil pole. Usual smooth curvature improvements of the elastic metric action give at least two derivatives on a local one-phonon stress matrix element, versus the physical momentum matrix element's leading one derivative; they cannot remove the leading overlap in this regular EFT. No claim is made for arbitrary engineered non-universal couplings or changed stress laws.

Code directly computes Riemann and Weyl from the full metric (not just the simplified expression), checks q-contracted conservation, gauges h→h+q⊗ξ+ξ⊗q, and computes the near-pole residue. c_T=.8, κ_g=1: 25 off-pole cases give source Ward error ≤2.22e−16, direct vs formula ≤2.65e−15 and normalized gauge change ≤3.26e−15. Every TT projection is zero. Exact Weyl residue is .0002399999100 at k=.003, .01597334666 at k=.2, .04728323307 at k=.6. One-sided relative-ε=1e−7 residue extraction agrees accordingly; this is separate from higher-precision off-pole comparisons.

## The absence of a sharp sound pole is not sufficient either

A positive-relaxation, hyperbolic telegraph control uses dot P+∂zF=0 and τ dot F+F=−ν∂z(P−Q), τ,ν>0, characteristic speed sqrt(ν/τ). It is a coarse-grained causal-response control, not a Hamiltonian vacuum quantization. Then P/Q=νk²/(νk²−iω−τω²). The slow pole ω=−iνk²+O(k⁴) reappears in the electric Weyl tide via −κ_g ωP/(4k), with residue −κ_g ν²k³/4+O(k⁵), even though there is no real-frequency sound pole. Zero shear in the original oscillator model is a singular no-stiffness limit, not the healthy positive floating recoil.

More generally, in a genuine local floating ordered state an equal-time commutator with a physical local order probe gives a nonzero momentum Ward contact. A uniformly gapped analytic set of all local correlators cannot supply that contact. If that gapless weight has nonzero overlap with the momentum density T₀x, the positive spectral matrix for T₀x and the local probe implies via Cauchy–Schwarz that T₀x also has low-energy spectral weight in its own channel. A universal Einstein probe has a local gauge-invariant curvature equation G^{lin} proportional to that very stress, so a pure coordinate change cannot hide the weight. This argument does not force an isolated sharp pole from conservation alone; it excludes hiding all gravitational curvature weight while retaining the stipulated local physical momentum overlap.

A TT-only probe passes a narrower radiation test but omits universal coupling. A Gauss-screened gapped construction avoids the sound pole but sacrifices an independently measurable local global momentum. Neither is a counterexample to the above scoped obstruction.

## Existing helicity-two poles cannot carry this one-particle transverse recoil on a cubic axis

The [001] little group contains C4 even at finite lattice spacing. The momentum combinations P_x±iP_y have rotation eigenvalues ±i. The two transverse-traceless components h_xx−h_yy and 2h_xy both have eigenvalue −1 (helicities ±2 agree as C4 characters). A C4-invariant vacuum and dynamics therefore have vanishing one-particle transverse-current matrix element to any such tensor graviton, including at a coincident sound/tensor speed. Degenerate frequencies do not permit mixing between these characters. Multi-graviton or orbital continuum states can transform differently, and a symmetry-broken background can evade this selection rule; neither is a one-particle two-helicity replacement for the analyzed recoil.

