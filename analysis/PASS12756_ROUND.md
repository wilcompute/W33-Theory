# Pass 12756 (Claude track): Page curves in qutrit codes, a geometric two-ring {5,4} code, the HL-LHC dated statement, W33 coordination request, qutrit-holography note

- **Script:** `analysis/explore_pass12756_round.py` → `data/explore_pass12756_round.json`.
- **Tests:** `tests/test_toe_pass12756.py` (3 pass).
- **New files:**
  - `analysis/COORDINATION_REQUEST_W33_portals.md`;
  - `analysis/NOTE_DRAFT_qutrit_holography.md`.

## 1. Page curves
Boundary qutrits are emitted one at a time, in random order and averaged, from a pure stabilizer state.

| state | N | peak S(R) | at k | S(N) |
|---|---|---|---|---|
| {5,4} one-ring HaPPY (bulk fixed) | 25 | 11.0 trits | 13 | 0 |
| {5,4} two-ring HaPPY (bulk fixed) | 85 | 34.3 trits | 44 | → 0 (sampled every 4) |
| random GF(3) graph state | 25 | 12.0 trits | 12 | 0 |

- **Result:** all three are Page curves. The holographic codes sit just below the random maximum because the minimal cut is shorter than k.
- **Interpretation:** the turnover at N/2 is the Page time. After it, the interior becomes reconstructable from the radiation (island-like).

## 2. A geometric two-ring {5,4} code
- **Construction:** tiles were generated in the Poincaré disk (circumradius tanh(R/2) with cosh R = cot 36° cot 45°) by reflecting across pentagon edges and deduplicating by centroid. That gave 61 tiles; ring 1 has 10 and ring 2 has 30.
- **Patch:** 41 tiles and 60 bonds, giving 126 legs (85 boundary + 41 bulk). It is a pure stabilizer state.
- **Reconstruction:** the centre is recoverable from **41/85** contiguous legs.
- **Interval entropies:** S(L) = 1, 2, 3, 3.8, 4.8, … 15.1 (L = 20), 26.2 (L = 40). The growth is still close to linear, about 0.62 per leg; a linear fit has residual 2.9 against 43.8 for a log fit.
- **Verdict:** the patch is too small for the CFT log regime, so **no central charge is claimed**.

## 3. The HL-LHC dated statement
- **Inputs:** literature-level pair cross-sections at 14 TeV (4.3, 1.28, 0.45, 0.15 and 0.055 fb at 1.5, 1.75, 2.0, 2.25 and 2.5 TeV), efficiency × BR of 3%, 3 ab⁻¹, and a low-background heuristic.
- **Reach:** discovery to about 2.0 TeV and exclusion to about 2.25 TeV. Published projections give about 1.6–1.8 TeV for discovery and 2.0–2.3 TeV for exclusion.
- **The statement:** *if HL-LHC (around 2040) finds no singlet T, the y′-decisive window shrinks to about 2.25–2.5 TeV, which is left to FCC-hh. A discovery below about 2 TeV would place the partner squarely in the window, at y′_floor ≈ 0.41–0.43.*

## 4. Coordination request to the W33 track
- **What it asks for:** for each sub-10¹³ GeV scalar multiplet, the mass, quantum numbers, multiplicity, tree-level Higgs-portal coupling and any couplings to the top sector.
- **Why:** to fold them into the floor Monte Carlo. A portal of 0.1 shifts the floor by 0.01–0.05.
- **Status:** a repository file only; nothing was sent externally.

## 5. Note for quantum-information readers
- **Contents:** `NOTE_DRAFT_qutrit_holography.md` collects:
  - the perfect tensors (AME(4,3) exists, AME(4,2) does not);
  - [[5,1,3]]₃;
  - exact RT, FLM and JLMS;
  - wedge-reconstruction fractions;
  - the erasure threshold;
  - the discrete Bekenstein–Hawking law;
  - Page curves;
  - the honest limits (no log law yet; quasinormal-mode trits are Schwarzschild-only).
- **Status:** not submitted.
