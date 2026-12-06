# Curvature dressing, optimal quadric controls, and joint recovery

Base: [f15426a](https://github.com/wilcompute/W33-Theory/commit/f15426aec56cb20662a8764a04ab7487185fc169). Reviewed the full parallel unification report, current master history, and relevant prior reciprocal-scalar and full Peierls reports. Re-ran the published Node flat-wall and recoupling entry points. This packet is additive; it does not change any earlier result or website files.

| Front | New result | Boundary of claim |
|---|---|---|
| [Quantum curvature dressing](dress/) | Finite-volume gauge-invariant Schrieffer–Wolff expansion. Virtual curvature suppresses the Wilson hopping and generates a positive spinless-link density interaction. The mixed-order anisotropic free bulk criterion is exact for its truncated symbol. | No interacting chiral continuum limit, mirror removal, or photon pole. |
| [Quadric controllability](quadric/) | Exactly 105 selectable weight-eight axes suffice and are necessary for full projective Clifford by pi/4 pulses on 52 logical qubits, with a reconstructed geometric certificate. Continuous control follows with a tunable axis. | Not a circuit-depth, fault-tolerance, or autonomous-Hamiltonian theorem. |
| [Recursive energy](recursive/) | Bounded affine microscopic energy-density obstruction survives the thermodynamic limit. A ternary-Haar response has log-periodic modulation; an incommensurate Pascal recursion gives a pure leading response with exponent 1/13. A Gaussian vacuum is a different observable. | Neither a native exponent selection nor a physical stress tensor. |
| [Defect coherence](defect/) | Exact four-defect census (81 input tuples, 1,053 output multiplicities), structural pentagon, and a concrete non-Clifford vacuum-channel reflection. | No table of all channel-gauged F-symbols or intrinsic braiding gate. |
| [Joint decoding](joint_ml/) | Exact circuit-ensemble maximum-likelihood recovery over 131,606,784 weighted two-distinct-column Pauli faults, with and without additional Gauss information. A phase collision proves syndrome and Gauss cannot be perfect. | Conditional fault ensemble with ideal ordinary stabilizer syndromes, not a hardware threshold. |
| [Extra: local versus global flatness](flat_kick/) | For a finite electric kick on the actual 40-site Singer slab, a positive density of relative plaquette fluxes is exactly independent even for coherent matter dressing. Global bare-sector survival decays with slab depth while local flux error stays fixed. | Not a long-time local transport law or interacting ground-state estimate. |

## Replay

From this directory:
- `python dress/replay.py` (NumPy)
- `node quadric/replay.js`
- `node recursive/replay.js`
- `node recursive/renewal.js`
- `node defect/replay.mjs`
- `node --max-old-space-size=1200 joint_ml/replay.js` (may instead run four sequential shards; see report)
- `python flat_kick/replay.py`

The [Schrieffer–Wolff linked-cluster theorem](https://arxiv.org/abs/1105.0675), [Kaplan's domain-wall construction](https://arxiv.org/abs/hep-lat/9206013), and [Kantor–Seress's statement of McLaughlin's classification](https://pages.uoregon.edu/kantor/PAPERS/ksfinal.pdf) are external mathematical inputs, not results this packet claims to originate. Focused local replays and proofs only; no full repository CI or physical hardware.
