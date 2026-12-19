# The octad sign, a logical axis action and a two-polarization test

Starting point is 59be9f544 and SPIN_AND_FLAGS.md. This report separates three permutation actions, an assumed dynamics, and two flavor exclusions.

## A sign shared by matchings, logical operators and a spin representation

Let G be the order-192 Mathieu stabilizer of the second support configuration in octa.json. Its projection on the six octads is the full order-48 signed coordinate permutation group in three dimensions. Let d be the determinant sign of that three-dimensional action and p the permutation sign on the three opposite pairs. The following statements apply to this representation and the first nativeatlas in tomotope.txt.

* The subgroup preserving this atlas is exactly ker(dp). The two atlases in its G orbit are exchanged by elements with dp negative. All four published tomotope generators occur in the image on the twelve matchings. The equality follows by checking all group elements, without a choice of isomorphism between order-96 groups.
* On proper rotations the six-point permutation representation with constants removed has character f-1, where f counts fixed octads. This differs from spin two on 12 of 24 rotations. Its twist by p has character (tr R)^2 - tr R - 1, the symmetric traceless tensor character. All 24 equality checks are exact. In the signed Parker construction below the dp sign appears on the six octad labels after one rephasing. Linearizing these labels with that sign and removing the signed constant line realizes the five-dimensional representation. The sixth line is not invariant pointwise when the sign is negative.
* A binary CSS representation constructed from the cocode kernel has the same three-axis permutation. Thus on proper rotations the sign needed in the preceding character identity is the parity on the three nonzero logical Z operators. In particular it is also the atlas exchange sign. The axis action detects permutations only, losing individual axis reversals.

The original Leech signs and the Parker signs are different constructions. In sections.py the signs needed to restore the oriented Leech vectors after each coordinate permutation are actual Golay words. All 192 permutations lift this way, versus 64 pure permutations of the signed rays. The compensation words obey the composition law on all pairs. The Leech lift does not imply splitting through the Parker loop.

## Lifting and controlling the ambiguity

In the standard Parker automorphism extension the kernel is the 12-dimensional binary cocode. We identify the cyclic and mmgroup versions of the Golay code by graph canonicalization and test equality of all 759 octads. The section solver is the existing analysis/toe_20261218_monster.py method. It checks the multiplication relations against unknown generator cocodes. There is no section over G, nor over any of its three index-two subgroups. This statement concerns this projection. It does not forbid other Monster embeddings.

For a lift with kernel B, B must be invariant under the projected group. kernels.py generates all cyclic submodules by orbit closure of every nonzero vector, then generates their sums in increasing dimension. Every invariant subspace is such a sum. For each candidate it reduces the linear relation errors modulo B. Over G the only invariant subspaces in dimensions 0 through 3 have counts 1,0,1,1. The first success is dimension three. The smallest order is therefore 192 times 8 = 1536. The kernel is noncentral. Each index-two subgroup separately admits a smaller order-384 lift. This is distinct from taking its order-768 preimage inside the chosen group. The order-48 control configuration needs only a central factor of two.

For G the extra kernel acts trivially on all six octads. Require that a common sign on these six labels can be obtained by rephasing them. We test the four possible characters 1,p,d,dp of the octahedral image. twists.py adds linear equations for the six rephasings. Only 1 and dp work for this minimal kernel. For each, the homogeneous solution space projected to generator cocodes modulo B has dimension nine. Conjugation by the cocode already supplies all nine, leaving a single class for each sign, under this equivalence. lift_classes.py checks these ranks. This does not classify lifts lacking the common-sign property.

| Character | Fixed in 196883 | Fixed over atlas subgroup preimage | Fixed over proper rotation preimage |
|---|---:|---:|---:|
| 1 | 233 | 393 | 393 |
| dp | 191 | 367 | 367 |

The full fixed dimensions distinguish the two embeddings even under Monster conjugation. verified_lift.py checks the spin choice through all 1536 elements and all generator products in MM. The two proper-rotation restrictions have the following multiplicities after taking invariants under the kernel of projection onto proper rotations.

| Character | scalar | sign | E | T1 | T2 | dimension |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 393 | 338 | 732 | 938 | 982 | 7955 |
| dp | 367 | 364 | 732 | 952 | 968 | 7955 |

This large multiplicity is a warning against identifying one physical spin-two particle from a group character alone.

## Two logical qubits

Let C be the extended binary Golay code, K the order-eight kernel, D the annihilator of K inside C and P the subcode of C constant on each of the twelve intersection duads. The dimensions of P and D are 7 and 9, and P is contained in D. Each nonzero member of K has minimal cocode weight four. The octad syndromes have counts 87 for zero and 96 for each other value. Of the 87, 39 lie in P. The remaining 48 form one G orbit and split 16 per nonzero coset of D/P.

Take X checks P and Z checks D perpendicular in the full binary length-24 ambient space. This gives two logical qubits. The three nonzero X cosets each have weights 8,12,16 with multiplicities 16,96,16. Exhausting Z words of weights one and two gives exactly twelve undetectable nontrivial weight-two words and no weight-one words. These twelve words are precisely the intersection duads. Group the duads by which of the three opposite axes their defining two vertices omit. The four duads in each class give one logical Z label, distinct across classes. This gives the equivariant identification with the axes, hence the full S3 logical permutation group. The distances are dX=8 and dZ=2. The weight-two weakness matters. These checks do not imply fault-tolerant implementation.

## What replaces a bijection between the two sets of 3240

Use the projective four-space model (vector dimension five) with dot product over F3. There are 36 norm-two root lines, 45 norm-one points and 40 isotropic points. The 40 totally isotropic lines represent the dual quadrangle's points. Coherent root triples are induced paths in the nonorthogonality graph. Witting triangles are triples of mutually disjoint isotropic lines. The common order-51840 reflection group is transitive on the first set and has orbits 360 and 2880 on the second. These have four and one common transversals respectively. No equivariant bijection exists.

The root triple stabilizer has smallest orbit eight in each target. Schreier enumeration gives nine minimal relations to the small orbit and twelve to the large one. Three of the former have 45 components. There is an explicit explanation. Each path span contains three mutually perpendicular norm-one points, canonically ordered by being nonorthogonal to one, two or three of the roots. Each such point is perpendicular to the lines of eight small-orbit triangles. These three choices produce the three relations, each component a complete bipartite graph on 72 and 8 objects.

There are 270 unordered orthogonal triples of norm-one points. Each completes uniquely to an orthogonal five-frame. There are 27 frames, ten triples per frame, six orders per triple, two root paths per ordering. Thus 3240 = 27 times 10 times 6 times 2. The frame intersection graph has parameters (27,10,1,5), verified by its adjacency identity A² = 5I - 4A + 5J. This recovers the complement of the Schlaefli graph from the path geometry. These facts use incidences, not a reconstruction of complex phase signs.

## Local field and clock tests

Assume a real symmetric traceless tensor field in three spatial dimensions, first-order spatial symbol linear in momentum, real skew-adjoint before multiplying by i, with proper octahedral covariance. This supplies thirty coefficients. selector.py uses exact rational matrices, including the nonorthonormal tensor basis metric. Two generating rotations give rank 28. Requiring preservation of transverse traceless (TT) states at momentum (1,1,0) costs one further dimension. The surviving symbol is proportional to [cross(k),h]. It preserves TT for every k since cross(k) annihilates k. In a frame with k along the third axis it squares to minus four times squared momentum on the two-dimensional TT plane. The helicities are plus and minus two. The overall speed and imposition of TT are inputs.

For a spatial difference momentum q define A=cross(q), D(h)=A h A^T and C(h)=i[A,D(h)]/2. This symmetrized curl of the double curl annihilates longitudinal and pure-trace shifts. It is transverse and trace-free by construction. A double curl alone leaks trace in the explicit vertex test. C is self-adjoint in the real-space inner product. On TT it squares to |q|^6. It supplies a local higher-derivative interaction in a continuous-time lattice Hamiltonian. With Y=C(h) use the kinetic and gradient energies plus the sum of

    g tr(Y^3)/3 + u tr(Y^2)^2/4.

The nonlinear force is -C(g Y² + u tr(Y²)Y). The quartic with u positive bounds the local interaction below. field.py tests the energy derivative and evolves a periodic 9 by 9 by 9 grid to time two with g=.08 and u=.02, using velocity Verlet. At step .01 relative departure from free evolution is .30008. Maximum relative energy drift falls from .000297 to .0000742 on halving the step. Final divergence and trace errors are below 2e-16. The odd grid avoids exact zone corners. The TT conditions are placed on the initial data. Linearized constraint preservation does not establish nonlinear spacetime diffeomorphism invariance. Every coupled tensor leg carries three derivatives, suppressing soft emission. Independent source coefficients are allowed. This model does not derive an equivalence principle or Einstein gravity.

The q component used here is (45 sin k - 9 sin 2k + sin 3k)/30. Its factor after extracting sin k is strictly positive. Thus the two-component Weyl Hamiltonian has eight zeros on the momentum torus, with alternating orientation. For a four-component control add an anticommuting Wilson-type mass (sum_i (1-cos k_i))²/8. This leaves only the origin massless, preserves cubic symmetry, and breaks axial symmetry away from zero. The time update is the Cayley transform with unit time step. Its spatial inverse is generally nonlocal. At radius .1 the sampled phase-speed spread is 6.85e-9 over 4096 directions and four controls. The common phase speed is about .999168. The symmetry and accuracy gains do not prove strict causal locality, a single chiral species or universal limiting speed. The finite derivative coefficients, Wilson coefficient and step are design choices.

## Flavor diagnostics

For A=W diag(a) W* and B=W diag(b) W* with real weights let G=W*W. Suppose B is invertible and the three eigenvalues lambda of A B^{-1} are distinct. With T=G12 G23 G31 the following scale-independent identity holds.

    |Im T| / det G = |det[A,B]| / (2 |det B|² product_{i<j}|lambda_i-lambda_j|).

Indeed the commutator between the two outer W factors has entries (a_i b_j-b_i a_j)Gij. Its determinant has just the two oriented triangle terms. In particular any common real Leech frame, even after real anchored filters, gives zero CP violation for Hermitian mass sectors. The benchmark needs J about 3.38e-5. This alone excludes the proposed joint fit within that real ansatz.

For a common amplitude filter with positive factor t along a normalized column j the Gram update before renormalization is G plus (t²-1) G[:,j]G[j,:]/Gjj. Its determinant scales by t² and its triangle imaginary part by t^4. Column renormalization cancels in the ratio. Thus the ratio scales by t². The independent Hesse and 30-degree Witting triangle controls both give 1/sqrt(12). Inverting the quark pencil, four branches have complex spectra and twelve have ratios from 11.09 to 163.61. For each real branch the ratio fixes t if filtering back to either target. All three anchors still fail, with minimum worst absolute overlap errors .1314 and .2088 respectively. This is a benchmark test for one anchored filter. The continuous witness from result.json passes the scaling check.

For the lepton test use the same positive charged inverse spectrum (1,.511/105.658,.511/1776.86) as leptons.py. Write A as a sum of three unit-column projectors with positive weights. If T is the sum of weights and z is the sum excluding the largest, the second elementary symmetric polynomial of A obeys e2 >= .75 z(T-z) since the absolute overlaps are at most .5. The larger quadratic branch violates z <= 2T/3. Thus z <= .006846. Project the eigenvector equation for the unit eigenvalue onto the complement of the dominant column w. The sum of the remaining projectors has spectrum in [0,z], so its off-diagonal block has norm at most z/2 by subtracting zI/2. After rephasing, the electron ray e is within epsilon=.003423 of w.

For inverse Majorana matrix B=W diag(b) W^T let M=B^{-1}. Then Mw is proportional to a conjugate dual column. Consequently |w^T Mw| = c ||Mw|| with c the reciprocal dual norm. Its minimum for a given Gram pattern is sqrt(det G/(1-a²)), where a is the smallest overlap. With beta=||Me|| and largest neutrino mass mmax, triangle inequalities imply

    |e^T M e| >= (c-2 epsilon) beta - (c epsilon + epsilon²) mmax.

Compare with the phase-aligned upper bound sum |Uei|² mi. flavor_bound.py bounds both sides by monotonic endpoint values on 100000 intervals per pattern using the NuFIT 6.0 central inputs of leptons.py. The checked exclusion endpoints are 3.972, 12.958 and 5.355 meV for the path, positive trine and negative mixed patterns respectively, normal ordering. This is floating-point arithmetic with explicit margins, not an experimental confidence interval. No existence above the endpoints is inferred.

## Reproduction

Run from this directory. Save standard output of triangles.py, frames27.py, selector.py, tensor_clock.py, field.py, flavor_bound.py and cp_test.py to the corresponding JSON names. They use NumPy, SciPy and SymPy. Keep the previous results and sources in place. For the Monster branch use Python 3.12 with mmgroup 1.0.8, igraph 1.0.0, NumPy 2.5.5 and SymPy 1.14.0. Run sections.py, kernels.py, traces.py, twists.py, lift_classes.py, verified_lift.py, compare_lifts.py, spectrum.py and syndrome.py in that order. These write their own JSON. sections.py reuses the solver prefix of analysis/toe_20261218_monster.py. igraph canonical labeling can change across versions. Then run check_pass.py for output consistency.

Background: [mmgroup standard extensions](https://mmgroup.readthedocs.io/en/latest/api.html), [quadrangle duality](https://backoffice.biblio.ugent.be/download/3217960/3226926), [Cotton-York complexes](https://arxiv.org/abs/2311.16077), [lattice doubling](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.59.2397), [NuFIT inputs](https://arxiv.org/abs/2410.05380). Repository comparisons include the December 18 tomotope, Monster and rank-five notes, the Witting interference paper, and the earlier inverse-pencil results in this directory.
