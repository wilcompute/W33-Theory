# Can topology select the two-fifths family turn? Exact finite holonomies and the transverse-force obstruction

[Pass13189](https://github.com/wilcompute/W33-Theory/commit/01d10696653807d1058071feeaafa05975fafa1c) finds 12-force and one-light-nine spectrum when the family holonomy (x,-x,0) is supplied near x=.4. The preceding family-stationarity replay established that unconstrained relaxation of these turns loses the nine. [Pass13190 reservation](https://github.com/wilcompute/W33-Theory/commit/3db7df0c8c179282eb03722964672d23e68b6adc) asks for the origin of the two-fifths turn; its substantive output was not yet available at the start. Here we investigate a real finite-topological locking alternative and give its bounds. We distinguish quantized holonomy from continuous dynamical stationarity.

## 1. No CP-even family-only correction can cancel the entire contact force

Let the three traceless family phases be (x,y,-x-y). A differentiable family-only potential that preserves family Weyl permutations and conjugation obeys V(x,y)=V(-y,-x). The latter involution fixes the line x+y=0; its derivative along (1,1) reverses at every point of the line, so the normal gradient must vanish. This symmetry proof applies to any coefficient or functional shape, not just the one-loop cosine sum.

The previous independent contact replay at x=.39,.40,.41,.42 and three nonzero contact strengths found gx+gy between -4.00178848e-6 and -2.46003298e-5, in the actual dimensionless potential. The added family-root winding coefficient +5 leaves the normal force unchanged to 1e-13 (as required by the symmetry). All 24 gradient records are included from that reproduced calculation; this script independently checks the normal-force range and cancellation. Thus an arbitrary conjugation-even family-only addition cannot make these fixed opposite turns stationary while keeping their E6 and height configurations fixed. A new term coupling the family to the heights, a symmetry-breaking geometric condition, or a shift off the exact opposite-phase line is needed. The numerical values are prior branch data, not a new universal nonstationarity theorem.

## 2. Torsion is a genuine kinematic way to freeze a turn, with a conditional energetic selection

A flat connection on an internal space with fundamental group Z5 has a holonomy satisfying H^5=I. An example is an order-five lens space; a usual circle or its free cyclic quotient still has fundamental group Z and does not impose this relation. In SU3 family space every such diagonal phase triple is p/5 with entries p in Z5 summing to 0. There are 25 ordered triples and seven classes under the family Weyl permutations.

Write g(x)=sum_{k>=1} cos(2 pi k x)/k^5. In the ideal E6 trinification turn, the 27 weights split 9+9+9 with phases 0,+1/3,-1/3. Summation cancels all harmonics except multiples of three and yields g(3x)/9. Thus with the supplied blocked-winding matter coefficient q=14 and family-root coefficient u=5, the exact discrete comparison is

    V(p) = (q/9) sum_a g(3 p_a/5) + u sum_{a!=b} g((p_a-p_b)/5).

The unique family Weyl class minimizing this **conditional** energy is (0,2,3), precisely the opposite two-fifths turn.

| family phases in units of 1/5 | conditional V |
|---|---:|
| 000 | 35.946828845 |
| 014 | -3.237930637 |
| 023 | -10.675519896 |
| 113 and 244 | -7.651107608 |
| 122 and 334 | 15.621349105 |

Gap to runner-up is 3.024412288 (unscaled winding units). If A=g(0), B=g(1/5), C=g(2/5), the comparison with the repeated-label rival gives the necessary threshold u/q>(A+B-2C)/(18(A-B))=.21425109686; the 014 comparison requires u/q>1/9. The quoted coefficients pass all seven comparisons. The Fourier evaluations are independently enclosed by rational interval arithmetic: Machin formula pi enclosures, alternating Taylor cosine enclosures, rational positive residue sums through k=120 and an analytic tail bound 1/(4*120^4). The winner is certified by disjoint enclosures.

This is a genuine exact discrete alternative to fitting x, but it conditions on an independently chosen E6 class and parent sector. The seed Z5 topology and its interaction must still be derived. Flat holonomy sectors do not themselves define transitions between them.

## 3. Full E8 and paired finite holonomies falsify unconditional selection

We use the actual 240 integer E8 roots and the highest-root coefficients in the simple basis, (4,6,5,4,3,2,2,3). By the standard affine-alcove/Kac coordinates theorem, conjugacy classes of elements of order dividing N are nonnegative integer labels s with sum_i a_i s_i<=N; the omitted affine label is N-sum. There is no alcove-center quotient for E8. Roots have phase (root coordinate vector dot s)/N. This gives 5,15,670 classes for N=3,5,15 respectively. Primary reference: Reeder, Levy, Yu and Gross, [Gradings of positive rank on simple Lie algebras](https://people.math.harvard.edu/~gross/preprints/PosRank.pdf).

The E6 trinification turn times the desired family turn is of order 15. Its native root phase histogram is

    [36,18,0,1,18,45,20,0,0,20,45,18,1,0,18].

Its Kac label is (0,1,0,0,0,0,0,3), unique within the census. Before the separately supplied brane projections, its centralizer has dimension 44. Under the uniform adjoint winding potential sum_root g(phase) the candidate ranks fourth, with energy -11.263939499; the actual best has energy -11.367800575 and centralizer dimension80 (the order-three SU9 sector). All rankings relative to this candidate and the minimum for each N are verified by the rational interval enclosures above. Even requiring faithful order15 excludes the first order3 rival but leaves two strictly better order15 rivals. One cannot simply invoke finite-order E8 topology and get the desired split.

A second exact census retains the split blocked-winding q=14,u=5 comparison but jointly permits all E6 holonomies of order dividing3 and all seven family classes of order dividing5. In simply connected E6, the order-three Kac labels must also satisfy integral evaluation by every weight of the 27 on 3t, ensuring the cocharacter is in the coroot lattice. There are eight admissible classes. Of the 56 paired classes, the target ranks 17th; even discarding the central E6 turns it ranks 11th. Rational interval bounds certify these strict comparisons. The global pair winner is a nontrivial center turn of E6 with family phase zero. The topology alone therefore does not select the favorable trinification background.

## 4. The physical spectrum changes if the topology is genuinely independent

For the actual full E8 family-only holonomy (0,2,-2)/5, precisely 27 of the 81 grade-plus roots are invariant, and the full gauge centralizer has dimension 134 (E7 plus U1), not just E6 plus two abelian generators. Imposing a separate order-three E6 holonomy as well gives centralizer dimension44 and nine invariant grade-plus roots. In a bulk reduction to covariantly constant wavefunctions the two other family labels lose their massless modes. In the actual compact manifold one must include all internal modes carrying compensating deck characters; the earlier one-circle shifted KK spectrum cannot be imported unchanged.

A smooth, closed, spin six-dimensional internal space with only a flat gauge bundle cannot derive net 4D chirality. The twisted Dirac index is integral of Ahat(TX) ch(E). A flat bundle has Chern character equal to its rank in rational cohomology; Ahat has degrees divisible by four, so the degree-six integrand vanishes. With non-flat gauge flux chirality may already exist; for a free Z5 deck action its equivariant index character vanishes off the identity by the equivariant fixed-point formula, so each character has equal net index (the cover index is a multiple of 5). A flat discrete Wilson line can select representation content but does not independently generate net chirality. Boundary/interface or non-flat-bundle mechanisms remain available. This limitation follows from the standard Atiyah-Singer formula, e.g. the six-dimensional compactification derivation in [Chirality Change in String Theory](https://iopscience.iop.org/article/10.1088/1126-6708/2004/06/014/pdf).

## 5. Actual supplied contact model, allowing all seven torsion classes

The actual E6 continuum angle optimization with the earlier supplied contact determinant and coefficients q=14,u=5 provides an independent numerical check beyond the ideal fixed E6 turn. The desired 023 class is *not* favored when the E6 configuration can respond. Representative multi-start energies across the same three tested point-contact coefficients .0018,.0045,.01 are approximately -0.00864620 (000), -0.00354817 (014), and -0.00284873 (023). This is a numerical relaxation comparison, not a global certificate for the continuous six-angle model. It agrees with the exact finite joint-census warning: one must derive the background class, not just constrain family holonomy.

The standalone exact verifier is familylock.py (NumPy/SymPy) with transverse_input.json containing 24 earlier checked gradients; it regenerates familylock.json. The numerical companion familycontact.py uses familypotential.py (NumPy/SciPy) and imports only local familylock.py; it enumerates 25 ordered phases at three contact strengths, 32 Fourier harmonics, 60 free starts per class, actual E6 Weyl orbit selection and extra starts. It regenerates familycontact.json. Both models condition on the supplied winding coefficients; neither derives the internal topology, physical chirality or the observed couplings.
