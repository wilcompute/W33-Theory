# Optimal exact determinant records from temporal probes

The previous causal Stinespring calculation (Life L551–554, packet
`reciprocal_constraints_20261229`) used V:C^d -> C^D (D=dr), P=VV†,
and a normalized Choi vector vec(V)/sqrt(d). When the hidden input frame
is forgotten, the trace Berry curvature has fractional periods; the
determinant line restores integer periods. A singlet projection on d
supplied Choi records obtained its normalized wedge state with
probability d^{-d}. Here we derive the **optimal exact heralded
probability with any fixed number n of identical records**, for either
discarded input frames or full Choi records. D>d is necessary; when
D=d the output subspace is known.

Literature cross-check: Keyl and Werner, [Estimating the spectrum of a
density operator](https://arxiv.org/abs/quant-ph/0102027), establishes
Schur sampling. Bene Watts et al., [Anti-symmetrization is cheap and
useful](https://arxiv.org/abs/2610.06737), Oct 2026, constructs efficient
streaming and Schur-based approximate anti-symmetrization and discusses
optimal sample complexity. Our scope here is the exact, universally
heralded, fixed-copy success probability; this does not settle their
approximate or efficient streaming questions. Repo search found earlier
fermionic exterior powers and antisymmetrization in bracket and
reciprocal-history reports; L554 supplied the single d-copy herald,
not an optimal fixed-n bound.

## Theorem: universal optimum

Let rho=P/d, for any rank-d orthogonal projector on C^D. From n
independent copies, a successful quantum instrument must return the
pure Slater ray det(P)=wedge^d ran(P), encoded in wedge^d C^D. The
maximum success probability (indeed achieved uniformly) is
```
p(n,d) = d^(-n) sum_{lambda partition n, length(lambda)=d}
                    f^lambda dim S_lambda(C^d).
```
The same optimum holds if each input is the full normalized pure Choi
vector of the unknown isometry V, with access to all reference legs,
and success must be exact for every V. These are supplied copies, not
a controllable isometry oracle.

### Mixed records: upper bound

For each successful Kraus map K, positivity forces K applied to every
vector in W^tensor n to land in the one-dimensional wedge^d W for
every d-plane W. If a product tensor's factors span a space of rank
<d, extend that smaller space to two different d-planes. Their wedge
rays are distinct since D>d. Thus K kills the product tensor.
The span of all W0^tensor n, dim W0=d-1, is precisely the direct sum of
Schur-Weyl blocks with <=d-1 rows: in a fixed coordinate (d-1)-plane
only these blocks occur, and its U(D) orbit spans the full
S_lambda(C^D) tensored with each permutation multiplicity space.
Therefore every success Kraus map vanishes on those blocks. For
rank-d input, no block with >d rows is present. Trace nonincrease
bounds success by the weight of exactly d-row blocks. Uniform
eigenvalues make that weight f^lambda dim S_lambda(C^d)/d^n.
For arbitrary positive spectrum on the d-plane the same proof gives
the Schur polynomial weight f^lambda s_lambda(eigenvalues).

### Achieving the bound by an explicit instrument

For each d-subset S of n slots denote by A_S its antisymmetric
projector, and A=sum_S A_S. This is a positive central element of
the permutation algebra. Its kernel on rho^tensor n contains exactly
the blocks with <d rows. Indeed, those blocks have no sign component
on d chosen slots; every block with >=d rows has one by the Young
branching rule, equivalently the antisymmetric column of d boxes.
The permutation translates span its whole irreducible block. Put
B=A^{-1/2} on its support and zero on the kernel. Use Kraus maps
A_S B, reorder selected slots first, discard the others.
Their squared sum equals BA B=projection onto support(A). Each
commutes, prior to reordering, with P^tensor n and returns the unique
d-fold antisymmetric ray in W; add a failure Kraus on the kernel.
This attains the bound without knowing P, also for unequal spectra.
Implementation may be expensive: the formula is an exact collective
instrument, not a claim of geometrically local circuit efficiency.

### Pure causal Choi records do not improve exact success

Take a successful Kraus K, and write f(V)=K vec(V)^tensor n (normalization
does not affect vanishing). Its entries are homogeneous holomorphic
polynomials in the matrix entries. The equations v_j wedge f(V)=0
for every column hold on the isometries. They also hold for all full
column-rank matrices: substitute the first d columns of U(D), which
is Zariski dense in GL(D,C) (the complexified Lie algebra is all
gl(D)); then the polynomial identities extend to GL(D,C). Full
column rank implies f(V) is in the determinant line of ran V.
At a rank-deficient V, take full rank limits in two distinct
d-plane extensions; continuity forces f(V)=0.

The symmetric n-th tensor power of C^D tensor C^d carries the
multiplicity-free Cauchy decomposition into S_lambda(C^D) tensor
S_lambda(C^d). The span of vec(M)^tensor n for rank(M)<=d-1 contains
exactly the blocks with <=d-1 rows: restrict to a fixed
(d-1)x(d-1) coordinate corner, use polarization and the Cauchy
decomposition there, and apply GL(D)xGL(d) rotations. Thus K kills
the lower-row blocks also with references retained. On the Choi
state, their weight is the same Schur probability (input marginal
I/d); all Kraus maps together cannot do better. Discarding references
and using the prior instrument achieves equality. This argument
does not assume permutation-only protocols or covariance of K.

If V is a controllable isometry oracle instead, preparing a
normalized antisymmetric input and applying V to each of d input
legs produces the determinant ray deterministically. The difference
between intervention and stored record access matters. None of these
protocols recovers an arbitrary hidden input-frame phase from P.

## Closed qutrit and qubit laws

For d=2 failure is the symmetric block, (n+1)/2^n. For d=3 the
failed partitions are (n-j,j). Hook and Weyl dimensions give
f=C(n,j)-C(n,j-1) and dim=(n-2j+1)(n-j+2)(j+1)/2.
Put N=n+1: f=(N-2j) C(N,j)/N. Sum over half of j=0..N,
using the symmetry j->N-j and zero midpoint. With X the sum of N
fair independent signs, E X²=N, E X⁴=3N²-2N, this gives
```
1-p(n,3) = (n²+3n+8)/8 * (2/3)^n.
```
For n=3 p=1/27 as before. For n=22 p=.9906774115, n=29
p=.9990847508, n=36 p=.9999191911. Disjoint triples instead give
1-(26/27)^floor(n/3), dramatically less. A qutrit single-time
input/output record plus one binary port has D=6 and determinant
coordinate dimension C(6,3)=20 as before. The asymptotically
successful collective protocol furnishes that integer-flux
record without secretly treating two temporal ends as two simultaneous
physical qutrits. It does consume multiple independently prepared
identical process records. A common unknown subspace across them is
essential, and the heralded output is a ray, not an absolute phase
reference or a physical metric dynamics.

## Verification

Run `OPENBLAS_NUM_THREADS=1 python determinant_records.py`. The code
computes exact hook/Weyl sums, checks qubit/qutrit closed forms,
independently enumerates word insertion shapes by RSK, constructs
the permutation-projector instrument on actual tensor spaces,
and verifies the output on random embedded complex 3-planes.
JSON contains the actual counts and residuals.

## Nonuniform spectra: the rare record fixes the exponential rate

For a rank-d mixed input with eigenvalues p1>=...>=pd>0, optimal
failure is the total Schur weight of partitions with at most d-1
rows. By the RSK correspondence it is also the probability that an
iid p-letter word has no decreasing subsequence of length d.
Missing the rarest letter is sufficient, yielding q_n>=(1-pd)^n.
Conversely, each Schur polynomial is bounded by its dimension
times p1^lambda1 ... pd^lambdad, because other weights are majorized
by its highest weight; with sorted log p this rigorously bounds
each monomial. Weyl's dimension is at most (n+d)^[d(d-1)/2].
The number of standard tableaux f^lambda is bounded by the
multinomial n!/prod lambda_i! (assigning the labels to rows uniquely
specifies a row-increasing tableau). Summing over all compositions
with at most d-1 nonzero entries in fixed positions yields
```
(1-pd)^n <= q_n <= (n+d)^[d(d-1)/2] (1-pd)^n,
lim q_n^(1/n) = 1-pd.
```
Thus the bottleneck is the least occupied information direction,
not the most energetic direction or an arbitrary scale. This is an
exact asymptotic statement for fixed d and fixed spectrum, not a
uniform bound as d grows. The verifier checks rational Jacobi-Trudi
weights for three nonuniform qutrit spectra to n=40 (120 tests).
