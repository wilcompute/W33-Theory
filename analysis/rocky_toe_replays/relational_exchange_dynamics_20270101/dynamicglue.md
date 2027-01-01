# Dynamical null geometry: quantum apex transport, irreducible gluing strain, and actual Lorentzian hinge curvature

Builds on [nullglue](../null_exchange_fields_20261231/nullglue.md) in the latest parallel tree/causal-cone packet. Repo search located that prior static projectivity result. Projectivities are the established combinatorial holonomy of [Joswig](https://arxiv.org/abs/math/0102186); metric matching and dihedral hinge curvature are standard [Lorentzian Regge geometry](https://doi.org/10.1088/1361-6382/ad37e9). The following distinction matters: projectivity incompatibility is not identical to Regge curvature. Here we compute both on actual supplied simplex complexes.

## 1. Soft rates cannot remove an apex mismatch

Restrict the signed K5 inverse Laplacian to a four-negative-spoke star with equal spoke rate -r and equal positive base rate b. At positive r,b with r<4b it has one radial negative eigenvalue -5r and three tangential eigenvalues 4b-r. Its metric edge intervals are exactly

    s_base = 2/(4b-r), a_apex = (r-b)/(r(4b-r)).
    q = a/s = (r-b)/(2r) < 1/2.

The base edges are spacelike, all four apex spokes null iff r=b. Crucially a<s/2 throughout this two-rate family. Allow *each* simplex independent r,b. On a shared face one can have either all six base intervals (apex omitted) or three base plus three apex intervals (apex present). Two differently placed apexes cannot exactly match their face intervals, even by changing scales: matching requires a=s in at least one cell, impossible in this family. For base scale s>=s_min>0, the squared mismatch when one apex is omitted obeys

    3[(s_i-s_j)^2 + (q_i s_i-s_j)^2] >= (3/5) s_min².

This follows by minimizing over s_i for fixed s_j>=s_min: the residual is 3 s_j²(1-q_i)^2/(1+q_i²), and q_i<1/2. If both apexes are present on distinct shared labels, the two double-counted unlike interval differences sum to -(1-q_i)s_i-(1-q_j)s_j <= -s_min, yielding at least s_min² by Cauchy-Schwarz. Thus the previous facet-projectivity hard mismatch obstruction persists under this continuously deformable two-rate metric family, not merely in the binary equal-weight limit. Scale collapse or more general anisotropic rates might escape it.

As a supplied elastic comparator, fix base s=2/3 and allow each q in [-.5,.24], so every apex hinge remains timelike. Cost divided by s² is sum of actual squared face mismatches plus lambda sum_i q_i². Globally minimize over assignments on the boundary of a 5-simplex (6 cells). For fixed assignments solve its convex box-constrained quadratic. Exact safe pruning: every base/apex unlike edge incurs at least .76² in these units, so an assignment with equal-rate cost C cannot go below .76² C. Full 15,625 assignments have minimum C=12 (30 assignments); only those 30 need continuous minimization after the lower bound. Numerical minima at lambda=0,1,10 are 6.9312,6.9888,7.5072, all positive; shared null rates remain selected on five aligned cells and the exceptional sixth cell shifts to q=.24, nearly a null hinge. At lambda=0 the minimum saturates the analytic 12*.76² lower bound exactly. Thus frustration actually deforms a causal metric toward a signature-boundary hinge in this supplied elastic model.

## 2. Reversible quantum motion of the local time/apex direction

In the full-four-star branch and one common metric sign only, use one five-level local register marking the apex (a label of the actual simplex, not a new coordinate). H_diag measures the sum of squared discrepancies between the six genuine shared-face intervals, divided by s². At q=0 a shared face has penalty 0 for matching projectivity; unlike face types cost 3; different present apexes cost 4. Add a label-symmetric onsite complete-graph mixer -g sum_x sum_(a!=b) |a><b|. This parent and mixer are supplied; transition does not derive from primitive exchanges. It is a real time-independent local Hermitian Hamiltonian, not a stochastic selection rule.

Cone over boundary of a four-simplex: 5 cells, 10 faces, full 3,125-state matrix. Unique classical minimum (all apexes at cone vertex 5), classical gap 9. Actual sparse ED at g=.1 gives ground probability .99907488 on that minimum, gap 8.6872 and mean mismatched-face count .00370182. At g=.3 probability .99098409 and gap 7.99898. Thus the previously selected common apex remains robust to finite coherent transitions in this comparator.

Boundary of a five-simplex: 6 cells, 15 faces, full 15,625 states. Every classical state costs mismatch; exact census gives minimum 12 (in s² units), four mismatched facets and thirty degenerate minima. These minima have five cells sharing a majority apex and the lone sixth cell (which omits that vertex) choosing one of its five labels. At g=.02 the ground remains .99996495 in those minima but is globally symmetric, not spontaneously choosing a unique global apex; mean mismatches 4.000134.

The thirtyfold degeneracy explains a new separation of dynamical scales. Within any fixed majority apex, the minority cell is free to hop among five labels, a K5 configuration graph with gap 5g. Changing the majority apex requires at least four cell flips. For each pair of majority labels the minimum Hamming distance four occurs in exactly one pair of local minima (15 such pairs). Its 24 shortest histories each cost intermediate denominators (12,16,12). Thus the leading offdiagonal within that pair is

    -24 g^4/(12*16*12) = -g^4/96.

Projecting onto the normalized uniform ground in each of the six majority groups divides this coefficient by 5. Six equal pair amplitudes give a K6 splitting gap

    gap = g^4/80 + O(g^5).

All path denominators and coefficients were exact rational checks. Full sparse eigenvalue gap/g^4 at g=.02 is about .01278, at g=.1 about .01403, approaching 1/80=.0125. The small g corrections and large-g behavior are not asserted universal. This is geometry-selected slow tunneling of a time-label record, not cosmological irreversibility or physical proper time.

## 3. Actual Lorentzian curvature even in the perfectly compatible null geometry

The cone is intrinsically perfectly matched at q=0, but far from flat. This separates the concept of projectivity matching from spacetime curvature. Choose its consistent apex and equal base interval s. The four apex displacement vectors have inner products

    Gram/s = I/2 + (q-1/2) all_ones.

At q=0 this is signature (3,1); every internal triangle joins apex to two base vertices and is timelike (its Gram determinant is -s²/4). Its spacelike normal plane sees *real Euclidean rotation*. The other two simplex-edge vectors projected orthogonally away from that timelike hinge have norm²=s and mutual product s/2. Hence the actual interior dihedral angle is pi/3. Each such hinge lies in three 4-simplices (choose two from the remaining three base vertices); there are ten internal triangular hinges. The Lorentzian Regge deficit, using positive spatial sign convention, is therefore

    delta = 2*pi - 3*pi/3 = pi.

The rotation holonomy in the normal plane is by pi, despite *zero* intrinsic mismatch and a perfectly consistent apex. Area magnitude at s=2/3 is 1/6. This is a curvature certificate, not merely a graph connection analogy. No Einstein equation or Regge stationary-action condition is claimed, and orientation/causal consistency at the singular cone vertex is not established.

For general uniform q<1/4 (same timelike hinge type), the Schur complement of the exact hinge Gram block gives

    cos(theta) = (2q-1)/(2(3q-1)),
    norm²/s = (3q-1)/(4q-1),
    delta(q)=2*pi-3 arccos(cos(theta)).

As q ranges from -infinity up to 1/4, cos(theta) lies strictly between 1/3 and 1, so delta > 2*pi-3 arccos(1/3)=2.590307 rad. Uniform softening of the star rates cannot flatten this cone while preserving the timelike hinge type. Deformations toward q=.24 only increase the deficit to 5.14243. This suggests two distinct energy terms in a dynamical geometry: compatibility cost to match neighboring metrics, and holonomy curvature cost even when they match. The former alone cannot be Einstein gravity.

Replay: OPENBLAS_NUM_THREADS=1 python dynamicglue.py. Exact simplex enumeration, exact symbolic metric inverse and hinge Schur complement, complete 15,625-boundary and 3,125-cone energy census, rational fourth-order path enumeration, sparse quantum diagonalization with fixed random start, convex soft-rate optimization with analytic pruning. All models hold fixed combinatorics, supplied rates, mixer, selected branch and penalty. No physical constants, gravitational dynamics or continuum unification derived.
