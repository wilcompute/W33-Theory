# Record counting, induced geometry and clock direction

## A common exchange operator

records.py uses N_i microscopic states in cell i. Equal symmetric rates 1/sqrt(N_i N_j) across each complete bipartite neighbouring pair preserve the subspace of cellwise constants. In the normalized basis its negative generator has off-diagonal -1 and diagonal sum_j sqrt(N_j/N_i). Uniform microscopic equilibrium gives cell weight N_i. This also occurs for a sparse rooted b-ary tree with symmetric rates 1/sqrt(b) per edge. Exact finite matrices and propagators are checked. More generally a biregular graph between layers suffices when rates are normalized accordingly. Counting explains the measure conditional on uniform microstate weights and equilibration. It does not require complete connectivity, but the precise rates and connectivity are assumptions.

## Time-dependent heat response

Life 0.189 studied static curvature. Here the exchange operator is varied in Euclidean time as well. Take periodic cells of spacing a=2 pi/n, log scale factors beta_i, S=sum beta_i, and cell measure m=exp(alpha S). The choice alpha=1 identifies state multiplicity with cell volume in a continuum approximation. On each axis i set the symmetric conductance from u to v to

    sqrt(m_u m_v) exp(−beta_i(u)−beta_i(v))/a^2.

Conjugate the weighted Laplacian by the square root of the measure. At unit lapse and homogeneous spatial slices its time part is precisely the record operator above divided by a squared. The spatial conductances encode inverse squared distances. This choice is supplied.

induce.py drives beta_i=epsilon b_i cos(time) on three spatial axes. Subtract the average heat trace of frozen slices and divide by the flat trace. Write B=sum b_i^2, s=sum b_i, p the one-axis lattice eigenvalue, mu and v its Gibbs mean and variance at heat time t, q the first eigenvalue. The time diagonal at second order averages to alpha^2 s^2 q/8. First order couples temporal frequencies differing by one. For R equal to the normalized heat interpolation integral between these frequencies the coefficient of epsilon squared is

    -t alpha^2 s^2 q/8
    + t^2 [(v B + (mu s + alpha q s/4)^2) R − v B − (mu s)^2].

Independent direct diagonalizations at n=8 match the second variation within 3e-6. In the continuum short-time window a^2 << t << 1, mu approaches 1/(2t), v approaches 1/(2t^2), q approaches 1, R=1−t/6+O(t^2) in the continuum. For this homogeneous calculation taking t=4/n also suppresses the remaining lattice errors. Multiplying the response by 12/t gives

    s^2 − B − (3/2)(alpha−1)^2 s^2.

Thus the spatial shear and trace have the Euclidean integrated-curvature ratio only for alpha=1 in this family. For the single-axis variation the response must vanish at this order, making a sensitive control. On the finest grid n=16384 the volume prescription gives −1.99995, 6.00277 and .00032 for shear, equal expansion and single-axis motion. The other two measures give nearly −1.5 for single-axis motion.

oblique.py also varies all four axes and uses momenta (1,2,1,0) and (1,1,1,1). At quadratic order the predicted answer is the sum over axes i of

    q_i^2 [(s-b_i)^2 − (B-b_i^2) − (3/2)(alpha−1)^2 s^2].

Here q_i denotes the integer wave number. The script evaluates the lattice variation by factorized Duhamel integrals with 20-point quadrature. Over 36 cases the maximum absolute errors at n=256,1024,4096,16384 were 1.3453, .3342, .08343, .02085. Linear extrapolation in 1/n on the final pair gives .0000185. These are numerical controls on diagonal metrics. This is neither a four-dimensional tensor proof by sampling nor a test of a native W33 matter spectrum.

**Continuum cross-check.** For a general smooth metric on a closed four-manifold use the same weighted diffusion form with measure exp(phi) times metric volume. Conjugating by exp(phi/2) into metric volume adds the scalar potential Delta phi/2 + |grad phi|^2/4 to the positive Laplacian, using Delta=div grad. The integrated scalar heat coefficient is therefore the integral of R/6 − |grad phi|^2/4, since the total divergence integrates to zero. Substituting phi=(alpha−1)S recovers the extra term above in the chosen chart. Arbitrary alpha generally requires extra density structure relative to a reference measure. Constant proportionality of counts to volume is sufficient and unique up to a global multiplier for this vanishing correction on a connected closed space. See [Vassilevich](https://arxiv.org/abs/hep-th/0306138) for standard heat coefficients. The mode spectrum, regulator, effective action weight, Lorentzian continuation and Newton coefficient are not derived here.

## How much direction can a path record supply?

motif.py replays the eight optimal signed orientations of the previous clock calculation. A is the conflict adjacency and w_i=(A^4)_ii. For a projective generator U count the length-three walks closing against U whose first step raises w. In matrix notation this is tr((A times the entrywise rising mask) A^2 U). Lowering instead reverses the observed preference. Without the mask inverse generators tie. All eight cases yield the following counts, up to relabeling.

|Two-step score|Rising forward|Rising reverse|Unfiltered per direction|
|---|---:|---:|---:|
|155|715|695|1845|
|115|625|615|1665|

Select a fixed projective neighbour class for a history and concatenate independent motif labels at each tick, resetting the internal motif start. Under equal weighting of all such length-m records the first class has share 1/(1+(1240/1410)^m). This is .99838 by m=50. The larger class has conditional signed drift 20/1410 per record. At 50 ticks that is .71 against a standard deviation of 7.07. Selection of a step size and detection of a direction occur at very different scales. The forward/reverse relative entropy per independent sign is (20/1410) log(715/695). This is a path statistic, not a heat dissipation measurement. The central lift is invisible to the projective count.

The microstate tree test is different from the fixed-length history ensemble. A blank root produces transient drift toward levels with more records. At depth 160 the finite reversible chain eventually saturates. Its equilibrium currents vanish. The rising comparison, available blank memory, fixed-class ensemble and reset are explicit resources. Removing them has not produced spontaneous time asymmetry. See [autonomous quantum clocks](https://arxiv.org/abs/1609.06704) for thermodynamic context.
