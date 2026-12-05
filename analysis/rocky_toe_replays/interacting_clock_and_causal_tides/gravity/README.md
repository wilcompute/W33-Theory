# A conserved-source test separating the spin-2 projector from a causal tidal readout

This is a flat, freely propagating lattice linearized-Einstein control, not a curved Regge Hessian, microscopic derivation or test of nonlinear universality. It goes beyond the prior scalar/conformal wave test by evolving the linearized Einstein system with a conserved source and reading the gauge-invariant electric linearized Riemann tensor. The comparison is motivated by the distinction in [Chu and Liu](https://arxiv.org/abs/1902.03294); actual curved Regge constraints and tensor modes would need an independent treatment (see [Dittrich and Hoehn](https://arxiv.org/abs/1411.5672)).

Use commuting spatial centered differences D_i on an odd cubic periodic torus of physical side one and continuous time; their Fourier symbols are i p_i with p_i=N sin(2π k_i/N). Replace all spatial derivatives in linearized Einstein and its gauge law by these same D_i. Commutation suffices for the linearized Bianchi and Riemann gauge identities; no nonlinear Leibniz rule is claimed. At nonzero p the vacuum TT sector has two positive-energy modes with omega²=|p|². The centered stencil also has low-energy Brillouin corner copies in the refinement limit, so this is not a finished one-graviton regulator. The smooth fixed source below suppresses those high-index Fourier modes.

## Matched source, exact cancellation

Let F be any time-independent trace-free symmetric spatial tensor field, in the experiment a compact radial C-infinity bump times diag(0,1,-1). Set covariant stress components
`T00 = D_i D_j F_ij g(t)`, `T0i = D_j F_ij g'(t)`, `Tij = F_ij g''(t)`.
Their conservation under the matching derivative follows identically by commutation. The source has compact spatial support enlarged only by a finite stencil; the pulse is C^4 and compact in time. The metric and curvature are linear responses and the overall Einstein coupling is set to one, not predicted. No positive-matter claim is made for this signed but conserved stress.

At a mode, define s=p², b=Fp, a=pᵀFp, and q as the scalar retarded solution q''+s q=g, q(0)=q'(0)=0. Evolve the trace-reversed field in harmonic gauge via componentwise wave propagation sourced by T. Trace reversal and the gauge-invariant Riemann derivative give

```
E_full = -(p b^T+b p^T) q''/2 - F q''''/2 + I a q''/4 - p p^T a q/4
E_TT   = -Pi_TT(F) q''''/2
q''    = g - s q
q''''  = g'' - s g + s^2 q
Pi_TT(F) = P F P - P tr(P F)/2,  P=I-p p^T/s.
```

The complete coefficient of q in both channels is the same *polynomial* tensor, `-s² Pi_TT(F)/2`. Thus the difference is entirely proportional to g and g'', and vanishes exactly after switch-off. During the pulse the rational factors in the TT-only contact term generically spread that term over the whole lattice; **the same conserved source** in the full tidal observable has only local polynomial contact terms. This is not an ambiguity about choosing two different sources. Shift, lapse and trace contributions reconstruct the gauge-invariant local response. The derivation and exact SymPy check apply to all trace-free F, not general time-dependent tensor decompositions. The homogeneous mode uses Pi_TT(F)=F for trace-free F (a conventional zero-mode assignment, not two helicities); it has no E_11 contribution in this test.

## Numerical and independent continuum controls

The source radius is .08, duration .205, and probe coordinate (1/9, 1/3, 0) is an exact lattice site on every tested grid. The first possible continuum arrival is .2713641845. The continuum wave equation guarantees zero prefront full response. Independent radial Kirchhoff quadrature reproduces zero through .270 and nonzero E_11 afterward: -7037.341862 at .320 and +25112.058189 at .385. This uses the exact spatial profile (unit integral), not a Fourier extrapolation. All numbers are response coefficients per unit source normalization. The truncated Fourier continuum comparator has prefront ringing of order .5 or less on these samples; the radial result, not the truncated comparator, is the prefront certificate. At .385 the truncated Fourier continuum amplitude agrees with radial quadrature within .03%. Representative lattice results:

| N | full E_11, t=.10 | TT-only E_11, t=.10 | common E_11, t=.385 |
|---:|---:|---:|---:|
|27| -.254855 | -1999.929 | 2326.332 |
|45| -.000207185 | -1622.842 | 4721.658 |
|63| -.000001298 | -1635.246 | 7556.370 |
|81| -4.90e-9 | -1613.268 | 10248.110 |
|99| -7.30e-11 | -1614.045 | 13500.261 |

Continuous-time finite-range lattice waves have nonzero exponentially small tails outside the emergent continuum front; the tiny numbers shown are not interval-certified. The early TT-only signal persists at finite magnitude as the full signal collapses. In the radiative region the two definitions agree after switch-off, but the coarse lattice amplitude differs substantially from the continuum reference: a tidal readout involves four spatial derivatives in this example.

The clean smooth-source continuum limit of the full *linear* readout does not rely on extrapolating the table. For any fixed Fourier index, p converges to 2πk. The sampled C-infinity spatial source has uniformly summable Fourier tails with arbitrary polynomial weights (aliasing included). The response multiplier is polynomially bounded by O(1+|k|^4) uniformly in mesh at fixed t; use sin(omega t)/omega = integral_0^t cos(omega u)du, also regular at omega=0. Dominated Fourier convergence therefore recovers the continuum retarded curvature, including strict prefront zero. This does not prove finite-h causality in the continuum metric, nonlinear covariance, native spacetime, curved Regge propagation, or common coupling to matter.

Replay with NumPy, SciPy and SymPy. `python symbol_check.py` tests conservation, projector trace/transversality, Riemann gauge invariance and cancellation; `python tidal.py` replays lattice and Fourier continuum comparison, and `python radial_reference.py` independently computes the continuum full curvature using radial means, without a TT decomposition or spectral grid.
