# Joint quantum records and orientation agreement

Starting commit da272827d. The parallel update 3ea589f5a reserved Pass 13181 with an empty diff. The work builds on [the star packet](../record_flux_20261231/README.md) and reads the prior torus generator directly. Run `python -B verify.py` here with NumPy and the adjacent exchange_volume_20261231 folder present. This regenerates results.json.

**Central result.** A whole-graph amplitude built from maximal minors corrects the old-phase leakage of the separately normalized local update. Each birth contributes at most one oriented phase to every minor. This makes the error coordinates decodable blockwise even with arbitrary correlations among them. Those same coordinates permit comparisons that need reveal only disagreement. With supplied feedback and an initial phase reference the signs can converge coherently while leaving logical histories untouched.

| Report | Code and tests |
|---|---|
| [Global record channel](memory.md) | global_channel.py, old_memory.py, extension.py and joint.py test the failed conditional rule, full determinant, online exterior update and logical reference fidelity |
| [Alignment](alignment.md) | consensus.py, filter.py, scaling.py and cat_vote.py test sign inference, a gap with a supplied global check, and quantum versus sign-resolving voter dynamics |
| [Other physical discriminators](discriminators.md) | geometry.py, gravity.py and families.py test W(3,3), length response, orientation bias and E6 family/mass constraints |

## Which claims survive

* Exact recovery on the specified determinant channel applies at arbitrary finite growth depth. The new physical choice of instrument matters. Coherent extension requires access to the old exterior state or re-encoding. General physical noise and erased growth order are outside the proof.
* The comparison can preserve a coherent superposition of opposite signs. Neither an absolute sign nor a thermodynamic arrow follows. We supply the dissipative feedback, a conditional clock convention and fresh comparisons. The passive unbiased determinant did not align the signs.
* W(3,3) describes the projective Weyl measurements of two check trits. Incidence alone erases inversion. The geometric action fails a flat-subdivision check. The minimal neutral texture has a charged-mass obstruction.

The core distinction is between learning a disagreement and learning a direction. The four-region numerical control gives the same classical consensus with either choice, but only the former retains the initial global phase.
