# Pascal parity gasket: native graph spectrum does not give the proposed shallow exponent

Lucas' digit identity says a Pascal entry C(n,k) is odd precisely when every binary bit of k is a bit of n. On triangular coordinates (x,y)=(k,n-k), this is x & y = 0. The allowed new corner choice at each binary digit is (0,0),(1,0),(0,1), hence the three-copy Sierpiński gasket construction. We put the unweighted nearest-neighbor graph Laplacian on the recursive triangular-cell graph, holding the three outer corners at Dirichlet zero. The choice of Laplacian is explicit; it is not an assertion that the information system must use it.

## Exact limiting spectral measure

Use the standard gasket spectral decimation theorem (see [Qiu's primary spectral-decimation paper](https://arxiv.org/abs/1206.1381)). At graph level m there are (3^(m+1)-3)/2 interior vertices. At birth level j there is one 2 eigenvalue when j=1 only, a 5 eigenvalue of multiplicity (3^(j−1)+3)/2, and a 6 eigenvalue of multiplicity (3^j−3)/2 for j≥2. Descendants use f±(x)=(5±sqrt(25−4x))/2, except that a 6 has only its plus child. Equivalently the spectral update has decimation polynomial x(5−x). The verifier independently constructs the bounded-degree graph and matches its first eight exact integer traces to the decimation eigenvalues for each level 1–5.

For a birth k steps behind the outermost level, asymptotic normalized multiplicities are 3^(−k−2) for each 5 descendant and 3^(−k−1) for each 6 descendant. The 2-series has total normalized mass tending to zero, since its number of descendants grows at most like 2^m and volume like 3^m. Because the uniformly bounded tails are geometric in (2/3)^k, these limits define a probability measure μ for the raw, unrescaled graph Laplacian. It solves
```
μ = δ_5/9 + δ_6/3 + ((f_+)_* μ)/3 + ((f_-)_*(μ−δ_6/3))/3.
```
Let μ'=μ−δ_6/3 and ν=δ_5/9+((f_+)_*μ)/3. Then μ'=Σ_(r≥0) 3^−r (f_-^r)_*ν, and ν is positive, supported on [3,5]. Both the weights and the scaling below come from the specified Laplacian, rather than a freely chosen list.

## Infrared response and exact nonconstant log modulation

Define Φ(x)=lim_(r→∞)5^r f_-^r(x) on [0,5]. The limit is positive for x>0 and strictly increasing, and Φ(f_-(x))=Φ(x)/5. Indeed, f_-(x)=x/(5−f_-(x)), so Φ(x) is x times a convergent product of positive factors 1/(1−f_-^j(x)/5), each increasing in x; the tails after r factors give relative error O(5^−r), uniformly on [3,5].

For E(X)=∫ X/(X+t) dμ(t), put b=ln5 and a=ln3/ln5=0.682606194486. The measure formula gives E(X)=X^a P(ln X)+O(X), with
```
P(u)=∫ Φ(x)^−a Σ_(r∈Z) h(u+rb−ln Φ(x)) dν(x),
h(z)=exp(−az)/(1+exp(−z)).
```
The O(X) includes the atom at 6, extending the unilateral sum, and replacing f_-^r(x) by Φ(x)5^−r. For the last point the absolute error for each kernel is uniformly O(X), since the two t values differ relatively by O(5^−r) and are comparable to 5^−r; the weights are summable. The derivative with respect to ln X obeys the same error analysis.

Every Fourier coefficient of periodized h is nonzero by the standard beta integral; its m-th coefficient is (π/b)/sin(π(a+i 2πm/b)). Therefore P would be constant only if the measure Φ^−a dν pushed to lnΦ modulo b were uniform. This is impossible: its support fits in a strict proper arc because f_-(5)<3 implies Φ(5)/Φ(3)<5. This proves that the smooth resolvent still has residual log periodicity without needing to prove any individual Fourier coefficient nonzero. The direct spectral replay estimates the first cosine amplitude at 7.12×10^−6 of the mean (small because smoothing strongly damps this harmonic). It includes the analytic bound on the missing anchor tail; the amplitude is a numerical estimate, not an interval-arithmetic certificate.

The trace-law exponent averaged over a log period would convert to w=−1+2a/3≈−0.544929. This is neither the previous hand-specified 1/13 response exponent nor a constitutive ground-state energy or stress tensor. This one clean, intrinsic Pascal-derived graph is a discriminating negative control for the hypothesis that recursive incidence alone picks near-vacuum response. A mixed-prime or nonlattice graph might remove the residual log periodicity, but it must also independently explain why its effective branch weight and its relaxation rate yield the right exponent.

Run `node replay.js`. The JS body was tested in V8; integer traces are exactly representable, and decimation verifications and Fourier estimates use floating point.

## General no-go: every uniformly elliptic scalar graph Laplacian

This part does not depend on spectral decimation. On any connected N-vertex graph with counting measure and edge conductances at least c>0, take a spanning tree and a depth-first closed walk on that tree, length 2(N−1) edges. Map vertex functions to functions on the 2N−1 visit positions by duplication: Jf(j)=f(v_j). Every vertex is visited at least once, so ||Jf||²≥||f||². Each tree edge is traversed twice, so the unweighted visit-path energy is exactly twice the unweighted tree energy, hence at most 2/c times the graph energy. Minmax on the image of the lowest k+1 graph eigenvectors yields λ_k(path_2N−1)≤(2/c)λ_k(graph), numbering from k=0.

Path eigenvalues are 4 sin²(πk/[2(2N−1)]). For 0<E<2c the strictly positive graph count at E divided by N is at most
```
[(2N−1)/N]*(2/π)*asin(sqrt(E/(2c))).
```
The same bound holds for the positive eigenvalues of disconnected graphs by summing component counts; zero modes are then separate atoms. For a connected sequence with N→∞ and size-independent c the zero-mode weight vanishes. Any weak limiting empirical spectral CDF obeys N(E)=O(sqrt(E)) (first at continuity points, then by right continuity); integrating the resolvent kernel by parts gives E(X)=O(sqrt(X)). The pure response exponent 1/13 is therefore impossible on **any** such scalar graph Laplacian, including mixed-prime or nonlattice variants, regardless of degree or how many scale branches are present. This is an infrared density bound, not a claim of diffusive transport. A finite number of pinned Dirichlet vertices does not invalidate the large-volume statement: restriction increases eigenvalues by minmax, while the normalization changes by a factor tending to one.

A related local bound holds on any infinite locally finite connected uniformly elliptic graph. With f=P_[0,E]δ_v and p=||f||²=f(v), one has energy(f)≤Ep. Along a simple ray from v, Cauchy–Schwarz gives |f(v_j)−p|≤sqrt(j Ep/c). Thus the first floor(cp/(4E))+1 amplitudes have magnitude at least p/2, yielding p≥cp³/(16E) and p≤4 sqrt(E/c). Any fixed finite-support vector inherits the same exponent via Cauchy–Schwarz for the positive projector. Genuine escape routes include higher-order dispersion, size-dependent weak couplings, and extended probes with no uniform locality bound. This theorem does not force that these routes also furnish a physical constitutive energy.

Run `node general_bound.js` for a direct check of the minmax direction over all 772 connected labelled graphs on up to five vertices. It diagonalizes the Laplacian independently with symmetric Jacobi rotations and compares every eigenvalue with the closed-form path benchmark.


## Constructive escape: a connected weak-bond comb

The lower bound on conductance is essential. Take an N-vertex unit-weight backbone path and attach one leaf to each backbone vertex i, with edge strength t_i = frac(i theta)^13 for any irrational theta. This defines a single infinite connected locally finite graph and its finite truncations, but not uniform ellipticity. With original variables (a_i,b_i) on backbone and leaves, let d_i=b_i−a_i. The energy becomes the direct sum of the backbone quadratic form in a and diagonal leaf stiffnesses t_i in d. The original norm is ||a||²+||a+d||² and is bounded below and above by c_- and c_+ times ||a||²+||d||², with c_±=(3±sqrt(5))/2 from a fixed 2x2 quadratic form. Hence for the eigenvalue counts at E, normalized per 2N, the actual graph's count is between the direct-sum counts at c_- E and c_+ E. By equidistribution, the leaf empirical count converges to t^(1/13) for 0<t<1, while the backbone contributes O(sqrt(t)). For every weak limiting bulk spectral law the graph CDF is therefore bounded above and below by positive multiples of E^(1/13), as is its resolvent response by X^(1/13). This identifies a genuine connected scalar-graph escape once increasingly weak edges are allowed. It does not prove an exact leading coefficient or derivative limit for the response, and the desired exponent is inserted into the leaf law, not selected or derived physically. Run graph_bound.py (NumPy) for minmax checks on example families and this comb.

If a scalar stiffness dominates c0 times the p-th power of a uniformly elliptic graph Laplacian in quadratic-form order, minmax similarly gives count O(E^(1/(2p))) and response O(X^(1/(2p))) for integer p>=1. In particular p<=6 still excludes 1/13 in the same normalization.
