# Six vacuum rays, a localization clock and a CP test without fitting

Base 1570917cc. Run `python verify.py` here with Python, NumPy and SciPy. [Results](results.json) include raw spectra. No fit file, experimental target or likelihood enters the calculation. The wave test imports the earlier mesh. Previously seen data informed the questions, so this is an internal test, not a blind experimental prediction.

[Pass 13175](../../PASS13175_HEAVY.md) finds a rank-one democratic source under family blindness and corrects the old gauge counting. [The phase model](../phase_dynamics_20261231/README.md) has a different interaction. Keep the nine-to-one elastic coupling and replace its fitted heights and depths by a candidate dynamics. The two hypotheses are distinct. The democratic source also makes a useful reset state since its three Z translates are orthogonal.

## 1. Select the complex heights before introducing profiles

Let h=(a,b,c) be any unit complex vector. Use the symmetric matrix Y with diagonal 9h and upper triangle (c,b,a) at 12,13,23. Write

    det(tI + YY†) = t³ + 83 t² + B t + D .

Maximizing this determinant minimizes a negative fermion log determinant at each Euclidean squared momentum t>0. Only the fermion contribution with fixed norm and positive integration weights is assumed. Counterterms, gauge energies and additional scalar potentials can change this answer.

**The global maximizers at every momentum are exactly six rays.** With omega a primitive cube root, their entries are

    h_j = omega^(p j² + k j)/sqrt(3),  p = 1,2 and k = 0,1,2.

Thus the bare sea determines two conjugate orthonormal bases. Their squared mutual overlaps are 1/3. The coordinate and Fourier bases complete a qutrit set of mutually unbiased bases. See [projective design background](https://www.microsoft.com/en-us/research/publication/mutually-unbiased-bases-complex-projective-2-designs/) and [Delta(27) flavor background](https://arxiv.org/abs/hep-ph/0607056).

### Proof

Write p_i=|h_i|², u_i=p_i-1/3, E=sum u_i², v_i=h_(i+1) conjugate(h_(i+2)), z=sum v_i, P=sum |v_i|²=1/3-E/2. Indices cycle. Expansion of squared minors gives

    B = 163 + 6336 P - 99 |z|² <= 2275.

Equality needs equal moduli and z=0. The three relative phases then form an equilateral triple with product one. This gives precisely the six rays above, modulo common phase.

For the constant term let A=731, S=sum h_i³. Then D=|A abc - 9 S|². We need the same maximizers for D. For a zero-sum triple u with u_i >= -1/3, product(u) <= E/9 (if positive, bound the two negative factors by the square of half their sum and the positive one by 2/3). Consequently

    product(p) <= 1/27 - E/18,
    |S|² <= 3 sum p_i³ <= 1/3 + 4 E.

For the second inequality use sum p_i³ = 1/9 + E + 3 product(u). Here the bound 3 product(u) <= E/3 follows directly, giving 1/3 + 4 E as a safe bound.

Write R_i=Re(v_(i+1) conjugate(v_(i+2))). Then

    Re(abc conjugate(S)) = sum p_i R_i
        = (|z|²-P)/6 + sum u_i |v_i|² - Re(conjugate(z) sum u_i v_i)
        >= -1/18 - 3 E/2.

Indeed sum u_i |v_i|² = -E/3 + 3 product(u) >= -E since a negative product has one negative factor of magnitude at most 1/3. Complete the square in |z| using |sum u_i v_i|² <= E P. Hence

    D <= (A²+729+27A)/27 - (A²/18 - 324 - 27A) E.

The coefficient of E is positive. All six rays attain equality. Their squared singular values are (91,91,67)/3. The equal doublet is an obstacle to physical flavor.

## 2. Derive depths from an oriented reset process

Z=diag(1,omega,omega²). Prepare a ray h from the six. A specified record in the uniform nine-state clock has probability 1/9. Postulate advance on this event and reset otherwise. The stationary density satisfies

    rho = (8 |h><h| + Z rho Z†)/9.

Contraction by 1/9 ensures uniqueness. Since h,Zh,Z²h are orthogonal, summing ages modulo three gives eigenvalues (81,9,1)/91. The positive square root relative to its largest amplitude therefore has depths **0,1,2** in powers of 1/3. Reversing the orientation swaps the last two. Allowing both orientations across different fields and all six reset rays gives 12 distinct profiles. Requiring two or three independent specified records per advance gives q=1/9 or 1/27 in diag(1,q,q²), included as controls only.

The coupling between reset and record, the choice of a directed Z step and the square-root rule are added microscopic assumptions. A diagonal profile distinguishing the original families cannot come from translation-invariant data alone since a diagonal matrix commuting with a cyclic permutation is scalar. These depths belong to coherent superpositions. They do not reproduce the previously fitted lists of integers.

## 3. Feed the localized states back into the energy

For each pair of profiles form M=L^T Y(h) R. The reset axes are frozen after the first stage. Reoptimize h over all complex unit vectors. cert.py checks simultaneous maxima of all three variable determinant coefficients for q=1/3,1/9,1/27. These are finite floating-point bounds with large margins, not interval arithmetic.

* The trace coefficient is a three-dimensional Hermitian Rayleigh quotient because M is linear in h. The top eigenvalue is simple for every profile pair.
* The determinant term is rescaled by a constant independent of profile order and orientation.
* For opposite bases write each minor as h^T A_i h with symmetric A_i. By Cauchy the summed square is bounded by the largest eigenvalue of sum A_i† A_i, at most 9.86238 for q=1/3.
* In equal bases each minor in transformed coordinates is a h_i² + b h_j h_k. Bound the cross term by |ab| p_i(p_j+p_k). In the simplex basis p_i² and 2p_j p_k the coefficients bound the polynomial since these basis functions sum to one. The greatest mixed coefficient is 6.91821 or less. The pure coefficient maximum 11.4639244 is attained by every trace winner.

There are twelve simultaneous winners. Each left profile has exactly one winning right profile and one height ray. The normalized masses in heavy-first order are

    1, q², sqrt(67/91) q^4.

Both quark sectors sharing the left profile therefore coincide and CKM is trivial. If these same two height vectors are used for two columns of a common-row bifundamental, they leave 15 generators including color. gauge.py counts the full infinitesimal stabilizer as in [the parallel calculation](../../toe_pass13175_stabil.py). Independent vectors leave 12. The identification of electroweak Yukawa heights with high-scale breaking directions is conditional.

## 4. A competing interaction and its phase boundary

Assume all three profile operators refer to one identified family space. Define C as the sum over the three pairs Q,U,D of the squared Frobenius norm of their commutator. This measures order dependence. For profiles in one basis the contribution vanishes. For different bases it takes the same nonzero value c for every ordering. A triangle with two basis labels can have at most two unequal edges.

Consider the leading large-momentum energy minimizing minus the sum of the two optimized traces minus kappa C, with equal sector weights. The aligned maximum trace per sector is T0=30.71122288 and the opposite-basis maximum T1=28.05886736. Thus the critical kappa is (T0-T1)/(2c) = 7.24015077 for q=1/3. Below it both align. Above it exactly one right sector switches. At equality both classes coexist. No kappa was fitted. Neither its sign nor the physical branch has been derived. Unlike the aligned result, this transition uses the leading trace approximation.

The competing branch contains 72 ordered triples of profiles, including sector exchange and conjugation. All have two independent heights, squared overlap about .36062 and |J|=4.72271e-6. The sign is undetermined. For one sector ordering the absolute mixing matrix in light-first convention is

    [[.996193, .086534, .010537],
     [.086878, .995459, .038914],
     [.007167, .039674, .999187]]

Sector exchange transposes it. The mass ratios in the switched sector are 1,.106031,.011068 in heavy-first order. These fail the quark hierarchy and the full mixing benchmark in the [earlier report](../phase_dynamics_20261231/README.md). No measured angle was used to pick a branch.

**Reciprocity control.** Mixing both step directions equally at each advance gives stationary weights (17,1,1)/19. Rerunning the same competition over the resulting six profiles yields 72 leading optima, all with zero J to numerical precision despite nondegenerate winning masses. The clock orientation is consequential in this model. A nonzero J alone would not determine the arrow of time.

census.py separately exercises all four bases with fixed bare heights, covering 497664 ordered pairs sharing a left profile. Its J counts are raw numerical diagnostics, including possible degeneracies. They are not a distribution of physical observations.

## 5. Three other tests

### Neutral sector

The [November cancellation](../../2026-11-30_seesaw_localization_cancellation.md) rules out extracting an absolute seesaw scale from right localization alone. For Dirac matrix YN and Majorana matrix M N^T F N, the effective shape is Y F^-1 Y^T for every invertible N. The scale v²/M remains free. scale_free.py takes F=I and checks cancellation for the twelve profiles across all 72 left-profile and height combinations. The possible normal ratios of squared gaps are .001870, .017897, .028632, .048531, .151674 and .270666. The calculation does not privilege any one ratio. Under M -> c M all absolute light masses scale by 1/c. A dimensionful record calibration or independently generated heavy mass is necessary.

### Retire by age without hand-picked tiles

waves.py uses the [coupled growth schedule](../interacting_slices_20261231/README.md). Exclude the seed and hub, retaining edges between centers born in the same or adjacent rounds. No spatial coordinates or grid bags enter. This rule acts on completed snapshots and still presupposes birth labels. Every site except on the first shell has two parents. Except on the last shell it has six children. The symmetric radial Laplacian has diagonal 6,8,...,8,2 and off-diagonal -sqrt(12). Factoring as a weighted difference operator gives nonzero eigenvalues 8-4 sqrt(3) cos(pi k/n), 1 <= k < n, since the reversed product is Toeplitz. Hence the radial gap tends to 8-4 sqrt(3)>0. At eight rounds the full gap is .012940 while the radial gap is 1.599175. Cheap angular modes survive, and a third acoustic direction still fails this test.

### Gravitational boundary response

Start from the [exact endpoint-phase condition](../phase_dynamics_20261231/README.md). Assume a torsion-free spatial metric is the only record variable and try the parity-odd local third-derivative momentum response

    C^ij(b) = epsilon^ikl covariant_k (Ric_l^j - b delta_l^j R).

Contract the antisymmetric part with epsilon. The contracted Bianchi identity reduces the result up to orientation to (2b-1/2) grad R. Symmetry for arbitrary metrics forces b=1/4. This fixes the relative coefficient inside the curl. For the Levi-Civita connection the transgression integral of 2 tr(Gamma wedge F_t) from t=0 to 1, F_t=t dGamma+t² Gamma wedge Gamma, gives tr(Gamma wedge dGamma + 2/3 Gamma cubed). On a periodic slice its integrated metric variation in this convention is -2 sqrt(g) C^ij delta g_ij. This yields the canonical translation used in the [Cotton closure test](../interacting_slices_20261231/README.md).

boundary.py differentiates this connection functional independently on a non-diagonal periodic metric varying along all three coordinates. At resolution 18³ the finite difference and Cotton contraction agree to about 4e-13. Relative antisymmetry falls below 7e-10, versus 1.36 for the raw Ricci curl. The prior nonlinear closure argument applies to this translated ADM ansatz. Record reversibility alone neither selects a parity-odd response nor supplies ADM, the overall coupling, global framing or a complete microscopic lapse algebra.
