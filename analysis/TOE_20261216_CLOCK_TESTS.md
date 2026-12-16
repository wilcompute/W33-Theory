# What clocks can and cannot protect

Companion to [the braid selection report](TOE_20261216_BRAID_SELECTION.md), 16 December 2026.

## 1. Can a return period act as gravitational time dilation?

Changing the seed of a reversible tape changes the number of operations to recurrence. It does not change the duration of a single operation. Two tapes can even run side by side with different periods in a flat laboratory. Interpreting a period as a lapse requires identical calibrated probes, a common comparison channel and a rule linking rates to all local processes. An integer period varying continuously on a connected region must be constant. A smooth nontrivial lapse therefore requires further degrees of freedom or a scaling limit.

Here is a test for a proposed continuum clock field. In units of asymptotic light speed one take a zero-shift static metric with lapse N and spatial metric h=psi^4 delta. Write u=psi-1. For identical reference clocks let N be the asymptotic period divided by the coordinate period at a site. If the metric describes them, static observers measure the frequency ratio N_emit/N_receive for the same ray, by conservation of Killing energy. Coordinate light speed is N/psi^2. The rate alone does not determine it.

The [static vacuum equations](https://pure.mpg.de/rest/items/item_148255_1/component/file_148254/content) are Hess_h N=N Ric_h and Lap_h N=0. Their trace gives scalar flatness and hence Euclidean Lap psi=0. Also Lap(N psi)=0. In an asymptotically flat radial exterior with psi=1+a/rho, write N psi=1+b/rho. Comparing the leading Hessian terms gives b-a=-2a, so b=-a. This fixes

\[
 N=(1-u)/(1+u),\qquad v_{\rm coord}=N(1+N)^2/4,\qquad u=a/\rho.
\]

This is the Schwarzschild exterior in isotropic coordinates with a=GM/(2c^2), on the positive lapse branch. The proper local light speed is constant. This is a consistency check against general relativity. Vacuum equations and the spatial metric form were supplied.

**Rigidity of the same ansatz without spherical symmetry.** Keep u harmonic and N=(1-u)/(1+u). Exact differentiation gives

\[
 N\,{\rm Ric}_h-{\rm Hess}_hN
 =\frac{2u\,D^2u-6du\,du^T+2|\nabla u|^2I}{(1+u)^2}
 =-\frac{u^4}{(1+u)^2}\,{\rm TF}\,D^2(u^{-2}).
\]

D and TF are Euclidean derivatives and trace removal. On a connected region with 0<u<1 this vanishes only if w=u^-2 has Hessian proportional to the identity. Commuting derivatives forces the proportionality constant to be constant. Thus w=A|x|^2+B dot x+C. Harmonicity of w^-1/2 gives 4AC=|B|^2. Positivity leaves a constant or one inverse-distance center. Two positive separated centers generically pass the trace equations but fail the tensor equation. For equal strengths 1/8 at plus and minus the first unit vector, the midpoint residual is diag(4,-2,-2)/25.

[Symbolic and finite-difference tests](toe_20261216_lapse_test.py) use a general trace-free second derivative at a point. On refining spacing 1/8 to 1/512 at (1.5,.75,.5), the one-center tensor residual falls from 4.34e-5 to 1.05e-8. The two-center residual tends to 0.010913, while its Laplacian tends to zero. [Outputs](toe_20261216_lapse_test.json) list spacing, absolute Laplacian and Frobenius residual. Matter, time dependence, anisotropic geometry or other lapse laws are outside this test.

## 2. Error-transparent implementation of the autonomous path clock

The switch quandle fits in eight binary digits per symbol. Identity on all invalid tuples extends a given permutation to a full register. On larger registers one can use a disjoint trivial extension of the rack, with all actions across different components trivial and the usual exchange of positions, to retain the braid relation. Keep the physical carriers distinguishable by path. Pack eight parallel copies of the five-qubit distance-three code across five photons, using eight internal qubits (256 modes) per photon. A single arbitrary faulty photon acts on at most one qubit of every copy. This covers coherent faults across those eight qubits by linearity. Losing two identified photons erases two known positions in each copy. This architecture replaces the single-excitation representation. Losing the only photon in an unreplicated encoding would erase the state.

Use the four cyclic stabilizers starting with XZZXI, logical X=XXXXX. For isometry V, the sixteen frames E V from the identity and fifteen one-site Paulis are orthogonal isometries. For a set L of one or two erased carriers, use 2^(|L|/2) times partial bra contraction of V against each computational string on L. These too are mutually orthogonal isometries at fixed L. The [physical test](toe_20261216_protected_braid.py) constructs all 66 frames and checks the intertwining equation on a six-site, two-route clock with a final logical X. It simulates a loss branch at three times, with unnormalized output errors below 2e-15. The test covers arbitrary logical inputs on this bit by testing both columns. A harmful ZZIII fault is decoded as a Y error at zero-based site 3, leaving a traceless logical operator.

For the large construction, tensor the appropriate frames over copies and registers. In each orthogonal syndrome or vacancy sector with frame F, embed the logical Hamiltonian as F H F*. Sum over the sectors, taking any uncoupled complement. The relation H_phys F=F H ensures a fault at arbitrary time in an initially clean block yields the same logical evolution at the endpoint followed by the recoverable error. Two ordered photon losses compose partial contractions. Missing carriers have to be represented by orthogonal vacuum flags with the correct static Hamiltonian in every surviving sector. This extends the proof to the programmed braid under ideal interactions. It is an algebraic construction. The full high-body Hamiltonian has not been built or simulated. See [error-transparent evolution](https://arxiv.org/abs/1210.8007) and [earlier ternary code analysis](TOE_20261214_CENTERED_HISTORY_ET_FAMILY.md).

With independent loss probability l and conditional single phase-fault probability p per carrier over one run, put c=(1-l)(1-p). The guaranteed correctable probability per five-carrier block is at least

\[
 c^5+5(1-l)p c^4+5l c^4+10l^2 c^3 .
\]

This counts disjoint cases, conservatively excluding mixed loss and surviving phase errors. At l=.01 and p=.002 it is 0.99956336 per block and 0.99869066 for three independent data blocks. The [table](toe_20261216_protected_braid.json) gives l,p and coverage for one, three and eight blocks. These are assumed probabilities, not hardware fidelities. A three-symbol test needs 15 data photons plus clock resources. One must additionally protect the clock, loading, interactions, detectors and recovery for end-to-end fault tolerance. Encoding an n-item permutation clock by binary index takes ceil(log2(n!)) more logical bits. Its local edges in clock space need not be local in hardware.

Bare rack gates are permutations with a finite image on fixed-size registers. They can entangle a superposition of two controls with a target on which the translations differ but do not supply arbitrary quantum amplitudes from a computational basis input. Dense universality requires added gates. Neither topological fault tolerance nor a nonzero circuit threshold follows.

## Replay

From analysis with NumPy, SciPy and SymPy, assertions enabled. The prior adjoint and braid-phase modules are imported. The switch table must be produced before the permutation-clock run. The cubic test imports the group module. Floating errors can vary.

```sh
python toe_20261216_switch_lift.py
python toe_20261216_switch_group.py
python toe_20261216_switch_cubic.py
python toe_20261216_switch_cone.py
python toe_20261216_braid_clock.py
python toe_20261216_lapse_test.py
python toe_20261216_protected_braid.py
```
