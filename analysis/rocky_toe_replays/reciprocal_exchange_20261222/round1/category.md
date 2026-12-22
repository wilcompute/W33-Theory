# Four chirality choices, one E8 complement, and a six-mode test

Passes 13086–13087 identify a Fibonacci × family-Z3 fusion architecture, but the minimum-D² criterion does not distinguish four unitary braided lifts. Let t,s=±1, θτ=e^(4πit/5) and q(a)=exp(2πis a²/3). S is the tensor product of [[1,φ],[φ,−1]]/sqrt(1+φ²) and exp(4πis ab/3)/sqrt(3), in the positive double-braiding convention; longitude inversion can conjugate the S convention. Fusion is Z3 addition times τ²=1+τ, independent of signs. The twist weights h in units 1/15 and Gauss-sum c mod 8 are:
- (+,−), Potts: [0,1,1,6,10,10], c=4/5.
- (−,−), SU(3)₂: [0,4,4,9,10,10], c=16/5.
- (+,+), reverse SU(3)₂: [0,5,5,6,11,11], c=24/5.
- (−,+), reverse Potts: [0,5,5,9,14,14], c=36/5.
SU(3)₂ uses the E6₁ pointed chirality but *reverse* Fibonacci, and its c differs from Potts even modulo 8. The WZW weights follow from h=C₂/(k+3) on (0,0),(1,0),(0,1),(2,0),(0,2),(1,1); the dimension-φ neutral object is the adjoint. Using standard Fibonacci F,R plus their conjugates gives a braided-category presentation: nontrivial F^{τττ}_τ=[[φ^-1,φ^-1/2],[φ^-1/2,−φ^-1]], R^{ττ}_1=e^(-4πit/5), R^{ττ}_τ=e^(3πit/5); pointed F=1 and R_ab=e^(2πis ab/3).

E8 supplies an additional *conditional* selection rule: fix the complement to F4₁ ⊠ SU(3)₁, with generators' weights 3/5 and 1/3. Of the four candidates, only Potts cancels its chiral central charge modulo 8. Stronger: the diagonal condensable gluing A=Σ_(x,a) (x,a)⊗(x,a)* is a Lagrangian algebra because the complement is the reverse category. Each matched twist is 1 and dim A=3(1+φ²)=sqrt(dim ambient); the combined c is 8 with the stated lifts. SU(3)₂ would instead need the opposite Fibonacci orientation in the complement. This uses a supplied E8 decomposition; no result forces that complement from exchange dynamics or shows a physical vacuum selects it.

Six modes polarisation x three rail/OAM labels suffice to distinguish all four: compare |vacuum label> and |τ,0> in an equal two-mode state and measure the relative phase in the Y quadrature after T; repeat for |1,1>. The complementary probabilities for t=+/- are .7938926261/.2061073739, and for s=+/- are .9330127019/.0669872981. Common framing phase cancels. Computational populations and cosine-only fringes would miss both signs. This simulates modular gates, not actual anyon braiding. Replay category.js checked all 864 Verlinde coefficients to 5.3e-16, Gauss sums, and both quadratures for all variants.

Sources: Potts/Fibonacci factorization https://arxiv.org/pdf/1709.05560#page=11 ; WZW weights https://scoap3-prod-backend.s3.cern.ch/media/files/61742/10.1007/JHEP04%282021%29267_a.pdf#page=41 . Repository cross-check: analysis/PASS13086_ROUND.md and analysis/PASS13087_ROUND.md at 98eeca7e.
