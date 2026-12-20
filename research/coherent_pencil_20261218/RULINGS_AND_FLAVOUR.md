# The regular ruling sector and its flavor tests

20 December 2026. This note extends [the vacuum geometry](HOPF_AND_WALL.md), [the correlation triplet](ANCHOR_TRIPLET.md) and [the warped solution](WARPED_RESPONSE.md). See [the companion physics tests](WALL_LIMITS.md).

## Audit and interpretation

[commit_inventory.py](commit_inventory.py) reads each complete Git patch by subprocess and indexes paths, message, topic matches and definitions. [The saved inventory](commit_inventory.json) covers all local and fetched refs for the 24 hours ending 13:10:43 New York time. It processed 42 commits including empty reservations and 574 file changes, counting repeated edits. This automated scan is distinct from close reading of the main results, scripts and later corrections. In particular the joint benchmark uses [Pass 13014](../../analysis/toe_pass13014_joint.py) after the corrections to the older partner assignments. [Pass 13017](../../analysis/PASS13017_ROUND.md) qualifies the random-fit evidence. [Pass 13019](../../analysis/PASS13019_ROUND.md) supersedes the narrow unification strip in [Pass 13018](../../analysis/PASS13018_ROUND.md). No proton lifetime fit or strong CP reanalysis is claimed here.

## Six orbits rather than three

[ruling_orbits.py](ruling_orbits.py) starts from the real quaternionic triple of the chiral graph block. B is the full signed permutation group on eight coordinates. H stabilizes the unordered triple up to signs. Breadth-first traversal gives 3360 right cosets. For an edge gP with chosen representative Q the element QᵀgP is in H. Closing these Schreier generators gives 3072 distinct elements. Left multiplication by H gives 51 double cosets. The numerical branch-invariant test of twistor_census.py is now needed only on representatives. Group sizes are exact. The j labels use checked Gaussian integer interpolation and rational reconstruction as before.

[ruling_kernel.py](ruling_kernel.py) acts on the twelve color lines. The image of H is exactly the same set of 192 permutations as in octa_action.py, with kernel K of size 16. This kernel differs from the kernel of the larger graph action. Since K acts nontrivially on the smooth cases, the wall group W=H/K acts on K-orbits. The columns T and A give multiplicities of the contrast triplet and its determinant twist in the permutation module. They are dimensions of stabilizer-fixed spaces, obtained by averaging characters.

| Case, zero based | j | H orbit | K orbit | W orbit | T | A |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 35937/17 | 192 | 8 | 24 | 0 | 0 |
| 1 | 1728 | 48 | 2 | 24 | 3 | 3 |
| 2 | 1728 | 48 | 2 | 24 | 1 | 0 |
| 3 | 1728 | 48 | 4 | 12 | 1 | 0 |
| 4 | 35152/9 | 96 | 4 | 24 | 1 | 0 |
| 5 | 1728 | 48 | 2 | 24 | 0 | 0 |

The four square-torus orbits are distinct. None of the six point stabilizers fixes a Golay coordinate or a color ray in the previously reconstructed actions. Equal degrees therefore do not produce an equivariant identification. The slot transformations here are extra choices, not all symmetries of the original graph.

### Why case 1 is special

The T fixed space has dimension three. Its point stabilizer therefore lies in the kernel of W→S₄. Both have order eight and coincide. The 24 states are a free transitive S₄ set. This is the only such smooth sector in this census.

[regular_sector.py](regular_sector.py) sums the six transpositions acting on this set. The resulting symmetric matrix C has spectrum −6, −2, 0, 2, 6 with multiplicities 1,9,4,9,1. Flattening the signed three-dimensional matrices gives a 24 by 9 matrix F with FᵀF=8I. Its nine columns span the +2 sector. Multiplication by orientation gives the orthogonal −2 sector. These are respectively three copies of T and three copies of A. In this space both the symmetric and antisymmetric flavor channels exist linearly, unlike the earlier 24 Golay relations.

### A controlled spectral-flow test

[sector_flow.py](sector_flow.py) adds a one-dimensional Dirac mass M(y)=C−bI+μ tanh(y)I. For μ=1, b=2 the endpoint negative eigenvalue counts differ by nine. All nine modes lie in T⊕T⊕T. The result persists throughout 1<b<3. Reversing the wall changes the sign. Moving b to −2 selects A instead. The unshifted control C/3+tanh(y)I selects 22 modes. Two hundred symmetric perturbations of norm 0.95 preserve the endpoint count at b=2. The unperturbed projector is FFᵀ/8.

The general flat-space count is the number of eigenvalues satisfying |λ−b|<μ. In the warped parent the profile after spin-connection rescaling is proportional to exp[−(λ−b)y] sech(y)^μ. Its norm carries weight exp(−A), so replace μ by μ−g/9 in the strict inequality. This differs from the endpoint count. At g=1 and b=2 all nine unperturbed modes survive. At g=9 none do for μ=1. The 0.95 perturbation test concerns the flat index only.

This construction introduces a propagating fermion per discrete label, a central hopping term and a singlet offset. No principle yet selects this orbit, that offset or a particular gauge representation. Nine components organized as three triplets do not establish three Standard Model generations. A mirrored copy would cancel the index.

## Direct flavor replay

For the cubic C(v)=v×(yz,zx,xy), solve for a prescribed unit arrow a. First impose a·v=0. With P an orthonormal basis of this plane, restrict the symmetric off-diagonal matrix D(a) with entries D₁₂=a₃, D₂₃=a₁, D₃₁=a₂. The second condition is the null cone of PᵀD(a)P. Its determinant is

    1−2 Σ aᵢ⁴ = (x+y+z)(−x+y+z)(x−y+z)(x+y−z),

where x,y,z are absolute components of a. For generic directions there are two projective lifts when the largest component exceeds the sum of the other two. The cubic scale fixes the amplitude. Degenerate directions require separate checks.

[cubic_lift.py](cubic_lift.py) tests all twenty saved benchmark branches. All have two lifts. A fixed 100,000-direction Gaussian control admits 64.995%. The best arrow is approximately (0.00405,−0.04195,0.99911). Locking |vᵢ| to √|Sᵢ| in the same frame misses its unsigned direction by 85.17 degrees. The axial hierarchy alone does not derive both matrices.

[joint_contrast.py](joint_contrast.py) imports the actual Pass 13014 threshold-running residuals and replays all forty lifts. Maximum change in χ² is 2.4×10⁻¹¹. This is a reparameterization. The earlier use of a pseudovector as an ordinary symmetric triplet needs a sign representation or a reduced symmetry. The regular module supplies both channels, but leaves their relation open.

For the best branch the script also substitutes normalized v or normalized (yz,zx,xy) in the lepton term while retaining the cubic quark arrow. Each substitution uses both starting lifts and the original arrow length. The bounded local searches bottom out near χ²=3120 versus 2.37 originally. Several parameters reach bounds. These runs disfavor the local substitutions and cannot exclude disconnected solutions. The two lifts exchange roles under the quadratic map because applying it twice returns xyz times v.

## Replay

Use Python, NumPy, SciPy and SymPy. Run ruling_orbits, ruling_kernel, regular_sector and sector_flow in order, then cubic_lift. Redirect stdout to the same stem with .json. Run joint_contrast.py directly from this directory with the repository analysis and data present. It writes its own JSON. Matrix labels follow the current deterministic traversal. The saved inventory records a historical snapshot and need not be regenerated to run the science tests.
