# Six-swap return, spatial rank and a fully gapped exchange walk

Follow-up to [exchange_hierarchy](../exchange_hierarchy_20270101) and [record_sector](../record_sector_20270101). Run python -B verify.py with NumPy and SymPy. The replay uses a temporary copy and both sibling packets. The exact certificates use integers and rational root isolation. Numerical controls are recorded separately.

## Result and scope

The previously selected shortest-return orbit is one dimensional. That is a property of the boundary optimum, not a general obstruction to having both a hierarchy and three mobile directions. Here the original W = SASB has all three directions and a positive global gap without adding a carrier, a mass matrix or a frame average. Its coins are (1,3,2) and (3,1,2) divided by sqrt(14). No experimental data enter. The new choice follows from a discrete rule below. Dynamics selecting that rule in a vacuum remain open.

Use the chord g=|sin(arg W/2)|. Coefficients in the table multiply squared momentum deviations in g². They measure band curvature, not group velocity at the minimum. Momentum is modulo pi per coordinate.

| record block | minimum location | global g | x and y | z |
|---|---|---:|---:|---:|
| 1 | 0 | 1/sqrt(7) | 3/14 | 4/14 |
| 4 | 0 | .0259986089167 | .0085995143 | .0194210182 |
| 5 | 0 | .000269783084583 | .0140932457 | .0315146203 |
| 3 plus 3' union | (pi/2,pi/2,0) | .0371535862750 | .0354070754 | .1231296988 |

This spectrum is anisotropic. The two triplets are certified as a union. No claim that the branches are observed particles or that there are only three families. The full localized register keeps all multiplicities.

## Deriving the two count vectors

The four outgoing labels have three perfect matchings. Label each by the mate of port zero. For each matching give the two ports of the pair containing zero a plus sign and the other pair a minus. The three resulting columns X are orthogonal, with X^T X=4I. This constructs the tetrahedral phase chart from the labels. Using independent commuting phases and a translation interpretation is an assumption. No metric spacetime or gravity follows from the count alone.

The complete-graph exchange generator on the three matching amplitudes is L=sum_{i<j}(I-Pij)=3I-11^T. Since L²=3L, its first positive real nonidentity unitary evolution occurs at time pi/3 for unit exchange strength. It is I-2L/3, exactly the previous reflection. A real readout condition and equal generator strengths are required. Continuous evolution alone does not choose the readout. This is a second construction of the familiar Grover coin.

The shortest closed register histories are six swaps alternating between two different ports (previous selection.py). After cyclic rotation and reversal there are six possibilities, the six edges of K4. Grouped by matching they supply two addresses per channel. Redirect one address between channels in one branch and take the reciprocal transfer in the other. This gives (1,3,2) and (3,1,2) up to permutation. Both are the first nontrivial integer reflection with all channels positive. Indeed if a+b is constant and the sums equal N, then 3 divides N. N=3 forces equality and N=6 leaves one nontrivial positive orbit. Allow a zero and the N=3 orbit recovers the old (0,2,1). law.py also tests higher floors. Counting equal coherent contributions as amplitudes, imposing a one-address transfer and requiring positivity are physical hypotheses. The return trace itself does not perform the redirection.

## Why the history count 60 matters

routing.py checks all 720 correspondences of K4 edges with the six Sylow-five addresses in the previous record. Exactly two respect the even blank stabilizer A4. They give the same matching colors. Under A5 there are 15 balanced seed colorings in that orbit. A specified transfer gives 15 times two distinct histories. After renaming colors by multiplicity, the sign Cij Cjk Cki on the three addresses outside the largest color is constant, using the previous signed conference matrix. Cyclic transfers have one sign and anticyclic transfers the opposite. Reversing the conference convention reverses this naming.

The 60 words of multiplicity (1,2,3) split into two 30-element orbits. Unsigned permutation transport fails to reproduce the original register. There is a precise repair. Give the two equal entries in the size-two color an ordering, and multiply by minus one on an order reversal in exactly one orbit. records.py finds matching C2 stabilizers in the two orbits. On one the stabilizer acts trivially and on the other by sign. The 60 images of their normalized equal superposition are orthonormal. This implements Ind(1) plus Ind(sign) = Reg(A5) from C2 and intertwines all 12 allowed exchanges, verified by integer matrices. The multiplicities change from (2,2,2,4,6) to (1,3,3,4,5). Either orientation convention works. The sign rule is extra information and real, so by itself gives no complex CP phase. This is a change of record basis, not evidence that every individual localized word is a localized permutation.

## Four probes reconstruct both quantities

For the normalized regular trace at fixed momentum define R(k)=Tr(W(k)^3)/240. Only the alternating six-swap words survive. Each gives its matching product cubed and the accumulated phase of its six shifts. Opposite pairs contribute conjugate phases. Thus

    R(k) = sum_i (a_i b_i)^3 cos(6 k_i)
    p_i = cube_root((R(0)-R(pi e_i/6))/2) = a_i b_i
    s² = (1-sum_i p_i)/2.

For nonnegative coins the rank of -R''(0) is exactly the number of common active matchings. Each such direction affects the trace. If a matching is absent in A its phase never enters. If absent in B remove that phase of SAS by diagonal congruence, leaving B fixed in the skew pencil. This gives the converse for the spectrum. The trivial block has g²=(1-sum_i p_i cos(2 k_i))/2. Rank alone says nothing about the other blocks being gapped. That needs the certificate below.

For reflected amplitudes the common midpoint component is mu=sqrt((1-s²)/3). The squared half-differences are mu²-p_i. Three signed half-differences must sum to zero, fixing their signs up to reversal wherever nonzero. This gives the previous exact k=0 quartet products s, s^4/4, s^5/64 in sectors 1,4,5 from just four trace probes. For the minimal positive orbit p=(3,3,4)/14. echo.py includes the old boundary, a rank-two control, another reflected pair and the uniform limit. The inverse is poorly conditioned at vanishing products.

## Full-zone proof

pencil.py expands Pf(SAS-lambda B) after stripping the common imaginary coin factor. Each matching in a Pfaffian contributes 2m pairs for an m-letter representation. The three spatial exponents of exp(2ik_i) are bounded by m in absolute value since only a single pair of ports carries a given signed phase. The six amplitude exponents are at most 12. Signed base-32 packing therefore has no carries after centering. Dynamic programming on the remaining sites yields 3054, 6468 and 6432 terms for the five-letter, six-letter unsigned and six-letter signed pencils. The first two include the trivial line. The last combines the two triplets.

cert.py divides by lambda^m and uses tangent variables x_i=tan(k_i), u=tan(arg(lambda)/2). In each variable the conversion is
    exp(2ik)^j (1+x²)^m = (1+i x)^(m+j) (1-i x)^(m-j).
The simultaneous inversion test eliminates all imaginary terms. A root has g=|u|/sqrt(1+u²). For the triplets invert the first two spatial tangents so that the tested corner becomes the origin. Isolate the smallest positive root of the corner polynomial with rational intervals. For instance the nontrivial quintet factor in u is

    19494 u^10 - 1348905 u^8 + 20817696 u^6 - 32915886 u^4 + 13739490 u² - 1.

To exclude any smaller gap, cover nonnegative u up to a rational upper cutoff past this root by u=L t/(1+t). Simultaneous inversion covers negative phases. Spatial exponents are either all even or all odd, so only two sign choices are needed. Split every spatial absolute tangent into [0,1] and [1,infinity] using v/(1+v) or its reciprocal. Clear the positive denominators. In the low cube subtract only the corner polynomial before the spatial transformation. It is positive below the first root and zero there. All remaining coefficients are nonnegative except possibly an xyz term at each transformed frequency degree. Its negative part is absorbed by A x²+B y²z² since its coefficient squared is strictly below 4AB. Corner coefficients check boundary faces including infinite tangents. The resulting inequalities are exact over the continuum. Positive pure spatial quadratic coefficients and the strictly negative root derivative give the curvature by implicit differentiation. The small number of decimals printed for each curvature is illustrative.

## Three further tests

1. Isotropy by summing frames. frames.py holds the record basis fixed and averages over the 12 proper tetrahedral rotations of the momentum argument. Each phase averages to h=sum cos(2 k_i)/3. Consequently the average is exactly h W(0), which is generally not unitary. Instead use the reciprocal recurrence psi_next+psi_prev=2D psi_now with D=h Re W(0) (Hermitian part). It preserves the positive two-slice metric with diagonal blocks I and off-diagonal -D whenever ||D||<1. Each eigenphase obeys cos(omega)=h cos(omega0), giving isotropic g² slope (1-2g0²)/3. The two light slopes are .3328827 and .3333333. The opposite corner also matters, with squared gap 1-g0². This changes the triplet minimum. This alternative adds temporal memory and an averaging rule. It is not the single-step theorem above. Compare [isotropic quantum walks](https://arxiv.org/abs/1708.00826).

2. Dynamic gauge control. links.py diagonalizes staggered half-filled matter on a four-site ring, in a basis satisfying n-bg=div E with normalized spin raising, fermionic boundary signs and the second-order electric stiffness from [Life 0.210](../native_exchange_eligibility_20270101/gauge). An onsite quartet gap supplies each staggered mass. Species use independent copies of the dynamical link ring. Average over regular multiplicity and orientations. Scan spins 1/2,1,3/2, hopping .125,.5,1, and equal, overlap or RMS directional hopping. Of five candidate pairs the discrete positive orbit wins zero of 27. Overlap hopping favors the uniform pair in all nine controls. This is a finite interacting comparison, not the shared-link thermodynamic vacuum. The strong hopping controls extrapolate the electric coefficient. There is no claim of a selected physical ground state or of solving the disagreement of the earlier actions. For background see [quantum link and ring exchange models](https://arxiv.org/abs/cond-mat/0503254).

3. Family ordering test. Parallel [Pass 13203](../../PASS13203_NEWMODEL.md) at 88c5492f6 reports ranks 2,2,3. A separate three-channel construction uses diagonal count matrices A,B, cyclic P and a primitive cube root w. Use I-P and I-wP for up and down, on either side of their respective count matrix, and B(I+wP) for leptons. These ranks are built in. Across all six labelings, same-side placements give zero determinant of the commutator of the left Gram matrices. Opposite placements give i sqrt(3) times 51303 or -210357. Replacing w by its conjugate flips the sign. For the displayed order A(I-P),(I-wP)B the numerical J is .01049017305. A serious failure is that both Gram spectra are (0,7,21). In general when one count is the sum of the other two, the nonzero eigenvalues are half and three halves of the sum of squared counts. These textures do not derive the parallel compactification, observed masses or mixing. The complex root and operator order are supplied. Pass 13204 was reserved during this work.

## What remains

A minimal positive six-address rule gives a counterexample to mandatory dimensional collapse. A vacuum derivation would have to produce the coherent address readout, protect the mixed sign transport and select the one-address move over the uniform background. The frame construction and family comparison are independent controls. Their added dynamics must not be silently folded into the proof for the original walk.
