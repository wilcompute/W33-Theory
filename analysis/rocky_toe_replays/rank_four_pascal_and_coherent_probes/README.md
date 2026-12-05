# Higher-rank Pascal geometry, physical parity probes, and soft transverse narrowing

Follow-up to [204d535](https://github.com/wilcompute/W33-Theory/commit/204d535d4ed43708d1215ae1f962368ea322f5f0). Scope is exact finite combinatorics, specified stochastic/Pauli models, and a perturbative spectral result.

| Front | Verified result | Main limitation |
|---|---|---|
| [Pascal codes under matched noise](noise/) | 52-edge square torus has 1.82× lower leading balanced failure at matched per-edge noise, 22.29× lower at matched expected errors per block. The 21-edge Császár torus wins in the asymptotic pure-X channel. | Ideal syndrome, independent uniform nonidentity X or Z events per sector. |
| [Rank-four q-Pascal](pascal/) | Colored Singer gluing works for rank four. Rank-four binary heptagon maps have genus 31; four cycle orders are simple on both sides and give (3,4) qutrit-CSS distances. | The order is a supplied symmetry-breaking datum. |
| [Noisy quantum timing checks](timing/) | Explicit verified parity-cat circuit: 29,980 single extraction-fault cases in the 12-check plan, 12,392 accepted. No decoder conflict, including arbitrary correlated extraction Paulis and the gauge-preserving carrier fault set. | Ideal outgoing syndrome, offline retry, not a native gauge-local layout or unrestricted carrier fault model. |
| [Neutral rotor inlet probe](route/) | One endpoint query suffices when the return permutation is a transposition; otherwise two queries identify the permutation. Reversal rule passed all 102,144 directed changed-face genus-preserving moves. | Addressed root, separate neutral carrier and reversible schedule. |
| [Transverse mode narrowing](spectrum/) | In the toy Maxwell-spin model, the order-detuning-squared soft spread scales as L^-8, whereas the unfiltered coefficient grows at least as L². | No uniform finite-detuning pole or realistic interacting electromagnetic continuum derived. |

**Extra falsifier.** The rank-four binary Singer surface and binary-power triangulated three-torus have exactly the same K15 skeleton and graph Laplacian. The surface edge code has 62 logical qutrits; the three-torus has 3. This isolates a concrete failure of any rule using only graph/spatial counts or one-skeleton spectra to recover higher-cell structure. Changes in cyclic ordering can also change the dual distance while preserving the skeleton, counts, and genus.

The full repository CI suite was not run. Each subdirectory documents the corresponding standalone replay and the mathematical scope.
