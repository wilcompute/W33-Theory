# Pass 12968 — Every bundle structure group that keeps the SM and a massless hypercharge leaves SU(5) unbroken (E₈ centraliser of the SM = u(1)_Y ⊕ su(5)′): the flag route is closed; the 4D light-adjoint model gives τ_p ≈ 8·10³⁵ yr and needs λ_T ≲ 0.06 to keep λ(μ₀) = 0

Claude track. Script: `analysis/toe_pass12968_round.py` → `data/toe_pass12968_round.json`. Verdict: `analysis/FLAG_ROUTE_VERDICT.md`. Test: `tests/test_toe_pass12968.py`.

## 0. Parallel bd9c50270, 237367a1a, c1cf5a2ed, c341fd788 (read)

Temporal W33 channels, fractal history groups, q-Pascal interference, a reversible ternary Clifford QCA with an exact renormalization cycle, fractal CSS codes, and a flagged-noise decoder with a certified threshold. These are quantum-information constructions with no flavour, unification or ledger content, so there is nothing to cross-test.

## 1. Item 1: non-abelian direct breaking

Under SU(5) × SU(5)′, E₈'s 248 = (24, 1) + (1, 24) + (10, 5) + (10̄, 5̄) + (5, 10̄) + (5̄, 10). The dimensions sum to 248. Only the (24, 1) contains an SM singlet (Y), so **C_E₈(SM) = u(1)_Y ⊕ su(5)′.**

A bundle leaving the SM unbroken has its structure group S ⊂ C(SM). Massless Y (tree-level Stückelberg, as in 12964) excludes Y-flux, so S ⊂ SU(5)′, which commutes with SU(5)_GUT.

**No structure group, abelian or non-abelian, breaks SU(5)_GUT to the SM with massless Y in this framework.** Homogeneous bundles with canonical connection on SU(3)/T² have abelian (T²) holonomy anyway. Non-canonical invariant (Wang-map) connections, like the parallel unwinding path, have semisimple holonomy, which is covered by the same argument.

**Caveat:** arXiv:1411.0034 treats Calabi–Yau hypercharge-flux models with a different masslessness analysis, which could not be verified from its abstract. This verdict rests on the tree-level Stückelberg statement.

## 2. Item 2: flag-route verdict

Written: `FLAG_ROUTE_VERDICT.md`. Three families, anomaly and instanton conditions work. **SM breaking is closed in every channel** (Wilson lines, abelian flux, any structure group, level-1 adjoints). The route is closed on the Claude track unless a Stückelberg-evading or non-perturbative construction is built.

## 3. Item 3: 4D light-adjoint model predictions

- **Proton decay:** p → e⁺π⁰ at M = 1.26·10¹⁶, α_G⁻¹ = 33.3. τ ≈ **7.7·10³⁵ yr**, scaled as M⁴α_G⁻² from Pass 12950. This is safe (Super-K 2.4·10³⁴) and **beyond Hyper-K's 20-year reach** (~10³⁵): no proton-decay signature.
- **Direct signatures:** the triplet at μ₀ ≈ 5·10¹⁰ and octet at ~6·10¹² GeV are inaccessible. In cosmology they are not produced if T_rh is below their masses (C-DM's T_rh ~ 10⁸; A's and B′'s reheating sit below as well).

## 4. Item 4: consistency with λ(μ₀) = 0

A light weak triplet with coupling λ_T H_u T H_d adds a tree-level quartic (λ_T²/2) sin²2β = λ_T²/2 at tan β = 1. From the NNLO pipeline, dλ/dM_t at μ₀ = −0.0059 per GeV, so the M_t error allows |Δλ| ≲ 0.0016 (PDG 0.27 GeV) to 0.0018 (closure 0.30 GeV). That gives **λ_T ≲ 0.057–0.060.** The light triplet must couple weakly to the Higgs doublets.

**Tuning count for the 4D model:**
- the light doublet (parallel λ = 1.6286);
- the triplet at μ₀;
- the octet at ~6·10¹²;
- plus λ_T small.

## Status

A : B′ = 1.41, unchanged. **The flag route is closed; the 4D E₆ comparator is consistent but tuned.**
