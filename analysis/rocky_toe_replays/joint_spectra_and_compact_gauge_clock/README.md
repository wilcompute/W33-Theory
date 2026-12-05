# Joint spectral tests, projected winding, and a local compact gauge clock

This packet builds on the W33 master snapshot `f1405a37161b433f5c1762d553893c4d4a8197c0`. In particular, Pass 12795 uses a different Hamiltonian from the hard-spin L6 runs reused here; no observations are pooled across the two models. Pass 12796's scale-dependent static coupling and tuned large-spin example are not a line-width measurement or a derivation of the fine-structure constant.

| Front | Result |
|---|---|
| [Photon](photon/README.md) | Joint 5-by-5 positive spectral fit over 60 entries. At longer projection, a measure with no weight in [1.10,1.70] fits within 2.2069 marginal-error units. Every single-common-line model needs at least 3.2321. These are descriptive distances, not a joint confidence result or an exclusion of a pole plus continuum. |
| [Winding](flux/README.md) | Doubled matched projection on L4/L5 with regenerative covariance and exact L2 controls; the L4 second-winding gap shows a late plateau candidate near 1.33, but L5 does not stabilize. No bulk winding stiffness estimate. |
| [Chiral bridge](chiral/README.md) | An explicit Laurent inverse certificate lifts any already-gapped finite supercell path to weak relative U(1) curvature with a volume-uniform gap. Demonstrated on a Wilson control; all ten native transverse weak windings are separately certified zero. No explicit native-to-rectangular path or intracell fluctuation proof yet. |
| [Curvature](gravity/README.md) | Fixed physical windows on a curved simplicial star now include the area variation. A smooth source gives a nonvanishing later response; the unit-link clock provably freezes. Direct curvature-to-curvature response is still mesh-dependent, and the dynamics are scalar. |
| [Quantum scale response](scale/README.md) | A running SU(3) threshold distinguishes a physically co-moving matching boundary from a change of subtraction scale; a fixed mixing mass is invisible to the one-loop threshold but changes a second observable. |
| [Single-vector gauge clock](extra/README.md) | An engineered compact U(1) rotor tick is exactly local and Gauss-preserving. Its harmonic limit has equal transverse dispersions with full arithmetic quotient rank on every box in the 17-power tower, and no real doublers. It picks a microscopic axis, can postpone its additional anisotropy to arbitrary order, and does not establish an interacting Coulomb phase. |

The most promising near-term test is to take the explicit clock beyond the quadratic approximation. For spectral comparisons, accumulate independent joint probe blocks instead of only pointwise error bars. Nothing in this packet establishes a TOE, the selection of the clock by W33, or universal spin-2 coupling.
