# Pass 12766 (Claude track): the code selects scalar operators; link goodput with real FEC; the coupled code is a tensor product; SM-code doc; check-in with the other track

- **Script:** `analysis/explore_pass12766_round.py` → `data/explore_pass12766_round.json`.
- **Tests:** `tests/test_toe_pass12766.py` (3 pass).
- **Doc:** "The Standard Model generation as a qutrit code", https://claude.ai/artifact/2kHsV4PQLwWtSMzH7pryAj (private until shared).

## 1. Why only scalar operators?
- Over all weight-3 logical errors in both triorthogonal conventions (and their conjugates) there are 32 distinct field contents.
- The only single-N vector four-fermion operator in the νSMEFT, O_duNe = (d̄γu)(N̄γe), never appears, directly or conjugated.
- Operators with two N's (vector (N̄γN)(f̄γf), scalar N⁴) are impossible: the logical qudit, which carries νᶜ, appears once.
- **Verdict:** the selection of the scalar single-N class is structural, not an accident of one convention.

## 2. Link comparison with error propagation and FEC
α = 0.3 one-tap ISI, blocks of 64 symbols with t = 4 symbol-error correction (8 parity symbols); goodput in bits/symbol at σ = 0.04 / 0.06 / 0.08.

| receiver | NRZ | PAM3 | no-jump PAM3 |
|---|---|---|---|
| slicer | 0.875 | ≈ 0.006 | **1.113 / 1.071 / 0.695** |
| real DFE (errors propagate) | 0.875 | **1.387 / 1.386 / 1.308** | 1.113 / 1.111 / 1.022 |

- **Verdict:** with a plain slicer, the no-jump code is the only PAM3 that works. With a DFE, error propagation does not erase plain PAM3's rate advantage at these noise levels, so it wins.
- Combined with Pass 12765's energy numbers: the no-jump code is the choice when an equaliser is unaffordable (about 4 fJ/bit against 83–250 fJ/bit per tap).

## 3. Is the generation-coupled [[45,3,3]]₃ a known code?
- Its classical span equals (SM [15,4] sign-bit code) ⊗ (ternary [3,2,2] MDS code), plus the three generation logicals. Rank is 11 and the span check is exact.
- Minimum nonzero weight is 14.
- **Verdict:** family coupling is tensoring with the [3,2,2] code. That explains the 8 checks (2 × 4) and the correlated two-output logical errors. It is a product code, not a new family.

## 4. SM-code doc
Four sections: the code rebuilt, the operators, three generations, sources.

## 5. Check-in with the other track
Three questions are appended to `analysis/COORDINATION_REQUEST_W33_portals.md`:
- tree-level portals for the 48 scalars in full matching;
- whether the two-sided falsifier is accepted as the joint deliverable;
- which family charge their flavour filters imply.

Sources: Liao & Ma 1612.04527; JHEP10(2024)212; Bravyi & Haah 1209.2426; Prakash & Ramya 2610.21879; Shahramian & Chan Carusone JSSC 2015.
