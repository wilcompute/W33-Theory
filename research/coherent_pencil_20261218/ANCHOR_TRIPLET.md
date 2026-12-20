# The wall group's family triplet is a correlation

[Pass 13013](../../analysis/toe_pass13013_family.py) found a unique order-eight normal kernel inside the subgroup fixing the three common octads. [anchor_triplet.py](anchor_triplet.py) constructs the quotient representation without searching for normal subgroups. It also determines exactly where its two triplets occur. The input is the wall group and 24 relations in [the vacuum calculation](HOPF_AND_WALL.md), independent of the choice among eight invariant codes.

Each relation has two distinguished rays of degree four. Each common octad groups these anchors as a two-by-two array, with two relations per cell. Label each axis's opposite rays + and − independently. On octad j set X_j to the product of the two anchor signs and zero off that octad. Thus each column is a checkerboard contrast repeated twice. Flipping a convention merely changes a column sign. The three columns satisfy XᵀX=8I.

For each of the 192 permutations P on relations the test checks PX=XM with M=XᵀPX/8. There are exactly 24 distinct signed permutation matrices and their three nonzero signs always multiply to +1. They preserve xyz and permute the four cube corners with xyz=1 as the full symmetric group S₄. The kernel has order eight. Forgetting the signs gives the three-octad action with its order-32 kernel. Thus the quotient lifts the permutation of axes to a genuine irreducible triplet.

The character inner product with each permutation action gives these multiplicities.

| Irreducible representation | 12 rays | 24 relations | 3 octads |
|---|---:|---:|---:|
| Contrast T | 0 | 1 | 0 |
| det(T) ⊗ T | 0 | 0 | 0 |

The triplet occurs exactly once in linear functions on the 24 objects. Neither the individual rays nor the three labels carry that representation. In particular the latter split as singlet plus doublet.

## A restriction on the antisymmetric flavor term

An antisymmetric 3 by 3 matrix on T transforms as the pseudovector det(T) ⊗ T. No equivariant linear map from any of the three permutation modules above can supply it. This restricts a proposed interpretation of the parallel flavor work, without changing any fit. Quadratic functions of a single contrast vector also fail. The diagonal quadratics transform by permutations of the axes and the off-diagonal quadratics (yz,zx,xy) transform as T. At degree three the cross product

    (x,y,z) × (yz,zx,xy) = (x(y²−z²), y(z²−x²), z(x²−y²))

does transform as det(T) ⊗ T and is generically nonzero. It is orthogonal to the original contrast vector and vanishes on equal-magnitude alignments. Two independent triplets could instead produce a cross product at degree two. This is a representation constraint, with no derivation of the particle assignments, CP phase or measured masses.

Run Python with NumPy in this directory and redirect stdout to anchor_triplet.json. All group and multiplicity checks use the earlier JSON fixtures. The character sums use integer fixed-point counts and the rounded determinants of signed permutation matrices.