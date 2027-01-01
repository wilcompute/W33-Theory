# Exact exceptional multi-plane vacuum: purity, Vinberg rank and the merging transition

Pass [13188](https://github.com/wilcompute/W33-Theory/commit/2e9e793e57689e4d9935319e3c99902683dc1a95) excludes the originally proposed one-parent circle model at discrete turns; [13189](https://github.com/wilcompute/W33-Theory/commit/01d10696653807d1058071feeaafa05975fafa1c) finds a rescue of its force/light-mode counting with supplied family turn near 2/5, but the tower coupling mismatch remains and its multi-plane scalar optimizer finds almost-zero parent costs accompanied by large merging. This calculation replaces the multi-plane numerical search by an exact theorem and explicit native witnesses. It does not challenge the separate circle potential and contact assumptions, or derive the family turn dynamically.

## 1. The cubic cost is exactly controlled by the same exchange and information purity

Use the actual E8 root basis and E6×A2 grading from the preceding [e8parent](https://github.com/wilcompute/W33-Theory/tree/88a79f7343e271b9831114dd2818a905808ed2e3/analysis/rocky_toe_replays/relational_vacuum_compensation_20270101). In conventional root-length-two normalization, the E6 force is

    Omega6 = I/6 + Swap/2 − D^†D/2,

with D the symmetric cubic contraction 27⊗27→bar27, DD†=10I. We reconstructed its signs from actual bracket coefficients on two distinct family weights, fixing the relative weight-basis phases with A2 raising generators. The signed 27×27×27 cubic has 270 nonzero entries; all 6,561 signed grade-plus brackets independently agree with D times the family epsilon tensor. The complete 729×729 exact integer matrix identity 6Omega6=I+3Swap−3D^T D is checked, 531,441 entries, including interference. This checks rather than assumes normalization relative to the one-parent E8 algebra.

Let P_i be n plane amplitudes each with 27×3 components and sum of squared norms 1. Write x_{ia} for its E6 column at family label a and

    rho = sum_{i,a} x_{ia} x_{ia}† ,
    J = 1/2 sum_{ia,jb} ||D(x_{ia},x_{jb})||²,
    d6² = sum_A (Tr rho T_A)^2,
    t² = squared A2 moment.

The tensor identity implies the exact nonlinear relation

    J = 1/6 + Tr(rho²)/2 − d6².

Thus at E6 D-flatness the putative merging suppression is impossible irrespective of the number of planes. The rank bound rank(rho)≤min(27,3n) implies J≥1/6+1/[2 min(27,3n)]≥5/27. This is not a statement about an individual basis weight; it holds for arbitrary coherent complex amplitudes.

In the conventions of the actual 13189 merge script, the normalized energy includes the moment term (d6²+t²)/2, the nonnegative bracket cost F=Σ_{i<j}||[P_i,P_j]||², and extra merging cost cJ. In particular the script's variable F is half of this bracket cost (because its parts routine sums both plane orders). Therefore

    E = c(1/6 + Tr(rho²)/2) + (1/2−c)d6² + t²/2 + F.

For 0≤c≤1/2 and n≤3 this establishes E≥c(1/6+1/(6n)). We next construct saturating witnesses.

## 2. Three genuinely distinct commuting planes and the exact global energy

Among 81 grade-plus E8 roots enumerate triples {r,s,t} with r+s+t=0. These are 270 A2 cyclic triples. Their pairwise orthogonality graph has degree32 and 4,320 edges. It contains precisely 1,440 triangles and no four-cliques. Every triangle of triples has nine distinct E6 projected weights and each triple has all three family labels. Pick one of these triangles and let X_k be the sum of the three unit root vectors in its k-th triple.

Within an A2 triple root differences are not roots; the diagonal Cartan bracket is proportional to their sum and vanishes. Distinct orthogonal triples have neither root sums nor root differences. Consequently all X_k commute with each other and with all adjoints. This is the exact normal (D-flat) commuting (F-flat) sector of the supplied parent scalar energy. It is not the same as forcing the separate symmetric cubic to vanish.

Take P_i=X_i/sqrt(3n), i=1,...,n. Both moments and bracket cost vanish exactly, rho has 3n equal nonzero eigenvalues, and every plane has equal squared norm 1/n. Thus

| n | exact minimum for 0≤c≤1/2 | merging J at constructed minimum |
|---:|---:|---:|
|1|c/3|1/3|
|2|c/4|1/4|
|3|2c/9|2/9|

If 0<c<1/2, every global minimizer must have zero moments and zero bracket cost and must saturate the purity bound. In particular at n=3,c=.3 the actual global minimum is 1/15=.0666666667, below 13189's sampled .0708065695. The nonzero positive cubic cost used by earlier height selectors does not emerge from merely adding free parent planes. Here we can certify the optimum rather than infer it by numerical relaxation.

## 3. A stronger all-plane obstruction from the actual Cartan subspace

Use the same canonical mutually orthogonal triple of triples. Exact rational elimination on the stacked adjoint bracket operators gives common centralizer dimensions 8,3,3 in grades 0,+,− respectively. In particular the three-dimensional semisimple commuting span is self-centralizing within grade+, hence is a maximal Cartan subspace of the order-three Vinberg grading. The six E8 roots perpendicular to all nine roots form an A2 *inside E6*, not the original family A2. The remaining grade-zero stabilizer dimension8 is exactly this A2 (its two-dimensional Cartan completes the six roots).

For any number of plane fields with F=0 and summed compact D moment zero, the faithful adjoint representation matrices commute. Simultaneous upper triangularization in an orthonormal basis is possible for commuting complex matrices. At the first diagonal entry of Σ[P_i,P_i†], all strictly upper triangular contributions are nonnegative squares. Their sum vanishes; induction removes every strictly upper off-diagonal entry. The matrices are therefore simultaneously normal and semisimple.

By Vinberg's Cartan-subspace theorem, every such semisimple commuting space lies in a maximal Cartan subspace and all Cartan subspaces are conjugate under the grade-zero complex group. Since the exhibited maximal space has dimension three, any number of parent zero-energy planes has span dimension at most three. Consequently the rank of the E6 column density is at most nine, giving the stronger universal flat-parent bound

    D=F=0 => J ≥ 2/9.

This bound is sharp even with any n≥3 planes (use an equal-row-norm tight frame of n vectors in the three-dimensional Cartan subspace; squared singular values 1/9 on the nine E6 weights follow from the frame operator). No increase in the number of directions removes the merging. At n=3 and 0<c<1/2, every global minimizer saturates rank(rho)=9, so its plane span is precisely a full Cartan subspace and its common grade-zero stabilizer is only eight-dimensional. Adding a Wilson-line constraint can only shrink the common stabilizer; it cannot give the desired 12 forces in this branch. This conditional conclusion applies to the supplied potential and flat branch, not to arbitrary brane-localized nonzero-energy sectors.

Primary reference for the Cartan-subspace theorem: E. B. Vinberg, [The Weyl group of a graded Lie algebra](https://mathweb.ucsd.edu/~nwallach/vindbergpaper.pdf). The concrete grade and centralizer checks above do not assume a generic rank from a table.

## 4. Exact nonmerging transition and a sharp obstruction at larger plane number

Rearranging the same energy gives

    E=(1/2)(1/6+Tr(rho²)/2)+(c−1/2)J+t²/2+F.

For c>1/2 and n≤2 the lower bound (1/2)(1/6+1/(6n)) is attainable with J=t=F=0. The actual basis nonmerge graph is the Schläfli graph: the clique counts for sizes1,…,7 are 27,216,720,1080,648,72,0. Pick a six-clique; use 3n distinct weights from it, three different family labels per plane, all equal amplitudes. Every cubic product vanishes, and rho is maximally mixed on 3n weights. Thus the global ground energy is exactly a piecewise-linear function proportional to min(c,1/2), with J jumping from 1/3 or 1/4 to zero across c=1/2 in the one- or two-plane model. At equality the minimizing set can be degenerate. This is an exact coupling transition in the supplied scalar model, not a dynamical derivation of c.

For n≥3, J=0 requires the entire column span L to satisfy D(L,L)=0, because J is a sum of squares. The projectivization of L lies in the rank-one Cayley plane. The maximal projective linear subspaces there are P^4 and P^5 (Landsberg–Manivel, [primary classification](https://people.tamu.edu/~jml/LMsexpub.pdf); see also Manivel, [On the derived category of the Cayley plane](https://arxiv.org/abs/0907.2784)). Consequently rank rho≤6 and every merging-free candidate has E≥1/8. In the three-plane model the earlier six-clique realizes this with two different family labels per plane, missing a different label on every plane.

There is a stronger explicit variational competitor. In the reproducible weight order select clique (0,1,2,3,5,9) and pair the six occupied weights by plane, each plane missing its own label. For each pair the unique new basis weight with precisely these two merge partners is respectively (21,13,4). The three new weights mutually merge. Put probability (1−r)/6 on each old weight, r/3 on each new weight in its plane's missing label. This keeps family moment zero and each plane norm exactly 1/3. Direct native cubic contractions give

    J=r/3,
    Tr(rho²)=(1−r)^2/6+r²/3,
    F=r²/3.

Thus E(r)=1/8+(c/3−1/4)r+11r²/24. For every 0≤c<3/4 its minimum within this interval at r=(3−4c)/11 is strictly below 1/8. No merging-free configuration can be a global minimum in the three-plane model until c≥3/4, even though one and two planes undergo a sharp transition at c=1/2. This lower threshold is not proved sufficient for three planes. It is independent of the parallel optimizer or any fit to masses and coupling constants.

The verifier reconstructs the native signed cubic and every graph from integer E8 roots. It checks exact 531,441-entry Casimir, rational centralizer ranks, all 1,440 clique weights, original-basis bracket cancellations, numerical normalized witnesses, interpolation path and 32 uniform random complex comparisons of the independently constructed operator and cubic cost. Replay with NumPy/SymPy: python e8family.py.
