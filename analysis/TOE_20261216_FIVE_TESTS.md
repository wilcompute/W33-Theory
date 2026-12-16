# Five tests of the W33 charge and optical models

16 December 2026. The [sixth-order certificates](TOE_20261215_LOCAL_SIGN_AND_COLLECTIVE_RESPONSE.md) and [independent multiplier test](TOE_20261216_COLLECTIVE_WINDOW.md) are inputs. All graph labels below are zero based.

## One negative direction has a finite incidence criterion

The archived neutral form has one negative direction out of 73 precisely when the three low points share a line or the three low lines share a point. The script [exchange](toe_20261216_exchange.py) tests the equivalence on all 31 orbits with the certified lower and upper indices. It uses the original incidence, including deleted edges.

For an independent count choose any of 80 centers and three of its four neighbors. Each neighbor has three outward choices of deleted flag, or its flag back to the center. At most one can choose the center. This gives 27 choices with none and 27 with one. Outward endpoints cannot coincide because the graph has no quadrangles of length four. The center is unique. Two centers on the same side would require a four-cycle. Opposite centers would give at least two distinct length-three paths between them or a direct edge and a length-three path, violating girth eight. Hence the exact count is 80 times 4 times 54, or 17,280.

A nonsingular real quadratic form of this index is algebraically Lorentzian up to sign convention. The vector space is a neutral charge space, dimension 73. No physical time coordinate or reduction to four spacetime dimensions has been derived. The original matching 59,93,139 has index four. The criterion classifies the checked family without explaining the coefficient signs from incidence alone.

## An exchange rule with no fitted continuous multiplier

Choose one retained flag uniformly. On the 74 regular sites let S change the sign at its regular endpoints, leaving every other entry alone. For two adjacent regular sites exactly six of the 157 flags touch just one endpoint. Thus the mean of the two signs multiplied together is 145/157. This falls inside the previously certified interval. Nonadjacent pairs have a different multiplier but the original response has zero entries there.

A sign reversal can leave the neutral subspace. To correct it, put P equal to the orthogonal projector subtracting the regular-site mean. For every input q use PSq in the old form. The averaged form is the entrywise product of PDP and the matrix of pairwise sign averages. This step no longer just rescales off-diagonal entries.

The [results](toe_20261216_exchange_results.json) certify that all regular dipoles have positive averaged response and every matching has a negative collective witness even after this correction. Enclose D by rounding outward to units of 1e-12. Its midpoint plus and minus the diagonal of row error sums bound D in quadratic form order. Projection, conjugation by S and averaging preserve that order. Use 74P and the integer sum of 157 sign products, giving denominator 74 squared times 157 times 1e12. The verifier uses the lower form for every dipole and checks a neutral integer vector against the upper form. A numerical eigenvector proposes that vector. Integer arithmetic decides the sign.

This gives one discrete mechanism for the interval. Uniform sampling and endpoint reversal are extra assumptions. There is no evidence yet that the unmodified Hamiltonian performs this averaging.

## Identifying the four isospectral graphs

For the four previously identified representatives the [port search](toe_20261216_optical_results.json) uses only common surviving labels. At unit hopping, the second return moment is degree. No single common port separates all four at this order. Ports 4 and 13 together suffice. The fourth diagonal moment at port 13 alone has four distinct values.

| Deleted flags | Degree at 4 and 13 | Fourth return at 13 | Sites with fourth return 26 |
|---|---|---:|---:|
| 0,4,9 | 2,3 | 16 | 5 |
| 0,4,33 | 2,4 | 26 | 12 |
| 0,5,29 | 3,3 | 17 | 11 |
| 59,93,139 | 4,4 | 27 | 9 |

Odd returns vanish by bipartiteness. This proves minimality for a single labeled port and fixed diagonal power among these four candidates. For unknown labeling the last column distinguishes classes after scanning sites. The count is one summary statistic, not one physical measurement. No arbitrary unlabeled graph reconstruction claim follows.

## A loss-aware four-arm test

The four shortest walks from point 3 to point 21 are listed in the optical archive. The branch 3–52–9–70–21 alone traverses edge 39. For a bench analogue, inject one input of a balanced four-port Hadamard splitter, implemented by two layers of balanced pair couplers with phase compensation. Route equal-length arms, insert a controllable amplitude z on the first arm and recombine by the inverse splitter. Detect the original output. The amplitude is (3+z)/4. Use z equal to +1, 0 and −1 for reference, blocked and phase-inverted runs. Normalize to launched or heralded trials, with detector efficiency calibrated independently. Postselecting on transmission would bias the blocked run.

| z | Ideal probability | Conservative optical range |
|---|---:|---:|
| +1 | 1 | 0.8924 to 1 |
| 0 | 0.5625 | 0.4825 to 0.6486 |
| −1 | 0.25 | 0.1977 to 0.3084 |

The model assumes power transmission from 0.95 to 1 in each active arm and absolute phase error at most 0.03 radians. The amplitude deviation is bounded by one minus the square root of 0.95 plus 0.03 by the triangle inequality. These ranges exclude splitter imbalance, dark counts and distinguishability. The separate 74-mode continuous walk simulation includes uniform power loss at rate 0.1 in hopping units. Its short-time intensity ratio approaches 16 to 9 to 4, while at time 1 the three ideal probabilities are about 0.007008, 0.003226 and 0.000899. The interferometer reads a four-step polynomial. It does not simulate all graph times. No hardware run was made.

## Orders four through eight

[eighth.py](toe_20261216_eighth.py) computes the full regular charge matrices for all 31 representatives at elementary Fourier cutoff one. The [compressed JSON](toe_20261216_eighth_results.json.gz) holds the sparse upper triangles indexed into each row's vertex list. The C++ engine evaluates the labeled recurrence of the previous report. A nonzero signed net has integer potential f. With unit insertions its total variation is at most eight. Each connected component of a positive or negative level set costs at least three boundary edges. There can be at most two such components over all levels.

To see the support bound, a cut of size at most eight was originally of size at most eleven, hence at most ten by even degree. A shore of size five to seven costs at least twelve in a forest. From eight through forty the original expansion bound (4 minus the square root of six) times s times (1 minus s/80) exceeds ten. Removing the nonzero net edges therefore leaves a component with at least 76 vertices, since otherwise a component or union would give a shore of size five through forty. Set f to zero there. Enumerate connected shores through size four and all signed sums of two whose costs sum to at most eight. Deduplicate up to global sign. The remaining insertions are cancelling pairs on any retained link, including repeated links. The recurrence divides by factorials of identical signed labels. Charge support on regular vertices requires a minimum net size of four. Global negation doubles the result.

For the original graph the sixth-order recomputation agrees with all 139 regular archived cutoff-one entries to maximum absolute discrepancy 6.15e-21 in dimensionless units. The [independent rational calculation](toe_20261216_eighth_exact_results.json) checks 391 connected regular three-site shores with eight boundary links. No proper subset closes. For the equal-potential sector, the all-harmonic answer is the stored rational multiplied by zeta(28). Eight inverse-square weights and seven inverse-square gaps supply exponent 30, reduced by two from the charge numerator. This covers those isolated net sectors only. The other eighth-order harmonic contributions and the perturbative remainder are unbounded here.

### Persistence test

Use dimensionless coefficients D4 through D8 with the common positive scale removed at each order. Define the formal continuation D4 + x D5 + x squared D6 + x cubed D7 + x to the fourth D8. This specifies x in the stripped recurrence and does not calibrate a physical coupling.

* At cutoff one D6 has one negative direction in every class. This disagrees with the full sixth-order indices in 26 classes. A first-harmonic truncation can create a misleading universal signature.
* D8 has 10 to 15 negative directions. Its value on the lowest D6 unit eigenvector is positive in all 31 cases. The original value is about 6.53e-10. A negative direction of one coefficient need not be reinforced by the next even coefficient.
* The [continuation check](toe_20261216_persistence_results.json) converts the polynomial on [0,8] into degree-four Bernstein form. Every control matrix is numerically positive definite on the neutral subspace, with smallest eigenvalue above 8.04e-5. Convexity thus gives a positive polynomial throughout that interval subject to numerical precision. At x=16 all 31 truncated polynomials have a negative direction. There is no convergence bound supporting a physical transition there.

## Replay

From the analysis directory with Python, NumPy, SciPy, SymPy and a Linux C++ compiler, run the following. The last command accepts either the generated uncompressed JSON or the archived gzip file.

```bash
export OPENBLAS_NUM_THREADS=1
python toe_20261216_exchange.py
python toe_20261216_optical.py
python toe_20261216_eighth_exact.py
python toe_20261216_eighth.py
python toe_20261216_persistence.py
```

The Windows isolated checkout independently reproduced the exchange certificates and optical discriminator. The C++ harmonic sums were run on Linux.
