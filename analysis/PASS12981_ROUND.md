# Pass 12981 — Exactly three families, confirmed by both tracks; but no tree-level Yukawa couplings; and a step back

Claude track. Scripts: `analysis/toe_pass12981_{spectrum,curves,yukawa}.py`. Data: `data/toe_pass12981_*.json`. Test: `tests/test_toe_pass12981.py`.

## 1. The family count is settled: three (item 1)

Full massless-state search in every sector with fixed points, over all 16 gauge directions:

| sector | states charged under E₆ |
|---|---|
| σ, six curves | none (the 56 of E₇ would need a trivial hidden twist, which never occurs) |
| σ, nine points | none |
| στ and στ², three points each | one 9 of SU(9) per point: (3,1,1) + (1,3,1) + (1,1,3), conjugate between the two |

**So the total is the three bulk families plus three vectorlike sets of fractionally charged triplets.** Three triplets per point set is exactly the number Pass 12978 derived from the gaugino anomaly, by a different argument.

**Independent confirmation.** The parallel track computed the same sectors separately and committed first (ad440ebb5, `toe_20261218_sectors.py`): zero E₆-charged states at the σ loci, nine at the mixed ones. They also find that the resolved space has χ = 72, h¹¹ = 36, h²¹ = 0. The result is theirs; this is the confirmation.

**The triplets are a second mass problem.** The parallel track (8f18d0ddb, `TOE_20261218_ICOSA_AND_SECTORS.md`) checked all 19,440 hidden-twist pairs: the hidden charges of a triplet and its conjugate never cancel. So their mass, like the Yukawas of §3, needs fixed-point vevs that also break hidden symmetry.

The hidden SU(4)³ anomaly cancels, but each piece vanishes by itself, so it is a weak check.

## 2. Correction to Pass 12980: one more consistency condition

Pass 12980 tested level matching at the fixed curves only for the constant part. On a curve the line-bundle degrees must also satisfy Σ xᵢdᵢ ≡ 2 (mod 3), the value the tangent bundle gives. Otherwise twisted states are not sections of honest line bundles.

**164,592 of the 535,248 pairs pass.** In every other pair the sum varies from curve to curve. The only uniform value that occurs is the geometric one, 2, which supports the condition. 2,628 of the 6,048 visible choices survive.

## 3. The Yukawa problem (item 2)

**The parallel track proved that the inherited bulk 27³ coupling is exactly zero** (ec0b7112e, `TOE_20261218_BULK_AND_FLUX.md`). This withdraws the "cubic tensor T_abc" of Pass 12980 §6: there is no such tensor in the bulk.

**Extension.** Rotating T² alone is an exact ℤ₃ R-symmetry of the orbifold. Bulk 27s are neutral and the superpotential is charged. A term 27³ T_σᵃ T_σ²ᵇ needs a + 2b ≡ 3 (mod 9). So:
- couplings of bulk families alone are forbidden **to all orders**;
- the first allowed ones carry two or three E₆-neutral fixed-point fields: 27³TT′ or 27³T³.

**Are such fields there?** In 40 randomly chosen fully consistent models, all 40 have neutral triples for 27³T³, and 18–28 have the pairs for 27³TT′.

**Verdict: not dead, but costly.** Every Yukawa is proportional to (⟨T⟩/M)² or (⟨T⟩/M)³. A top Yukawa of order one needs these vevs near the string scale, i.e. fixed points fully smoothed out, outside the control of the orbifold description. D- and F-flatness of such vevs were not checked.

## 4. Where a hierarchy could come from (item 3)

L is supported entirely on the nine A₂ singular points of X. In 5,724 of the 6,048 choices all three families are localised there; in 324 one is spread out and two are localised. Couplings between fields at different points are normally exponentially suppressed. The fixed-point vevs also differ from point to point. **So this geometry has a natural source of hierarchy**, unlike the generic tensor of Pass 12980. No mass ratio has been computed.

## 5. Strength of the hidden force (item 4)

With 1/R = 2·10¹⁶ GeV and the standard relation M_s = M_Pl √α_U / 2, one large torus gives R ≈ 45 string lengths and a ten-dimensional coupling **g_s² ≈ 29 or more**. (Estimate, K3 at string size.)

**The heterotic description is strongly coupled at the required sizes.** The right language is then the dual F-theory on F₃. This is bad for perturbative claims and good for a strong hidden sector. Holomorphic and topological results (spectrum, vanishing, level matching) are the ones to trust. The needed 1/α_h ≈ 2.5 is 5% of the visible value and requires being close to the boundary where the −3 curve shrinks. Not derived.

## 6. Coxeter–Todd and W(3,3) (item 5): no link found

K₁₂/(1−τ)K₁₂ is a six-dimensional space over F₃. The 60,480 vectors of norm 10 fill 252 of its 729 classes, 240 in each. The 6,048 good choices meet all 252 and are not a union of classes. Under the 36 geometric symmetries of the curves they split into 89 orbits. **They do not form one symmetric family.** The group here is O₆⁻(3), not the O₅(3) ≅ Sp₄(3) of W(3,3). The established W(3,3) link remains the A₈ twist (Pass 12977), and only that.

## 7. Step back: what is actually supported?

Six passes went into one ultraviolet model. Listing evidence rather than progress:

| claim | status |
|---|---|
| Higgs Parity predicts M_t = 172.45 or 172.86 ± 0.40 GeV (measured 172.60 ± 0.27) | **the only numerical success**; chance probability ~6% (Pass 12975), so suggestive at best |
| that prediction supports the E₆/F₃ model | **no.** Pass 12979 proved it is independent of everything above v′. It cannot favour this model over any other with parity and unification |
| three families | an output of the geometry once L² = −10 is chosen; L² = −8 or −12 would give two or four. Anomaly balance and κ motivate it, but it is still a choice |
| masses, mixings, Higgs mass scale, dark energy | not explained |
| testable consequences of the ultraviolet model itself | none at accessible energies (no proton decay; exotics at 10¹⁶ GeV) |

**Consequence for direction.** More geometry cannot raise the probability of the model unless it yields masses or mixings. The decisive tests are all on the low-energy side, where they hold for *any* parity-symmetric completion:
1. top mass together with α_s: a miss by more than about 1 GeV kills it;
2. any TeV-scale gluino, wino, higgsino or vectorlike top kills it (Pass 12980);
3. a lightest neutrino mass well above zero contradicts the N₁ dark-matter version;
4. a neutron EDM far above 10⁻²⁶ is already excluded, and a null at 10⁻²⁸ would strain it;
5. observed proton decay kills the κ = 1/3 branch but not Higgs Parity.

## 8. Status

Settled: three families, spectrum, consistency conditions. Damaged: Yukawa couplings, perturbative control. Open: everything in the last rows of the table above. Not a theory of everything. Ledger unchanged (A : B′ = 1.53).
