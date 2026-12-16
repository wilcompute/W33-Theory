# When positive dipoles conceal a negative collective response

**A finite calculation on the W(3,3) model, 2026-12-15**

On 518,400 of the 596,160 ways to delete three disjoint flags, **every regular two-site dipole has a positive sixth-order response, yet a neutral many-site charge has a negative response**. In fact one local prescription gives a negative direction for every matching. The number of independent negative directions ranges from one to five.

This statement concerns a single coefficient of the specific continuum expansion in [the previous calculation](TOE_20261215_FERMAT_FAMILY_OPERATOR_BRIDGE_CONTINUUM_FAULT_REPAIR.md). It says nothing by itself about the sign of the complete energy, a phase transition, an unstable vacuum or a measured coupling. The [companion report](TOE_20261215_SPECTRAL_W33_AND_FOUR_E8_FRAMES.md) gives the spectral reconstruction, root lattices, control protocols and their assumptions.

## 1. Definitions and results

Take the bipartite incidence graph of W(3,3) in the repository's 0–79 labeling. A flag is a point-line edge. Delete a matching of size three. Call its six endpoints **low** because they now have degree three. The remaining 74 vertices are **regular**. For a retained edge $uv$ with both endpoints regular, write $a,b$ for the numbers of low neighbors of $u,v$ respectively, computed after deletion. An edge joins at most three such neighbors in total because there are three marks and no 4-cycle.

**Sign theorem for the model.** For a unit dipole $e_u-e_v$ the sixth-order coefficient is negative exactly when $\{a,b\}=\{1,2\}$. Every other regular pair has strictly positive coefficient, including pairs at distance greater than one. The table counts ordered sides of the bipartition but counts each edge only once.

| Low neighbors | Regular edge cases | Sign |
|---|---:|:---:|
| 0,0 | 56,358,720 | + |
| 0,1 or 1,0 | 23,846,400 | + |
| 0,2 or 2,0 | 1,114,560 | + |
| 1,1 | 1,671,840 | + |
| 0,3 or 3,0 | 8,640 | + |
| 1,2 or 2,1 | 77,760 | − |
| **All** | **83,077,920** | **No zeros** |

For the native matching of edges 59, 93, 139 the low points are 14, 23, 34 and the low lines are 64, 68, 77. Edge 39 joins point 9 to line 70. Its adjacent low vertices are 68 on one end and 23, 34 on the other. It is the only negative regular link among 139. On removing the positive overall scale, the first integer enclosure is $[-115041341434,-10393424671]/10^{18}$. The sharper bounds in section 5 give the scaled interval approximately $[-1.100,-1.082]\times10^{-22}$, rounded outward. The finite-depth examples at 27 and 81 have opposite signs. A claim at every finite depth would fail.

**Geometric interpretation.** At a site $c$ choose an incident neighbor $p$. The eight-dimensional root frame at this flag vanishes on $c$ and on the nine distance-two sites reached via neighbors other than $p$. It is nonzero somewhere in each of the other 30 coordinates. This support statement is checked on all 320 oriented flags in `mirror_e8`. For matching deletions the full frame survives precisely when its three same-side marked coordinates vanish. This is independent of the glue sign. Among regular links the ones joining two surviving centers are exactly those with $a+b=3$. There is at most one per matching. The assertion is verified across the orbits below. Equivalently, a marked flag whose endpoints are collinear or concurrent with both centers must attach to one of the centers through a neighbor, since otherwise it completes a circuit of length at most six. Conversely, if each of the three marks attaches this way, at most three local directions are used at either center, leaving a permissible flag.

The first proposed criterion, incidence between surviving centers alone, fails. Deletions 0,4,8 and test edge 19 give $(3,0)$ and a positive coefficient. Of 86,400 center-to-center cases, 8,640 fail that first test. Splitting the three contacts across both endpoints resolves all cases. An independent count for the negative pattern chooses the test edge, the side receiving two contacts, one of three neighbors on one end, two of three on the other, then one of three outward marks for each. Girth eight prevents coincidences. This yields $160\cdot2\cdot3\cdot3\cdot3^3=77,760$.

## 2. The observable and the scope of the proof

Use a consistently oriented incidence boundary $B$ and put all signed octagon rows in $L$. The original 1,620 unoriented octagons are enumerated once. Retain only rows avoiding the marks. There are 1,382 in the native example. Over every orbit representative, binary rank of the retained rows is 78. This implies real rank at least 78. Connectivity and $LB^\top=0$ give the other inequality on 157 edges. A net harmonic $n$ closes exactly when $Ln=0$, so $n=B^\top f$. The potential $f$ may be chosen integral by following a tree. An edge background $q$ therefore enters closed-word phases only through $\rho=Bq$ since $n^\top q=f^\top\rho$. This proves independence of the chosen route connecting a dipole. Every integral neutral charge has an integral route.

The positive common scale is $(4\pi^2)^{-6}(2\pi^2)^{-4}$. The dimensionless coefficient uses six labeled signed nonzero Fourier insertions $k_j$ on edges $i_j$, columns $u_j=k_jL_{i_j}$, and subset gaps $g_S=\|\sum_{j\in S}u_j\|^2$. Use $\psi_\varnothing=1$ and $E_\varnothing=0$. Put $V_S=\sum_{j\in S}\psi_{S\setminus j}$. At zero gap take $E_S=V_S,\ \psi_S=0$. Otherwise take $E_S=0$ and

$$
\psi_S=\frac{-V_S+\sum_{\varnothing\ne T\subsetneq S}E_T\psi_{S\setminus T}}{g_S}.
$$

Sum $-E_{[6]}(f^\top\rho)^2\prod_j((-1)^{k_j}/k_j^2)$, divided by the product of factorials of link multiplicities. This is the repository's labeled recurrence with the charge factor polarized. All certificates here are conditional on that specified model. There is no assumption that order six dominates lower orders. For related general methodology see [Hamiltonian linked-cluster expansions](https://www.sciencedirect.com/science/article/pii/0550321384902189).

## 3. Completeness and symmetry reduction

The group calculation in `matching_law` takes the 648 spectral permutations, adds a change of base and ternary inversion and checks all generators against the actual incidence. The generated action has order 51,840. A breadth-first traversal of the unordered three-edge sets with six distinct endpoints gives 596,160 matchings in 31 orbits. Only invariance under this generated group is required. A relabeling permutes or reverses octagon rows and permutes edges, preserving the recurrence. The archive covers 4,321 regular target links on representatives before applying orbit sizes. Each representative retains its own data.

There are two cut checks. For the original marks an exhaustive tree-cut enumeration inspects all subsets of one to six tree edges. For all marks the following expansion proof suffices.

* Any cut of size at most six after deletion had size at most nine originally. A shore with 4–7 vertices induces a forest and has original boundary at least $2s+2$ for size $s$. For $8\le s\le40$ the original spectral gap gives boundary at least $(4-\sqrt6)s(1-s/80)>9$. The gap follows from the verified incidence identity $(H^\top H)^2=6H^\top H+4J$.
* Delete the support of any closed net, of size at most six. There must be a component with at least 77 vertices. Otherwise a component or a union of components gives a shore of size 4–40. Subtract the constant potential on the large component. At most three sites carry nonzero potentials.
* For a contribution on regular charges at least one such site must be regular. Disconnected nonzero sites cost at least seven boundary edges if a regular site occurs. The connected possibilities are a regular singleton, an adjacent pair and a three-site path. Three sites cost at least $4+3+3-4=6$ boundary edges. All three potentials must agree. An adjacent regular pair already costs six. The only eligible unequal potentials are an adjacent low and regular pair, with two low singles of net $h$, three regular singles of net $k$ and the shared insertion of magnitude $|h-k|$. A zero shared net returns to the equal-potential case.
* For a common potential the boundary size $d$ is 4, 5 or 6. Use all positive multiplicity compositions of six. A further zero-net link is possible only for $d=4$ with multiplicity two. If its column is orthogonal to the boundary columns, every subset gap splits additively. The corresponding product eigenvector has additive energy, so its connected coefficient vanishes. The native calculation also ran with the weaker disjoint-row exclusion and agrees. A zero-net repeated internal edge where the common boundary already has more than four arms is impossible.

All regular sites participate in at least one regular link. A contributing equal-potential shore with regular sites is detected by a boundary regular link. For a regular pair, making all six outer neighbors low would require more marks because opposite branches cannot be paired by an edge without a 4-cycle. This justifies the same job list for the polarized calculation. Inside that list the sites with at least two incident boundary arms are exactly the relevant regular sites after dropping low vertices. An exterior vertex cannot touch two sites of a connected shore of size at most three without a short cycle.

## 4. Integer intervals and infinite Fourier tails

The C++ recurrence in `integer_enclosure.cpp` uses signed 128-bit integers for products of dyadic endpoints with common denominator $2^{64}$. Every division rounds outwards. Intermediate factors are checked to have magnitude at most one half, except the empty state which never multiplies a closed proper term. Gaps are computed from integral Gram matrices. With $|k|\le24$ and at most 1,620 rows, all gap and factorial computations fit their declared types. The code checks output representability and compiles with overflow trapping. Outer summation, multiplicities and tails use Python fractions. No floating-point value determines the sign. A separate binary64 calculation agreed on every sign. At cutoff four the independent scalar and old row-wise methods agreed to about $7.2\times10^{-36}$ in scaled absolute error on the native regular links.

For each support, enumerate every binary column combination. Verify that the only parity-zero combinations are reductions of the displayed integral kernel relations. If an integer shift has parity zero, subtract a corresponding integral relation and halve. A nonzero shift eventually has nonzero parity. The minimum positive binary support $g$ bounds every nonzero squared gap from below. The least bound over all representatives is 30. The native one is 46.

In every expanded monomial there are five inverse gaps. Each insertion connects two partial shifts, allowing a zero endpoint at a closed subword. This follows inductively, since appending a label adds one step, and a normalization product inserts a closed subword with zero net. If an elementary harmonic exceeds $K$, one of the two adjacent shifts has norm at least half its insertion norm. A corresponding denominator has gap at least $cK^2/4$, where $c$ is the shortest squared column norm. The other four gaps are at least $g$. Thus each absolute harmonic tail is multiplied by $4C/(cK^2g^4)$ and divided by multiplicity factorials. Counting recurrence branches while ignoring impossible closures first gives $C=6480$.

For clarity, let $Z=10/3$, $Z_4=8/3$ upper bound the two-sided inverse-square and inverse-fourth sums, and $T_s(K)=2/((s-1)K^{s-1})$. The latter bounds the two-sided tail by integration. For $m$ insertions of net $h\ne0$, the absolute convolution is at most $m^3 Z^{m-1}/h^2$ by selecting a largest insertion and summing the others. When $|h|\le K/2$ and one insertion is excluded, a second has magnitude at least that of the first divided by $2(m-1)$. Choose both positions, bound the second weight, sum the other $m-2$ freely and use $T_4(K)$. These are the conservative bounds in `certified_continuum_tail`. For unequal adjacent stars the comparable sector has both frequencies above $K/4$ when one exceeds $K/2$, and the imbalanced sector gets the shared-link denominator. The exact interval archive stores the resulting lower and upper endpoints.

## 5. Collective result and sharper certificate

Write the dimensionless form on regular charges as $\rho^\top D\rho$, restricted to $\sum\rho=0$. A common potential contributes a coefficient times the square of the sum on its regular shore. The unequal case has only one regular site. The only off-diagonal entries are therefore on adjacent regular pairs. Those arise from six distinct boundary arms of the two-site cut and are strictly positive. Diagonal entries also pass strict positivity. Substituting every link dipole recovers the independent single-edge calculation. All other dipoles give a sum of two positive diagonal entries.

The tighter proof in `charge_inertia` uses the following improvements.

* With no proper closure the recurrence has 720 expanded monomials. A single cancelling pair and its complement give 816. Two possible cancelling pairs sharing a position give 912. The last case requires a triple insertion on one edge. For two doubles, a double and four singles of common nonzero net, or six distinct equal-net arms, proper closure is impossible. The separate zero-net edge gives one pair. For unequal adjacent stars a proper closure would require the shared edge to carry one of the two separate potentials, which would force the other to vanish. These cases exhaust the support kernels.
* Partial fractions give $C_2(h)=2Z_{\rm exact}/h^2-6/h^4$ for $h\ne0$, so $C_3(h)\le(4Z^2+Z_4)/h^2$. For $0<|h|\le20$, define $U_h=((K+1)/(K+1-|h|))^2 T_4(K)$. Excluded doubles cost at most $2U_h$, excluded triples at most $6Z U_h$, by selecting the large term and summing the convolution of the rest. Sum these small nets explicitly and bound larger nets by integration. A zero-net pair on an extra link has tail $T_4(K)$.
* For the regular-site charge in an unequal adjacent pair the absolute weight is $|h|^{-4}|k|^{-4}|h-k|^{-2}$. For $|h|>K$ split on $|k|\ge |h|/2$ and bound the complementary factor on each piece. Include the symmetric case and the shared-link exclusion. The resulting bound is $40Z_4T_6(K)+32ZT_8(K)$.
* Starting from the outward-rounded entry intervals, subtract only the improvement in the proved tail, rounding the subtraction down. Preserve the entire finite-sum uncertainty. For integer midpoint matrix $D_0$ choose diagonal $R$ of absolute row error sums. Then $D_0-R\preceq 10^{18}D\preceq D_0+R$. For each endpoint, numerical eigenvectors propose a neutral integer basis. Exact integer congruence gives a strictly diagonally dominant matrix. This proves independence of the columns and fixes inertia by deforming the off-diagonal entries to zero. Both endpoints have the same inertia in every orbit.

| Negative directions out of 73 | Matchings |
|---:|---:|
| 1 | 17,280 |
| 2 | 116,640 |
| 3 | 103,680 |
| 4 | 69,120 |
| 5 | 289,440 |

There are no neutral null directions in this restriction. The native matching has **four negative and 69 positive directions**. In particular one negative link understates the collective effect.

### A neutral witness without diagonalization

Mark the low sites which still touch another low site. On each regular vertex take $+1$ for a point or $-1$ for a line. Multiply this value by $1-t$ if that vertex touches one of those marked low sites. Subtract the mean over all 74 regular sites, and put zero on low sites. At $t=1/2$ clear denominators for a primitive integer charge.

This construction gives a strictly negative coefficient for every matching for the entire interval $11/50\le t\le13/20$. The signs remain opposite on the two sides. Using upper diagonal bounds and lower off-diagonal bounds gives an upper quadratic in $t$. Its maximum is checked at both endpoints and the stationary point when appropriate. The unattenuated version fails for 8,640 matchings. This is a sufficient interval, with no claim of optimality. The rule was found by examining the representatives and is exhaustively checked within this finite family. It has no independent experimental validation.

The calculation covers $596160\binom{74}{2}=1,610,228,160$ unordered regular dipoles by symmetry. In 77,760 matchings exactly one is negative. All regular dipoles are positive in the other 518,400. Section 5 concerns the original charge coefficient throughout. The next test deliberately changes the operator.

## 6. An optional hopping test with a tunable complex link

Take the induced graph on the 74 regular sites, put unit hopping on its edges, and replace the unique negative edge by $z$ in the point-to-line block $H$, with the conjugate in the reverse direction. This is an explicit diagnostic assumption. Encoding coefficient signs as hoppings would require a separate physical justification.

All four negative classes have the **same singular spectrum for every complex $z$**. Yet even their unweighted graphs are pairwise nonisomorphic. The multiset of the pairs of diagonal entries of the second and fourth powers of the bipartite adjacency distinguishes all four. The local moments are small enough to check directly. In contrast, no experiment using only the global eigenvalues of this one-link family can identify which class is present.

The common determinant of $sI-HH^*$ is

$$
s^{11}(s-6)^{16}(s^2-6s+6)
\left[A(s)+B(s)\operatorname{Re} z+C(s)|z|^2\right].
$$

Every minor is affine in $z$ with real coefficients. Cauchy–Binet gives the stated dependence, so three real samples $0,1,-1$ determine the polynomials exactly. The script also tests $2+3i$ by integer realification. See [the transfer polynomial](toe_20261215_phase_probe_results.json). The bracket at $s=0$ is $648|1-z|^2$. There are 24 zero modes at $z=1$ and 22 for any other $z$. The small splitting has squared slope $9/143$. Its rank signature alone cannot distinguish a sign flip from cutting the edge.

At unit modulus the change of the eighth trace moment from $z=1$ is $288(1-\operatorname{Re}z)$ when subtracting the new moment from the original. All shorter trace moments agree. There are 18 surviving octagons through this link, each with 16 rooted and oriented traversals. At $z=-1$ their loop products are negative and the moment difference is 576. No rephasing of the vertices changes the loop products.

For the native graph the $(3,21)$ entry of the fourth power is $3+z$. Its values at $z=1,0,-1$ are $4,3,2$. These are walk amplitudes, not probabilities. In continuous time the first nonzero contribution to this transition is $(3+z)t^4/24$ in unit hopping, since shortest distance is four. The short-time intensity ratio is therefore $16:9:4$ at leading order. This would test an imposed hopping law. Observation of a sign in the perturbative coefficient alone does not predict a laboratory phase.

## Reproduction

Run [the replay driver](toe_20261215_replay.py) from this directory. The source and result files use the prefix `toe_20261215_`. Start with [integer_law](toe_20261215_integer_law_results.json), [charge_inertia](toe_20261215_charge_inertia_results.json) and [collective](toe_20261215_collective_results.json). The calculation uses no network, no external experimental data and no fitted physical constants. For context on gain-graph balance see [Cavaleri, D'Angeli and Donno, arXiv 2001.08490](https://arxiv.org/abs/2001.08490).
