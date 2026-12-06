# Mode-resolved wall source and a third-moment obstruction

Work in the neutral coexact continuum-link hard-wall oscillator at fixed even side (L\ge4), after removing clock discretization. Let (C) be cubic curl, (D_h=\{A:|CA|_\infty<h\}), (H=-g^2\Delta/2+|CA|^2/(2g^2)) with Dirichlet boundary, normalized positive ground ψ, ground energy (E), and (B=H-E). For a normalized real coexact eigenvector (v) of (C^*C) at frequency ω, put (F=\omega v\cdot A), (f=F\psi), (w=Bf). Translation is not required for the identities below; cubic symmetry enters the pressure specialization.

## Exact boundary source

Multiplication by (F) preserves the operator domain (bounded (F), linear derivative, zero trace). The commutator gives
```
w=-g^2\omega\partial_v\psi,\qquad Bw=\omega^2 f\quad\text{in the interior}.
```
The second statement is **not** an operator-domain assertion. For a normalized Dirichlet eigenfunction φ with (B\phi=\lambda\phi), a Green identity, or equivalently testing the distributional equation against (H^1_0) and then integrating by parts using φ in (H^2), gives
```
(\lambda^2-\omega^2)\langle\phi,f\rangle
 = \frac{g^4\omega}{2}\int_{\partial D_h}
      (v\cdot n)\,\partial_n\bar\phi\,\partial_n\psi\,dS .
```
Indeed φ has zero boundary value and (w|_{\partial D_h}=-g^2\omega(v\cdot n)\partial_n\psi). Bounded convex polytope Dirichlet Laplacian has (H^2) regularity, so the traces are justified; lower-dimensional corners do not contribute facet integrals.

Each curl row has norm 2. For every plaquette (p), (A=h C_p^*/4) lies in the relative interior of its positive facet, since other curl rows are not proportional and have strict Cauchy bound there. The negative facet is analogous. Because (Cv\ne0), some facet has (v\cdot n\ne0). Hopf's boundary lemma on its interior gives nonzero ground normal derivative. Thus (w) does not lie in the form domain (H^1_0(D_h)). The spectral theorem gives, exactly,
```
\int\lambda^2 d\mu_f(\lambda)<\infty,
\qquad \int\lambda^3 d\mu_f(\lambda)=\infty .
```
In particular no argument requiring a uniform bare third moment of the continuum hard-wall curvature measure can prove concentration. The hard wall introduces a genuine UV component even with extremely rare walls. This does **not** preclude an infrared pole or weak spectral convergence. At finite clock size all moments instead exist; removal of the clock cannot be interchanged blindly with third-moment estimates.

## Mode-resolved boundary strength

Translation, cubic rotations and (A\mapsto -A) make the positive ground's integrated squared normal derivative equal to a common (P_{\mathrm{facet}}) on all (6L^3) facets. There are two facets of normal (\pm C_p^*/2) per plaquette, so
```
\|w\|^2_{L^2(\partial D_h)}
=\frac{g^4\omega^4}{2}P_{\mathrm{facet}}.
```
This is a genuine momentum-sensitive ω⁴ boundary-source suppression, including for the lowest mode. It does not by itself bound the Dirichlet-to-Neumann response near ω. As another expression, with ground kinetic (T) and potential (V), the dilation Rellich identity gives
```
2(T-V)=\frac{g^2}{2}\int_{\partial D_h}(A\cdot n)|\partial_n\psi|^2dS
      =\frac{3g^2 h L^3}{2}P_{\mathrm{facet}}.
```
The first equality follows by testing the eigen-equation with (A\cdot\nabla\psi); the second uses (A\cdot n=h/2) on each facet. Thus the source norm equals (2g^2\omega^4(T-V)/(3hL^3)).

For small (g), the earlier uniform per-site wall upper bound also makes ((T-V)/L^3) exponentially small. To see this without controlling the derivative of an error term, vary the potential by a scalar λ near 1. Its free energy is (B_{\rm free}\sqrt\lambda), and the wall error per site is uniformly (O(e^{-c/g^2})) on a fixed small neighborhood (rescale (g) to (g\lambda^{-1/4}) and scale the Hamiltonian by (\sqrt\lambda)). The wall energy is concave in λ by the variational principle. Its derivative at one equals (V) by the simple-ground Hellmann–Feynman theorem and is trapped by secant slopes. With secant step (e^{-c/(2g^2)}), its difference from (B_{\rm free}/2) per site is (O(e^{-c/(2g^2)})). Substituting (E=T+V) proves the stated pressure bound. No fixed-coupling infrared pole is established.

The replay uses a Dirichlet interval control with exactly known eigenfunctions to check the sign in the Green identity, and distinguishes finite first/second from divergent third spectral moments. It also checks the flux-normal prefactor algebraically for transverse cubic Fourier modes. Neither check is an exact diagonalization of the coexact cubic wall spectrum.
