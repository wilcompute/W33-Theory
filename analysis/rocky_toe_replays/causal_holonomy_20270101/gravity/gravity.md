# Pregeometry from constrained exchange currents: diameter selection, the tetrahedral hinge, and a quantum-vacuum obstruction

Run `OPENBLAS_NUM_THREADS=1 python gravity.py` (NumPy, SciPy). Frozen results `gravity.json`. This packet builds on the previous exact spin-two current-energy construction and reviews parallel [5c2c6fd](https://github.com/wilcompute/W33-Theory/commit/5c2c6fd), whose bundle/Higgs progress is complementary rather than an adjacency selection mechanism.

The new result is a geometry-free optimization rule with an unexpectedly sharp relation to the dimension of response records. It starts with anonymous labels and permits every pair to exchange. The fully optimized graph is supported on the **diameter** pairs of the resulting voltage records, not nearest neighbors of an assigned embedding. This leads to a finite coordination threshold between three and four response dimensions. It also gives a sharp obstruction: isotropic full-record minimization, even after adding an opposing quantum oscillator vacuum contribution, produces graphs of diameter at most two and a uniformly nonzero gap, not extended three-dimensional space.

## 1. Eliminate connectivity and exchange currents together

Let N anonymous vertices have all unordered pairs available. Choose an arbitrary reference orientation and form the incidence matrix D. Supply a neutral family of r record demands B (an N by r real matrix, 1^T B=0). Let c_e >= 0 be an exchange conductance with budget sum c_e=W>0; zero conductance means the edge is absent. For currents f_e in R^r, define

    cost(c,f) = sum_e ||f_e||²/c_e,  D f = B.

The zero-conductance convention permits only f_e=0 at c_e=0, with zero cost there. The constrained current minimization is precisely the generalized graph Thomson principle already used in our spin-two packet, now with unknown adjacency. At fixed connected graph, with L=D diag(c) D^T and V=L^+ B, its value is F(c)=tr B^T L^+ B.

Eliminating the conductances at fixed currents by Cauchy-Schwarz gives

    min_c cost(c,f) = (sum_e ||f_e||)^2/W,
    c_e = W ||f_e|| / sum_a ||f_a||.

Consequently the geometry-free graph selection is equivalent to a vector minimum-total-flow problem:

    min_c F(c) = (min_{Df=B} sum_e ||f_e||)^2/W.

The dual of the norm minimization is max tr B^T X over X satisfying ||X_i-X_j||<=1 for every pair. Strong finite-dimensional convex duality holds since the equality equation has a feasible current. This exposes response geometry directly: all pairs are exchange eligible, but the vector demand and convex cost select a particular support. There is no given spatial embedding or locality notion.

At a connected optimum, KKT differentiation gives

    partial F/partial c_(ij) = -||V_i-V_j||².

Thus every positive conductance must attain the largest voltage separation over **all** possible pairs. Every unused pair has separation at most this common diameter. Equivalently the optimal graph is a subgraph of the diameter graph of its row vectors V_i in R^r. This condition is sufficient as well: if c* and V obey B=L(c*)V and all active edges have maximal length d, then F*=Wd². For any other graph/current pair, including disconnected ones if the demand is feasible, Cauchy-Schwarz gives

    (tr B^T V)² <= cost(c,f) W d².

At the candidate, tr B^T V=Wd², so its cost attains the global lower bound. This certificate never assumes a connected competitor. For disconnected optima, the dual formulation still provides a feasible potential whose active edges saturate diameter, though the componentwise pseudoinverse gauge choice need not be that potential.

The fixed-topology electrical optimization background is [Ghosh, Boyd and Saberi, Minimizing Effective Resistance of a Graph](https://web.stanford.edu/~boyd/papers/eff_res.html). The elimination of topology and the diameter condition follow from the above direct current-law derivation; this is not a proof that nature supplies B, W or this equilibrium law.

## 2. The three-coordinate threshold and the toroidal hinge

Where the r response vectors are distinct, known Euclidean diameter graph theorems imply:

* r=2: at most N diameter edges (N>=3).
* r=3: at most 2N-2 diameter edges (N>=4), and every diameter graph embeds in the real projective plane. See [Swanepoel, A new proof of Vázsonyi's conjecture](https://arxiv.org/abs/0705.0606), including its projective-plane consequence.

Thus three independent distinct response records cannot select a connected six-neighbor cubic periodic graph, which requires 3N edges. This is not simply an insufficiency of numerical sampling. Repeated voltage vectors can make blow-ups and bypass the count, but those vertices are indistinguishable in the selected response geometry; the theorem is on distinct rows. Additional flux costs, restricted exchange eligibility, higher-rank records or a different energy law can evade it.

The tetrahedron and the two user-prioritized toroidal maps provide a particularly revealing test:

* The self-dual tetrahedron K4 has six edges and exactly attains 2N-2 in r=3.
* Császár's vertex-complete K7 has 21 edges, exceeding the rank-three diameter bound 12.
* Szilassi has the Heawood adjacency graph on 14 vertices and 21 edges. While this does not exceed 26, the Heawood graph has girth six and cannot embed in the real projective plane. For a cellular projective embedding, Euler's formula and six-edge minimum faces imply E<=3(V-1)/2=19.5. A noncellular projective-plane embedding of a connected graph would yield an embedding in a surface of smaller Euler genus, also impossible by the planar girth bound. (The graph is cubic and bridgeless, so facial boundary lengths do not create a bridge exception.)

Thus the simple three-record current law admits the tetrahedral common hinge but does not admit either complete-adjacency toroidal polyhedron as its distinct-record optimal support. This is not a claim about their possible dynamics under other laws.

At rank four the edge-capacity class changes drastically. Put m points on a short arc of the circle in the first two coordinate directions of R^4 and n on a short arc in the orthogonal plane, both radii 1/sqrt(2). Arc angular length <pi/2 makes all same-arc distances strictly less than one, while every cross-arc distance is exactly one. The diameter graph is K_(m,n), with mn edges; for balanced arcs this grows quadratically. Hence dimension three versus four makes a profound distinction in the number of permitted active exchanges under the same primitive current energy.

## 3. Exact saturating families and independent graph-free numerical replay

For odd m>=3, put m points equally spaced on a plane circle of radius R=[2 cos(pi/(2m))]^-1. The diameter edges form one odd cycle (step (m-1)/2). Add an apex at height sqrt(1-R²) over the circle center. It lies at distance one from all m cycle vertices. The complete diameter graph is the wheel with 2m=2N-2 edges, attaining the rank-three bound for N=m+1. The m=3 case is K4.

Supply the demand B=L_diam V obtained from those target voltage vectors and unit conductances on diameter pairs. This is an explicit family of input records, not an autonomous derivation of these records. The preceding dual inequality exactly certifies global optimization over all conductances, with value equal to edge count at diameter one. Uniqueness follows because any other optimal graph must use only diameter edges, and equality requires the same voltage differences. Hence D diag(delta c) D^T V=0. At each circle vertex the two cycle-edge displacement vectors are noncollinear in the plane and the apex edge has nonzero normal component; all three incident coefficient differences vanish. Thus every weight is unique. The rank-two odd polygon is likewise unique by its two independent incident displacements.

The code independently optimizes the all-pair conductances with constrained SLSQP from uniform initial weights and no supplied expected graph. It also checks the primal/dual values, fixed-voltage stress-map rank and exact candidate support. Twelve families:

| records | vertex counts | active edges |
|---|---|---|
| rank 2 odd polygon | 5,7,9 | 5,7,9 |
| rank 3 odd wheel | 4,6,8,10,12 | 6,10,14,18,22 |
| rank 4 orthogonal short arcs | 6,8,8,12 | 9,15,16,36 |

All twelve energy optima agree with the analytic certificate within 1.04e-11 relative; total numerical conductance outside the diameter support is below 8.44e-15. The rank-three and rank-two solutions are unique; the rank-four (4,4) and (6,6) examples have nontrivial stress kernels (rank 15 of 16 and 27 of 36). This last degeneracy is another warning against identifying energy optimization with unique geometry.

No spatial external positions have been used by the optimization program. The numerical data are constructed demands, designed to test the exact theorem, not a spontaneous rank-selection calculation.

## 4. Isotropic neutral full-record energy intrinsically disfavours extended space

For all neutral directions equally weighted, take B an orthonormal neutral basis (BB^T=P=I-11^T/N). Then F=Tr L^+, and the nonzero eigenvalues lambda_j sum to 2W. Jensen proves

    F >= (N-1)^2/(2W),

with equality only when L=(2W/(N-1))P, which has strictly positive edge conductance 2W/[N(N-1)] for every pair. Thus complete graph is the unique optimizer, not a spontaneous extended geometry. The exact excess formula with mean mu=2W/(N-1) is

    F - (N-1)/mu = sum_j (lambda_j-mu)^2/(mu² lambda_j).

One might impose a degree-six budget by hand to exclude complete graph. Even this is not sufficient to select cubic geometry. The replay compares 3D periodic cubic graphs against equally weighted simple degree-six graphs formed from three edge-disjoint random Hamiltonian cycles, using the same number of vertices and edges. On N=64,125,216,512 every chosen nonlocal graph has lower current energy, by increasing factors 1.00717,1.02711,1.05087,1.08703. At 512 the torus gap is .585786 and the chosen nonlocal graph gap 1.58219. This finite comparison is illustrative, not an asymptotic random regular graph theorem.

## 5. Can a competing quantum zero-point energy select extended geometry?

The natural objection is that information-current optimization alone omits the quantum vacuum preference. To test a definite competing law, take one ordinary harmonic oscillator per nonzero Laplacian eigenmode. Their supplied zero-point energy is proportional to Tr sqrt(L) and competes with Tr L^+, since sqrt is concave. In normalized units with mean nonzero eigenvalue one let

    E(L) = Tr L^+ + r Tr sqrt(L),   r>0,
    sum lambda_j = m=N-1.

Both terms are anonymous and depend only on the reciprocal exchange spectrum. Remarkably, every absolute minimizer has graph diameter at most two, even though a genuine spectral symmetry-breaking transition occurs.

Proof: minimize first over the positive eigenvalue simplex, where the inverse term forces the minimum to lie away from zero. Each stationary eigenvalue satisfies

    f'(lambda) = -lambda^-2 + (r/2)lambda^-1/2 = multiplier,
    f''(lambda)=2lambda^-3 - (r/4)lambda^-3/2.

The second derivative changes sign exactly once from positive to negative; hence there are at most two distinct stationary values. If two values occur, the larger is in the negative-curvature branch and cannot be repeated at a minimum, because shifting two such eigenvalues oppositely lowers energy at second order. All candidates therefore have either uniform eigenvalues or m-1 copies of alpha<1 and one beta>1, with beta=m-(m-1)alpha.

Every candidate spectrum is physically achievable by a nonnegative-conductance graph: take the actual matrix

    L=alpha P+(beta-alpha)u u^T,
    u=(e_1-e_2)/sqrt(2).

All off-diagonal entries are negative, and the row sum vanishes. Hence optimizing over all conductance graphs gives exactly the spectral-simplex minimum. Moreover every graph optimum must have that spectrum. For a nonuniform minimizing graph, spectral decomposition gives the same form with a general zero-mean unit vector u. Every pair of opposite-signed or zero u components has strictly negative off-diagonal entry, since alpha>0. Vertices with same-sign nonzero components can always travel in two steps through a vertex of opposite sign. All zero coordinates link to all vertices. Thus any graph minimizer is at most diameter two.

There is also an infrared obstruction not relying on unweighted graph diameter. The optimum energy does not exceed uniform energy m(1+r) and the repeated inverse contribution alone is (m-1)/alpha. Therefore

    lambda_min >= (m-1)/(m(1+r)).

This is volume-uniform at fixed r and normalized mean eigenvalue, exactly the scaling of fixed mean conductance degree. No growing-volume acoustic gap can emerge from this supplied competing energy. Other quantum vacuum branches, nonquadratic matter and additional terms could evade the theorem; this is not a general no-go for emergent space.

## 6. Genuine symmetry-breaking transition, but not geometry

Uniform spectrum is a strict local minimum for r<8, unstable for r>8. The absolute transition occurs earlier for m>2. At r<=2, global uniformity follows from x^-1+2sqrt(x)>=3 (AM-GM) and Jensen for x^-1; equality requires x=1. At r=8 the cubic derivative at one is -3, while the quadratic vanishes. Perturb m-1 values to 1-delta and one to 1+(m-1)delta. The sum of their cubic shifts is (m-1)m(m-2)delta³>0; hence the energy decreases. Thus for finite m>2 the exact critical ratio lies strictly between 2 and 8 and is first order (the coexistence minimum is separated from the uniform stationary point).

Explicitly the threshold is the minimum over 0<alpha<1 of

    r_c = [(m-1)/alpha+1/beta-m]/[m-(m-1)sqrt(alpha)-sqrt(beta)],
    beta=m-(m-1)alpha.

The code uses a cancellation-free equivalent derived by the two identities
x^-1-1+(x-1)=(x-1)^2/x and
sum (sqrt(lambda)-1)^2=2[m-sum sqrt(lambda)].
The ratio tends to 8 at alpha=1 and diverges as alpha approaches zero. These endpoint properties and strict AM-GM prove r_c>2 at fixed N, while the negative cubic proves r_c<8. First order refers to the minimizing eigenvalue configuration, not real-time quantum phase dynamics.

As N grows, for any fixed r>2 try alpha=(2/r)^(2/3), beta=m-(m-1)alpha. Energy per eigenvalue tends to alpha^-1+r sqrt(alpha), strictly below 1+r. Thus r_c tends to 2 from above; no monotonicity assertion is needed.

Numerical threshold controls: N=4 gives 7.668210; N=9 gives 6.061721; N=33 gives 4.303604; N=1025 gives 2.599705; N=65537 gives 2.138843. In addition 24 spectral optimization/configuration tests at N=5,9,17 and r=.1 through 100 validate the one-high construction against independently initialized full spectral optimizers. Threshold numbers are one-dimensional numerical minimizations; the candidate classification and endpoint conclusions are analytic.

## 7. Consequence for the information-system program

A geometry-free primitive least-current rule really can distinguish rank-two, rank-three and rank-four exchange geometries, with sharp contact to tetrahedral and toroidal structures. Yet its explicit global minima expose a serious obstruction. Asking for efficient information transport, even while paying a simple competing quantum vacuum cost, does not yield a universe with extended local spatial directions. In the isotropic model the system becomes either fully connected or acquires one high eigenmode and stays within two exchange steps of every label, with a nonvanishing low gap.

The derivation isolates three missing physical ingredients: (i) an autonomous source-record law selecting a low rank without supplying its geometry; (ii) a constraint or energy selecting a growing distance hierarchy rather than maximum response separation; (iii) consistent dynamics beyond static optimum, including the nonlinear gravitational constraints. The packet does not solve those three, derive Newton's constant, or claim a validated TOE. Its graph optimization and spectral no-go are exact conditional mathematics, and its explicit source constructions and quantum oscillator assumption are supplied comparators.

## 8. A reciprocal autonomous conductance-selection flow and its convergence theorem

The static optimality condition itself generates an explicit conductance update without selecting target edges. Let c initially be strictly positive on every anonymous pair, and define

    s_e(c)=||V_i-V_j||², V=L(c)^+B,
    c_dot_e = c_e [s_e(c) - F(c)/W].

Since sum c_e s_e=F, this preserves the conductance budget. The descent identity is exact:

    F_dot= -sum_e c_e [s_e-F/W]^2 <= 0.

The physical interpretation of this feedback rule is a supplied hypothesis: reinforce relative voltage-demand outliers, offset by the common exchange budget. It is not a fundamentally conservative microscopic quantum evolution. There is no hand-selected target edge or given geometry in the rule. Positivity persists at every finite time because (log c_e)_dot >= -F(c_initial)/W; the simplex budget gives an upper bound, so the smooth solution exists globally in finite time. Sparsification is an asymptotic, not instantaneous, event.

Convexity of F on the positive conductance simplex follows from the dual supremum representation F(c)=sup_V[2 tr B^T V - sum c_e ||V_i-V_j||²]. It extends as a lower-semicontinuous cost to the boundary, including disconnected graphs with feasible demand. For any global minimizer c*, define relative entropy with the same total mass,

    D(c* || c)=sum_e c*_e log(c*_e/c_e),

with the zero coefficient convention. Along the flow

    D_dot=(c-c*)·s <= F* - F(c),

the inequality being the supporting-hyperplane inequality of convex F. Integrate and use the monotonic energy:

    0 <= F(c(t))-F* <= D(c*||c(0))/t.

Thus from any strictly positive initialization the energy converges to the global optimum. If the optimizing conductance vector is unique, compactness and lower semicontinuity also force c(t)→c*. This includes the constructed odd-polygon and odd-wheel demands. Uniform full-record demand started in the uniform positive graph is an exact stationary point, and a global minimum; no geometry breaks spontaneously there.

The script integrates in logit coordinates c=W softmax(y) from completely uniform initial conductances. On four examples, the budget and monotone energy are verified. At dimensionless t=100:

| target demand family | initial energy | final energy | initial off-diameter weight | final off-diameter weight |
|---|---:|---:|---:|---:|
| rank3 wheel, N=6 | 12.795085 | 10.000000 | 3.333333 | 4.50e-27 |
| rank3 wheel, N=10 | 30.508718 | 18.00000000020 | 10.8 | 8.86e-10 |
| rank2 polygon, N=7 | 11.405813 | 7.000000 | 4.666667 | 1.09e-15 |
| rank4 arcs, N=6 | 13.355048 | 9.000000285 | 3.6 | 1.00e-16 |

The last example converges more slowly in individual active weights (~.0054 discrepancy at t100), despite energy and support already very close. This is not a finite-time exact graph transition or a derived physical timescale. It is an explicit anonymous pair-exchange feedback with a rigorous global convergence bound for its supplied demand and budget. The negative extended-space results therefore concern not only static optimality but also the attractor of this concrete descent dynamics.
