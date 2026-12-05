# How local can the Heawood coherent branch correction be?

The [newest coherent handle-transfer result](https://github.com/wilcompute/W33-Theory/commit/f61caf3) gives an inverse syndrome transfer using any incident two-edge minor, but leaves a global flat choice unresolved. The previous branch comparison found that equal relaxed face rowspaces can still give distinct actions on old logical qudits. This pass finds the exact smallest data-edge footprint to undo that action.

Work with face Z checks and fixed vertex X checks. With the same two oriented lost rows as labels for both branches, let B and C be local linear sections writing the released qutrit digits. Relative transport translates old logicals by D j=(B−C)j. A compensating controlled translation has two columns in the classes of −D modulo the fixed vertex X rowspace. We count **distinct addressed edges across both syndrome columns**, not gates or circuit depth. The minimum is independent of simultaneously applying the same invertible change of basis to both ancilla registers: the support of a linear map is exactly its set of nonzero edge rows. We do not allow separately relabeling the check coordinates in the two branches.

## One-star obstruction and exact minima

On a single reversing vertex's three incident edges the map to the two released digits has rank two; its kernel is exactly the span of that vertex's X check. Hence changing the two incident edges or other local linear right inverse changes only a stabilizer, not the old logical branch action. The same argument shows that no nontrivial compensation can act on just either of the two reversing vertex stars: its old syndrome would have to be zero. The statement is about data X translations, not arbitrary higher-depth protocols with external distributed resources.

All 60,032 equal-relaxation pairs were enumerated. The outcomes below concern a footprint fixed for all two-qutrit input syndrome values, including coherent superpositions over all nine values.

| Rank of old logical action | Pairs | Minimum within union of reversing stars | Global minimum anywhere on Heawood graph |
|---|---:|---:|---:|
| 1 | 24,528 | 2 | 2 |
| 2 | 20,832 | 4 | 3 |
| 2 | 14,672 | 4 | 4 |

The original two local sections each use at most two data edges, so the uncompacted compensation always has union support at most four. Exhaustively listing every ternary shift of weight 0 through 4 is therefore sufficient: quotient each by deterministic elimination of the vertex stabilizer rows, index support masks by class, and minimize the union across the two correction columns. Signs do not affect minima because X inversion preserves support. This is an exact search, not a sampled decoding estimate. Any rank-one minimum uses one edge from each reversing star because the union solution has weight two and neither star alone suffices. Rank-two corrections within their union need four edges; allowing off-star access gives the measured one-edge saving but can require communicating an ancilla digit to a different support. The proof establishes data support, not the range or speed of that routing.

One constructive fixed-Hilbert-space protocol stores the two syndrome digits coherently, applies the inverse controlled X products using the two-star representative, then reverses syndrome transfer as needed. If two branch sections are identified, this cancels the relative unitary exactly on every syndrome and old logical state. This does not give a simultaneous flat section over arbitrary geometry loops or prove fault tolerance.

Replay: `node minimize.js > candidate.json && diff -u compensation_results.json candidate.json`.
