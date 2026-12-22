# Pass 13048: the E6 wall on a hexagonal torus generates exactly the family group; the heaviest up partner rules out a Hořava–Witten completion at the GUT scale and sits at half the heterotic string scale; whole-model scoreboard

Claude track, 21 December 2026. Follows [Pass 13047](PASS13047_ROUND.md). Script: `toe_pass13048.py`, data `data/toe_pass13048.json`.
No new parallel commits.

## 1. The wall bundle on a hexagonal torus is the family group

Put the qutrit clock D and shift S of the E6 wall (arXiv:2612.30255) on a hexagonal (u, v) torus. The 120° rotation of that torus is
implemented by a unitary C with CDC⁻¹ ∝ S and CSC⁻¹ ∝ (DS)⁻¹. **C exists**, is unitary and has order 3 mod phases. The 180° rotation is
J (Pass 13044).

**⟨D, S, C, J⟩ has exactly 54 elements mod phases = G162 / centre**, the family group of Passes 13023–24.

So the family symmetry that selects every mass texture of the fit is the symmetry of the E6 wall's Wilson lines on a hexagonal torus.
C is not real up to phase, so τ (charge conjugation × L↔R) maps C to the opposite rotation and normalises the group. This matches the
geometric lifts on the twisted torus (Passes 13045–46).

## 2. What the partner spectrum says about the ultraviolet completion

The fit puts the up partners at S = (1.75e17, 3.3e14, 7.5e11) GeV. The D and Δ partners are r·S = (1.7e13, 3.3e10, 7.4e7) GeV.
Unification is at M_GUT = 5.6e15 GeV (Pass 13018).

**Hořava–Witten** (Witten 1996: α_GUT = (4πκ²)^{2/3}/2V, G_N = κ²/16π²Vρ):

| M_c | 1/α | M₁₁ | 1/ρ | ρM₁₁ | S₀ below M₁₁? |
|---|---|---|---|---|---|
| 5.6e15 | 25–45 | 1.1–1.25e16 | 1–2.5e14 | 50–110 | **no** (15× above) |
| 2e16 | 25–45 | 4.0–4.5e16 | 0.5–1.1e16 | 4–9 | no |
| ≥ 8e16 (needed) | 25–45 | ≥ S₀ | ≥ 4e17 | **0.25–0.46** | yes, but the interval is shorter than ℓ₁₁ |

There is no controlled Hořava–Witten regime with S₀ below M₁₁. The paper's own vacuum has 1/ℓ₁₁ ≈ 1.3e11 GeV, far lower still. **The
heaviest up partner is incompatible with an M-theory wall completion** unless it is a contact term rather than a state. In that case the
up-quark entry would not follow the universal-coupling ansatz.

**Weakly coupled heterotic** (Kaplunovsky M_s = 5.27e17 g GeV): M_s = 2.8–3.7e17 GeV for 1/α = 25–45, so **S₀/M_s = 0.47–0.63**. The
heaviest partner sits just below the string scale, as a near-string-scale vector-like state. So the fit prefers the weakly coupled
heterotic string. This is consistent with the repository's heterotic orbifold programme (Z3 twist, E6 × SU(3) ⊂ E8, three-family GUTs).
The twisted-torus and Wilson-line ingredients of Passes 13042–47 have heterotic analogues (heterotic on twisted tori with flux), so the
geometry carries over. The orientifold planes do not. They would be replaced by the heterotic Bianchi identity.

## 3. S hierarchy: status

The log steps are 6.273 and 6.087 (ratio 0.970). Equal steps are excluded by data (Pass 13031: χ² 19.4 vs 2.65), and so are Landau-level
overlaps (Pass 13047: step ratios 2–3). Two-parameter forms such as e^{−an−bn²} (b = 0.093) or n^p e^{−an} (p = −0.65) fit any two steps
and are not evidence. **No mechanism.** This is the model's largest unexplained input.

## 4. Draft

The realisation paragraph now:
- describes the twisted-torus geometry (twist 1 families, twist 4 partners, lifted rotations, flux triple);
- states the wall-group identity;
- states the UV-completion preference (heterotic over Hořava–Witten);
- replaces the obsolete SO(10) Green–Schwarz sentence with the E6 result;
- cites arXiv:2612.30255.

Recompiled.

## 5. Whole-model scoreboard

| sector | status | where |
|---|---|---|
| quark and charged-lepton masses and CKM | fitted with χ² ≈ 2.65 (13 observables). Calibration: 6.8% of random data do better, so weak evidence | 13006–36 |
| mass textures | **derived** from G162; G162 = hexagonal torus symmetry = E6 wall group on a hexagonal torus | 13023–24, 13048 |
| factor 3 (lepton vs quark partners) | **derived** as \|E[2]\|−1 with exact 3 : −1, given the quotient families and the Z2 and vacuum conditions | 13036–42 |
| strong CP | solved by aligned couplings (Nelson–Barr type), θ̄ ≈ 1e−12 | 13029, 13031 |
| hexagonal shape | stable iff H₀ > T + V₀ + 3 (E6 content: 7 > 4); the twisted-torus base is hexagonal with a flux triple | 13038, 13044 |
| anomalies | E6 bulk passes Green–Schwarz and positivity | 13044–45 |
| unification, proton, dark matter, leptogenesis | one strip (v′ ≈ 5e11, M_GUT 5.6e15, τ_p 1e34–1e35 yr); baryon-asymmetry source missing | 13015–19 |
| neutrinos | degenerate-component version fails; extended version fitted with extra parameters | draft |
| S hierarchy | **unexplained** | 13031, 13047, 13048 |
| UV completion | heterotic preferred (S₀ ≈ M_s/2); Hořava–Witten at the GUT scale excluded | 13048 |
| gravity, dark energy | not derived. The shape modulus is heavy (no fifth force); the dS mechanism exists in the paper but not in our geometry | 13047, 2612.30255 |
| cosmological constant | not addressed | — |

## Status

- **Identified:** the family group with the E6 wall on a hexagonal torus.
- **Constrained:** the UV completion, by the heaviest partner (heterotic preferred).
- **Open:** the S hierarchy, gravity, and the cosmological constant.

This is not a theory of everything.

**Correction (Pass 13055):** the Horava-Witten exclusion holds only if the heaviest up partner is a state; as a contact term at M_11 (coefficient 0.07-0.25) the M-theory route remains open. See [Pass 13055](PASS13055_ROUND.md).

**Correction (Pass 13065):** the wall group shares G162/centre's order and element-order spectrum but is not the same matrix group; isomorphism and conjugacy are open. See [Pass 13065](PASS13065_ROUND.md).
