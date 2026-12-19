# Loop controls, tensor pairing, residual modules and quantum flavor

These tests build on [exchange sectors](EXCHANGE_SECTORS.md) and [the oscillator proposal](FLUX_MEDIATOR.md). The independent optical construction is in [TAO_SOURCE.md](TAO_SOURCE.md). For the NumPy/SciPy tests run each named script in this directory and redirect stdout to its matching JSON. The group scripts write their JSON directly and require GAP, with mmgroup for intertwiners.py.

## A qutrit on four blocks

Take a block to be the real vector representation of O(4) complexified. The three pairwise contractions of four blocks are invariant. Normalize each pair as $\Omega=\sum_i |ii\rangle/2$. Their Gram matrix has diagonal one and all off-diagonal entries 1/4. They therefore encode a three-dimensional space. The alternating epsilon tensor is a separate SO(4) singlet. Each adjacent pair projector P annihilates epsilon and each swap S negates it. Neither mixes it into the code.

On the pairing space, $P_{12}$ and $P_{34}$ both project onto the same pairing. Together with $P_{23}$ they generate a four-dimensional unitary Lie algebra. Conjugation of $P_{12}$ by the middle swap supplies the third pairing projector. The three nonorthogonal projectors span all nine Lie directions after commutation, as checked by loop_logic.py. One way to see the closure is to commute two projectors to get an antisymmetric dyad, then commute again with a projector to recover its symmetric partner. The three independent pairing vectors yield all dyads. This requires independently timed projector pulses and access to the middle swap. The original H pulses alone close in dimension four. No protection against arbitrary errors follows.

With $e=4P$, $e^2=4e$ and $e_i e_{i+1}e_i=e_i$. A constant braid $I+ze$ requires $z(1+4z+z^2)=0$. The nontrivial eigenvalue ratios are $-7\pm4\sqrt3$, excluding a unitary constant braid in this ansatz. A standard spectral-parameter solution is

$$R(u)=I+\frac{\sinh(iu)}{\sinh(\eta-iu)}e,\qquad \cosh\eta=2.$$

The exceptional eigenvalue is $\sinh(\eta+iu)/\sinh(\eta-iu)$ and has unit modulus. Substituting into the adjacent braid relation reduces it to the hyperbolic addition formula. The numerical additive Yang–Baxter residual at (0.27,0.53) is below 2e-15, versus 0.614 for unmodified linear pulse timing. Spectral integrability alone does not supply universal topological braiding.

## Paired tensor alternative to the ferromagnetic ring

paired_tensor.py realizes a cell inside two earlier blocks. Use the scalar pair as vacuum and the five symmetric traceless products of triplet states as excitations. Direct Casimir eigenvalues are 0 and five copies of 6. Choose a gap of one, and couple like components on adjacent cubic sites by $-J(b+b^\dagger)_i(b+b^\dagger)_j$. The creation operators are vacuum-to-quintet transitions. Replacing the hard local constraint by harmonic bosons is an approximation. Number-conserving and anomalous terms both occur. With $X=(b+b^\dagger)/\sqrt2$ the stiffness is $1-4J\sum\cos k_i$, critical at J=1/12. A staggered sign transforms the antiferromagnetic case to the same expansion at the zone corner.

Use the forward difference $p_j=e^{ik_j}-1$ and let D contract the traceless tensor with p. Add a local divergence penalty giving total stiffness $|p|^2 I/6+2D^\dagger D$. In the long-wavelength axial limit the two transverse helicities ±2 have speed $1/\sqrt6$, two mixed polarizations have speed $\sqrt{7/6}$ and the longitudinal traceless mode has speed $\sqrt{3/2}$. The choice to identify internal rotations with spatial rotations is an input. The numerical test checks 342 nonzero momenta for divergence rank. Analytically a null vector of the adjoint would make a symmetric dyad proportional to the identity, impossible by rank unless that dyad vanishes.

**Obstruction.** For a continuous finite-dimensional Hermitian stiffness on these five components, a pair of low modes separated from all others by a fixed gap at zero has a continuous spectral projector there. The transverse traceless projectors along x and z differ in Frobenius norm by $\sqrt{7/2}$. They cannot both limit to that projector. Indeed spanning the TT planes over all directions spans all five components, so all five must soften if they are exact limiting zero modes. A finite divergence penalty changes speeds and cannot isolate the desired two. This argument assumes a nonsingular kinetic metric and ordinary unconstrained tensor coordinates. Gauge constraints and singular effective variables deserve separate tests.

## Constructing the last 24 regular copies

intertwiners.py removes the 84 free coordinate orbits and the eight pairs recorded in packing.json. From 7188 remaining axes remove the trace direction on the 24 diagonals by requiring zero sum there. Choose 24 integral seeds (NumPy default generator seed 422, int16 entries from −2 through 2 before trace correction). Translate all by each of the 192 quotient words. The output stores the word tree, seed and exclusions, so construct(422) regenerates the entire matrix in the chosen order. The script verifies every generator edge on every vector. The word indexing uses the basis permutation convention decoded from mmgroup.

GAP rank modulo five is 4608, proving rational and complex independence by a nonzero minor. Seed 421 only gave 4596 modulo five. The resulting map from 24 regular copies into the trace-free remainder is injective and equivariant. After these and the earlier 92 copies the complementary dimension is 2579. Orthogonal projection gives a complement for the signed permutation action. This exhausts the complex capacity established by quotient.py.

leech_test.py compares the coordinate permutation module of the Golay automorphism subgroup on the 24 Leech frame coordinates. Its degrees are 1+2+3+3+3+6+6, each constituent once. The final complement has capacity for 16 such modules. The index on the 24 constructed seeds is freely chosen. In fact the diagonal action on regular tensor any 24-dimensional module is isomorphic to 24 regular copies by untwisting the second factor on group element g by its inverse. Thus existence cannot identify a privileged Leech lattice or Conway extension.

## Quantizing the angular selector

flux_rotor.py solves the periodic rotor with $-\kappa\partial_\theta^2+D(\theta)n+J(\theta)(b+b^\dagger)+\epsilon D(\theta)$ using the Pass 13000 shapes. It also allows all three shape coordinates to tunnel between two nearby values each, with offsets (0.01,0.01,0.02) and hopping 0.001. These are illustrative inputs, not fitted uncertainties. This is a reduced collective-coordinate model. It omits global orientations and a derivation of the CP² kinetic metric.

For $\kappa=0.00002$ and zero pair force, the even-sector effective angle $\arccos\langle\cos\theta\rangle$ is 93.291° and 93.104° on branches 12 and 3. Doubling the angular grid from 192 to 384 and increasing the oscillator cutoff from five to seven changes each by less than 0.001°. The standard deviation of the cosine is about 0.20, so these are broad states. The smallest tunneling splittings approach numerical precision. The even projection is explicit and its residual is checked. The CP-odd expectation vanishes by parity although the RMS is nonzero. With shape tunneling and $\kappa=0.0002$ the angles are 92.891° and 92.725°. At the smaller kinetic coefficient a +0.01 pair term moves them to 102.69° and 103.05°. CP symmetry permits this term. Even a symmetry preserving the oscillator number and its D-dependent spacing preserves D itself. Protection remains open.

## Test prompted by the Pass 13001 reservation

For three independent nonorthogonal rays W, $A=W\,\mathrm{diag}(-1,0,1)W^{-1}$ generates a holomorphic projective flow fixing them. Any independent triple works. These eigenvalues are illustrative. A deterministic quantum channel fixing each pure ray has a Stinespring isometry taking $w_i$ to $w_i\otimes e_i$. Inner products force identical environment vectors for all overlapping pairs. As W spans the qutrit the channel must be identity. Thus a nontrivial such flow needs another interpretation, e.g. classical order parameters or conditional evolution.

ray_channel.py gives the smallest uniform generator shift making this example contractive, hence a no-jump implementation. Equal-success unambiguous mapping to orthogonal labels requires $W^\dagger W\ge pI$ and is attained by $\sqrt p W^{-1}$. At the fitted flux angles the optimal probabilities are 0.9873% and 0.7418%. This test only concerns single-copy quantum state readout.
