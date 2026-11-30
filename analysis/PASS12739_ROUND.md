# Pass 12739: the lepton triangle and the quartic zero do not meet (running Q = 0.66783 from M_Z to M_Pl), so the lepton track is closed as a side result. Making both lepton sectors triangles is structurally impossible for PMNS. A gate-level ternary adder needs 3.3× more binary gates, and its carry chains are 2.4× shorter (correcting 3.5×). The weekly τ watcher works. A live-predictions table is on the page.

Claude track. **Not a theory of everything.**
- Script: `explore_pass12739_round.py`.
- Tests: `tests/test_toe_pass12739.py`, 3 tests passing.
- `build_toe_status.py` now adds τ and ν prediction keys.
- Page: version 18.

## (1) Do the lepton triangle and the quartic zero meet?
- **Running:** one-loop SM running of g₁,₂,₃, y_t and the three lepton Yukawas from M_Z to M_Pl.

  | scale | y_τ | Q | δ |
  |---|---|---|---|
  | M_Z | 0.00993 | 0.6678240 | 0.22113 |
  | **μ₀ = 2.5×10¹⁰ GeV** | 0.00997 | 0.6678259 | 0.22113 |
  | M_GUT | 0.00939 | 0.6678271 | 0.22113 |
  | M_Pl | 0.00904 | 0.6678276 | 0.22112 |

- **Result:** Q of the running masses stays 1.16×10⁻³ above 2/3 at every scale, and nothing happens at μ₀. **No meeting point.**
- **Decision: the lepton triangle is closed as a side result.** Its note is `NOTE_DRAFT_lepton_triangle.md` and its live tests are the τ mass and Σmν. Work returns to the quartic-zero programme.

## (2) Strumia's texture and "both sectors are triangles"
- **Joint fit with Strumia:** our charged-lepton circulant *is* Strumia's K₁ (2610.10696), so joining it with his neutrino textures reproduces his fit: cos δ_CP ≈ −0.858, m_ββ ≈ 3.6 meV. There is nothing to sharpen.
- **Both sectors circulant:** with the flux = Q neutrino solution, U = P_lᵀ F† Φ† F P_ν is a circulant unitary. Every row then has the same three magnitudes, while the measured PMNS rows do not (e row about 0.82, 0.55, 0.15; μ row about 0.4, 0.6, 0.7).
- **Fit:** best χ² = 1253 over all 36 eigenvector assignments. **Impossible** as a structure; the neutrino matrix must not be circulant (as in Strumia's A-textures).

## (4) Ternary adder at gate level (your ternary idea, measured)
- **Ternary cell:** a balanced-ternary full adder with 2-bit encoding (p, n per trit), minimised to sum-of-products. It uses **86 two-input gates, 6 inverters, depth 7**, and an exhaustive 4-trit ripple test passes.
- **Binary cell:** a binary full adder in the same sum-of-products style uses **16 gates, 3 inverters, depth 4**.
- **Equal range** (n trits against ⌈1.585n⌉ bits): **3.3–3.4× more gates** for ternary, ripple depth about 8% longer, and 23% more wires.
- **Carry chains (simulation, 2×10⁴ random sums):**

  | trits / bits | mean longest chain (trit positions) | mean longest chain (bit positions) |
  |---|---|---|
  | 8 / 13 | 1.22 | 2.92 |
  | 64 / 102 | 2.57 | 5.99 |

  Binary chains are **2.4× longer** in positions. **This corrects the "3.5× shorter" of Pass 12713.**
- **Reading:** ternary keeps its carry advantage, but on binary-gate hardware the extra gates cost more than the shorter chains save. Ternary arithmetic wins only with native three-level devices (CNFET or multi-threshold cells) or in a redundant carry-free form. The page's arithmetic row moves from "wins" to "mixed".

## (3) The weekly τ watcher works
- **Test run:** I triggered a manual run (session cse_01HxypbUDsc8YYpGsxinf7Bt, 16 s). It reported **no new τ-mass result**. The pulls are −0.43σ (Koide) and −0.41σ (flux); BESIII's 50 keV is planned only, and there is no PDG change.
- **Known limitation:** the arXiv list is noisy (it returns theory papers), which the agent filters correctly.

## (5) Live predictions table on the page
- **Contents:** it lists four predictions with their value, today's status, kill threshold and timing:
  - the y′ floor of 0.40 (killed below 0.35);
  - m_τ = 1776.967–1776.969 MeV (killed if more than 3σ off at 10 keV);
  - Σmν = 70.5 meV for the flux = Q rule (DESI ΛCDM Δχ² = 2.1);
  - Σmν = 59.3 meV for Koide.
- **Data source:** the numbers load from `status.json`, built by `build_toe_status.py`.

## Status
- **Lepton triangle:** closed as a side result, with live tests running.
- **Ternary:** an honest, mixed verdict on arithmetic.
- **Next:** back to the quartic-zero completions (A, B′, hybrid).
