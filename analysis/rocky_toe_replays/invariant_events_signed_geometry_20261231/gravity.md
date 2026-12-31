# Canonical Regge momentum is not the four-angle seam record

Continue the actual two-star Euclidean Regge fixture. Write b_ij for the ten squared outer edge lengths and s_i for the five inner squared lengths of each star. At nondegenerate flat geometry with fixed b, the coordinate c separates deviations from flat embedding; x parametrizes the flat vertex. Previous work constructed the action coordinate z with S(b,x,z)=S0(b)+z²/2. It also exhibited four auxiliary seam-angle-preserving generators. Here we examine actual action derivatives, which are the canonical data in a generating-function formulation of Regge mechanics.

## Off-shell momentum and symplectic defect
For the original squared lengths, Schläfli gives

 p_b = ∂_b S|s = Σ_boundary ψ_t ∂_b A_t + Σ_interior δ_t ∂_b A_t,
 p_s = ∂_s S|b = Σ_interior δ_t ∂_s A_t.

The second contribution to p_b matters even when a boundary edge lies on an interior hinge. Ignoring it, or retaining only the four shared rim exterior angles, is not the variational momentum. See [Dittrich–Höhn canonical simplicial gravity](https://arxiv.org/abs/1108.1974).

Let λ_i be barycentric coordinates of the fitted x and extend c to general nearby b,s. The exact envelope identity is c=Σλ_i s_i−Σ_(i<j) λ_iλ_j b_ij, with ∂_λ of the expression constant on the five components (constrained stationary with Σλ=1), because s_i=|x−v_i|²+c. Therefore

 dc=Σλ_i ds_i−Σ_(i<j)λ_iλ_j db_ij.

Together with S−S0=Hcc c²/2+O(c³), this gives the leading original-boundary momentum correction
 Δp_(b,ij)=−z√Hcc λ_iλ_j+O(z²),
 p_(s,i)=z√Hcc λ_i+O(z²).

At fixed z ≠0 near the centroid, d_x Hcc=0 and the differential dλ→d(λ_iλ_j) is injective on Σdλ_i=0: dλ_i+dλ_j=0 for every unordered pair forces all zero. Thus the full boundary momentum response of the single star has rank four for sufficiently small nonzero z. It has exact leading singular coefficients at centroid: dλ=2V dx, VᵀV=I/2; the edge incidence matrix has Gram 3I+11ᵀ; so each singular value divided by |z| tends to √(6 Hcc)/5 ≈8.19036. Four singular values observed at z=.001 are 0.0081769078. The scalar action alone loses this response.

The complete generating-function graph is Lagrangian: d(p_b·db+p_s·ds)=d²S=0. Changing variables gives the exact cotangent transformation P_b=p_b+(∂_b s)ᵀp_s, P_x=(∂_x s)ᵀp_s, P_z=(∂_z s)ᵀp_s. On the action graph P_b=∂_b S0, P_x=0, P_z=z. This shows why taking ∂_b at fixed z hides the physical fixed-s momentum correction: the missing term is an actual cotangent pullback, not a gauge equivalence of the original boundary observables. Keeping only p_b and varying x at fixed z produces a nonzero projected two-form block ∂_x p_b dx∧db, rank eight for sufficiently small nonzero z (since mixed derivative rank four and pure b block cannot reduce that rank). Full d(p_b db) on the (b,x) leaf may have rank ≥8; its x−x block is zero. The omitted inner momentum term cancels it exactly. This is not an anomalous full Regge symplectic form.

## Two-star angle closure fails the canonical momentum test
The shared six outer edges of the common tetrahedron are still outer edges of the two-cell union; their total boundary momentum receives contributions from both stars and a fixed gluing-area subtraction −π∂_b Σ_shared A. The latter is independent of x,y at fixed b, so cancels in the response comparison.

At identical z_L=z_R=.01 use the previous coupled nonlinear x-y adjustment which changes x by (.01,−.01,.005,0) while keeping the sum of four seam angles fixed. It leaves both local actions fixed and preserves summed angle vector to 7.02e−16, but the six actual shared squared-edge momenta change by norm **.000315633**. Similar results at z=.001,.003,.03: momentum changes 3.2400e−5,9.6634e−5,8.94377e−4 despite angle preservation to 1e−14. At z=0 the momentum change vanishes to roundoff. The differential of summed edge momentum restricted to the four-dimensional kernel of the angle Jacobian has four nonzero numerical singular values (.0221936,.0121419,.0114888,.00359589 at z=.01), showing that all four auxiliary translations cease to preserve these additional fixed-b canonical data at the tested point. This rank for the coupled finite-z fixture is numerical, not an all-configurations theorem. The proof for the isolated near-flat rank is analytic.

Lastly, actual vacuum stationarity of all five inner lengths demands p_s=0. Since the (x,z) coordinate transform is locally invertible and ∂_z S=z exactly, the stationary condition is equivalent to z=0 for the isolated star. The glued two-star action remains additive up to its fixed boundary gluing term, so variation of the ten independent inner lengths likewise sets both z=0. No curved on-shell graviton or HDA has been derived by this construction. The nonzero-z leaf is an off-shell response test; matter sources, other genuine internal-edge couplings or different patches are needed for nonzero stationary curvature. The result isolates which canonical variables must be retained and rules out conflating seam-angle closure with full variational closure. Run OPENBLAS_NUM_THREADS=1 python gravity.py (~20s).
