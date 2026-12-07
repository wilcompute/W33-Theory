# Moving Weyl nodes, unpinned relays, and temporal fault collisions

Follow-up to [fast-channel mass alignment and product-check readout](../fast_channel_cut_bounds_and_paired_checks/README.md). Reviewed and preserved the incoming [finite exchange geometry](../../finite_exchange_geometry_20261207/README.md) and [winding and causal-depth refinement](../../finite_exchange_geometry_20261207/RECONCILIATION_AND_WINDING.md). The incoming rail model is pinned; the construction here introduces magnetic plaquette motion. The packet's calculations are explicit controls, not a full interacting TOE or repo-wide CI.

## 1. Trade a finely tuned Dirac mass for two Weyl nodes that can move

Let \(P_f\) project onto the bare fast flavor and \(P_b\) onto the shared massive combination. The remaining normalized light flavor \(s\) has fast weight \(\eta=.25\). Supply the local 4-band Hamiltonian
\[
H(k)=M\,\sigma_z\otimes P_b+{\boldsymbol d}(k)\cdot\boldsymbol\sigma\otimes P_f,\qquad
{\boldsymbol d}=(v\sin k_x,v\sin k_y,z_0-\cos k_z+2-\cos k_x-\cos k_y).
\]
Use \(M=1.25,\ v=1.6,\ |z_0|<1\). In the bare slow/fast basis the slow block is \(M\eta\sigma_z\), which is invertible. At zero energy the Schur complement of that block is exactly \({\boldsymbol d}\cdot\boldsymbol\sigma\); the rank-one shared term cancels algebraically. Therefore the only zeros on the full momentum torus are \(k_x=k_y=0,\ k_z=\pm\arccos z_0\). The zero-space flavor is \(s\), and projection gives velocities \(\eta v,\eta v,\eta|\sin k_z|\) and slow-channel pole residue \(1-\eta\). The remote bands at each node are at \(\pm M\). A full projected-occupied-bundle lattice Berry flux on small surrounding cubes independently gives opposite Chern numbers \(+1,-1\).

A momentum-local charge conjugation constraint \(C=i\sigma_y\mathcal K\), with all flavor projectors real, gives \(CH(k)C^{-1}=-H(k)\). It can be implemented on the number-conserving half-filled comparator by charge conjugation composed with lattice inversion. It fixes the two middle bands at opposite energies. While translation is retained, a small regular perturbation maintaining the symmetry and the sphere gaps cannot erase an individual node: if the interior were gapped its occupied bundle would extend across the ball and have zero sphere Chern number. This is not an all-order many-body pole theorem; in particular, the argument does not rule out Green-function zeros under interactions. See [the Weyl-band benchmark of Wan et al.](https://doi.org/10.1103/PhysRevB.83.205101) and [an interacting Green-function caution](https://arxiv.org/abs/1406.0843).

For a concrete interaction, put \(U(n_{f,+}-1/2)(n_{f,-}-1/2)\) on the fast orbitals. The first-order Hartree–Fock self-energy is \(U(I/2-\rho_f)\), with \(\rho_f\) the fast block of the Brillouin-zone averaged occupied projector. Charge conjugation fixes \(\operatorname{Tr}\rho_f=1\), and twofold rotational symmetry removes its off-diagonal sector. Thus the self-energy is a fast \(\sigma_z\) shift, moving the zeros rather than gapping them. The replay evaluates \(U^{-1}\Sigma_z=.4021897\) on a \(32^3\) grid. At \(U=.25\) the nodes shift from \(\pm1.5707963\) to \(\pm1.4700787\); transverse speed remains .4 and axial speed .24873. This is one first-order correction, not a solution of the interacting many-body spectrum.

Negative control: a period-two fast \(\sigma_z\) modulation \(w\) folds the opposite nodes together and gaps them. The zero-energy Schur complement in the folded zone reduces to an ordinary fast Weyl pencil with longitudinal valley mass \(r_\perp I-\cos k_z\,\tau_z+w\tau_x\), where \(r_\perp=2-\cos k_x-\cos k_y\). With \(0<|w|<\sqrt3\), no zero survives anywhere: vanishing transverse sine requires a zone corner, and \(r_\perp=0,2,4\) cannot equal the corresponding allowed eigenvalue magnitude \(\sqrt{\cos^2 k_z+w^2}\). The smaller folded-point gap is .00497012 for \(w=.01\). The mechanism therefore buys robust masslessness in a translation-symmetric weakly perturbed comparator, **at the cost of an opposite Weyl node**. It is not a protected single Standard Model family or a derivation of its small masses.

Replay with NumPy: core/weyl.py.

## 2. Magnetic plaquette motion can coexist with the relay doublet

[Exact Gauss parameterization and finite-size replay](relay/README.md). Signed rail fluxes move with a bounded magnetic shift and compensate adjacent rung fluxes. The independently soluble model has an all-size hard band, and local gauge-preserving dressing yields actual charge–rail correlations without changing its spectrum. A separate bare electric junction term was tested in 15 sparse eigensolves through 93,312 Gauss states. Finite-size results do not prove a uniform gap for the bare coupled model.

## 3. The curvature ambiguity now has on-shell tests

[Scalar scattering proof and rational replay](lapse/README.md). To first order in curvature-squared EFT terms, minimally coupled distinct scalar scattering sees independent \(t^2\) and \(s^2+u^2\) structures after subtracting the common Einstein pole. The result is exactly unchanged by trading the Ricci operators for induced matter contacts under field redefinition; only invariant combinations are observable. A scalar-dependent coefficient additionally opens a five-point process invisible in the elastic tree-level channel around zero scalar background. This is an on-shell EFT discriminator, not a prediction of the microscopic coefficient or a vacuum-graviton test.

## 4. Wilson matter with genuinely quantum disk links

[Finite quantum disk replay](chiral/README.md). This uses a two-dimensional Wilson-Chern control with a one-dimensional connected boundary and dynamical Z3 links, not a production three-dimensional chiral model or a compact Coulomb photon claim.

## 5. Temporal faults can hide a charge pattern that no reordering can repair

[Full-record collision and independent-guard replay](faults/README.md). Existing record products and repetition cannot distinguish certain inherited logical bursts from transient physical single-carrier Z patterns. The temporal witness uses two post-CNOT physical faults and restores the data residual while matching all verification and readout distributions. It is conditional on an inherited burst, not a demonstration of two physical faults failing from clean input.

## Extra: Fano color order has a second tunnelling scale

Use the same local pair-incidence energy as the previous pass and equal single-bit kinetic amplitude \(-h\), with penalty units fixed to one. On each of the four stabilizer orbits of shortest ground-to-ground moves, the replay sums **every** shortest ordering with exact integer-scaled denominators, \(F(S)=\sum_{i\in S}F(S-i)/E(S)\) with no denominator at the endpoint. It verifies that no proper mask along those histories is itself a ground state. The width-12 edge coefficient is \(657472069/578680200\). The two width-16 orbit coefficients are \(1.519161577\) and \(1.544721992\) (exact fractions saved). Just using peak barriers would miss this difference between the two width-16 orbits.

At order 12 the adjacency within either color-parity component is the line graph from the preceding result, of degree 14 and second eigenvalue 8. The within-component gap begins with \(6t_{12}h^{12}\). The alternating group acts transitively within each component and an odd permutation exchanges them, so their uniform states have matching diagonal corrections. The leading intercomponent symmetric/antisymmetric splitting is \(2(21t_{16,a}+7t_{16,b})h^{16}\). Thus the ratio of leading gaps is \(12.53213361h^4\), or .00125321 at \(h=.1\), even though the shortest cross-component routes have a *lower* maximum barrier. These are leading finite-system coefficients, not an exact finite-\(h\) splitting or a macroscopic observed mass. Replay: core/fano_tunnel.py. Background: [generalized Heawood tori](https://arxiv.org/abs/2307.11859).
