# Family selection and the neutral adjoint problem

20 December 2026. Follow-up to [Hexagon channels](HEXAGON_CHANNELS.md), [Pass 11927](../../analysis/PASS11927_FOURIER_SPURIONS.md) and [Pass 13021](../../analysis/PASS13021_ROUND.md). For the gravity and radiation tests see [Null lift](NULL_LIFT.md). Run the linked Python files here with NumPy and SciPy, redirecting standard output to the corresponding JSON. Run central_filter before mediated_gap. flux_guard imports the repository's Pass 13021.

## 1. An obstruction and an induced interaction

[central_filter.py](central_filter.py) reconstructs the previous representative and evaluates all five S4 characters on every overlap shell. We still average over the opposite regular translations. For a weight w_k on score k, subtract w_0 everywhere, which leaves the ordering on nonconstants unchanged. The central adjacency eigenvalue on the doublet minus that on the standard T is

    (5 w_1 − w_2 − 2 w_4 + 3 w_6)/3.

It is nonnegative for every nondecreasing rule, by writing the numerator as 5w_1 + (w_6−w_2) + 2(w_6−w_4). Consequently T cannot be the unique lowest nonconstant Laplacian sector under any such rule. Raw overlap gives 13 versus 26/3. The previous score-four shell is a special choice. A smooth band B=4r(1−r), r=k/8, gives T first for powers B^p with integer p≥3. Indeed the comparison reduces to 5(7/16)^p+2(3/4)^p < 2. The sign and axial sectors also lie below T in adjacency.

[mediated_gap.py](mediated_gap.py) gives one explicit statistical model realizing a transition. Place an angle at each vertex and two complex Gaussian variables on each unordered pair for every translated copy of the graph. The pair kernel has unit diagonal and real off-diagonal √(λ B) cos(θ_i−θ_j). All kernels are positive for 0≤λ<1. Each complex Gaussian integral contributes the reciprocal determinant. After subtracting the aligned value, the effective action per pair is

    log[1 + λB sin²(θ_i−θ_j)/(1−λB)].

Its quadratic weight is λB/(1−λB). Average the action over copies. In the resulting adjacency the eigenvalue of T minus that of the doublet is exactly

    λ(35λ²−77λ+36) / [(λ−1)(3λ−4)(7λ−16)].

The unique interior crossing is (77−√889)/70 ≈ 0.674055671. Above it the aligned Hessian's lowest nonconstant space has dimension nine, three copies of T. The sign eigenvalue is −2w_4, the axial eigenvalue is below T by (4w_4−2w_2)/3. At λ=0.9 the T and doublet Laplacian values are 31.4750 and 35.0079 before the common Hessian factor of two. Below the crossing the doublet leads for positive λ. This is a conditional mechanism. The mediator, variance-shaped coupling, copies and alignment are postulates. No mass offset, chiral assignment or relation to the torus flux follows from the crossing alone.

## 2. Nonflat Higgs profiles and a hidden sensitivity

[flux_guard.py](flux_guard.py) checks all 169 waves with |n|,|j|≤6 against the independent grid overlap in Pass 13021. In its square torus conventions the compressed wave is

    exp[−π(n²+j²)/6 + iπnj/3] Z^(−j) X^n,

where X advances one basis state and Z has entries exp(2πia/3). Maximum entry error 5.56×10⁻¹⁵ or less. This uses the established magnetic translation mechanism, see [Abe et al.](https://arxiv.org/abs/1404.0137).

Every profile periodic under both one-third translations has only modes in 3ℤ². Its compression is exactly scalar. Products and local scalar functions of invariant profiles retain that property. The positive test 1+0.45(cos 6πx + cos 6πy) and its fourth power gave traceless maximum entries below 2×10⁻¹⁵. A fundamental 45% cosine gave 0.1333. These statements assume the same three modes on both sides. Symmetry breaking in the states or elsewhere in the action can invalidate the protection.

The proposed small arrow at n=4 is sensitive to multiplication before compression. Multiplying cos(8πx) by 1+0.45cos(2πh x) gives the ratios below relative to the original traceless maximum.

| h | ratio |
|---:|---:|
| 3 | 580.59336 |
| 6 | 121.48562 |
| 9 | 1.00202124 |
| 12 | 1.0000000000031 |

All four profiles individually give scalar couplings. The difference comes from the sideband 4−h. For positive profiles of mean one with Fourier support in hℤ², every coefficient has modulus ≤1. The absolute relative change of the coefficient for the positive wave is bounded by the sum of exp[−π((4+hi)²+(hj)²−16)/6] over all nonzero integer pairs. The conjugate wave occupies a different Weyl channel. mediated_gap sums through magnitude five on each axis. The omitted tail for h≥9 is below 10⁻⁴⁰⁰ by comparison with a geometric series starting at |4−54|. Thus h=9 bounds the change below 0.009 and h=12 below 1.22×10⁻¹¹ in this setup. These tests do not compute a full strong-CP loop correction.

## 3. Which particles actually see the flux?

[flux_index.py](flux_index.py) constructs the 240 E8 roots and adds the Cartan. Under Spin(10) × SU(4) the adjoint branches as (45,1)+(1,15)+(10,6)+(16,4)+(conjugate 16,conjugate 4), see [the branching table](https://arxiv.org/abs/hep-ph/0407267). Every 45 root has zero internal coordinates. A family flux commuting with Spin(10) in this SU(4) cannot give the 45 three Landau zero modes. With fundamental charges (3,−3,0,0), a charged 16 and a neutral Higgs 16 cannot couple to this neutral 45 in a flux-invariant local trilinear. In contrast the 10 contains opposite charges. The proposed common torus overlap therefore needs additional matter, symmetry breaking or another source for the partners. Neutrality does not exclude massive neutral excitations.

A single traceless family generator also has zero net 16 index on one torus. On three factorized tori we searched flux entries from −3 to 3 and inverse-area weights 1 through 4, requiring a (3,±1,±1) row of product 3, two zero-product rows, tracelessness, zero slopes and a neutral fourth row. Ten ordered-geometry hits including rescalings, with the middle two rows sorted. One example is

    (3,−1,−1), (−3,3,0), (0,−2,1), (0,0,0),    weights (1,1,2).

The sum of the row products is three. This is a local index candidate only. Pairwise column inner products −12,−3,−1 give nonzero second Chern data, so a flat torus with no compensating contributions fails the integrated heterotic Bianchi identity. A zero index need not imply absent vectorlike modes. The 45 obstruction survives.

The earlier 5:20:30 count gives no ten-dimensional anomaly cancellation by itself. For conventional chiral N=1 supergravity plus super Yang–Mills, the irreducible gravitational anomaly requires gauge dimension 496. Five individual generators, five copies of 45 and one E8 all fail if interpreted as the whole gauge algebra. A tower block need not count generators. Even satisfying the dimension test leaves factorization, global consistency and the mass spectrum to demonstrate. See [Green and Schwarz](https://doi.org/10.1016/0370-2693(84)91565-X) and [Adams et al.](https://arxiv.org/abs/1006.1352). No complete quantum action is claimed.

## 4. Phase and withheld angle

[phase_hold.py](phase_hold.py) keeps the four charged branches and the H/20 convention. Replace the heavy tensor by μI+s(S+exp(iφ)H/20), with real μ,s,φ. Right singular vectors of the complex symmetric neutrino matrix give mixing moduli and the rephasing-invariant J. We minimize the old residual for sin²θ12, sin²θ13 and the square root splitting ratio only, using 36 starts per branch. The previously seen sin²θ23 target 0.480±0.030 is excluded from this optimization. This is an internal diagnostic on known data, not a prospective blind trial.

For training χ² < 10⁻⁶ the distinct held-out results rounded to five decimals were

| branch | sin²θ23 |
|---|---|
| 0 | 0.00887, 0.03273, 0.36373, 0.49796, 0.79075, 0.94717 |
| 1 | none found |
| 2 | 0.21831, 0.44517, 0.70424, 0.78591, 0.93256, 0.93337, 0.98823 |
| 3 | 0.81995, 0.90419 |

The branch-0 solution at 0.49796 has |J|≈0.01661. The closest recovered branch-2 value misses by 1.16 standard deviations. Conjugation flips J with identical training observables. Choosing the answer closest to the withheld angle would reuse it. The multiplicity of roots defeats a unique phase prediction. The numerical search is incomplete, and the JSON best field merely sorts training errors, including floating-point ties.
