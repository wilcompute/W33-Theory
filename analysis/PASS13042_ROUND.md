# Pass 13042: with the families on the half-period quotient, the factor 3 : −1 comes out exact with no adjusted amplitude

Claude track, 21 December 2026. Follows [Pass 13041](PASS13041_ROUND.md). Script: `toe_pass13042.py`, data `data/toe_pass13042.json`.
No new parallel commits.

## 1. The embedding was the problem

Passes 13039–41 placed the families (three flux units) on the same torus as the partners (twelve), joined by a flux-9 Higgs. That
embedding produced the fixed mix (√3−1)/2 and the tuning of Pass 13041. The covering picture of Pass 13026 says something else: the
twelve-flux torus is a fourfold cover of the three-flux torus, and the families are the modes pulled back from the quotient by the half
periods E[2].

| check | result |
|---|---|
| E[2]-invariant twelve-flux modes | **3** |
| equal to the K = +3 triplet | 3e−15 |
| u, v on it | 1 to 5e−15 |

So **families on the quotient are exactly the K = +3 triplet.** This needs a freely acting Z2 × Z2 under which the families are invariant,
or simply families that live on the smaller torus.

## 2. Couplings and seesaw factors

| coupling of the quotient families | lands in | singular values | k_eff |
|---|---|---|---|
| Δ: constant background (e.g. 45 along T3R) | **+3 only** | equal | **3** |
| D: odd first-level profile (45 along B−L) | **A only** | equal | **−1** |
| D: fixed-point-sourced odd profile (Pass 13039) | **A only** | equal | **−1** |

The ratio k_Δ/k_D is **−3.0000000000**. No amplitude is adjusted. The 3 is |E[2]| − 1 (Pass 13036), and both couplings are identity maps
in the G162 sense, as the ansatz requires. This **reverses the downgrade of Pass 13041**: that tuning was an artefact of the same-torus
embedding.

Contrasts, for the record:

| embedding | k_eff |
|---|---|
| flux-3 families on the twelve-flux torus (13039–40) | −1.953 and −6.464 (excluded, 13σ) |
| a partner confined to one boundary sector | −3/2 for both |

## 3. Conditions that remain

1. The plain ψφX coupling must be forbidden for D. A Z2 under which X and the Σ fields are odd does this, and then Δ needs its own
   vacuum (Σ′ along T3R or a singlet+54). The passing 6D content (3, 7, 3) has the third 45 (Pass 13041).
2. The partner mass must be the exchange operator K without a self term (Pass 13026, open). On the quotient's sectors, K acts as
   Σ_{t≠0} χ(t): 3 on the trivial character and −1 on the others.
3. The odd profile breaks the 60° rotation unless the background is also odd internally (e.g. under B−L → −(B−L)). With the 120°
   rotation and the qutrit translations alone, the family group is 27 elements mod phases. The full G162 (54 mod phases) needs that
   internal oddness. This matters for the lepton δ term (Passes 13023–24).
4. Not done: the flux U(1) in the anomaly conditions.

## 4. Draft

The realisation paragraph now uses the quotient families and states the exact 3 : −1, with conditions 1–2. Recompiled.

## Status

- **Restored:** the factor 3 as a prediction, given the quotient families and conditions 1–2.
- **Open:** the self term of K, internal oddness for the full G162, the flux U(1) anomaly, and the S hierarchy.

This is not a theory of everything.
