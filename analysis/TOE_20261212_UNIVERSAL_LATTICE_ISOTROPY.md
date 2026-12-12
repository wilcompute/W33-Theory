# Universal finite-order isotropic positive lattice exchange

This addendum separates exceptional-lattice efficiency from existence of isotropic stencils. Related work: Neumaier-Seidel Euclidean designs and the harmonic-moment characterization summarized at https://www.sciencedirect.com/science/article/pii/S0195669809000857 ; weighted theta Poisson functional equation in https://people.math.harvard.edu/~elkies/M272.19/oct16.pdf . A related recent result concerning normalized spherical shells is described at https://srfp311t1.com/universal_lattice_cubatures ; no priority claim. The present argument treats unnormalized lattice displacement moments and all mixed radial powers simultaneously.

## Theorem
For every full-rank Euclidean lattice L and every finite integer t, some finite prefix of its nonzero shells admits strictly positive shell-constant weights such that every displacement moment through degree t is rotationally invariant. The prefix can be required to include any prescribed finite prefix. If the Gram matrix is rational, positive rational weights exist.

Proof: Fix a basis of the finite-dimensional space of polynomials spanned by |x|^(2j) H_h(x), with H_h homogeneous harmonic of positive degree h and h+2j<=t. Let c_m be the vector of the sums of these polynomials on shell m, and W=span_R{c_m}. For any linear functional y on W, its evaluation on c_m is the shell sum of a polynomial P in that space. The Gaussian integral of P is zero by spherical harmonic orthogonality. Poisson summation applied to P(x)exp(-s|x|^2) shows that sum_m y(c_m)exp(-s r_m^2) tends to zero as s decreases to zero. Indeed its Fourier transform is a polynomial times a Gaussian, its zero-frequency value is zero, and all nonzero dual-lattice contributions decay exponentially in 1/s, up to polynomial powers of 1/s. The origin contributes zero.

If y is nonzero on W, its sequence of shell sums is not identically zero. It cannot be everywhere nonnegative, because any fixed strictly positive term then gives a positive lower bound in the small-s limit. Applying the same argument to -y excludes everywhere nonpositive sums. The sets {y: y(c_m)<0} cover the unit sphere of W*. Compactness gives a finite subcover and hence a finite prefix of columns whose conical hull is W (finite polyhedral cone duality). Enlarge the prefix to include any prescribed shells. Represent -sum_m c_m as sum_m a_m c_m with a_m>=0. Then w_m=1+a_m is strictly positive and sum_m w_m c_m=0. If W=0 all choices work. For a rational Gram matrix, harmonic polynomial bases and shell sums can be taken rational in lattice coordinates. Rational points are dense in the affine solution space of the rational linear equations; strict positivity is open, so the weights can be chosen rational. Clearing denominators gives positive integers. Fischer decomposition proves the desired rotational invariance for all polynomial moments through t. QED.

The theorem has no quantitative bound on the required maximum radius. It does not imply exact isotropy to infinite order of a fixed finite stencil. The previous finite-Fourier-support obstruction excludes that possibility in dimensions >=2.

## Exact comparison
Direct integer moment enumeration verifies degree-eight stencils in five additional lattices. All lower prefixes have full column rank, even with signed weights. Coordinates: FCC = integer triples of even sum, BCC = integer triples with all three coordinates of equal parity. The latter is a scaled conventional BCC lattice. Square/cubic are Z^2/Z^3; D4 is the even-sum integer lattice in rank four.

| Lattice | dimension | minimum prefix | neighbors |
|---|---:|---:|---:|
| square | 2 | 5 | 24 |
| cubic | 3 | 7 | 92 |
| FCC | 3 | 6 | 86 |
| BCC | 3 | 6 | 64 |
| D4 | 4 | 4 | 168 |
| E8 | 8 | 2 | 2400 |

Counts include both directions. E8 has fewer radial shell parameters in this specific comparison but not fewer displacement neighbors; the dimensions differ. The theorem excludes selecting E8 solely on existence of arbitrarily high finite-order rotational isotropy. Selection would require an independently justified locality cost, dynamical law, spectral structure, topology, or physical prediction.

No claim of Lorentz invariance, emergent dimension, Standard Model dynamics or TOE completion. Both analytic proof and exact comparator are independent of W33. Full weekly semantic commit audit and full CI not completed.
