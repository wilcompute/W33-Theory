# Modular kinematics, complex poles, and four independent falsification tests

This packet is a research replay, not a proposed completed TOE.

| Front | Result | Evidence |
|---|---|---|
| Exact modular constraints and complex amplitudes | An exact solvable 3D mixed local probe sees a transverse gapless Maxwell pole and an optical modular line. The modular gauge law is exact but the Maxwell sector is supplied. | [Derivation and controls](hybrid_poles.md), [replay](rotor_and_poles.py) |
| Fixed-lattice stress | A normal FCC resonance connects degenerate states with unequal free currents. No exactly conserved charge continuously connected to the free one exists with the fixed onsite quartic, even if the charge is nonlocal. | [Proof](fcc_charge_resonance.md), [exact replay](fcc_charge_resonance.js) |
| Curved vacuum refinement | Uniformly shape-regular geometric refinement of the unequal-deficit saddle fails stationarity in new edge directions, yet the Hessian pulled back to coarse variables agrees exactly. | [Local stars](kuhn_refinement.js), [projected Hessian](kuhn_projected_hessian.js) |
| Matter-sector selection | An energy-cut estimate excludes wrong spectator blocks for −1/6≤g≤1/8, with gap margin >.0399 per wrong site for the stated Gauss-penalized model. | [Proof](spectator_selection.md) |
| Wilson flux arrangement | Homometric spatial controls test whether low-order flux information can diagnose the full determinant family. | [Wilson analysis](wilson_homometry.md) |

Extra controls: a cyclic qutrit link permits a ±3 integer dipole without violating its modular Gauss law, while the hard lift forbids it. For a supplied free TT mode the double-curl curvature response has **two** nonzero residues, both |s|³/2: a useful low-momentum tensor gate distinct from the photon test.

## Refinement identity

In any fixed coarse simplex, a fine edge with endpoint barycentric difference w_i has squared length `s_f=-Σ_{i<j} w_i w_j s_ij`. With consistent global order and inherited face subdivisions this is a single linear map P. The bulk and boundary Regge actions match on that embedding: coarse hinge areas partition and all new interior non-inherited hinges are flat. Hence `S_f(Ps)=S_c(s)` and `P^T H_f P=H_c` exactly. However any inserted vertex in the relative interior of one coarse curved hinge sees its deficit only. Shifting all incident squared edge lengths by u gives `dS/du=(δ/4)Σ ℓ_opp/h_opp`, with all signs the same. For the Kuhn barycentric hinge vertex with six subtriangles, this is `δ Σ s_side /(4 A_hinge)`. The two tested fine residuals do not shrink when the mesh spacing goes to zero. Bounded normalized Hessian on the fixed compact shape/star neighborhood then rules out o(1) relative stationary repairs for those fixed deficits. It does not rule out solving for a different geometry or using a different action. [Bahr and Dittrich's improved-action construction](https://arxiv.org/abs/0907.4323) integrates out dynamical fine lengths; that is distinct from the geometric pullback here.

Inputs compared with the parallel reports [Dec 2k](https://github.com/wilcompute/W33-Theory/blob/e73e9434e3596e2585eaabe03831a51d69d9db9d/analysis/2026-12-02k_refinement_information_Cartan_universal_free_stress.md) (local CSS logical dynamics, exact free stress, refinement map) and [Pass 12781](https://github.com/wilcompute/W33-Theory/blob/e73e9434e3596e2585eaabe03831a51d69d9db9d/analysis/PASS12781_ROUND.md) (finite-size characteristic and leading-order caging controls). Local complex propagation compatible with modular checks does not invalidate the all-size obstruction for a single finite-field stiffness operator.

Core replays: `python rotor_and_poles.py`, `python tensor_curvature_control.py`, `python spectator_selection.py`, `node fcc_charge_resonance.js`, `node kuhn_refinement.js`, `node kuhn_projected_hessian.js`. Outputs archived beside the scripts. Sources are standalone and do not depend on other report code.
