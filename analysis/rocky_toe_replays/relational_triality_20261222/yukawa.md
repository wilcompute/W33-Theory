# Conventional SO(10) 45+54 matching: correlated thresholds obstruct the fixed supersymmetric comparator

Checked master f07b21f96 and cc788b0bb (Pass13096), plus actual data/toe_pass13095_unify.json in 2c35668cb: at μ=3×10^16 GeV, the same fitted flavor partners give running A=(47.5402081369316,30.90744474173924,30.119281475631592) for inverse unnormalized hypercharge, weak and color. Pass13095 uses two independent non-supersymmetric vector thresholds, omits scalar thresholds and quotes common inverse coupling 33.7131, M_X=1.35905×10^16 GeV, M_LQ=1.42620×10^15 GeV. The present test asks whether the **one fixed** canonical supersymmetric 45+54 comparator from the preceding pass can simply be grafted onto that input. It cannot. This does not exclude the free-vector fit as stated, a different 45+54 superpotential, or a consistent supersymmetric re-run of the gauge evolution and flavor spectrum.

## Full physical tree-level charged spectrum of the fixed comparator

Use the conventional [Babu–Barr 45+54 sector](https://arxiv.org/abs/hep-ph/9409285), W=(mA/2)Tr A²+(mS/2)Tr S²+(1/2)Tr A²S+(1/3)Tr S³ with a=1, s=8, mA=−8, mS=161/40 in common mass units. LR-preserving F/D-flat background A=diag(J,J,J,0,0), S=diag(8I6,−12I4). On the 99-dimensional complex chiral field space use orthonormal Frobenius basis for skew and symmetric traceless matrices. The canonical holomorphic Hessian differs from the F-map linearization in its skew-output sign due to trace pairing. Diagonalize the resulting real symmetric matrix; absolute eigenvalues are both higgsino and complex scalar masses in the uneaten chiral supermultiplets. D-terms do not split these physical chiral masses in the exact SUSY comparator. The 30 zero holomorphic positions are eaten into the massive vector multiplets; do not double count them. Their computed summed Dynkin-index vector is (34/3,6,5), independently agreeing with X=(26/3,6,4) plus LQ=(8/3,0,1).

| Mass / common unit | Complex dimension | (T_Y,T_2,T_3) |
|---:|---:|---:|
| 0.0498136629 | 8 | (0,0,3) |
| 0.0982028192 | 1 | (0,0,0) |
| 4.0732028192 | 1 | (0,0,0) |
| 10.025 | 24 | (26/3,6,4) |
| 19.975 | 9 | (6,6,0) |
| 20 | 6 | (2,2,0) |
| 20.025 | 12 | (16/3,0,5) |
| 20.0748136629 | 8 | (0,0,3) |

Dynkin rows are independent traces of squared normalized LR Cartan action on each mass eigenspace, computed by commutators on both field types; total uneaten (22,14,15). Notably, a color octet has mass about 403× below its octet partner. A single scalar GUT mass cannot reproduce this spectrum.

## One-loop logarithmic matching invariant

Use SUSY matching [Aulakh et al. threshold formula](https://doi.org/10.1016/j.nuclphysb.2014.03.003) and [explicit SO(10) chiral log convention](https://doi.org/10.1103/PhysRevD.104.035031). In a common SUSY logarithmic matching convention the chiral contribution has b=T and massive gauge multiplet b=−2T (vector plus eaten chiral). For UV inverse α_U and scale λ>0, A_low=(5/3,1,1)α_U + (Σ b log(μ/M))/(2π). The heavy total b=(−2/3,2,5). Canonical gauge masses are proportional to gλ√401 and 2gλ, and any common convention factor in both cancel below. Project with w=(3,−9,4). It annihilates canonical common coupling (5/3,1,1), the heavy total b, and the vector index sum (34/3,6,5); hence the projected value depends on neither λ, matching μ explicitly, α_U, nor the shared gauge factor g. It depends only on the computed unequal heavy masses. Numerical replay gives w·A_model=+1.30948964858, while the repository running at μ=3×10^16 gives w·A_input=−15.06925236233. The mismatch is −16.37874201091, so no choice of overall VEV scale or coupling fits the fixed comparator against these input data. The vector log alone contributes −[24 log(√401/2)]/(2π)≈−8.80; the physical chiral logs change even its sign in this projection.

This is a complete heavy 45+54 **sector** comparison under the stated tree spectrum and one-loop SUSY log convention, not a complete phenomenological model. To compare against realistic data, one must rerun with the actual light gauginos/higgsinos, sfermions or their soft thresholds and their flavor partners; supply the LR→SM sector; include physical splitting if SUSY is broken at GUT scale; and check finite scheme terms consistently. Extra sectors can repair the projected mismatch, but their projected thresholds must be explicit rather than hidden in two freely retuned vector masses. Dependence of the input running on μ is not annihilated; the exclusion here is at the given μ and spectrum.
