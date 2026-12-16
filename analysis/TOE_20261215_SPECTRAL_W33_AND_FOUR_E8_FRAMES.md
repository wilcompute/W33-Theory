# From a spectral pencil to W(3,3), four surviving E8 frames and controlled rotations

**Research note and replay guide, 2026-12-15.** The baseline for this work is [a4435bc](https://github.com/wilcompute/W33-Theory/commit/a4435bc48b0c7ef06d27951295e9bd130f0db5f3). All examples use the repository's actual integral data and the existing three deleted flags. The most direct result for the dynamics is in [the local sign and collective response report](TOE_20261215_LOCAL_SIGN_AND_COLLECTIVE_RESPONSE.md).

The pencil supplies a construction of all 160 incidence flags. On the native marked graph the two sides have different integral lattices and different spans of their surviving root frames. A sequence of real hopping controls can approximate an explicit product of four mixed-root reflections. The full simulation also exhibits a failure of leakage as a stand-alone fidelity diagnostic.

Several choices enter this chain. A spectral labeling is needed to compare with the marked graph. The root constructions use metric normalization and a discriminant gluing. Implementing rotations requires time-dependent controls. None of these choices establishes a physical gauge group, a particle spectrum, a continuum space-time or a theory of everything.

## 1. Intrinsic characteristic-zero cubic

Work over $\mathbb Q(\omega)$ with $\omega^2+\omega+1=0$. Use the prior verified blowdown coordinates $x(u)$, Fermat equation $F=\sum_{i=0}^3 x_i^3$ and $b=(x_0,2x_1,4x_3,3x_2)^\top$. On the 24-dimensional space of symmetric first arrows $A$ with quadratic entries and $Ab=0$ on the surface, there is a constant vector $\lambda$ satisfying $Ab=F\lambda$ in the ambient ring. In the specified cochain frames the intrinsic flag cubic satisfies

$$
P_A(u)=243(1+\omega)\,\lambda^\top b(x(u)).
$$

Here is how this was calculated.

1. `exact_intrinsic_cech` reuses the exact map and jet routines in `toe_20261211_tianyau_exact_cyclotomic_yoneda.py`. For each of the three Laurent representatives $t$, split $bt$ into a Čech cochain $\alpha$. Lift $\delta\beta=A\alpha$ monomial by monomial, subtract a quintic matching the exceptional jets, then subtract a global section to enforce $b^\top\beta=0$. The patch differences and vanishing conditions are checked directly.
2. Pair the symmetric expression $\beta_i^\top\alpha'+\alpha^\top\beta'_i+\alpha^\top A\alpha'$ by the jet obstruction map to obtain $S$. The mixed product $T$ has a one-dimensional solution space for $M$ with $T(X,Y,MY)=0$, and the computed $M$ is invertible. Thus $P_A(Y)=S(Y,Y,MY)$ is invariant under changing the $Y$ lifts by $X$ terms. The symmetric tensor itself uses the chosen lift.
3. All operations up to the fixed identification are linear in $A$. `universal_family` evaluates the map on eight independent vectors in each of the three character spaces and reconstructs the three original samples from their coordinates. `anticanonical_identity` verifies the polynomial identity on the 24 independent vectors. Their images have ranks 2, 1, 1. Cubics through the six base points have dimension four by the checked evaluation rank six. This identifies the full image.
4. The six Koszul vectors $b_j e_i-b_i e_j$ yield 21 symmetric products annihilating $b$ already in the polynomial ring. Their rank is 20 with one relation. They therefore span the full invisible kernel of this invariant.
5. `archive_comparison` reduces the mixed tensor and changes the lifts into the archived frames modulo 10009. It recovers the 27 base values, all 81 branch-specific $YYZ$ entries and the three independent projective point counts 10,173, 9,828 and 9,828.

The three sections are $7x_0+x_1=0$, $x_2=0$ and $x_3=0$. Each smooth pure-character section is diagonal after eliminating one coordinate, hence has $j=0$. A zero invariant or a singular member does not give an elliptic curve. In the mixed example $x_0+x_1+x_2+2x_3=0$, an exact Fourier substitution gives the Hesse parameter 4 and $j=884736/343$. A smooth spectral quartic for that first arrow is checked by good reduction on all four charts. The mixed example lives on the cover and need not descend. The scalar in the formula is frame dependent. The other components $XZZ,YZZ,ZZZ$ and physical normalization remain open.

See [the full extension basis](toe_20261215_universal_family_results.json), [the image and kernel certificate](toe_20261215_anticanonical_identity_results.json) and [the Hesse pencil background](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/hesse09.pdf).

## 2. Recovering W(3,3) from the four sheets

The prior [spectral matter calculation](TOE_20261215_SPECTRAL_MATTER_FULL_CUTS_PARITY_RECOVERY.md) supplies smooth connected genus-19 curves $C$ with free cyclic action of order three, genus-seven quotients $D$, and a nontrivial descending two-torsion line bundle. Keep the invariant pencil $f:D\to\mathbb P^1$ given by $[x_0:x_1]$. At $x_0=1$ put $r=x_1,\ a=x_2^3,\ b'=x_3^3,\ c=x_2x_3$. Then $a+b'=S=-1-r^3$ and $ab'=c^3$. Each actual quartic reduces to $D_0(r)a+E(r,c)=0$ with $D_0$ linear and $E$ quadratic in $c$. The eliminated equation is

$$
G=-E(SD_0+E)-D_0^2c^3=0.
$$

`tetragonal_spectral_marking` and `spectral_w33` check the base locus, leading coefficient, discriminant and resultant. At $D_0=0$ the two simple roots of $E$ each have two distinct lifts, explaining the extraneous fourth power of $D_0$ in the discriminant. The remaining degree-20 factor is squarefree and irreducible over the rationals. Twenty simple branch points exhaust Riemann–Hurwitz for degree four and genus seven. Connectedness and transpositions give geometric group $S_4$. Direct quotient counts over $\mathbb F_{10009}$ are 10,038, 10,004 and 10,038. These counts concern the genus-seven curves, distinct from the plane cubics of section 1.

The key extra relation, with $q=[c^2]E$, is

$$
\prod_{i=1}^4 a_i=(E(r,0)/q)^3.
$$

The resultant verifies it branch by branch. On an ordinary fiber choose lifts so $\prod x_{2,i}=E(r,0)/q$. There are 27 compatible transversals. Label them by $A=\{v\in\mathbb F_3^4:\sum v_i=0\}$. Let $w_i$ be zero in coordinate $i$ and one elsewhere.

* Use four sheet points $P_i$ and 36 points $(i,[v])$ with cosets modulo $\langle w_i\rangle$.
* Use a line at infinity, twelve lines $L_{i,t}$ and 27 transversal lines indexed by $A$.
* Each $P_i$ lies on infinity and its three $L_{i,t}$. Each coset lies on $L_{i,v_i}$ and the three transversal lines $v+t w_i$.

The resulting graph has all 160 flags, and each nonincident point and line have a unique length-three path. The code constructs and verifies isomorphisms to the archived incidence with any of the forty native base lines. Evaluating the binary quadratic $y^\top B y$ at the four points of $\mathbb P^1(\mathbb F_3)$ identifies the translations with symmetric two-by-two matrices. This translation group is abelian. It must be kept separate from the nonabelian order-27 Heisenberg action elsewhere in this repository.

### The lift and a restriction on the proposed identification

For a connected unramified cyclic lift of degree $m$ the simple branch generators are sheet transpositions with opposite cyclic shifts. A spanning tree of these transpositions can be made unshifted by choices of origins. The tree generates all sheet permutations. Multiplying each remaining generator by its unshifted transposition gives a translation on a pair of coordinates. Connectedness forces the labels to generate the whole cyclic group. Conjugation then gives the augmentation subgroup. This proves the group $G(m,m,4)$ in these lifts. The binary and ternary covers have coprime degrees, so their fiber product is connected. `deck_tower` checks orders 192, 648 and 5,184 for $m=2,3,6$ and verifies the common $S_4$ fiber product. The full lift contains elements of order 18. The enumerated projective similitude group on the incidence has none. The action used here is the ternary quotient.

The degree-12 matter divisor also cannot generally be identified with a vertical 12-sheet fiber over the base field. The factor patterns $(12),(3,9),(1,2,3,6)$ have respectively 0, 144 and 0 matching elements in the computed ternary group.

### Where rank fourteen can occur

The 27 translations have 16 orbits on flags. With edges oriented point to line, the invariant integral flows have four layer multipliers $(-27,9,-3,1)$ times integers $e_i$ with $\sum e_i=0$. Kirchhoff's equations force these multipliers, and the last layer shows saturation. The metric is 1080 times the usual augmentation metric. The sheet permutation action on this rank-three lattice is checked element by element. Under the fixed three deletions its intersection has ranks 0, 1, 2 for respectively 16, 22, 2 base lines.

One can instead vary the incidence with the pencil. On the unbranched locus its translation-invariant flow system is the trace-free sheet system. Extend it by inertia invariants. This is the kernel $\mathcal A$ of the trace $f_*\mathbb Z\to\mathbb Z$. At a simple branch the doubled sheet has weight two and the two unramified sheets have weight one, so the trace remains locally onto. Finite fibers have no higher cohomology, the global trace on constants is multiplication by four, and $H^1(\mathbb P^1,\mathbb Z)=0$. The exact sequence gives

$$
0\longrightarrow\mathbb Z/4\longrightarrow H^1(\mathbb P^1,\mathcal A)
\longrightarrow H^1(D,\mathbb Z)\longrightarrow0.
$$

This recovers rank fourteen modulo torsion on the **moving** system. It leaves the previous obstruction to a canonical rank-fourteen quotient of the one fixed marked 78-cycle lattice intact. The sheaf argument is analytical. The code checks the incidence system and its action.

For context see [Donagi on the tetragonal construction](https://sites.math.duke.edu/~hain/papers/donagi.pdf) and [Dolgachev and Duncan on cubic surfaces](https://arxiv.org/abs/1712.01167).

## 3. The two E6 lattices

Use the three mutually orthogonal sign rows $(1,1,-1,-1)$, $(1,-1,1,-1)$ and $(1,-1,-1,1)$ as ternary coordinates on $A$. In this grid the 36 cosets are body diagonals, and the 27 Fermat lines correspond to axis parallels. Concretely, the plane $\sum_i\omega^{-v_i}x_i=0$ contains the lines with equations $x_i+\omega^{v_i-v_j}x_j=x_k+\omega^{v_k-v_l}x_l=0$ for the three partitions into pairs. Every containment and every pairwise intersection is tested over the cyclotomic field.

Write $W$ for the 36 by 27 incidence of body diagonals and $N$ for the 27 by 27 tritangent incidence. Their Grams are $4I+A_3$ and $3I+A_1$ for Hamming distance matrices $A_j$. Their ranks are 21 and 19. For a grid line parallel to axis $t$, form a signed row equal to the indicator for the fixed value on axis $t+1$ minus the indicator on axis $t+2$, cyclically. Stack the rows in $D_*$ and let $H$ denote the actual Fermat meeting graph. Then

$$
WD_*^\top=0,\quad N^\top D_*=0,\quad HD_*=-5D_*,\quad
D_*D_*^\top=9(I-H)+3J,\quad (D_*^\top D_*)_{ij}=6(2-d(i,j)).
$$

Over all 648 permutations the two six-spaces have ordinary intertwiner dimension zero and sign-twisted dimension one. The signed map requires the sheet permutation sign. These relations compare two distinct 27-object actions.

With the ambient scalar product divided by nine the integral kernel of $W$ has determinant $1/3$. The three sets of coordinate contrasts give $A_2^3$ of determinant 27. Each signed weight is a sum of two opposite residue classes of the corresponding $A_2^*$ factors. They generate the index-nine extension with residue sum zero. Smith form checks saturation. Its shortest vectors are the 54 signed weights of squared length $4/3$, since nonzero residues require at least two factors. The dual has equal residues, determinant 3 and 72 roots of squared length two, comprising 18 axis roots and 54 glue roots. A simple system, reflection permutations and the group of order 51,840 are verified in `fermat_weights`.

The dual incidence orientation gives a different integral kernel. At site zero a saturated free-column basis has Gram determinant 3 **after division by six**. Integer pairings of a dual vector of norm squared at most two with norm-two basis vectors lie in $\{-1,0,1\}$ except for equality with a signed basis vector. Exhausting these possibilities gives 72 roots and 54 shortest dual weights. Transport the basis through the actual group to all points. Thus the left orientation supplies $E_6$, the right $E_6^*$, with the metric choices stated. These are lattice conclusions. The classical relation of cubic surfaces, the Schläfli graph and $E_6$ is reviewed by [Brouwer](https://aeb.win.tue.nl/graphs/Schlaefli.html).

## 4. Projection holonomy and four surviving E8 frames

On the original right zero band take the six-space $K_L$ of currents vanishing on a line and its twelve neighbors. The forty orthogonal projectors sum to sixteen times the identity on the 15-dimensional kernel. For 240 meeting pairs all squared principal cosines equal $1/3$. For 540 skew pairs they are $1,1,1/9,1/9,1/9,1/9$. Normalized projection along a meeting pair is an isometry. Using it as a postselected measurement would cost success probability $1/3$ at each hop.

At base 40 the 24 directed triangles yield eight commuting complex structures spanning dimension three. The 324 directed induced squares yield simple rotations with cosine $-7/9$. Their angles are irrational multiples of a full turn because twice this rational cosine is not an integer, as it would have to be for a root of unity. Their skew generators span twelve dimensions and grow to fifteen under brackets. Products along these three loops already generate a dense subgroup of $SO(6)$.

* 40 → 41 → 45 → 44 → 40
* 40 → 41 → 49 → 48 → 40
* 40 → 41 → 62 → 58 → 40

An orientation is propagated and checked on all meeting pairs. The archive includes exact rational loop matrices. The Lie ranks are lower bounds by a good prime and attain the real upper bounds.

For either orientation let $H_0$ map site values to neighbor sums. The original kernel projector is $P=I-H_0^\top H_0/6+J/24$. At a center choose one of its four neighbors. The other three sites on that neighbor give an $A_2$ with roots $\sqrt2 P(e_j-e_k)$. The four $A_2$ spaces, the six-space and the central projection are mutually orthogonal, accounting for $8+6+1=15$ dimensions. Glue one $A_2$ to the normalized $E_6$. The two shortest dual lengths add to $4/3+2/3=2$. This gives $72+6+162=240$ roots. Each selected simple-root Gram has determinant one and the root list is closed under the simple reflections.

| Side | Surviving flags, center first | Shared dimension | Span | Even reflection closure on the span |
|---|---|---:|---:|---|
| Points | (9,52), (9,69) | 6 | 10 | $SO(10)$ |
| Lines | (70,21), (79,33) | 4 | 12 | $SO(12)$ |

The original kernel vectors surviving three deleted flags are exactly those vanishing on the three affected coordinates. For any triple of distinct sites the principal projector minor is strictly diagonally dominant, with diagonal 9 and off-diagonal magnitudes at most 3 after multiplication by 24. This holds on both sides. Hence the three-edge perturbation has full rank between the two projected endpoint triples, forcing the marked incidence rank to be 28. The surviving subspaces exhaust both marked kernels. All 320 oriented flag supports are checked. The 160 right flags retain dimensions 5, 6, 7, 8 with counts 62, 78, 18, 2.

On the left the frames share their $E_6$ and have orthogonal $A_2$ factors. Two mixed roots have inner product $4/3$. On the right the squared principal cosines are $1$ four times, $1/9$ twice, $4/9$ once and $4/81$ once. Two roots have inner product of magnitude $1/3$. Products of the corresponding reflections have cosines $-1/9$ and $-17/18$. Their powers fill a rotation circle. The conjugates of its infinitesimal skew generator under the two sets of simple reflections span 45 and 66 dimensions respectively. The modular certificates at 10009 give exact characteristic-zero lower bounds. Orthogonality supplies the matching upper bounds, so the closures contain the full special orthogonal groups. The right calculation tests both gluing signs independently in each frame. The reported left calculation fixes the displayed gluing.

The reflection groups are constructed operations on subspaces. The existence of roots in a kernel does not make the marked drift execute reflections or realize the adjoint Lie algebra of $E_8$.

## 5. Controls, compilation and stress test

The fixed list of native link IDs is `0, 4, 8, 13, 21, 25, 29, 33, 38, 53, 73, 78`. After a bipartite gauge change the coherent drift has real skew form with upper-right block equal to the marked incidence and lower-left block its negative transpose. Independently signed variations on these twelve existing links have three useful properties.

* Fewer than twelve link controls leave a nonzero vector in a twelve-dimensional side kernel vanishing on all controlled endpoints. It is fixed by drift and controls. With twelve, rational kernel frames and their Gram metric give projected real Lie rank 276. An extra imaginary quadrature at edge 0 gives 299 more traceless symmetric directions, yielding $\mathfrak{su}(24)$.
* In the full space, two control rotations and a nested bracket with the drift isolate a connected four-site seed of $\mathfrak{so}(4)$. Once $\mathfrak{so}(U)$ is present, commute it with a driver and remove the internal block. This leaves cross rotations. Products of elementary skew matrices span all matrix units on $U$ when $\dim U\ge3$. Repeated commutators isolate the cross rotations to each image direction, and their brackets close the enlarged special orthogonal algebra. The invariant hull grows through 4, 8, 14, 27, 51, 74, 80. An imaginary quadrature then generates all imaginary symmetric traceless directions by orthogonal conjugation and linear span. These are Lie-rank statements with no timing guarantee.
* A projected half-turn in the two active directions acts as paired reflections on the two sides. On either side the eleven products with the first reflection have irrational angles. Their planes span all rotations through the first normal, and brackets span $\mathfrak{so}(12)$. The connected closure projecting onto both simple factors is either the product or has a graph Lie algebra. In the graph case conjugation by every word must intertwine the two adjoint actions. The adjoint traces for the 0,4 pair are $3747/133$ and $1958/63$, ruling this out. Even words are dense in $SO(12)\times SO(12)$. The numerical gate sequences below allow variable pulse areas.

### A gate on both sides and its error budget

The first 480-link word uses root zero from each right chart, leaving the left side unchanged. Projected operator error is $1.56\times10^{-11}$. The full 80-mode replay with 512 time units and 512 segments per link has worst state error $1.70\times10^{-5}$ and final leakage probability $1.02\times10^{-13}$.

The second target uses root 78 of each of the four frames, all in the mixed glue sector. The two inner products are $4/3$ and $-32/27$. The two rotation cosines are $-1/9$ and $-217/729$. The associated nonreal unit eigenvalues belong to the distinct imaginary quadratic fields with radicands $-5,-473$. A multiplicative relation would put powers of both in their intersection, the rationals, forcing a root of unity. Neither is one by the rational cosine test. The **ideal** single word therefore has dense powers on a two-torus. This argument gives no error bound for unlimited repetition of an approximate implementation.

For each pulse, $z$ is the desired signed instantaneous splitting. With $L\Sigma R^\top$ the singular decomposition of the drift block, the scalar inverse comes from the two-site determinant lemma. Let $C$ be the off-diagonal entry of the symmetric hopping resolvent at $z$, and $A,B$ the two diagonal entries multiplied by $z$. The increment is $h=z/(zC+\sqrt{AB})$ on the branch through zero. The code constructs a sampled sine-to-the-eighth envelope. The endpoint projections in each repeated singular multiplet span an invariant subspace together with their drift partners. Calibration propagates the two active initial columns in this space, of dimension 20 or 26, and corrects the phase. Independent validation propagates the entire 80-mode system by exact constant-segment exponentials evaluated numerically through SVD. The first pulse is cross-checked by direct matrix exponentiation. There are no intermediate projections or resets.

The robust optimizer fits the derivative of each pulse angle with respect to a common gain at 15 Chebyshev nodes per link. It propagates both the word $Y$ and gain derivative $Z$. A reverse sweep minimizes $(\|Y-T\|_F^2+0.015\|Z\|_F^2)/2$. Finite differences check the tangent and adjoint. The offset tests below use the full propagator, independently of that derivative fit. Composite-pulse cancellation is established control methodology, see [Brown, Harrow and Chuang](https://arxiv.org/abs/quant-ph/0407022).

| Sequence | Duration in unit hopping | Nominal state error | Gain 1.001 | Gain 0.999 |
|---|---:|---:|---:|---:|
| 480 pulses | 184,320 | 1.47e−9 | 8.42e−3 | 8.43e−3 |
| 864 pulses | 331,776 | 2.18e−9 | 1.32e−5 | 1.32e−5 |

Both use 384 time units and 256 constant segments per pulse. State error is the operator norm of the actual output minus the target frame over all unit vectors in the starting 24-dimensional band. Final leakage is the squared norm of the component outside that band. It remains near $2.2\times10^{-18}$ for the shorter sequence despite substantial coherent error. The longer word improves the two gain-offset errors by factors 636 and 637 at an 80% duration cost. These tests cover only a uniform gain applied to the increments. Independent drift disorder, loss, clock error and decoherence were excluded. The two offset samples provide no guarantee over a continuous noise range.

## 6. Separate erasure calculation

For the repository's concatenated five-qutrit construction the local logical rank is zero with at most two erasures and two with at least three. A lost inner block therefore exposes both logical dimensions. Applying the same criterion on the outer code reduces all $2^{25}$ subsets to block counts. The script verifies representatives of all $6^5=7776$ patterns by ternary symplectic ranks and weights them by multiplicities. Exactly 16,777,216 subsets are correctable. Under independent heralded output loss the failure probability is $f(f(p))$ with $f(p)=10p^3-15p^4+6p^5$, giving $6.192\times10^{-6}$ at 10% loss. The recursion crosses at one half. The modeled verification circuit uses 1,478 disposable ancillas without restart. These statements about an already verified encoded resource cannot be applied as a hardware threshold to the coherent gate simulations.

## Replay

Run in a clean checkout under `analysis/` with assertions enabled. Tests here used Python, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and a C++17 compiler with signed 128-bit integer support. The previous analysis scripts and their archived inputs are required. The quick audit reads saved data and independently checks charge signs, recentered inertia, witnesses and explicit projected rotations. The long options regenerate files in place. Do not use them on a checkout containing changes to these generated outputs that you want to preserve.

```bash
cd analysis
export OPENBLAS_NUM_THREADS=1
python toe_20261215_replay.py
python toe_20261215_replay.py --full
# Optional. Refit the gates as well as rerunning the simulations.
python toe_20261215_replay.py --full --refit
```

The gate optimizer may follow a different numerical path on other BLAS or SciPy builds. The checked-in angles allow replay without reoptimization. The individual calculations were run during development, with the combined quick audit performed after assembly. No repository-wide CI result is implied.

Useful entry points include [the incidence](toe_20261215_spectral_w33_results.json), [the two right frames](toe_20261215_two_e8_results.json), [the two left frames](toe_20261215_mirror_e8_results.json), [the control certificate](toe_20261215_minimal_control_results.json), [the four-root schedule](toe_20261215_double_rotation_results.json), [the robust schedule](toe_20261215_robust_results.json) and [the full gain replays](toe_20261215_robust_replay_results.json).
