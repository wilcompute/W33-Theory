# The minimum dimension law for sharing quantum metric and phase curvature

The user proposed that W33 may describe a single qutrit input/output process rather than two simultaneous carriers. This independent investigation tests a precise version of the idea that one quantum record may carry both geometry and gauge curvature. Background [quantum geometric tensor experimental definition](https://arxiv.org/abs/1906.01462), [geometric metric–curvature inequality](https://arxiv.org/abs/1906.02213), [mixed state geometry](https://arxiv.org/abs/2305.07597). Existing repo includes Gram polar reconstruction and non-Abelian record curvature; scoped search did not find this dimension/minimality statement. The result is local differential geometry, not a physical identification of electromagnetism with Berry curvature.

For normalized pure ψ(x) in C^D, let J be the D−1 complex-dimensional horizontal derivative matrix for m real coordinates. Q=J†J=g+iF/2, g real positive definite, F real antisymmetric (choice of Berry sign convention). Normalize B=g^−1/2 F g^−1/2/2. Its real skew canonical blocks have singular values λ_j, each repeated twice; an odd leftover coordinate is zero. Q is congruent to I+iB, so positivity forces 0≤λ_j≤1. Each saturated λ_j=1 produces exactly one complex null direction. Thus

 rank_C Q = m − #{j: λ_j=1},  D_min=1+m−#{j: λ_j=1}.

Necessity follows from rank J≤D−1. Sufficiency is constructive at a point: factor Q=J†J with that rank and choose ψ(x)=(1,Jx)/sqrt(1+||Jx||²). This gives the requested metric and curvature at x=0. There is no global integrability or curvature-field equation implied.

Consequences:

* For one pure qubit, a three-dimensional positive metric is impossible.
* One pure qutrit can give a full three-dimensional metric, but it forces exactly one saturated skew block, λ=1. Hence in a g-orthonormal frame the length of the curvature pseudovector is exactly 2. In particular flat U(1) curvature is impossible with nondegenerate spatial metric. It cannot freely model low arbitrary magnetic fields at a fixed spatial metric.
* Four levels are necessary and sufficient at a point to support any 3D g and any F obeying the positivity bound (including F=0), and five for arbitrary four-dimensional positive metric with F=0.
* One pure qutrit parametrized by four independent metric coordinates forces both skew blocks to saturate. The positive quantum metric cannot itself provide Lorentzian signature. Any identification with spacetime needs a causal/indefinite structure elsewhere.

Single-qutrit input/output subtlety: a pure normalized Choi state of a trace-preserving qutrit-to-qutrit channel must come from a unitary (one Kraus operator). A tangent to its unitary process is vec(iUH)/sqrt(3), H Hermitian, remove its trace for horizontality. Q_ab=tr(H_a H_b)/3 is real for every pair. Thus the pure unitary process can carry an eight-dimensional positive metric but its Abelian Berry curvature is identically zero locally. This does not rule out non-Abelian holonomy or mixed-channel geometry.

Conversely purification geometry is not automatically an observable channel geometry: choose the Stinespring isometry V(x)=|e(x)>⊗I for an arbitrary normalized environment ray. The reduced channel is exactly the identity for every x. By choosing |e(x)>=(1,Jx)/norm as above, its purification realizes the same g=I and arbitrary allowed F, all with identical input/output channel. Therefore assigning gauge or metric curvature from a process dilation requires physical access to the retained records or an invariant construction. This is directly relevant to temporal self-entanglement and hidden memory; it is not an anti-ontology test by itself.

512 random tangent controls, 120 explicit feasible factorizations (max residual 1.22e−13), 64 qutrit-unitary tangent Gram controls (imaginary residual <1.65e−16), 15 distinct identical-channel dilation checks. This exact pointwise dimension and identifiability result constrains a proposed shared record law without supplying a gauge potential or metric dynamics.

Replay python record_geometry.py.
