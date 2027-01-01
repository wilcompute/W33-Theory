# Common quantum tree-pair readout of the intrinsic and extrinsic curvature terms

This extends the preceding quantum tree state and Weyl schedule comparator in `tree_record_collision_20261231` and `action.py`, and the parallel tree-exchange gravity identities. Established holonomy context: [Regge curvature and spin connections](https://arxiv.org/abs/1211.2166), [exact Regge Bianchi identity](https://arxiv.org/abs/gr-qc/0107031). The contribution here is a single tree-record distribution that supplies the directional weights of *both* ADM terms, a unitary phase test, and a relative-sign/weight obstruction. It is not an intrinsic derivation of the spin connection or action.

## Pair completeness gives the scalar curvature without a supplied directional quadrature

For positive edge weights z, the tetrahedral Slater state has normalized occupied one-body subspace with columns of the whitened matrix W=A^(-1/2) D sqrt(Z), where A=DZD^T and WW^T=I. Write w_i for column i. The probability that both edges i,j occur in the measured three-fermion tree is its two-point occupation determinant

    p_ij = ||w_i cross w_j||².

Thus each pair is naturally weighted by the squared area of its parallelogram in the whitened orthonormal frame. Exterior-square Cauchy-Binet gives the exact completeness identity

    sum_(i<j) (w_i cross w_j)(w_i cross w_j)^T = I_3.

For unit plane normal n_ij and any symmetric curvature operator C on bivectors, the sectional curvature is S_ij=n_ij^T C n_ij. In three dimensions the trace of C is half the scalar curvature R. Consequently, for the SAME random occupied tree S,

    E[sum_(i<j in S) S_ij] = sum p_ij S_ij = R/2.

The identity holds for arbitrary positive z and any algebraic three-dimensional Riemann tensor. No longitudinal/transverse weighting needs to be fitted, and no separate directional probability ensemble needs to be chosen. The previous exact kinetic relation uses the same p_ij:

    Kij Kij-K² = -E[P]/2, P=sum_(i<j in S) u_i u_j.

These are mathematically exact finite identities once the spatial curvature and fractional velocities are specified.

## Signed holonomy in the same finite bus comparator

For every plane pair choose frame (x,y,n) by Gram-Schmidt on w_i,w_j. Consider a coordinate square of side eps in this plane in orthonormal coordinates at a point. To provide a genuine nonconstant geometry test, use the smooth conformal metric exp(x^T H x) I, with arbitrary symmetric H. At the origin the curvature operator is C=H-tr(H)I, R=-4 tr(H), and the metric-compatible connection in the orthonormal coframe generates along a straight segment

    G = grad(f) dx^T-dx grad(f)^T, f=(x^T H x)/2.

Integrate dU/ds=G U along the four actual segments. No curvature value is used to construct these rotations; H supplies the metric. In this convention the positively oriented square rotates the circular state psi=(1,-i,0)/sqrt(2) by signed phase eps² S_ij at leading order. Conjugating by the pair frame makes the common reference state usable. A three-level rotation block can be embedded in the Q-dimensional Weyl bus of the kinetic comparator. The kinetic schedule produces its scalar phase and returns the entire bus, so it commutes with that rotation block. This is the same *bus/register* with two kinds of operations, not a claim that plain Weyl shifts alone produce the Levi-Civita connection.

Let theta=2 pi/Q and eps=sqrt(theta). On each original tree occupation branch, multiply the exact kinetic scalar exp(-i theta P) by the product of the three pair holonomies (each repeated r times, inverse if negative). Average the circular-state amplitude over the tree weights. If this complex amplitude is F_r, expansion of the actual path products gives

    Im F_r/(2 theta) -> Kij Kij-K² + (r/4) R.

The eigenphase of a generic finite loop is not always exactly its projected sectional rotation; this is a controlled small-loop limit. Even the trace-zero but anisotropically curved control exhibits nonzero finite-size errors. Replays use ODE integration, 300 actual SO(3) loops and 120 relative phase settings. The 100 additional synthetic curvature matrices verify the directional completeness for general symmetric C (equivalently arbitrary H=C-tr(C)I/2). At Q=3413 all combined readouts have absolute errors below .002 and unitarity is tested throughout.

Example z=1,u=1,H=diag(-.3,-.2,.1): the kinetic form is -1.5, scalar curvature +1.6. At Q=3413 the r=0,1,2,4,-4 estimates are -1.4999924,-1.1000291,-.7000683,+.0998413,-3.0998501, approaching their exact predicted limits -1.5,-1.1,-.7,+.1,-3.1. A second anisotropic comparator gives Kij Kij-K²=.2302158273, R=-1.6; r=4 gives -1.3700307 vs -1.3697842; r=-4 gives +1.8303180 vs +1.8302158.

## Relative coefficient nonidentifiability even at fixed exchange count

The Einstein-Hilbert ADM combination occurs for r=4 in the stated calibrations, but nothing in the supplied bus algebra, overlap tree probabilities, local covariance or total exchange count forces that choice. In fact the r=4,2,0,-2,-4 alternatives can all be realized with exactly FOUR curvature-loop slots per occupied pair: choose respectively 4,3,2,1,0 forward loops and fill the other slots by reversed loops. The reverse is the exact inverse unitary; net power of a given pair holonomy is r, including r=0. All have the exact same number of path steps and the same tree and rate marginals; the r=4 and -4 schedules can be paired by complete local orientation reversal. A history count alone does not select relative sign or weighting even in the continuum limit. Under supplied hypersurface-deformation closure and normal propagation conventions, parallel work already fixes the coefficient; this test sharpens the microscopic task of selecting that closure rather than fitting it.

An interference path integral with these conditional phases could give stationary variation of the corresponding kinetic-plus-curvature function in a large-action limit, but its history measure, admissible histories, volume factor, local constraint enforcement, orientation rule, and continuum scaling are undetermined. No Newton or cosmological constant, Lorentzian causal sign, or autonomous dynamics have been derived. The precise gain is common microscopic pair statistics for both geometric contractions plus an ordering-sensitive relative phase comparator and a fixed-cost obstruction.

Run python ordercurv.py to regenerate JSON. Uses NumPy/SciPy; no repository-local dependencies.
