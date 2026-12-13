# Pass 12945 — Flavour under one fair-null likelihood: textbook FN recovered (P = 0.20), the parallel 1–2-symmetric texture fails (P = 0), the "geometric row" claim does not survive look-elsewhere, and the parallel texture fits neutrinos instead

Claude track. Script `analysis/toe_pass12945_flavour.py`. Data `data/toe_pass12945_flavour.json`. Test `tests/test_toe_pass12945.py`. Cross-track note: `analysis/CROSS_TRACK_12945_FLAVOUR_TEXTURE.md`.

## 1–2. Full quark-flavour test

**Method:** additive (Froggatt–Nielsen-type) charges Y_u ∝ ε^(Q_i+u_j) and Y_d ∝ ε^(Q_i+d_j), with O(1) log-normal complex coefficients and ε ∈ {0.15, 0.2, 0.25}. A draw matches if all seven observables (four mass ratios, three CKM angles) fall within 0.5 dex.

**Results:**
- **Best overall:** Q = (3,2,0), u = (5,2,0), d = (1,0,0) at ε = 0.2, with **P = 0.20**. This is the standard textbook assignment, which validates the test.
- **With the parallel track's 1–2 symmetry imposed (Q₁ = Q₂, u₁ = u₂, d₁ = d₂): P = 0 for every charge choice.**
- **Anarchy:** P = 0.
- **Consequence:** the tetraquadric model needs generations 1 and 2 on different line-bundle labels.

## 3. The earlier "geometric row" claim (Passes 11869–12051) under a fair null

**What it says:** a Schmidt spectrum (1, ε, ε²) means equal log spacing, r = ln(m₂/m₁)/ln(m₃/m₂) ≈ 1.

**Observed r:** up 1.13, down 0.77, leptons 1.89. The null draws log-gaps uniformly in [1, 7].

| sector | r | p |
|---|---|---|
| up | 1.13 | 0.15 |
| down | 0.77 | 0.31 |
| leptons | 1.89 | 0.62 |

**Best of three (look-elsewhere): p = 0.39.**

**Verdict:** the claim "fits quarks, not leptons" reduces to a moderate fit for up-type quarks alone, which is **no evidence.** This supersedes the framing in the Siegel-modulus passes.

## 4. Flavour and the quartic zero

The string corner's heavy-quark Yukawa y_Q = 0.38–0.7 is O(1), i.e. FN charge 0, like the top. That is compatible with the best texture (Q₃ = u₃ = 0). **No tension, and no additional prediction.**

## 5. Cross-track note

`CROSS_TRACK_12945_FLAVOUR_TEXTURE.md` gives the parallel track the test, the conditions under which it applies, and the minimal charge split that works.

## 6. The parallel texture as a neutrino mass matrix

With symmetric Majorana-like coefficients, at ε = 0.05–0.2:
- the median two-heavy ratio is 0.43–0.45;
- **P(normal-ordering-like) ≈ 0.23–0.26, against P(inverted-like) = 0.001.**

**Reading:** the texture acts like neutrino anarchy in its 1–2 block (Hall–Murayama–Weiner, hep-ph/9911341), so it fits the lepton sector better than the quarks. It also agrees with DESI's normal-ordering preference and with completion A's preference for normal ordering.
