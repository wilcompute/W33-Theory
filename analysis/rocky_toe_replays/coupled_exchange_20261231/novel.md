# Non-Abelian Wilson character tomography from color-blind records

This advances the previous signed-U(1) population protocol in `activation_record_dynamics_20261231`'s successor `novel.py`: one internal scalar detuning gave the missing sine quadrature of an oriented Wilson loop. Here we derive an all-winding theorem for an isolated even cycle with arbitrary matrix-valued unitary links. The probe carries color but is maximally mixed in it; neither its preparation nor detection resolves a color basis. Higher short-time derivatives reconstruct the full conjugacy spectrum of the non-Abelian Wilson loop. Joint spectra alone are insufficient for a graph connection, but an additional sharp SU(2) word-character protocol solves that issue under composite-route access.

Prior repo searches identified `analysis/w33_20261013_toe59_wilson_girth_moments.py` (trace moments and first flux-sensitive girth), `analysis/2026-11-03_second_order_TOE_frontier.md` (transported non-Abelian Bianchi comparison), `analysis/2026-10-09_toe29_cat_covers_e7_ads_c8.md` (W33 incidence free fundamental group of rank 81), and `analysis/2026-11-05_five_fronts_h27_lorentz_mub_overlap_report.md` (finite non-Abelian gauge comparator). We are not claiming the prior free-group rank, Wilson-loop concept, Newton identities or quaternion character geometry as new. The new explicit protocol consists of a nonzero leading coefficient for **each winding** of the color-blind probability, its detuning quadrature, and a short word-query count for joint SU(2) calibration. Relevant established experimental work includes [Non-Abelian gauge field optics, Nature Communications 10, 3125 (2019)](https://www.nature.com/articles/s41467-019-10974-8) and [Wilson loop and Wilczek-Zee phase from a non-Abelian gauge field](https://www.nature.com/articles/s41534-021-00483-2).

## 1. The closed-ring matrix connection reduces to a single conjugacy class

On an even cycle with n>=4 sites labelled 0,...,n-1, let oriented hop j->j+1 apply w_j U_j, where w_j>0 and U_j in U(d); reverse hop is its adjoint. The color frame at each site is freely gauge-changeable. Place a calibrated real scalar onsite potential V at site 1, and zero onsite elsewhere. The probe starts at site 0, in color I/d; measure only presence at site n-1. Put

    P(t;V) = tr[A(t;V) A(t;V)^dagger]/d,
    A(t;V) = <n-1| exp(-i t H(V)) |0>.

The Wilson matrix W=U_(n-1)...U_0 transforms by conjugation at site 0. Tree gauge removes all U except the seam W; eigenbasis diagonalization decomposes P into the average of d scalar walk probabilities. Thus any color-blind record on this ring depends only on the normalized moments p_k=tr(W^k)/d, p_0=1, p_-k=conj(p_k). The following theorem shows it determines those moments individually.

## 2. The all-winding leading coefficient theorem

Let w=product_j w_j, k a positive integer and m=kn. Define c_m(V) as the Taylor coefficient of t^m, so P^(m)(0;V)=m! c_m(V). The winding exponent r in the scalar walk expansion corresponds to a difference between two seam-crossing exponents of the two paths contributing to the probability. A winding-k path pair needs at least kn hopping edges: their signed difference contains k times the entire oriented cycle. At exactly m=kn hops, every edge is traversed exactly k times in the combined pair counted with the second reversed. There is no backtracking. Since source and target are distinct adjacent sites, the two paths traverse opposite directions. With r=0,...,k-1 and s=k-1-r, their lengths are

    a=1+rn    (short direction plus r revolutions),
    b=(s+1)n-1    (long direction plus s revolutions).

The common phase factor in the probability cross term is z=i^a(-i)^b=-(-i)^m, independent of r and s because n is even. The common oriented product is w^k W^k after removing weights. Therefore, after subtracting all lower-winding contributions (a finite computation with known weights and already recovered moments), the remaining coefficient at V=0 is

    c_m(0)|_k = 2 z w^k Re(p_k) sum_{r=0}^{k-1} 1/(a! b!).

The sum consists entirely of strictly positive terms. In derivative units this equals 2 z w^k Re(p_k) C_k with C_k=sum binom(m,b)>0. There can be no cancellation of the highest winding coefficient, unlike in more general odd-cycle expansions. This is a recursive quadrature inversion, not an assertion that lower windings vanish at high derivative order.

At order m+1 with detuning, form the odd contrast c_(m+1)(+V)-c_(m+1)(-V). Winding k can use exactly one diagonal insertion and still have at least m hopping edges. The long path visits detuned site 1 exactly s+1 times and the short path visits it r times. The two insertions carry opposite imaginary phase factors. The resulting coefficient after subtracting lower windings is

    [c_(m+1)(+V)-c_(m+1)(-V)]|_k
     = 4 V z w^k Im(p_k) sum_r [
        (s+1)/(a! (b+1)!) - r/((a+1)! b!)].

Every bracket is strictly positive: factor 1/(a! b!) and use

    (s+1)/(b+1) - r/(a+1)
      = 1/n - r/(nr+2)
      = 2/[n(nr+2)] > 0.

Thus the missing signed sine quadrature of *every* power trace is observable. In derivative units the positive integer combinatorial factor for unit/integer weights is B_k=sum[(s+1) binom(m+1,b+1)-r binom(m+1,b)]. The coefficients of highest positive exponent in the Laurent-polynomial implementation, with P^(m)=i^m sum_l R_m(l) p_l and V=1, are exactly R_m(k)=-w^k C_k and [R_(m+1)(+1)-R_(m+1)(-1)](k)=2w^k B_k.

This argument does not depend on whether the microscopic links commute. The ring gauge makes them irrelevant to the color-blind probe except through W. To recover lower-winding contributions exactly, propagate the scalar seam-Laurent polynomials K_j for H^j_{n-1,0}. Then

    R_m(l)=[z^l] sum_{j=0}^m (-1)^j binom(m,j) K_j(z) K_(m-j)(z^-1).

These are real polynomials in weights and V, with integer coefficients before substituting physical weights. At each inversion step we know all p_l with |l|<k; the two nonzero leading terms determine Re and Im p_k. At k=d the first d power sums d p_k, through Newton identities, determine the characteristic polynomial of W exactly, including multiplicities. Therefore the color-blind population record under the two control settings (baseline and signed detuning contrast, experimentally three values 0,+V,-V) separates every U(d) conjugacy class. Highest derivative order is nd+1; for qutrit color on native point quadrangles this is 13, on incidence 8-cycles 25. Actual estimation at such high orders may be severely ill-conditioned, and we do not assert sample complexity or robustness. For special unitary groups fewer moments can suffice by their determinant/reality relations; the generic theorem uses d.

## 3. Joint non-Abelian connection tomography on graph cycles (SU(2))

Knowing each separate conjugacy spectrum does not fix the relative color axes of several loops. In a connected graph choose a spanning tree gauge. The independent non-tree link holonomies U_i, i=1,...,m, are all based at one root (using supplied tree transport). Simultaneous conjugation is the remaining gauge freedom. For SU(2), write U_i=a_i I+i v_i dot sigma with real a_i,v_i and a_i^2+||v_i||^2=1. Conjugation acts as a proper common SO(3) rotation on the three-vector v_i. Single word characters give a_i=tr(U_i)/2; pair characters give

    v_i dot v_j = a_i a_j - tr(U_i U_j)/2.

All pair characters therefore recover the vector Gram matrix, but only up to an orthogonal frame, not necessarily proper. A reflected vector set preserves every individual-loop spectrum and every pair-character trace. If the span has rank 3, any spanning triple detects the sign of orientation:

    tr(U_i U_j U_l)/2
      = a_i a_j a_l - a_l (v_i dot v_j)
        - a_i (v_j dot v_l) - a_j (v_i dot v_l)
        + (v_i cross v_j) dot v_l.

(The sign follows our U=a I+i v.sigma convention.) One triple character determines the nonzero determinant sign, resolving the complete residual discrete ambiguity. If the vectors span at most a plane, any orthogonal reconstruction can be adjusted to a proper rotation by flipping an unused direction; no triple is needed.

One need not measure all O(m^2) pair traces. Pick independent anchors adaptively by Gram rank tests, at most three. Select the first nonzero axis, query its inner products against later candidates until a second independent axis is found, and so on. The norm of each candidate is known from a_i. Every vector that was dependent at its inspection has its coordinates reconstructed from the earlier anchors, so no extra query to later anchors is necessary. At most 3m-6 total pair queries for rank three and m>=3 (three anchor pairs, at most three per remaining vector); for rank lower, fewer suffice. Together with m single characters and one triple, at most 4m-5 scalar word characters determine the entire gauge class at rank 3. For the W33 Levi incidence graph m=81 this gives 319 scalar character readouts.

This is a constructive gauge calibration under access to the traces of **ordered composite based loops**, not a claim that one isolated simple-loop experiment measures a whole graph's non-Abelian connection. A supplied routing apparatus may compose tree-to-loop paths sequentially or unroll a closed word to a ring comparator using the corresponding link operations; that resource is distinct from the native graph's passive static Hamiltonian. SU(2) word traces are real, so for accessible even ring comparators the first passive winding coefficient suffices; no detuning is needed for those traces. A single class function is not a joint connection. The reflected control explicitly witnesses the distinction.

## 4. Verification

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python novel.py` (NumPy, mpmath). 240 exact integer highest-winding coefficient checks on lengths 4,6,8,10,12, three weight patterns per size and windings 1..8 passed. Seven independent noncommuting matrix-link tests used actual block Hamiltonian powers (not only a diagonal-W surrogate), up to 8 sites and d=5 internal dimension; highest derivative 33. At 75-decimal working precision the worst recovered-moment error was 2.023e-59; characteristic polynomial compared against independent floating eigenspectrum max 2.69e-15. In a random 81-holonomy SU(2) connection the 319 queried traces recovered the common axes with max error 1.88e-14. One thousand further unqueried random product traces matched to 6.84e-14; the reflected connection had numerically identical pair traces but triple half-trace difference .0665946. The reconstructed orientation matrix determinant was .9999999999999906.

This is a calibrated, destructive single-excitation population measurement of a supplied classical matrix connection. It is not a nondemolition measurement of a spacelike Wilson operator on a dynamical non-Abelian gauge field. The latter is subject to relativistic causality obstructions established by Beckman et al., [Measurability of Wilson loop operators](https://arxiv.org/abs/hep-th/0110205). No native matter/gauge dynamics, physical TOE, one-photon ontology or experimental QED deviation follows from the comparator. What does follow is a constructive operational hierarchy: adjacency records -> individual oriented conjugacy spectra -> relative gauge geometry through ordered word traces.
