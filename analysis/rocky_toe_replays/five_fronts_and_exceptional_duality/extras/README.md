# Two independent extensions of the incoming parallel report

Context: [native regulator bridge](https://github.com/wilcompute/W33-Theory/blob/b8a90ca143ea23c9b46c1abd4f7e637306ed3f7f/analysis/TOE_20261205_NATIVE_REGULATOR_BRIDGE.md). Replay with `python3 replay.py`, and optionally `python3 characters.py` (NumPy).

## The two 146-sector doubles actually are braided equivalent

The parallel work proved the group nonisomorphism and counted 146 sectors for both. The structural reason they match is stronger than a table comparison. Set A = F2^4 / <1111>, with the coordinate action of K = S4. The completion group G = A ⋊ K is a **split** extension. Its Weyl counterpart is W(D4) = A* ⋊ K, since the coordinate pairing identifies A* with the even-weight subspace of F2^4, equivariantly. The underlying groups are genuinely different, but exchanging the abelian normal group with its dual is a categorical Morita equivalence for these split products.

Explicit proof: in Vec_(A ⋊ K) use the algebra object R = ⊕_(a∈A) a. An R-bimodule simple is indexed by (χ,k), for χ in A*, k in K. Its basis vectors |a> in grade (a,k) carry left translation by b and right action of c given by χ(kc)|a+kc>. To see completeness, left A translates freely across the grades of each supported coset; choose the fiber at (0,k). Commuting left and right actions induce a usual A-representation on that fiber, so simplicity forces one character. The relative tensor product has the map

    |a>_(χ,k) ⊗ |b>_(ψ,l)  ↦  χ(kb) |a+kb>_(χ(k·ψ),kl),
    (k·ψ)(c)=ψ(k⁻¹c).

This is balanced over R and intertwines the two exterior actions. On three factors the two composites agree by multiplying the same character factors, so there is no residual associator twist. Thus the dual category is Vec_(A* ⋊ K) with trivial associator. Equivalent Drinfeld centers follow by [categorical Morita equivalence](https://arxiv.org/abs/math/0605530). In the canonical unitary ribbon structures, this gives equality of fusion and braiding with appropriate relabeling, not equivalence of the flux/charge labels or of microscopic dynamics. The claim is for **untwisted** doubles; arbitrary 3-cocycles and the proposed completion-selecting transition are not addressed.

Independent exact check: for each flux representative g, the number of centralizer irreducibles with spin satisfying spin^n=1 is the number of conjugacy classes of C_G(g)/<g^n>, since g is central in its centralizer. The exact counts for spin orders 1,2,3,4,6 are 82,42,6,14,2 in both groups. A separate floating-point central-class diagonalization, using integer dimensions and root-of-unity checks, reproduces the identical histogram of (quantum dimension, individual spin). The braided conclusion follows from the exact bimodule proof, not those histograms.

## Non-power-law central bonds still cannot reach w near −1

Take a positive affine energy density from independently stretched central bonds, with conserved cell density a^−3. At a given isotropic scale define A and B as the log-length first and second derivatives of the total bond energy divided by the energy: if E(a)=Σ_i E_i(aℓ_i), A=(dE/dln a)/E and B=(d²E/d(ln a)²)/E. Different shells may have different analytic/non-power bond laws. Assume the affine quadratic elasticity tensor is isotropic. The isotropic shear expression can be calculated by rotationally averaging the directions of each shell, since such averaging does not alter an already isotropic response.

For tracefree h and metric exp(h), δlnℓ=(n h n)/2+[n h² n−(n h n)²]/4+O(h³). The isotropic trace identities give δρ/ρ=(B+3A) tr(h²)/60. Conservation and dA/dln a=B−A² give w=−A/3 and c_a²=−A/3+(B−A²)/[3(3−A)]. Using the [linear isotropic elastic equations](https://arxiv.org/abs/astro-ph/0703744),

    c_T²=(B+3A)/[5(3−A)]
    c_L²=(3B−A)/[5(3−A)].

Assume positive inertial density ρ+p, so A<3. Positive c_L² requires B>A/3; subluminal c_T² requires B≤15−8A. Consequently A<9/5, i.e. **w>−3/5**, pointwise for any stable affine isotropic independent central-bond law under those hypotheses. Allowing marginal c_L²=0 replaces strict by weak inequalities. This rules out using curvature of the same affine bond potential to reach w≈−1. Positive mixtures of powers are more restrictive: Jensen B≥A², recovering A≤√31−4. The stronger negative result is not an obstruction for non-affine relaxations, many-body interactions, separate vacuum terms not modeled as bonds, or anisotropic media.

One strict control beats the old power-law bound: at the reference size, choose E=e^(1.75 y−1.13125 y²), y=ln(ℓ/ℓ₀). Then A=1.75, B=.8, w=−.583333, c_T²=.968 and c_L²=.104. The weighted FCC/axial deformation replay verifies the quadratic coefficient to within 3e−9 in its finest check. It is a local-in-scale response example, not a viable cosmology.
