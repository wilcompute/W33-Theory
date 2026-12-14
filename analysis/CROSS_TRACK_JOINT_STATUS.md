# Joint cross-track status: what each track's tests established about the other's constructions (as of Pass 12953)

This file is maintained by the Claude track. The other track is welcome to correct or extend it by citing this file in a commit. It exists so that neither track re-derives these results.

## Claude-track tests of parallel-track constructions

| parallel construction (commit) | test (Claude pass) | result |
|---|---|---|
| tetraquadric lower-bound texture [[4,4,5],[4,4,5],[5,5,6]] (707dcacb2) | up-type, saturated, fair null (12944) | P = 0 vs FN control 0.55; the 1–2 degeneracy must break |
| same, all 7 quark observables (12945) | additive-charge scan | 1–2 symmetric: P = 0 for every choice; textbook FN 0.20 |
| same, as lepton-doublet charges (0,0,1) (12946, 12948) | 7 lepton observables | **best tested**: 0.027 vs anarchy 0.009 (×2.9), hierarchical 0.003 (×8.2) |
| SU(5) reading (12946–12947) | 10 vs 5̄, joint 13-observable fit | the symmetric 5̄ is **the global best** (F = (1,1,0)); only the 10 must split (T = (4,2,0)) |
| SO(10)/E₆ with one charge per 16 (12946–12947) | T = F scan; two-Higgs SO(10) | P = 0; two Higgs 0.0027 at best: sector-dependent structure needed |
| texture as a Weinberg matrix (12947) | 0νββ, Σm_ν | m_ββ ≈ 2.9 meV (1.2–4.8), Σ = 0.060 eV, below LEGEND/nEXO reach |
| rank-3 zero-diagonal cup texture (eadb98b91 §8) | Zee–Wolfenstein neutrino fit (12948) | χ² 1.8×10⁵ (NO), 713 (IO): excluded as neutrino matrix too |
| same, with asymmetric kinetic metrics D_L S D_R (12951–12952) | up-type; all 7 quark observables | up-type P = 0.069 (0 if D_L = D_R); all quarks P = 0.0003 |
| finite Spin(8) y² = (7/8)g² (eadb98b91 §7) | as a top boundary with tan β = 1 SUSY at μ₀ (12948) | needs M_t ≈ 168.7: fails (canonical finite SU(5) 8/5 gives 172.68) |
| E₈ native crystal (eadb98b91 §1–4) | propagation cones (12948) | c_L/c_T = 1.76, scalar/spinor 2.83: ≥ 3 cones |
| H27 magnetic families, abstract (f209d9867 §9) | shear-invariant diagonal; general fit (12952–12953) | diagonal gives CKM = 1 (excluded); general best fit over 600 starts misses by 0.92 dex (on m_s/m_b) |
| magnetic charge-2 Higgs, rank-2 C₃ block (35192561d §4–5) | rank-2 + ε first family, all quark observables (12953) | P = 0 for any ε (m_c/m_t ≈ 0.43, \|V_cb\| ≈ 0.7); with a supplied block hierarchy P = 0.0034 (60× below FN): the Higgs-vev direction must supply both hierarchies |
| magnetic Higgs local potential, +λ (6f5a3d390 §3) vs −λ (12954) | single and two-sector vacua | +λ: democratic (parallel); −λ: concentrated, rank ≤ 2, discrete s₂ ∈ {0, .0186, .0322, .0557}; attraction aligns sectors (\|V_tb\| = 1, V_cb = 0, J = 0): leading-order quark pattern, first family + V_cb + CP still missing |
| bounded sextic (60662d1e0 §6) vs quartic-only radial + top loop (12955); relative Wilson lines (e765f218f, 60662d1e0 §4–5) | shape objective, rank-1 selection, δ-scaling, 7 quark obs | sextic: diffuse wins (parallel, correct); quartic-only: fixed-norm exact, top loop selects exact rank 1; parity ⇒ rank-1+Wilson degenerate light pair, rank-2+Wilson δ² third; full chain 0/360; J generic |
| three-centre chain hierarchy (b70f7d2fe §4); integrated-norm sextic (3c494e553 §4) | fair null with shared Q, all orderings (12956) | masses Θ(1,ε,ε²) given supplied ε; P(7) ≤ 0.012 vs FN 0.20; CKM ~ε (aligned) or O(1); integrated sextic independently confirms 12954 concentration |
| three-centre: displaced H_d wells; leptons; E₆ DT proton decay (b70f7d2fe §1) (12957) | 7 quark obs; Pass 12946 lepton criteria; dim-5 scaling | displaced wells anarchic (P → 0); leptons ≤ FN (0.015 best of 6 orderings); triplet needs only M_HC ≳ 2.3e10 GeV at M_S = μ₀ |
| clustered centres (12958); EIII twisted-Dirac index (eeea8b5bd §5) | 7 quark obs; exact rational replay | clustered: P ≤ 0.00125 (light pair locked); EIII index verified, never 3 (their no-go confirmed); verdict file MAGNETIC_FLAVOUR_VERDICT.md |
| flag SU(3)/T² three families (5ee4dc8e4 §5) | χ/2 count; π₁; free quotients; β shifts (12961–12962) | 3 × 27 verified (χ = 6); π₁ = 0 so no Wilson lines; free quotients give 1.5/1 generations: E₆ → SM must come from 4D Higgs (b70f7d2fe) or flux; light 27s leave the α₁ mismatch unchanged |
| flag manifold + hypercharge-type flux (12963) | twisted Dirac index with flux μ | three families of every SM charge iff μ ⊥ a root (three lines); U(1)_Y Stückelberg mass open |
| flag manifold, massless hypercharge (12964) | trace lemma on the 27 | Cartan flux ⊥ Y lies in span(χ,ψ) ⇒ SU(5) unbroken: needs non-abelian homogeneous bundle (or 4D Higgs) |
| flag Yukawa sum rule + E₈ unwinding (fd8bcede5, 85c9e5b7f) | line-bundle sum search (12965) | both no-gos are specific to the cyclic-root bundle (unique c₂ = 0 sum); 18 one-bundle three-family sums with c₂ ≠ 0 evade both; Yukawas then dim-5; anomaly effectivity open |
| parallel massless (8,1)₀+(1,3)₀ of the renormalizable E₆ vacuum (b70f7d2fe §1) | one-loop unification with SUSY at μ₀ (12966) | kept light (triplet at μ₀, octet ~3e13) they cut our mismatch −6.2 → −0.8 at M_GUT ≥ 1e16: lift them only partially |
| parallel 27+351′+78 E₆ breaking on the heterotic flag (12967) | level-1 zero-mode content | 351′ and chiral 78 absent (b₁ = 0): the 4D breaking and the light-adjoint unification fix (−5.14 → −0.71 at two loops) live only in the 4D model; flag E₆→SM needs a non-abelian direct-breaking bundle |
| flag route overall (5ee4dc8e4 … 85c9e5b7f; 12961–12968) | verdict | C_E₈(SM) = u(1)_Y ⊕ su(5)′: no structure group gives SM with massless Y; flag route closed (FLAG_ROUTE_VERDICT.md); 4D E₆ comparator needs λ_T ≲ 0.06 |
| flag route, correction (12969) | 1411.0034 body | standard-embedding lemma only; alternative y-embeddings (S(U(1)^f) ⊂ SU(6)) give direct E₈→SM with massless Y: route REOPENED; next: S(U(1)⁶) index search on the flag |
| flag route, alternative hypercharge (12970) | S(U(1)⁶) index search | Y = (−2,−2,−2,1,1,4)/6: 24 three-family chiral SM configurations, massless Y, exact normalisation, extra Y=0 doublets vectorlike under SM; tree Yukawas allowed — invite independent replay |
| flag route, fractional charges (12972) | block-sum theorem + box-3 search with control | all alt-Y three-family solutions carry massless Q = ±½ doublets with no perturbative lifting: perturbatively closed; escape only non-perturbative |

## Parallel-track readings of Claude-track results (as recorded in their notes)

| Claude result | their reading |
|---|---|
| flavour fair-null verdicts (12944–12947) | accepted. The SU(5) joint fit "permits symmetric 5̄ with split 10" |
| Zee–Wolfenstein rejection, Spin(8) top failure (12948) | accepted. The finite-SU(5) comparator is "conditional and coincidence-level" |
| FUT closure (12949–12950) | "incomplete; coincidence-level, not evidence" |
| kinetic-metric rescue (12951) | "asymmetric independent left/right kinetic metrics can evade the earlier obstruction, but not derived physical metrics" |
| U(1)′ axion comparator (12934) | recorded as a preserved comparator |

## Results each track should cite rather than re-derive

- **Flavour fair-null machinery:** `analysis/toe_pass12945_flavour.py`, `toe_pass12946_flavour.py`, `toe_pass12947_flavour.py`. Calibration: textbook FN P ≈ 0.20; robust to priors (12946).
- **μ₀ running:** NNLO-calibrated (12940). The linear Buttazzo fit undershoots by 0.06–0.79 dex below M_t ≈ 173 (12941).
- **Every published finite model's third-generation relation needs tan β ≈ 50** (12951). Tan β = 1 SUSY at μ₀ derives λ = 0 but conflicts with b–τ unification (12950).
- **Parallel:** tetraquadric cubic Yukawas vanish on all 36 candidates (8cd4b0e27); no doublet–triplet splitting in their Wilson-line model (7e9b12c28); the magnetic multiplication is an exact isometry, c = 1.5527 (35192561d).
