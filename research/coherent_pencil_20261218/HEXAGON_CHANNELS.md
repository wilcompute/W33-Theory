# Four hexagons, a triplet harmonic and an orientation test

20 December 2026. Extends [Rulings and flavour](RULINGS_AND_FLAVOUR.md). Compare the gauge cubic and rank limitations of [Pass 13020](../../analysis/PASS13020_ROUND.md) and the [matched wall](MATCHED_WALL.md). Results below concern a chosen orbit, basis and interaction rule.

## The central channel

[ruling_distance.py](ruling_distance.py) reconstructs smooth representative 1 from ruling_orbits.json. The 48 signed configurations above the 24 tetrahedral matrices M_i have two lifts per label, each carrying three real 8 by 8 matrices. For labels i,j sum the squared Frobenius inner products over all four lift pairs and all nine pairs of triplet components. Divide by 64 to obtain R. This removes component sign and ordering dependence. The distance script reports the unscaled integers.

[shell_selector.py](shell_selector.py) finds scores 0,1,2,4,6,8 with counts 7,8,4,2,2,1 per row. R is invariant under simultaneous right multiplication. The indicator A of score 4 is four disjoint hexagons. Summing its translates by left multiplication gives exactly

    Σ_g L_g A L_g⁻¹ = 8 C,     C = sum of all six transpositions in the regular action.

This is an entrywise identity. Each vertex has two neighbors in A. Conjugation spreads these over six transpositions with multiplicity 24·2/6. Since transpositions generate S4, the averaged graph is connected. The class sum acts by six times the transposition character divided by irrep dimension. Consequently 6I−C has spectrum 0,4,6,8,12 with multiplicities 1,9,4,9,1. Minimizing graph energy orthogonally to constants gives precisely the nine matrix elements of the standard triplet T, or three copies of T. Their C eigenvalue is 2.

This supplies a variational reason to examine C−2I. Choosing the score-4 interaction, averaging and pinning the mass to this harmonic remain assumptions. Score 6 is closer by overlap. The construction does not establish three observed generations.

## What survives before averaging

The identity row gives H=Σ R_ej M_j and J=Σ R_ej det(M_j) M_j.

    H = [[3,4,−3],[4,20,−4],[−3,−4,3]],    J = (1,2,1)ᵀ(1,2,1).

Their spectra are (0,4,22) and (0,0,6). The unaveraged operator thus resolves multiplicity. [shell_flavour.py](shell_flavour.py) finds that the six individual shell blocks span a five-dimensional subspace of symmetric matrices. Its Frobenius normal is [[−10,−1,6],[−1,4,3],[6,3,6]]. In the marked contrast basis the minimum relative residual for diagonal S over permutations and 20 saved Pass 13014 charged solutions is 0.254842. The best charged solution's arrow is at least 14.01 degrees from a single shell commutator even allowing signs and permutations. Two-step anticommutators span all six symmetric directions and commutators span all three skew directions. Free coefficients at that order remove the obstruction and also remove the texture constraint.

## Two different cubic contractions

[cubic_channels.py](cubic_channels.py) checks each component of the regular sums:

    Σ M_ia M_jb = 8 δij δab
    Σ M_ia M_jb M_kc = 4 |εijk| |εabc|
    Σ det(M) M_ia M_jb M_kc = 4 εijk εabc.

The four allowed sign patterns have product +1, so the cubic survives only for distinct rows and columns. The determinant contributes permutation parity. Equivalently one of the three factors is axial. The paired tensor is symmetric under interchange of complete slots. Using the antisymmetric factor in the Yang–Mills cubic of Pass 13020 would still require a gauge embedding and an explicit contraction on the other index.

Fixing the third slot to I gives X ↦ tr(X)I−Xᵀ, with singular values 2 once and 1 eight times. For diagonal D the determinant is −2(det D)³. The ranks at diagonal entries (1,0,0), (1,1,0), (1,1,1) are 4,6,9. This full nine-state rank does not resolve the single-Higgs three-state rank obstruction.

## A fixed charged-sector comparison

[shell_neutrino.py](shell_neutrino.py) runs the Pass 13015 fitter with 16 starts per form and four fixed charged solutions at scale 3×10¹⁶, xu=0.55, uni=1. Entries are neutrino χ² alone. The last three columns use the pre-existing forms.

| branch | charged χ² | H/20 | J/4 | d_same | d_opposite | vv |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 3.374 | 480.148 | 282.600 | 16.189 | 0.119 | 897.677 |
| 1 | 2.526 | 284.205 | 279.127 | 0.310 | 19.474 | 830.421 |
| 2 | 3.390 | 0.148 | 467.093 | 18.492 | 0.056 | 882.435 |
| 3 | 2.536 | 528.112 | 3.664 | 9.961 | 0.036 | 920.439 |

[locked_neutrino.py](locked_neutrino.py) independently reconstructs branch 2 from the saved charged data. With U the charged eigenbasis including the column rescaling, use

    B = μI + sS + tH/20
    Mν ∝ Uᵀ [ B⁻¹/2 + (4S/3 + 2B)⁻¹ ] U.

The unconstrained fit gives s≈−0.003672 and t≈−0.003770, χ²≈0.148. Setting s=t leaves two parameters for three mixing angles and the square root of the splitting ratio. The resulting χ² is 2.276 with sin² angles (12,13,23) = (0.286308,0.022433,0.485092) and ratio 0.172068. Setting Δm²31=0.002513 eV² gives normal-ordering masses of magnitude (3.64,9.36,50.26) meV, sum 63.26 meV and effective Majorana mass 6.29 meV in this real model.

[neutrino_null.py](neutrino_null.py) conjugates H by 512 Gaussian QR orthogonal frames with positive-diagonal QR convention. Each tensor is divided by its maximum absolute entry. With the same 16 starting points and 55 damped iterations per tensor, one control beats the original, reaching χ²≈0.369. The server median is about 471. This measures performance under a finite optimization budget. It gives no global minimum certificate. The branch and equality were chosen after fitting, equality depends on normalization, several existing textures fit better, and no CP phase was fitted. The control conditions on all these choices. Its count is not a discovery significance or a blind prediction.

Run from this directory with NumPy and SciPy. Run ruling_distance and shell_selector first. Redirect each script's stdout to its matching JSON except shell_neutrino.py which writes its own. Use the existing repository data and analysis directories.
