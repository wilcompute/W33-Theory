# 2026-12-11 (pass 12886): monodromy classes, character–glue duality, Jordan family symmetry, protection structure, hidden E7, nonlocality

This note follows up `TOE_20261211_E8_TETRACODE_INJECTION_PROTECTION_WALL.md`. All files are new apart from my own test file.

- **Monodromy (`12886a`).** I generated W(E6) (order 51840) from reflections in Z^{1,6}; both Z3 actions lie in it.
  - Each centraliser has order 108 and acts on the invariant lattice through a group of order 12.
  - The 8 elements that preserve the 9 triples generate a group of order 8, with orbits {0,1,2,3}, {4,7}, {5}, {6,8}.
  - So there are at most 4 monodromy classes.
- **Character–glue duality (`12886b`).** The Fourier transform of ε is again ε, and it reproduces the computed character support up to one label shift. Block charges equal the pairing ⟨h, glue class⟩ for all 27 h.
- **Jordan symmetry (`12886f`, exact).** The stabiliser of det[ν1|ν2|ν3] in gl9 is sl3 ⊕ sl3 (dim 16), the structure group of M3(C).
  - The right Cartan equals the bundle's U(1)², so the right factor is the complexified bundle SU(3).
  - The left factor contains the geometric Z3.
- **Protection structure (`12886c`).**
  - The orbit tangent space has dimension 65, and all p-image directions are tangent.
  - In the equal-character singlet block (0,0,0), the one your note flags as natural, every F-flat point has f1 ≡ 0.
  - In the other blocks f1 is not tangent, but δ = 0 for the class-A characters.
- **Conifold no-go (`12886d`).** It survives deformations by x1x2x3, by x2³, and by real and complex combinations of all four invariant cubics: 63 more jumps, all through singular fixed points.
- **Kähler proxy (`12886e`).** In a Fubini–Study proxy, the three character norms of the L1 family agree to 0.4%. So there is no hierarchy at the Fermat point in this proxy.
- **Hidden E7 (`12886g`).** n56 ≤ 2 for all 36 hidden bundles, so b ∈ {54, 48, 42} and the hidden E7 always condenses. A naive estimate gives m3/2 ~ 10⁷–10⁸ GeV.
- **Nonlocality (`12886h`).** By LP: GHZ 0.628, Aharonov (Yukawa) 0.696; under Kähler deformation v* rises to 0.85. These differ from the quoted literature values, so treat them as indicative.
