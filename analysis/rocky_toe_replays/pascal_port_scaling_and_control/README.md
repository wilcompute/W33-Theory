# The two-port Pascal interface is rank-dependent, and its cost can be traded

Follow-up to [5f171e3](https://github.com/wilcompute/W33-Theory/commit/5f171e32c2468dc4d1039763a319dd98624af1bd). The intervening [parallel Singer transport report](https://github.com/wilcompute/W33-Theory/commit/f968936) treats a different 130-qubit, distance-eight incidence code under pure coordinate permutations. Its distance-preserving path is compatible with the rank-six ternary result here: our faster path deliberately decodes one conjugate pair to a single physical coordinate and is not distance preserving.

| Test | Result |
|---|---|
| [Next Pascal rank](rank8/) | All 127 rank-eight two-port separations are correctable, even with the original orbit retained. So are up to 12 consecutive ports. Rank-ten tests imply correctability of every pair of balls alone. |
| [Smallest two-port support](minport/) | Optimal size 64, with as few as two propagation coordinates. All nine minimum X and Z representatives are common and split across the exclusive neighborhoods 32–32. |
| [Gauge-compatible exchanges](exchange/) | Actual contact matchings attain order 32 with two-memory-site terms and order 16 with connected four-memory-site terms, using supplied gauge-check ancillas. |
| [Finite strength](finite/) | Pure-site perturbation gap 7 Delta; certified bandwidth ≤1.19e-20 Delta at h=7 Delta/256. An exact eight-block reduction gives a separate eighth-order control and finite-strength numerical spectra. |
| [Check switching](switch/) | An explicit 644-SUM, two-SWAP move transports a logical to an adjacent port and restores all checks, at intermediate distance one. |

These are finite constructions and exclusions, not a native TOE interaction, a scalable protected processor, or full repository CI. The most important negative result is the failure of rank-six port activation to scale automatically. The most important positive result is that the fixed-code perturbative cost can be reduced with a specified larger term set, but not without paying in spatial support or protection.
