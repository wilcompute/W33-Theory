# Off-critical quantum propagation, local recoil, and three finite geometry controls

This is a reproducible research packet, not a TOE derivation. It extends [the previous fixed-link spectral packet](https://github.com/wilcompute/W33-Theory/tree/8cf6bf91fc9b224190625347e656050ff9c317df/analysis/rocky_toe_replays/finite_link_spectra_and_curved_refinement).

| Front | Result | Replay |
|---|---|---|
| Cubic photon test | Finite-β off-RK reweighting on isotropically growing cubes suppresses transverse weight, but responses do not yet scale as a dominant linear photon. Projection-time drift and weight collapse are measured instead of fitted away. | [Derivation and data guide](off_rk_cubic.md), [producer](ice_fk.cpp), [matrix calibration](fk_calibrate.py) |
| Local FCC recoil | The full matter-plus-mechanical charge is exactly conserved and scattering survives. Real gapless acoustic emission persists, so this is not a gravity solution. | [Proof](fcc_local_recoil.md), [replay](fcc_local_recoil.js) |
| Curvature-adapted Regge | Every nontrivial geometric subdivision of a curved hinge fails vacuum stationarity. The relaxed adaptive solve can free the original vertex by flattening the geometry, not by restoring a curved gauge mode. | [Derivation and controls](curved_vertex.md), [gradient witness](curved_hinge_split.js), [relaxed solve](curved_vertex_adaptive.js) |
| Four-sector spectrum | For the physical reduced dual model at h/J=.10, the four-state cluster width shrinks by 8.5× from 3×3 to 4×4. Native matter winding terms on those sizes are not negligible and were not diagonalized. | [Proof and bounds](finite_twist_ed.md), [replay](finite_twist_ed.js) |
| Flat Wilson torons | At least nine locally certified simple closings along a flat-holonomy path, leaving every plaquette unchanged. A one-axis crossing continues to a local phase wall. | [Details](wilson_flat_toron.md), [replay](wilson_flat_toron_map.py) |

## Parallel context

Read the new [toroidal caging energy bound](https://github.com/wilcompute/W33-Theory/blob/55bdaeecbaba202cc8de5db263d0ce093aa85620/analysis/TOE_20261203_TOROIDAL_CAGING_ENERGY.md) and the [gauge-reduced surface flow and memory test](https://github.com/wilcompute/W33-Theory/blob/55bdaeecbaba202cc8de5db263d0ce093aa85620/analysis/TOE_20261203_GAUGED_SURFACE_FLOW.md). The latter finds two gauge-reduced ground cochains when the dual graph is bipartite, but a local gauge-invariant edge observable distinguishes them. This is independent of the volume-dependent *twist* splitting studied here; a ground-state count is not a proof of encoded topological memory in either case.

Two recent primary preprints on smooth rectangular-lattice chiral measures are discussed in [literature scope](literature_scope.md); neither is automatically applicable to the rough native Wilson example.
