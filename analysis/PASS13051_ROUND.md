# Pass 13051: the near-fixed-point S hierarchy puts the lepton δ term at 1.3× its bound, needs a non-Hermitian partner mass and is not produced naturally by flux; the heterotic radion is too steep for dark energy

Claude track, 21 December 2026. Follows [Pass 13050](PASS13050_ROUND.md). Script: `toe_pass13051.py`, data `data/toe_pass13051.json`.
No new parallel commits.

## 1. The lepton δ prediction, made quantitative

From the fitted steps T = 6.180, u = e^{−T} = 2.07e−3. With τ = ω(1+ε) (Pass 13032), |u| = ε/√3 to 0.2%, so **ε = 3.59e−3**. The
quadratic-phase breaking that protects the lepton texture is 0.74ε = **2.66e−3, i.e. 1.33× the bound** (2e−3 of the arrow term, Pass 13022)
at unit coefficient.

The mechanism therefore needs an O(1) coefficient ≲ 0.75 and **predicts the lepton diagonal term within a factor of about 2 below its
present limit**. A tighter bound (better lepton data or a refit) would falsify it. This is the sharpest test of the hierarchy mechanism.

## 2. Can flux produce ε ≈ 3.6e−3?

With quanta (p, p, p+1) along the three base directions, the minimum moves off the hexagonal point by:

| p | 1 | 5 | 10 | 30 | 100 | 300 |
|---|---|---|---|---|---|---|
| ε | 0.40 | 0.11 | 0.056 | 0.019 | 0.0058 | 0.0019 |

ε ≈ 0.57/p, so the needed ε requires **p ≈ 161** flux quanta. That is unnatural. The small deviation would have to come from elsewhere
(e.g. a loop-suppressed rotation breaking, ε ~ 1/16π² × O(0.5)). Open.

## 3. The partner mass must be non-Hermitian

| form of S | median log steps |
|---|---|
| Hermitian on one triplet, charges (0,0,1), (1,1,2) or (0,2,2) | 0.45, 0.85: **no hierarchy** (diagonal entries are neutral) |
| Dirac D between (0,0,1) and (1,1,2) (Pass 13050) | ≈ 6.2, 6.4 |
| Hermitian S = DD† | 12.4, 13.1: steps doubled, so u = e^{−T/2} = 0.045, ε = 0.082, breaking **30× the δ bound**: excluded |

So the hierarchy can only come from a **non-Hermitian Dirac S between differently charged triplets**. The flavour fit and the strong-CP
alignment criterion (Pass 13029: Hermitian partner masses, aligned couplings) both assumed a Hermitian S. Whether a non-Hermitian S with
the same singular values fits the data and keeps θ̄ ≈ 0 is the **decisive open test** of this hierarchy mechanism.

## 4. The heterotic radion is not dark energy

For two extra dimensions the canonical radion is φ = 2M_P ln L (from φ = M_P √(d(d+2)/2) ln L, which gives √(3/2) for d = 1). The slopes λ
of V ~ e^{−λφ/M_P} are:

| source | λ |
|---|---|
| twisted-torus curvature (V ~ L⁻⁴) | 2 |
| H-flux on the base (V ~ L⁻⁶) | 3 |
| Casimir (V ~ L⁻⁸) | 4 |

Acceleration needs λ < √2, and w ≈ −0.9 today needs about 0.6. **The runaway is too steep to be dark energy.** With Pass 13050 (no negative
source), the heterotic completion preferred by the flavour data offers neither de Sitter nor quintessence from this sector. Dark energy
must come from elsewhere, e.g. the repository's sparse-tower / dark-dimension work (Passes 12546–12628).

## Status

- **Sharpened:** the S-hierarchy mechanism. It predicts the lepton δ term within a factor of 2 of its bound, needs a non-Hermitian
  partner mass (fit and strong CP to be redone), and is not produced naturally by flux.
- **Not dark energy:** the heterotic radion.
- **Not done:** baryon asymmetry, neutrinos.

This is not a theory of everything.

**Correction (Pass 13052):** the non-Hermitian partner mass this mechanism requires fails the flavour fit (chi2 >= 624 even with all block angles free, against 3.4), so the near-fixed-point S hierarchy and its lepton delta prediction are excluded. See [Pass 13052](PASS13052_ROUND.md).
