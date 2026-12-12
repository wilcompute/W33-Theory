# Pass 12706: the E₆ 650 + 78 vacua that leave only Q + U light carry no leftover massless states (zero modes = Goldstones exactly, 25/25), unlike SO(10) 45 + 210; A's successful leptogenesis prefers the Majorana phase near 0 but leaves δ and m_ββ unconstrained (1.4–3.7 meV)

Claude track. **Not a theory of everything.**
- Script: `toe_pass12706_round.py` (≈10 min).
- Certificate: `data/toe_pass12706_round.json`.
- Tests: `tests/test_toe_pass12706.py`, 3 tests passing.

**Timing.** The pass number was reserved on 2026-11-23 (3b390e1fd). The session ended before the science was committed, and Passes 12707–12739 followed. Three of the five reserved items were done later and are **not** redone here:

| reserved item | where it was done |
|---|---|
| SO(10) + 54 to lift the octet + triplet | Pass 12717: the renormalisable 45 + 54 B−L vacuum (30 Goldstones, everything else O(m)) |
| three-scenario decision table | Pass 12718, `TOE_DECISION_TABLE.md` |
| summary page | the status page of Pass 12739 (`status.json`) |

This pass does the two remaining items.

## (1) E₆ 650 + 78: the full mass matrix

**Setup:**
- The construction is that of Pass 12705: e₆ is the derivation algebra of the cubic norm on the 27.
- The superpotential has both 650³ invariants, tr A², 78·78·650 and 650·650·78.
- All **728 chiral fields** are kept: a 650 basis built as the orthocomplement of 1 + 78 in 27 ⊗ 27̄, plus the 78, both orthonormal under tr.
- Vacua: 300 Newton starts on the SM-singlet slice, for each of three new parameter sets.

**At each vacuum:**
- the full gradient vanishes, with |dW|/|v| ≤ 3×10⁻¹⁴ (symmetric criticality checked over all 728 fields);
- the zero modes are compared with the Goldstone directions [T, ⟨X⟩], [T, ⟨A⟩] for T ∈ e₆;
- any extra massless states are labelled by their SU(3) and SU(2) Casimirs and Y.

| vacua found | 86 (46, 23 and 17 for the three parameter sets) |
|---|---|
| Goldstone count = 78 − dim H | **all 86** |
| SO(10)×U(1) control (dim 46, 4 vacua) | 32 Goldstones, no extras |
| **Q + U-only vacua** (unbroken SM×U(1) or SM×U(1)², dims 13/14) | **25, all with zero extra massless states** |
| vacua with extra massless states | 1 of 86: a non-Q+U SM×U(1) vacuum with a massless (1,3,0) |

- **Contrast with SO(10).** In the SO(10) 45 + 210 truncation (Pass 12705), every Q + U-only vacuum left a massless (8,1,0) + (1,3,0) or (3,2) pairs. In real E₆ with the full 650 + 78, the cubic couplings that SO(10) truncation drops give all those states masses.
- **Lightest massive state.** At 23 of the 25 Q + U-only vacua it is ≥ 1.2×10⁻⁴ of the heaviest mass (median 9×10⁻³). At the other two, one three-state multiplet sits at 4–5×10⁻⁶. It is a parameter-dependent near-degeneracy, not a protected zero mode, and its quantum numbers were not computed.
- **Reading:** the tuned 650 + 78 route to a light Q + U (Passes 12705, 12710) is now **internally consistent at the renormalisable level**: no leftover light states threaten unification. What remains against it is the two tunings (Pass 12710's Bayesian penalty). The pseudo-Goldstone route of Passes 12714–12718 removes that cost, so this result closes the 650 + 78 branch as consistent but tuned. It does not revive it.

## (2) A's low-energy predictions from MFV leptogenesis

**Setup:** the Pass 12705 model (M₀ = 1.24×10⁷ GeV, c₁ ∈ [−3, 3], |c₂| ∈ [0.3, 3], Λ = M_GUT, normal ordering, m₁ = 0), sampled at 40 000 points. The signed asymmetry is kept.

| sample | n | P(cos α > 0) | P(cos δ > 0) | P(\|Im z\| < 0.75) | m_ββ 95% |
|---|---|---|---|---|---|
| prior | 40 000 | 0.507 | 0.501 | 0.502 | 1.44–3.66 meV |
| \|η_B\| ≥ obs | 3 439 | **0.644 ± 0.009** | 0.505 | **0.653** | 1.44–3.66 meV |
| η_B ≥ +obs | 1 695 | 0.646 | 0.512 | 0.659 | 1.45–3.66 meV |
| η_B ≤ −obs | 1 744 | 0.641 | 0.499 | 0.647 | 1.44–3.66 meV |

- **Majorana phase:** successful points prefer α near 0 (convention U·diag(1, e^{iα/2}, 1)). The histogram over six bins is 766, 611, 324, 335, 646, 757, so the bins around α = π are suppressed by ×2.3. Both signs of η_B give the same result.
- **Dirac phase δ: unconstrained.** The phase combination that enters m_ββ is therefore flat, and **m_ββ = 1.4–3.7 meV**. This is the generic band for normal ordering with m₁ = 0, below LEGEND-1000 and nEXO reach. Σm_ν = 58.6 meV.
- **Status:** A predicts no 0νββ signal at the ton scale. A detection, or an inverted ordering (which would need the m₃ = 0 version, not run here), would rule out this two-N realisation. The α preference cannot be measured in practice. The same m_ββ band appears for the lepton triangle in Pass 12735, for a different reason.

## Status

- **Hybrid via 650 + 78:** consistent (no leftovers) but tuned. The pseudo-Goldstone route (12714–12718) remains the preferred light-Q + U mechanism.
- **A:** null 0νββ at the ton scale. A Majorana-phase preference that cannot be measured. No δ_CP prediction.
