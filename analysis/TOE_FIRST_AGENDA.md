# TOE-first agenda (2026-12-09, Pass 12811)

This note starts from what a theory of everything (TOE) must deliver, not from W33. W33 then appears only where it fits a TOE-level structure that is already established.

## Requirements ledger

| Requirement | Status in this programme | TOE-first reading |
|---|---|---|
| Gauge couplings | α = 1/(2πS) for finite links; 40/27/26 conjecture | **Couplings are inverse current-algebra levels** (spin-S link = top integrable rep of SU(2)_{2S}; α⁻¹ = πk). This is the same rule as the heterotic string's k_a α_a = α_str. |
| Hypercharge normalisation | S = 40, q0 = 1/2 | Only S·q0² = 10 is measured, so α_Y⁻¹ = 20π. This is equivalent to **k_Y ≈ 4/3** at α₂ = α₃ (computed 1.338; Cho–Hagiwara hep-ph/9709279 found 1.33–1.35). It is a known number, not a W33-specific prediction. |
| Unification scale | μ* ≈ 10^16 GeV | At k₂ = k₃ = 1 the Kaplunovsky scale lies 0.98 dex above the α₂ = α₃ point. String thresholds must close that gap. Integer self-consistency without thresholds needs (k₂, k₃) ≈ (21, 22), which is unnatural. |
| Three generations | S3 family symmetry from W33 lines | Orbifold: W33 seen from p is PG(3,3) = AG(3,3) ∪ PG(2,3). This matches the 27 fixed points of T⁶/Z3 plus their 13 directions. Lines missing p are affine fixed-point triples. With two Wilson lines a triple carries three families (Kim hep-ph/0305002). AGL(1,3) = S3. N_gen = 3 = the order of the twist. |
| Yukawa structure | Koide circulant, quark phases | The space-group selection rule "f1 + f2 + f3 = 0" is the same as collinearity in AG(n,3) (verified on all 2925 triples). Translations along a line give circulants. Untwisted E8-bracket Yukawas (ε_ijk) are antisymmetric, give the eigenvalue pattern (0, ±v) and are excluded (Kim hep-ph/0308160). So families must come from the twisted sector. |
| Chirality | not addressed | It must come from topology: the CY/orbifold index, or a lattice QCA index (parallel note: Jones–Lim Fibonacci index). E8's (27,3) + (27̄,3̄) is vectorlike on its own. |
| Gravity | tensor-block scale ~2e17 GeV | The heterotic M_s ≈ 2.8e17 GeV (g ≈ 0.52) is the same ballpark: independent agreement on the scale where gravity joins. |
| Λ, hierarchy | hilltop DE fit; no hierarchy mechanism | Open. |

## What the parallel commits changed

- **Hypercharge audit** (96c5046f1, 6af276d25):
  - Y + t/3 is anomalous if gauged on its own.
  - A period-2 hypercharge circle mixes in α₃.
  - The paper now states only S·q0² = 10, with two equivalent carriers: S = 40 with q0 = 1/2, or S = 10 with q0 = 1 (the e^c hop).
- **E8 gluing** (c4867ce62): 248 = 78 + 8 + (27,3) + (27̄,3̄). The SU(3) commutant acts as a family group, which supports the orbifold/CY reading in which three families sit in a triplet structure.
- **Fibonacci/ADE QCA**: the index (chirality as transport) is the right language for the chirality requirement.

## Null result

The species bound Λ_sp = M_Pl/√N with N = link Hilbert dimensions (81, 7714, 1.7e9) does not reproduce μ*: it would need N ≈ 10^5.

## Scripts

- `analysis/explore_pass12811_kacmoody.py` → `data/explore_pass12811_kacmoody.json`
- `analysis/explore_pass12811_orbifold.py` → `data/explore_pass12811_orbifold.json`
- `tests/test_toe_pass12811.py`

## Next TOE-first attacks

1. Build an explicit heterotic Z3 orbifold with two Wilson lines and a non-standard hypercharge embedding with k_Y = 4/3. Check its massless spectrum (lattice search over E8×E8 shift vectors).
2. String threshold Δ needed for the 0.98 dex gap: compute it from the Dixon–Kaplunovsky–Louis formula for the Z3 orbifold moduli.
3. Δ(54) flavour: fit charged-lepton and quark masses using fixed-point instanton suppression e^{−cA}. Test whether the Koide phase 2/9 arises from triangle areas.

## Pass 12812 lattice checkpoint

Pass 12812 starts attack 1 by constructing the 240 E8 roots exactly and
enumerating order-three shifts.  Shift
`(0,0,0,0,0,1,1,2)/3` leaves 78 roots split into components of 72 and 6,
giving an exact E6×A2 root commutant.  There are 1,120 such shifts.
The Wilson pair search already yields explicit phase constraints leaving
24 residual roots, but these candidates remain phase-only certificates:
massless spectra, hypercharge, chirality and kY are still open.

## Pass 12813 exhaustive pair checkpoint

Pass 12813 enumerates all 896,260 unique rank-two Z3 subspaces of the
F3^8 Wilson vector space for the same E6×A2 base shift.  Individual
Wilson vectors give residual histograms from 10 to 78 roots, while
rank-two subspaces give residual histograms from 0 to 42 roots.  Exactly
20,160 pairs fix no residual roots and 725 leave 24 roots.  These counts
remain root-phase evidence only; massless spectra and chiral indices are
not inferred.

## Correction absorbed (Pass 12812-Q43, after parallel commit 5fa0024c8)

The E6 trinification graph is **Q(4,3)**, the point–line dual of W(3,3). Both are SRG(40,12,2,4), but their non-collinear triples have different common-neighbour counts: 0/2 for Q(4,3), 1/4 for W(3,3). Trinifications are therefore W(3,3) *lines*. Verified directly on E6 roots (`explore_pass12812_q43.py`):

- The 27 trinifications opposite the vacuum p form AG(3,3) in su(2)³ coordinates.
- The 36 lines missing p are the **full parallel classes** of the 4 directions (1,±1,±1). These are the null points of the conic x²+y²+z² = 0, and each line through p is one of these directions.
- The colour plane is p^⊥/p ≅ PG(2,3), the plane at infinity of AG(3,3). Its incidence spectrum is unchanged (±4, ±√3).

This version fits the orbifold reading *better* than W(3,3) did, where only 3 of the 9 lines per direction occur. A two-Wilson-line configuration (kernel direction d) partitions the 27 fixed points into 9 triples, and these are exactly the lines meeting a line through the vacuum. The paper has been corrected accordingly.

Spin-1/2 GFMC at L = 14 is still photon-like: g² = 4.5 ± 0.4 at the smallest q, about 3.6 at intermediate q; the law gives 4.0.
