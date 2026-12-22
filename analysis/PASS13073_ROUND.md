# Pass 13073: the family structure is self-similar under length doubling (flux 3 -> 12 -> 48, 4^k copies), not under tripling; Fibonacci on the heterotic worldsheet; one-photon hybrid entanglement realises the factor-3 twirl; the exchange clock gives the GR lapse with the spatial field

Script: `analysis/toe_pass13073.py`, data `data/toe_pass13073.json`.

## 1. Self-similarity across flux scales
Irreducible triplets of <rotation, qutrit translations X^(N/3), Z^(N/3)> on the N lowest modes of the hexagonal torus:

| flux N | 3 | 9 | 12 | 27 |
|---|---|---|---|---|
| triplets with the family group (27 mod phases, orders 1/3 : 1/26) | 1 | 0 | **4** | 0 |
| other blocks | - | groups of 9 (abelian), singlets | - | groups of 9, singlets |

The qutrit translations commute (the Heisenberg structure is lost) exactly when 9 divides N. **The family qutrit recurs at N = 3 x 4^k** (half-period covers, lengths doubled), with 4^k copies at level k. It does **not** recur at 9 or 27. The self-similar ladder has scale factor 2 in length.

## 2. Where Fibonacci lives
E8_1 contains G2_1 x F4_1 as a conformal embedding. Every heterotic worldsheet current algebra E8_1 therefore contains the Fibonacci theory. A physical (spacetime) G2 sector would need, for example, a G2 bundle in the hidden E8 (gauge group F4). It is not part of the present content. Open.

## 3. Photonic experiment
The OAM circuit (Pass 13072) generates G162/centre. Verification: measure the 54-element group by process tomography of D, S, F Q^-1 C Q F^-1 and J on a qutrit; fidelity target > 0.95 per gate (typical for OAM qutrit gates).

## 4. Self-entanglement and the factor 3
K = 4 P - 1 with P the projector onto a maximally entangled two-qubit state (Pass 13036). Single-photon hybrid entanglement (spin-orbit: polarisation x two OAM values) prepares exactly such states inside **one** photon. So the factor-3 twirl can be realised on a single photon's two degrees of freedom: the 'self-entanglement' route.

## 5. Emergent time
The parallel track's signed exchange-count rate (1-u)/(1+u) (CRYSTAL_GRAVITY.md) equals the two-field static solution's lapse N = (1-a/r)/(1+a/r) for u = a/r (Pass 13058). With the spatial field psi = 1 + a/r added, this gives beta = gamma = 1 and M_ADM = M_Komar. **The exchange clock reproduces GR's proper-time rate in the static weak-to-strong field**, provided the spatial conformal field is present. Dynamics remains open (Pass 13059: tensor needed; Pass 13070: closure O(a^2)).

This is not a theory of everything.
