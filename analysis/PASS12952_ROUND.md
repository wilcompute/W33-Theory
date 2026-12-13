# Pass 12952 — Only finite SU(5) among tan β = 1 UV principles; kinetic rescue works for all quarks only rarely; the parallel H27 magnetic-family texture fails quark mixing

Claude track. Script `analysis/toe_pass12952_round.py`. Data `data/toe_pass12952_round.json`. Test `tests/test_toe_pass12952.py`. Cross-track addendum 5 in `analysis/CROSS_TRACK_12945_FLAVOUR_TEXTURE.md`.

## 0. Parallel commits

**f209d9867** (no newer parallel commit):
- §9 introduces **magnetic H27 families**: flux 3 gives three generations, with Yukawa Y_ii = a h_i, Y_ij = b h_k, and a shear-invariant reduction Y = a·diag(h_i).
- The other sections are a D5 Casimir, chiral walks and temporal constraints, with no overlap.
- They acknowledged Pass 12949's verdict.

## 1. UV principles that favour tan β = 1, as closure relations

| principle | c = y_t/g | predicted M_t |
|---|---|---|
| finite SU(5) | 1.265 | **172.68** |
| N = 2 (Higgs as hypermultiplet partner, y = √2 g) | 1.414 | 174.12 (+6σ) |
| gauge–Higgs unification (y ~ g) | 1.0 | none (needs M_t below the stability boundary) |

**Reading:** the natural tan β = 1 principles do not reproduce the top mass. Only finite SU(5) does, and it fails b–τ (Passes 12950–12951). **The new open question of Pass 12951 has no answer among these standard principles.**

## 2. Kinetic rescue with down quarks and CKM

**Setup:** shared quark-doublet normalisation D_Q, Y_u = D_Q·S·D_u (parallel signs), Y_d = D_Q·S′·D_d (zero diagonal, random signs), ε = 0.2, powers in {0..5}, 200,000 samples.

**Results:**
- up-type alone: **P = 0.068**;
- **all seven quark observables: P = 0.0003** (example Q = (1,5,3), u = (5,3,1), d = (4,3,3)).

**Reading:** possible but rare, about 600× below textbook Froggatt–Nielsen's 0.20.

## 3. Coincidence accounting

That c = 1.265 lands exactly in the tan β = 1 corner is the same coincidence as the top hit, not a second one. The look-elsewhere P ≈ 0.024–0.05 (Passes 12948–12949) already counts it.

## 4. Freeing b–τ with a 45_H

A 5_H : 45_H mixture with the Georgi–Jarlskog Clebsch −3 gives y_b/y_τ = (x + y)/(x − 3y). **y/x = 0.093** gives the required 0.71. That leaves minimal finite SU(5), and whether a finite model with a 45_H keeps g_t² = (8/5)g² is not checked.

## 5. The closure is paused

It is recorded as a coincidence-level top hit (172.68 ± 0.30 GeV) attached to a model whose bottom sector fails, and whose tan β = 1 requirement conflicts with finite third-generation relations. **No further passes are planned on it unless a UV principle answering the Pass 12951 question appears.**

## 6. Test of the parallel H27 magnetic-family texture

**Shear-invariant version.** Y = a·diag(h_i) in both sectors is diagonal in the same basis, so **CKM = 1 and |V_us| = 0. Excluded analytically.**

**General version.** Y_ii = a h_i, Y_ij = b h_k, with a, b complex and hierarchical complex vevs, 18 real parameters. Least squares over 150 starts gives a **best maximum residual of 0.96 dex** on the seven quark observables. It is too rigid, because the vevs enter both diagonal and off-diagonal entries. This is best-found, not proved.

**Prior art:** Δ(27) flavour from magnetised extra dimensions ([1211.4317](https://arxiv.org/pdf/1211.4317), [0812.3534](https://www.arxiv.org/pdf/0812.3534)); quark fits on magnetised orbifolds and the m_u/m_t problem ([1605.00140](https://arxiv.org/pdf/1605.00140)).
