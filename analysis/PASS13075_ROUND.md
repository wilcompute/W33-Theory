# Pass 13075: correction of 13074's bundle count (spacetime Fibonacci and six Delta pairs CAN coexist; five-branes never help); the K4-crystal wave travels at 1/sqrt2 per shift, isotropically and strictly inside an anisotropic light cone 0.895-1.155; a hexagonal de Sitter branch exists as the T2/Z6 form of the known dS4 x S2 flux window; the tick is 3.65 Planck times under the corpus's conditional coupling; one-photon test budget

Scripts: `analysis/toe_pass13075_bundles.py`, `analysis/toe_pass13075_cone.py`, `analysis/toe_pass13075_more.py`; data `data/toe_pass13075_*.json`; test `tests/test_toe_pass13075.py`.

## 1. Five-brane escape -> correction of Pass 13074

Pass 13074 used n26 = (k2 - 14)/2 for a G2 bundle (commutant F4). That formula was **wrong**. With the index rule n_r = T(r) k - dim r and moduli h(H) k - dim H, the 6D gravitational anomaly H - V + 29T = 273 closes for every split only with **n26 = k2 - 7**. Known-answer controls are SU(2)^2 (12,12), SU(2) 24, E8 24, SU(3) 24 and 13061's (22,2), all at 244 = 273 - 29. Each five-brane carries one tensor and one position hyper.

| k1 (SU(2), first E8) | k2 (G2, second E8) | n56 | n26 | >= 6 Delta pairs | 9 families |
|---|---|---|---|---|---|
| 17 | 7 | 6.5 | 0 | yes | no |
| 16 | 8 | 6 | 1 | yes | no |
| 15 | 9 | 5.5 | 2 | no | no |

- **A spacetime Fibonacci (F4 at level 1) sector and the Z12 ALP's six Delta pairs coexist at (16,8) or (17,7) with no five-branes.**
- The (9,0) family content needs nine 56s, i.e. k1 = 22, leaving k2 = 2 < 7. So Fibonacci and the chosen (9,0) content are exclusive.
- Five-branes lower k1 + k2 = 24 - n5 and never help (maximum n56 drops to 6 with one brane).
- 13074's "mutually exclusive without five-branes" is withdrawn. Its escape route (five-branes) was also wrong.

## 2. Gravitational-wave speed versus the exchange-clock cone (resolved)

The K4-crystal steps come from CRYSTAL_GRAVITY.md (edge length sqrt2). The light cone of any walk on a periodic graph is the maximum cycle mean of u.v over closed walks of the quotient.

| direction | acoustic speed / shift | light cone / shift | ratio |
|---|---|---|---|
| [100] | 0.70711 | 1.00000 | 0.707 |
| [110] | 0.70711 | 0.94281 | 0.750 |
| [111] | 0.70711 | 1.15470 | 0.612 |
| all (2e5 directions) | 0.70711 | 0.8946 - 1.1547 | <= 0.790 |

- The "2" of 13073/13074 is the [100] cone per pair of shifts. The wave's sqrt2 per pair is in the same units. **The acoustic wave is isotropic at order k and strictly subluminal relative to the lattice cone in every direction** (at most 79% of it), so lattice causality is respected with room to spare.
- The sampled maximum group velocity over all bands (0.693) does not exceed the acoustic value.
- The physical c must be defined by the wave, not by the cone.
- At order k^3, theta/k = sqrt2 (1 - c2 k^2) with c2 = 0.042, 0.084, 0.097 on [100], [110], [111], a spread of 0.056. For GW170817 (|dc/c| < 1e-15 at 100 Hz) that allows any lattice spacing below about 6 cm, so it is no constraint at Planckian spacing.
- Whether light rides the same branch (which would make c_gw = c_gamma exactly at leading order) is not derived.

## 3. A hexagonal de Sitter branch (known form, new realisation)

Reducing 6D Einstein-Maxwell-Lambda on T2/Z6 gives a 4D Einstein-frame potential, with x = 1/R^2:

V = a x - b x^2 + c x^3

- a = Lambda6 > 0.
- b = 2 pi chi - sum of positive brane tensions. The cone deficits at the order-6, 3 and 2 points sum to 4 pi, so chi = 2: T2/Z6 is a sphere.
- c = n^2, from the flux.

There is a minimum iff b^2 > 3ac, and V > 0 there iff b^2 < 4ac. The window **3ac < b^2 < 4ac** gives a metastable dS4 (checked at b^2/ac = 3.2, 3.6, 3.99, with AdS at 4.1). The 60-degree rotation fixes tau = e^{i pi/3}, so the shape modulus that killed every earlier symmetric construction (13056-13061) is frozen by the orbifold.

**This is the known dS4 x S2 flux branch of Bousso, DeWolfe and Myers (hep-th/0205080), who find stable dS x S^q only in a narrow flux window. Only the hexagonal Z6 realisation is ours.**

Caveats:
- Lambda6 > 0 needs a non-supersymmetric 6D vacuum.
- The string-theory 6D dilaton is not stabilised.
- Flux tunnelling and decay to nothing are not computed.
- The window does not explain why Lambda4 is small; it needs b^2 tuned to 4ac.

## 4. Newton constant: the speed conversion is now fixed

Independently reproduced from CRYSTAL_GRAVITY.md: cell volume 32 and far field G(r) ~ 2/(pi r). The corpus's conditional G_eff = a c^4/(6 pi E0) left "the speed conversion" open. Section 2 fixes it: c = a/(sqrt2 tau), with a the coordinate unit and tau one shift. With E0 = hbar/tau (one exchange quantum per tick):

**tau^2 = 3 sqrt2 pi t_P^2, so tau = 3.651 t_P, and the edge is 2 c tau = 7.30 l_P.**

This is conditional on the corpus's identification u = (extra count)/72 and on E0 = hbar/tau. It is a consistency statement, not a prediction of G.

## 5. One-photon test of K = 4P - 1: budget

The measurement gives <K> = 4F - 1. Spin-orbit separable states have F <= 1/2, so <K> <= 1.

- With q-plate conversion 0.95-0.99 and OAM-sorter crosstalk 1-5%, F = 0.915-0.983 and <K> = 2.66-2.93.
- Statistically, 2-12 detected photons already exceed <K> = 1 by 5 sigma, so systematics dominate.
- **Honest scope:** the two degrees of freedom of one photon can be non-separable classically (classical-entanglement beams give the same numbers). The test checks the operator K and the factor 3. It is not a test of nonlocality or of a quantum universe.

## Status

Not a theory of everything. The cosmological-constant size, the dilaton and the photon-graviton speed equality remain open.
