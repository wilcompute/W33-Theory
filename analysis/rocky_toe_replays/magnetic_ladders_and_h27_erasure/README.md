# Full-cubic magnetic ladders and erasure-resilient H27 stationary encoding

Read the incoming [parallel native variational bridge](https://github.com/wilcompute/W33-Theory/blob/0ee74c2a295c8b18be130fc146c06414491f2619/analysis/TOE_20261205_NATIVE_VARIATIONAL_BRIDGE.md), including its finite entropy response and explicit minimal reference. This continuation targets the full-cubic Maxwell crossover and tests whether losing a quantum share of the reference must destroy the stationary encoding.

- [Magnetic ladder](magnetic/README.md): exact magnetic minima on the full admissible cubic clock lattice, explicit periodic compact links attaining them, and nonperturbative finite-volume brackets on sector gaps. Along K=L² and δ/g→∞, every fixed admitted magnetic label recovers the Maxwell quadratic ladder while normalized electric stiffness tends to zero by the prior full-volume inequality. Matching even a whole labelled magnetic ladder is not enough. At K/L²=1/2 the second-to-first gap ratio instead falsifies any one-parameter quadratic fit. The statement concerns the kinetic-negligible regime and does not show sufficient joint scaling for recovery of both fields.
- [Erasure-resilient stationary H27 representation](reference/README.md): a Fourier/permutation intertwiner identifies the parallel minimal 9-dimensional reference with two qutrits carrying U⊗U. Alongside memory this is the known three-qutrit erasure code. Any surviving two shares recover the stationary logical qutrit coherently and covariantly, with an optimal two-SUM implementation of the exact reversible decoder. This is a new connection to the specific repository representation, not a novel secret-sharing code or proof of native clock dynamics.
- [Flagged-loss distinguishability](reference/README.md#exact-distinguishability-budget-under-correlated-loss): relative entropy is multiplied by the probability at least two shares survive. Equal per-share reliability gives different logical/entropy response under different correlations, with a sharp interval fixed by the marginals.

No full CI, hardware, cosmic predictions, or physical TOE claimed. The packet uses exact finite arithmetic plus analytic inequalities; it does not replace a full finite-coupling magnetic/electric/photon simulation.

## Five independent next tests

- Derive a sufficient joint electric-plus-magnetic refinement rate, rather than another necessary cutoff condition.
- Track what the flux-shell curvature degeneracy does to the neutral spectral gap when the kinetic approximation is no longer small.
- Compile the H27 covariant decoder into check-preserving local gates and inject decoder faults as well as erasures.
- Measure spatially correlated reference loss and compare the actual logical entropy response to the marginal-only bounds.
- Add reciprocal matter sourcing to the joint lapse loop and hold out a nonlinear stress response.
