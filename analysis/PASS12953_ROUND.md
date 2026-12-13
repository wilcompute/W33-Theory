# Pass 12953 — The parallel magnetic construction's rank-2 Yukawa gives only half the hierarchy; the H27 failure is robust; joint cross-track status written

Claude track. Script `analysis/toe_pass12953_round.py`. Data `data/toe_pass12953_round.json`. Test `tests/test_toe_pass12953.py`. Joint status: `analysis/CROSS_TRACK_JOINT_STATUS.md`.

## 0. Parallel commit 35192561d (read in full, §4–5)

- **The Higgs.** It must carry charge 2 and lives in a 12-dimensional lowest-Landau-level space.
- **The multiplication.** The map Sym² H⁰(L) → H⁰(L²) is an exact isometry (m†m = cI, c = 1.5527). So **the Yukawa is whatever symmetric matrix the Higgs-vev direction selects.**
- **The C₃ lift.** The actual geometric C₃ lift is diag(ω², 1, 1). Its invariant Higgs directions give a symmetric Yukawa on the generation block {1, 2}: rank ≤ 2, with the first family massless.
- **A W33 link.** A Payne/W33 intertwiner for the family Clifford group (order 216).
- **They read Pass 12951 accurately.**

## 1. Item 1: their geometric overlaps (replaces my abstract theta-function plan)

**Setup:** symmetric Yukawas with O(1) entries in the block {1, 2}, using independent Higgs directions for up and down, plus an ε-sized C₃-breaking first-family row and column. The test is all seven quark observables within 0.5 dex.

| ε | P(7) | median m_c/m_t | median \|V_cb\| |
|---|---|---|---|
| 0.003–0.3 | **0** | 0.43–0.46 (needs 0.0034) | 0.66–0.71 (needs 0.042) |
| with a supplied block hierarchy (ε₂^q on family 1) | **0.0034** (best: ε = 0.1, q = 3, ε₂ = 0.2) | — | — |

**Reading:**
- The rank-2 structure explains only the massless first family. The 2–3 hierarchy and the small V_cb must come from the Higgs-vev direction inside the 12-dimensional space.
- With that supplied by hand, P = 0.0034, still 60× below textbook FN (0.20).
- **The construction needs a Higgs potential that selects a hierarchical vev direction.**

## 1b. The general H27 texture, harder fit

**Setup:** 600 least-squares starts, half seeded with hierarchical vevs.

**Result:** the best maximum residual is **0.92 dex**. The residuals are [0.26, 0.03, **0.92**, 0.00, 0.50, −0.66, 0.31] for m_c/m_t, m_u/m_c, m_s/m_b, m_d/m_s, V_us, V_cb and V_ub.

**The Pass 12952 failure is robust.** Geometry (theta overlaps fixing a and b as functions of τ) can only restrict this family further, so it cannot repair it without Wilson lines that change the structure.

## 2. δ_CP

With O(1) random phases, δ_CP is approximately uniform for every texture. A δ_CP window rescales all lepton P equally, so the lepton ratios of Passes 12946 and 12948 are unchanged.

## 3. Finite SU(5) with a 45_H

None found in one literature search ([finite-unification reviews](https://arxiv.org/pdf/1101.2476) and [0810.0727](https://arxiv.org/pdf/0810.0727)). **The closure's only revival route remains open and unbuilt.**

## 4. Ledger flavour check

Nothing new. B′'s top partner passes |V_tb| and ΔT (Pass 12947), and A's heavy quarks mix negligibly. **A : B′ stays at 1.27.**

## 5. Joint cross-track status

`CROSS_TRACK_JOINT_STATUS.md` tabulates every test each track ran on the other's constructions, how the other track read each result, and what each should cite rather than re-derive.
