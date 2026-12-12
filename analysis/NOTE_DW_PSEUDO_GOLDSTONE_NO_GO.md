# A no-go for Dimopoulos–Wilczek splitting in pseudo-Goldstone GUTs (Claude track, Passes 12719, 12904–12907)

**Scope.** These are SUSY SO(10) models in which light fields are pseudo-Goldstone bosons of an accidental symmetry. That symmetry is protected by a discrete or abelian symmetry against explicit breaking up to some operator dimension d_Q. Doublet–triplet splitting is attempted with the Dimopoulos–Wilczek (DW) mechanism: a 45 with B−L VEV, W ⊃ 10·Σ·10′ plus a mass for 10′. The hybrid of the quartic-zero programme is one example: Q + U pseudo-Goldstones, d_Q = 11 (Pass 12715).

## Statement
With one copy of each field in the DW chain (10, Σ, 10′, the field giving 10′ its mass) and of the symmetry-breaking sector H, H̄:

1. **Any symmetry acts through its abelianisation.** With one copy each, every field must sit in a one-dimensional representation, so only characters matter. Σ² needs χ_Σ² = 1.
2. **Without a singlet, DW forces a GUT-scale μ** (Pass 12719). 10′10′ and 10Σ10′ allowed imply 2q₁₀ ≡ 0, so 10·10 is allowed. A continuous U(1) forces q_Σ = 0, which also allows 10·10′.
3. **With a singlet X giving the 10′ mass** (10′X10′), the charges obey 2q₁₀ ≡ x. So 10·10 carries the charge of X.
4. **Hence an identity.** The μ operator 10·10·X^e(H̄H)^c, of dimension d_μ, and the quality-violating operator H̄Σ²H·X^{1+e}(H̄H)^{c−1} have the same charge. So the **dimension of the leading harmful operator is ≤ d_μ + 3**.
5. **Phenomenology closes it.** μ ≥ 1 TeV needs a(a/M_Pl)^{d_μ−1} ≥ 10³ GeV with a ~ 10¹⁶ GeV, i.e. d_μ ≤ 6. So harmful operators appear at dimension ≤ 9 < d_Q = 11, and Goldstone quality fails.

**Exhaustive checks (computed):**
- every Z_N, N ≤ 40;
- Z₂ × Z_N with Σ odd under the Z₂, N ≤ 30;
- all 32 Z_M × Z_N with gcd > 1 and M ≤ N ≤ 12;
- Δ(27): no DW assignment exists at all, because Σ needs a self-conjugate representation;
- a matter-free version (no matter or anomaly conditions): maximum harmful dimension 9;
- the Giudice–Masiero variant (μ from SUSY breaking, superpotential μ absent): still no solutions;
- **control:** without the X insertions, tens of thousands of assignments reach dimension ≥ 11, so the zero is not a counting artefact.

## Escapes (each costs something)
- **Several copies of a DW field.** Tripling the Higgs 10 leaves extra light Higgs pairs; each shifts the α₃ mismatch by +1.2 to +7.3, depending on its mass.
- **Orbifold doublet–triplet splitting** (S¹/(Z₂×Z₂′)). It is consistent at ΛR ≈ 10–14. For the quartic-zero hybrid with tr S³ = 0, its threshold *improves* unification (80–84% of vacua).
- **Accepting lower quality** (d_Q ≤ 9). The pseudo-Goldstones then get masses a(a/M_Pl)^{d−3}, far above the TeV for d ≤ 9.

## Where the inputs are
| piece | script / certificate |
|---|---|
| no-go without a singlet, Z₁₀ singlet search | `analysis/explore_pass12719_round.py` |
| Z_N ≤ 40, Z₂ × Z_N ≤ 30 | `analysis/toe_pass12904_zn.py`, `data/toe_pass12904_zn.json` |
| Z_M × Z_N ≤ 12 | `analysis/toe_pass12905_zmzn.py`, `data/toe_pass12905_zmzn.json` |
| Δ(27), the identity, matter-free and Giudice–Masiero checks, extra-Higgs cost | `analysis/toe_pass12906_d27.py`, `data/toe_pass12906_d27.json` |

**Not covered:**
- abelianisations outside the searched range (orders above 40, or other multi-factor groups; Z₂³ and the groups in the addendum are now covered);
- non-minimal field content beyond one tripled field.

The identity in step 4 does not depend on the group, so it should extend to any abelian group with the same charge relations. That is argued, not proved here.

## Addendum (Pass 12908): three and four cyclic factors
`analysis/toe_pass12908_zk.py` (`data/toe_pass12908_zk.json`) checked nine further groups: Z₂ × Z₂ × Z_N for N = 2, 4, 6, 8, 10, 12 (N = 2 being Z₂³), Z₂⁴, Z₃³ and Z₂ × Z₂ × Z₃ × Z₃. **None passes.**
- **Structural exclusions:**
  - In Z₂^k every element has order 2, so 2q₁₀ ≡ 0 always: the Pass 12719 theorem then gives a GUT-scale μ.
  - Odd-order groups cannot give Σ a charge, since χ_Σ² = 1 forces χ_Σ = 1.
- **Quality exclusions (Z₂² × Z₆, Z₂² × Z₁₀, Z₂² × Z₁₂, Z₂² × Z₃²):** the X insertions cap the harmful dimension at 6–10.
- **Control:** Z₂² × Z₁₀ has 8,960 assignments reaching dimension 12 without them.
