# Two ways to compile the eight-site Pascal equality block

The earlier eight-block oscillator supplied an eight-site Pauli per block. Here we target its actual signed weight-64 representative. In its sign frame the 128 degree-two checks are eight K4,4 equality components; the other 40 active check rows have weights four and eight on this support. This is a pure-Pauli-sector calculation.

## Exact contact circuit

Name the four plus sites 0–3 and the four minus sites 4–7. A contact broadcast C consists of the disjoint layers (0→4), then (0→5, 4→1), then (0→6, 1→7, 4→2, 5→3). Use SUM with coefficient equal to the product of the signs of source and target. The verified conjugation C X₀ C† translates all eight signed coordinates. It also conjugates a one-site generator X₀ + X₀† to the full block generator, so a single-site analog rotation between the two SUM networks implements the exact block rotation. All 6,561 basis inputs were checked. It uses fourteen two-site SUMs of contact depth six and one single-site pulse. Within ancilla-free conjugations of a single-site drive, seven entangling gates and three disjoint layers on each side are optimal: a gate adds at most one site to the drive support and a layer at most doubles it. If only the fixed Pauli translation is wanted, eight separate one-site Pauli translations already suffice; the nontrivial compiled resource is the continuous coherent block rotation.

The endpoint commutes with the equality checks. Intermediate gates need not, and this construction is not a fault-tolerance result. It does not promise simultaneous compliance with all original checks, which an individual block flip itself violates. In the enlarged gauge model a computational-basis update x→f(x) has an exact affine extension on the check label a, namely a→a−A(f(x)−x). The check charge Ax+a is unchanged, but decomposing that affine update into separate two-register operations is not individually gauge preserving.

## Virtual contact-dimer route

Give the degree-two equality checks penalty W and the remaining checks penalty Δ. Match the two opposite sign classes inside each K4,4. Each of the four dimers is a two-memory-site contact translation. For literal gauge-invariant Hamiltonian terms in the enlarged model, a dimer is dressed by its twelve syndrome-shifting check auxiliaries as in the prior exchange packet. Therefore it is two-body **on memory**, not a total two-body gauge-dressed term. Without that dressing these are two-body terms in a penalty Hamiltonian, not exact microscopic Gauss symmetries.

The dimer sector of a block is four ternary coordinates. A subset of k translated dimers costs 2k(4−k)W in equality violations; explicit incidence enumeration over all 24 matchings per block gives additional costs (0,6,10,12,12)Δ for k=0,1,2,3,4 out of the all-zero configuration. The bare-zero fourth-order forward matrix element contribution in the equality-projected resolvent is

    −24 t^4 / [(6W+6Δ)(8W+10Δ)(6W+12Δ)].

At W=Δ this is −t⁴/(162Δ³); when Δ=0 it is −t⁴/(12W³). Each shortest history inserts four distinct forward dimers, so no lower-order path shifts the whole block, and none cancels at first appearance. At Δ>0 this is an off-diagonal resolvent coefficient at the indicated background and spectral argument, not a degenerate energy splitting; the final block carries nonzero residual syndrome, and other backgrounds give other denominators.

For Δ=0, a block factors out exactly. Its three total-translation phase sectors each have 27 states. The cut energy in units W for dimer occupancy counts n₀,n₁,n₂ is 16−sum_a n_a², with exact gap 6 at t=0. The finite-dimensional spectra are numerical. At t/W=.25, the splitting is .001258586751 W and worst low-band eigenvector leakage beyond the all-equal block is .01547518. At .5 they are .025287237412 W and .07361422. This is a local block-control benchmark, not full logical-gate performance.

## Full leading logical coefficient factorizes in a controlled hierarchy

Enable thirty-two matched dimers on the 64-site logical representative. No different check-free state is reached by a nonempty proper forward dimer subset: a partly shifted block cuts equality edges; all-uniform subsets instead have strictly positive residual cost unless all eight blocks have shifted, as the exact subset DP checks. Weight 64 and two-site supports force at least 32 insertions. At order 32 each successful history uses every dimer exactly once in the selected direction and has the same sign.

At fixed Δ>0 and W/Δ→∞, an order-32 history can have at most seven intermediate all-uniform prefixes (at total dimer counts 4,8,...,28). To attain seven, it must complete one block before starting the next. The corresponding internal denominator product gives 1/(12W³) per block after summing its 24 orders. The seven remaining denominators are precisely the eight-block subset DP with Δ-scaled energies. Every other history uses at least 25 high-energy denominators rather than 24, so is asymptotically suppressed by at least one power of Δ/W. Thus the leading amplitude of the full logical shift is

    −t^32 * [19801/199065600] / (12^8 W^24 Δ^7) * [1+O(Δ/W)].

This is an asymptotic statement about the leading perturbative coefficient, not a uniform error estimate for finite t and not an autonomous mechanism for choosing W, Δ or the controls.

Replay: `python -B verify.py ../../two_port_pascal_interface` (NumPy). Discrete assertions use exact arithmetic; floating-point last digits of the eigensolve may vary.
