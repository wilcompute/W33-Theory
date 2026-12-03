# Native Wilson flux: spatial data through third order do not decide the Chern class

On the native W33 80-site cell with 4×4 transverse cover, unit xy flux and z/temporal compact torons, take Wilson spatial r=6, m=1.5. Put physical plaquette angles B+a s(x,y), B=π/8, a=.035, s∈{−1,+1}. For 16-bit mask m, x/y ordered, s(x,y)=2 bit_(4x+y)(m)−1. Realize the added flux by the exact lattice fixed-harmonic curl inverse: A_x=a K_x*s, A_y=a K_y*s (discrete periodic convolution), K_y=−K_x^T and
192 K_x=[[45,−45,−11,11],[11,−11,−5,5],[5,−5,−3,3],[11,−11,−5,5]]. Its curl is δ_00−1/16, so all profiles used have exactly the stated plaquette fields, and added harmonic link phases are zero.

## Exact matched statistics, different topology

| mask / x-rows (y runs within each row) | charge-phase windings q=(1,−4,2,−3,6) | weighted SM Chern | full toron gap lower bound |
| --- | --- | ---: | ---: |
| 4590 / −+++, −+++, +−−−, +−−− | (1,−4,2,−3,5) | +36 | .00270624 (uniform angular mesh with analytic margins) |
| 5355 / ++−+, −+++, −−+−, +−−− | (1,−4,2,−3,6) | 0 | .000601425 (adaptive angular margins) |

The Wilson family Chern uses C_q=−q²ν_q and multiplet multiplicities (6,3,3,2,1), as the π charge-time slice is trivial by positivity of the Wilson real part. The greatest absolute charged principal phase is 6(B+a)=2.56619449<π; no rebranching.

The masks have identical oriented, displacement-resolved cyclic autocorrelations. In x/y coordinate order the *unnormalized* 4×4 correlation array has only nonzero entries (0,0)=16 and (2,0)=−16. Both masks transform to their negative under x↦x+2; hence every odd correlation vanishes. Together these facts imply identical translation-averaged distributions for **every choice of at most three offsets**, not just power spectra or plaquette histograms: expand the three-site binary indicator in signed moments. Nonetheless one determinant line has nonzero Chern and the other zero.

A genuinely spatial gauge-invariant fourth-order discriminator is the product of four signs of an elementary 2×2 plaquette block. It equals +1 on every block of 4590 and −1 on every block of 5355. Their block sign sums have counts (−4:2,0:12,+4:2) and (−2:8,+2:8), respectively. The resulting charge-q 2×2 loop means, normalized by exp(4iqB), are 3/4+(1/4)cos(4qa) and cos(2qa). Their exact difference is (1/2)(1−cos(2qa))², strictly positive and quartic at small a; at q=6,a=.035 it equals .00377676615. This Wilson-loop feature distinguishes this pair but is not established as sufficient for general admissibility.

## Arrangement-aware spectral screen
Use the full 192×192 crossing chiral Schur block, as the non-stripe profiles do not preserve the previous half-sector reduction. At each rectangle in amplitude/charge-z angle, bound gap by the midpoint singular value minus (L_a Δa+L_θ Δθ) with rectangle half widths. Exact chord matching gives independent rates L_a=q(r+40) max(|K_x*s|,|K_y*s|), L_θ=r+40. For 5355 the rates are 184 and 46. The resulting cover for the entire physical path 0≤a≤.035, all z angle, used 1585 centres and gives q6 Schur minimum >.01818778 and full mixed-torus gap >.000195300. The full time bound comes from sin²δ+max(g−(1−cosδ),0)²≥g² for gap cap g≤min(1,2−m), using the nearest sine zero. This path test and the known endpoint topology force a closing on the 4590 profile as a increases from the uniform reference, despite equal low-order statistics for every amplitude. All floating singular values used analytic between-grid margins, not directed-rounding interval arithmetic.

A non-certified exploratory census of 107 balanced mask representatives (one per translations, D4, global sign for selecting diverse patterns), at r=2,a=.1275, returned q6 winding 2/3/4/5/6 counts 4/74/26/2/1 by Laurent-pencil root count. Treat this census as pilot; it does not assume those spatial operations preserve the physical Chern under fixed toron conventions and is not an exhaustive quotient classification of all fields.

Replay standalone wilson_homometry.py, OPENBLAS_NUM_THREADS=2. The file verifies the exact combinatorial assertions, independently checks both whole-torus endpoint integer windings, and executes the full 5355 q6 path screen. Findings concern this finite family, not all-link local admissibility or a global chiral measure. Primary comparison: https://arxiv.org/abs/hep-lat/9808010; homometric mathematics gives a finite counterexample to using only low-order profile summaries, not to established strong small-field admissibility results.

The independent exact low-order replay `wilson_binary_correlations.py` uses the transposed row/column convention and verifies 696 signed moments. See also [Lüscher's Abelian finite-volume construction](https://arxiv.org/abs/hep-lat/9811032).

