# Pass 12980 — An explicit K3 and bundle with three families, living in the Coxeter–Todd lattice

> **Corrected by Pass 12981:** the total family number is three (no localised families). A further condition on the fixed curves reduces the 535,248 pairs to 164,592. The cubic tensor of §6 is zero in the bulk (parallel track, ec0b7112e).

Claude track. Scripts: `analysis/toe_pass12980_{k3,rest}.py`. Data: `data/toe_pass12980_*.json`. Test: `tests/test_toe_pass12980.py`.

Pass 12979 left the model "not excluded, but no bundle constructed". This pass constructs one.

## 1. The geometry (item 1; exact lattice computation)

**Surface.** X = resolution of (E×E)/ℤ₃ with E = ℂ/ℤ[ω]: the K3 of Picard rank 20. It carries 24 explicit rational curves.
- σ = (ω, 1) is the non-symplectic order-3 map. It fixes 6 curves and 9 points and acts trivially on the Picard lattice.
- τ = translation by a fixed point in both factors is symplectic, commutes with σ, and is combined with a translation on T².

**Bundle.** V = L ⊕ τL ⊕ τ²L with L + τL + τ²L = 0. Then:
- det V is trivial, and every invariant Kähler class gives slope zero, so **V is polystable with no tuning**;
- c₂(V) = −3L²/2, and each line bundle gives −2 − L²/2 copies of the 27.

**L² = −10 gives c₂ = 15 and nine 27s, three per line bundle.** τ permutes the line bundles, so it acts on the nine as the three regular representations that Pass 12977 needs to split the families.

**Where L lives.** The classes with L + τL + τ²L = 0 form the Coxeter–Todd lattice K₁₂ with form scaled by −1 (a known theorem of Garbagnati–Sarti, [math/0603742](https://arxiv.org/abs/math/0603742)). The computation reproduces its vector counts exactly: 756, 4032, 60480 for norms 4, 6, 10. K₁₂ has no vectors of norm 2, so no unwanted roots appear.

**The decisive test.** All nine 27s must carry one σ phase (the condition that killed the twist-broken version).

| σ characters on H¹(L), norm 10 | vectors |
|---|---|
| (2,1,0) | 45360 |
| (1,1,1) | 9072 |
| **(3,0,0): pure** | **6048** |

The holomorphic Lefschetz formula returned valid non-negative integer characters for all 64,512 bundles tested, which calibrates it.

**Hidden bundle.** The same construction with L′² = −6 gives c₂ = 9. Together 15 + 9 = 24, the K3 value, with no five-branes.

## 2. Level matching over the whole group

Matching at the σ-fixed loci alone accepts 9936 visible/hidden pairs. **All of them fail the full test.** The obstruction Q must be a quadratic form on ℤ₃×ℤ₃. The permuting elements have Q(τ) = 1 and Q(στ) = Q(στ²) = 2, so the parallelogram law forces Q(σ) = 1 at all 15 fixed loci.

- **535,248 pairs satisfy this**, in 8 local-type classes, with Q = m² + n².
- Q is then cancelled by flat twists in the hidden E₆: two commuting elements of norm 4 (mod 6), orthogonal mod 3. They exist, and break the hidden group to **SU(4)×U(1)³**.
- The other translation (shifting one factor only) gives no consistent pair.

**Not done:**
- matter localised at the fixed points has not been counted, so **the total number of families is not yet established**. The bulk gives exactly three;
- the colour-centre twist shares the τ element; its norm is 0 mod 6 and it is orthogonal to the rest, so it does not change Q;
- the string consistency argument is made at the level of the Q classes, not from a full partition function.

## 3. Supersymmetry breaking (item 2)

Gaugino condensation in the hidden SU(4) would need 1/α_h ≈ 2.5 to push superpartners above v′. At the visible coupling it gives essentially zero. **No mechanism in this model is strong enough unless the hidden sector is strongly coupled.** Having more instantons on the visible side (15 against 9) does push the hidden coupling up, but how far depends on a modulus that is not fixed. Open.

## 4. The light Higgs pair (item 3)

The twist leaves **three** candidate pairs, one scalar H_L + H_R in each family's lepton multiplet, not one. Parity ties each H_R to its H_L, so a single tuning makes one pair light. The tuning itself is not explained. Open.

## 5. What would falsify the prediction (item 4)

Below v′ the condition 5/α₁ − 9/α₂ + 4/α₃ = 0 is shifted by any charged particle. J is its contribution (the Standard Model has 21). Couplings only; new Yukawas would add to this.

| new particle | J | shift of predicted M_t (GeV) | verdict |
|---|---|---|---|
| gauge singlets (neutrinos, axion, dark matter) | 0 | 0 | harmless |
| complete 5 + 5̄, 2 TeV | 0 | 0 | harmless |
| electrically neutral KSVZ quark, 5·10⁹ GeV | 8/3 | +0.05 | harmless |
| second Higgs doublet, 1 TeV | −1 | −0.2 | mild tension |
| vectorlike down-type quark, 2 TeV | 4 | +0.7 | tension |
| higgsino or vectorlike lepton doublet, 1 TeV | −4 | −1.1 | excludes |
| vectorlike top singlet, 2 TeV | 8 | +1.2 | excludes |
| gluino, 2 TeV | 8 | +1.2 | excludes |
| wino, 1 TeV | −12 | −6 | excludes |

**This makes the models mutually exclusive:** B′ needs a vectorlike top near the TeV scale, which would rule out the Higgs Parity prediction. A collider discovery of any particle in the last four rows does the same.

## 6. Flavour from the geometry (item 5)

The family couplings are one cubic tensor T_abc on the three-dimensional H¹(L), contracted with the Higgs direction. With generic entries it does **not** reproduce quark masses (P = 0 in 10⁵ samples; typical mass ratios 0.3–0.6). So the topology gives the number of families but not the hierarchy. That would need special points in moduli space, or the kinetic terms. T_abc was not computed for the actual L.

## 7. Status

| | |
|---|---|
| now explicit | K3, both automorphisms, visible and hidden bundles, anomaly balance 15 + 9 |
| open | localised matter, supersymmetry breaking, light Higgs, hierarchy, cosmological constant |

Not a theory of everything. The search found the lattice theorem but no earlier use of this construction. It was a single search, so novelty is provisional. Ledger unchanged (A : B′ = 1.53).
