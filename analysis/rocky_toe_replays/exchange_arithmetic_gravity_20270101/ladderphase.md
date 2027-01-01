# Exact finite carrier family-ladder phase boundaries and vanishing energy gap

Parallel [Pass13180](https://github.com/wilcompute/W33-Theory/commit/9b6915e03d7705ff8d74440756b97f82862c0958) replaced the earlier family triple cost by a one-body depth price. It gave the thermodynamic two-family window 2/3 < x=de/eta < 2 and numerical finite scans. Pass13181 derived the exchange contribution from the actual E6 two-carrier operator. We now solve the supplied ladder exactly for *every* finite N, including degeneracy and gap obstruction. This is a spectral result under the already stated entangled bosonic family law and the attainability of the nonmerging branch, not a derivation of its coefficients or physical family counts.

For sorted Young partition n_0≥n_1≥n_2≥0, sum N, the minimum depth in the family representation is the highest weight with the largest occupation at depth zero. Its energy divided by eta, after multiplication by N(N−1) and omission of a common constant, is

    F(n) = Σ_i n_i² + b Σ_i i n_i,   b=(N−1)x−2.

If b<0 transfer from a too-large row to a too-small row while respecting sortedness: this reduces squares and increases depth. Thus the balanced three-row partition is the minimizer (for b=0 same). For b>0 the minimization is exactly the selection of the N smallest elements in three arithmetic lists

    1+bi, 3+bi, 5+bi, ...  (i=0,1,2).

Marginal costs within each list increase, so selected positions form an initial interval; and a minimizer has sorted occupancy (otherwise swapping inverted occupations strictly reduces the linear part). Ties at the last marginal cost give the entire degenerate set. This solves the entangled-copy optimum without a Kronecker census, using at most O(N log N) elementary operations, versus O(N²) partitions.

## Exact thresholds

For positive b the first marginal cost of family 2 is 1+2b. Count smaller entries in the first two lists: ceil(b)+ceil(b/2). Count smaller-or-equal: floor(b)+floor(b/2)+2. Thus all optimal partitions exclude family 2 iff the strict count is at least N; some exclude it iff the nonstrict count is at least N. The lower boundary b_c is the first integer b with floor(b)+floor(b/2)+2≥N, and there is a tie at the boundary. This is a closed integer formula; b_c/N→2/3.

Likewise the first marginal cost of family 1 equals the last marginal for a single-family configuration at b=2N−2. Above it the single-family shape is the unique minimizing partition. Thus the finite-N upper price is x=2N/(N−1), rather than exactly 2. The thermodynamic window follows with no fitted constant.

## Gap

Throughout a two-row interior with both nearest occupancy transfers available (n_0−n_1≥2, n_1≥1), the two possible one-carrier moves give nonnegative F differences whose sum is exactly 4. The minimum *positive* of the two differences is at most 4 even in the presence of a tie. Both shifted family shapes are attainable on the same nonmerging branch by a fully symmetric left factor and matching right/family Specht labels, as in the preceding heightgap result.

    ΔE ≤ 4 eta/[N(N−1)].

Consequently the family ladder does not repair the spectral-gap obstruction of the old all-copy survival cost: even when the averaged Hamiltonian is multiplied by N for extensive total energy, its positive gap necessarily closes no slower than O(1/N) in the interior. It may be smaller or vanish due to other competing modes. Rational x of fixed denominator yields exact rational family shape increments, not a continuum stability guarantee.

The verifier compares all minimizing partitions against direct Fraction enumeration for 59 sizes and 54 prices each, and tests both thresholds. Larger sizes up to 10,000 use the exact marginal rule, not enumerating the full many-boson Hilbert space. Neither the physical origin of the depth price nor the protected subcode of the favored manifold is implied by this family-energy analysis.
