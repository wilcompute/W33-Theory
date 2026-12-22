# Pass 13080: one three-family E6 spectral cover on the elliptic CY3 over F1 (h21 = 243), with room for the hidden bundle; landscape estimate (one vacuum below 1e-120 needs quintic flux radius sum n^2 <= 121); stop mixing |X_t/M_S| < 1.25; Fibonacci string-net T-cost bounds; two photons host 7 Fibonacci strands; on hexagonal fibres the rotation-commuting family translations are global 3-torsion sections exactly when g = a^2

Script: `analysis/toe_pass13080.py`, data `data/toe_pass13080.json`, test `tests/test_toe_pass13080.py`.

## 1. A Calabi-Yau threefold for the E6 x F4 content

Friedman-Morgan-Witten SU(3) spectral covers (commutant E6):

- N_gen = lambda eta.(eta - 3 c1), with lambda in Z + 1/2 and eta = c1 mod 2.
- Conditions: eta - 3 c1 effective, and eta with b >= r a.
- Hidden room: 12 c1 - eta effective.
- Scan: F0, F1, F2 (h11 = 3, h21 = 243) and P2 (2, 272).

**Exactly one solution: base F1, eta = 8S + 9E, lambda = 3/2, eta.(eta - 3c1) = 2, so N_gen = 3.** It leaves 16S + 27E for the hidden bundle (for G2 -> F4) and five-branes. P2 has none (a(a - 9) cannot be 2 or 6 with a odd).

Scope:
- Effectiveness is necessary, not sufficient, for an irreducible spectral cover.
- The second Chern class's base part and the G2 hidden bundle are not constructed.
- Three-generation FMW models on Hirzebruch bases are known in the literature (Curio; Donagi-Lukas-Ovrut-Waldram). This is our content placed there, not a new class.

## 2. Landscape statistics

- **dS fraction:** from the 13077 inverse design, binned by |W0|, the dS-minimum fraction averages 0.34% (0-1.6% per decade).
- **Typical vacuum energy:** the geometric mean of the per-bin medians is V_typ ~ 4e-22 M_P^4.
- **Vacua needed:** one vacuum in (0, 1e-120), with a flat prior near zero, needs N_vac >= 1.1e101.
- **Quintic lattice:** the exact theta-series count reaches this at **sum n^2 <= 121**.

This is a standard landscape estimate. It assumes the flat prior and that the 13077 model's statistics carry over to the threefold; it explains nothing about why Lambda is small beyond selection.

## 3. Stop mixing at tan beta = 1

The threshold is (3 y_t^4/16 pi^2)(X^2 - X^4/12) = 1.33e-3 (X^2 - X^4/12) in the corpus normalisation (y_t = 0.514 at mu0). Keeping M_S within x3 of mu0 requires

**|X_t/M_S| < 1.25, or 3.23 < |X_t/M_S| < 3.64** (the second window lies around the X^2 = 12 zero).

With A_t ~ m3/2 ~ M_S in gravity mediation, O(1) mixing must sit in the first window. Generic but not automatic.

## 4. Fibonacci string-net preparation cost

| code distance | qubits (honeycomb) | T lower bound (magic, M2 0.155/qubit vs 0.415 per T) | T upper (F-move circuits, eps = 1e-6) | raw states (15:1) |
|---|---|---|---|---|
| 3 | 27 | 11 | 3.4e4 | 5.1e5 |
| 5 | 75 | 29 | 9.4e4 | 1.4e6 |
| 7 | 147 | 55 | 1.8e5 | 2.8e6 |

- The lower bound uses the golden-chain magic density as a proxy for the string-net. It is heuristic: M2 is not a strict monotone for all stabiliser protocols.
- The gap between the bounds (3-4 orders) is the room for better compilation.

## 5. Two photons

Each photon carries polarisation x OAM{-1, 0, +1} (6 modes).

| strands | dim | fits a prefix/suffix split over two photons |
|---|---|---|
| 6 | 13 | yes |
| 7 | 21 | yes |
| 8 | 34 | no (best 5 x 8; photon B needs 8 modes, e.g. 4 OAM values) |

- For the 8-strand middle cut, only sigma4 and sigma5 cross between photons.
- A word with c crossing gates succeeds with postselected probability (1/9)^c, e.g. 1.2% for c = 2. Braids local to one photon are deterministic.

## 6. Outside the box: global family translations on the fibres

- The hexagonal fibre has 9 points of order 3. Exactly **3** of them (0, and (1/3, 2/3), (2/3, 1/3) in lattice coordinates) are fixed by the 120-degree rotation.
- These are exactly the family translations that commute with the family rotation: R T_t R^-1 = T_{omega t}.
- On a j = 0 Weierstrass fibration the rotation is x -> omega x, fixing O and (0, +-a). On **y^2 = x^3 + a^2**, the tangent at (0, a) meets the cubic in x^3 = 0, so (0, +-a) are 3-torsion **sections**.
- **The rotation-commuting family translations exist globally over the base exactly on the g = a^2 locus (Z3 Mordell-Weil torsion, hexagonal fibres everywhere).**
- Over F1 this locus has about 42 complex-structure moduli and 86 invariant flux integers. One vacuum below 1e-120 then needs sum n^2 <= 1203. That is still a landscape, but a thinner one.

Not checked:
- the type IV fibres along a = 0 and their resolution (which changes the Hodge numbers);
- whether the spectral cover of section 1 survives on this locus.

## Status

Not a theory of everything. Advance: a concrete threefold (F1 base) carries three E6 families, and the hexagonal family structure has a precise global home (Z3 torsion sections). Open: G2 hidden bundle, irreducibility and stability of the cover, the resolved torsion locus, and gravity dynamics.
