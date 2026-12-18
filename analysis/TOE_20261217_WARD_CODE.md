# What the tetrahedral constraints protect

17 December 2026, base e0cdb5dd4. See [the linear model](TOE_20261217_TETRA_GRAVITY.md) and [matter, order and induced gravity](TOE_20261217_ORDER_AND_SCALES.md). Reproduction uses toe_20261217_ward_css.py, toe_20261217_nonlinear_slice.py and toe_20261217_adm_algebra.py with Python, NumPy and SciPy. Each writes its matching JSON.

## Two distinct quantum codes

The original grid memory uses 120 binary coordinates and encodes 11 qubits. Here we quantize the commutative linear constraint algebra as an odd-prime Pauli check system. This is a different code. Dividing by two, the off-diagonal tensor pairing and the tetrahedral change of basis require odd characteristic. There is no direct reduction to the original binary stabilizers by these formulas.

Take a primitive periodic cube of side L>=2, n=L^3 cells, six p-level qudits per cell. Write bar for reversing shifts. In the notation of local_adm, the momentum checks are symmetric divergence H and the curvature checks are Z=C* with the symmetric pairing. Off-diagonal weights in Z are doubled, while H acts on the dual coordinates. The script clears harmless powers of two. H Z^T=0 over the integers. Thus violations of the four families give consistent Pauli syndromes.

For odd prime p the free logical count is

    k = 2n + 4 if p does not divide L
        2n + 10 otherwise.

Here is an algebraic derivation including repeated roots. Work first over the Laurent ring of three primitive shifts. The three components v of conjugate d are an invertible linear recombination of the three inverse shifts minus one. Write m for the augmentation ideal. The cokernel of divergence has three generators e_i with relations v_i e_j+v_j e_i=0. All quadratic multiples vanish by interchanging indices cyclically and using 2 invertible. What remains is three constants and three skew linear generators. Periodicity kills the linear generators exactly when L is invertible.

For the scalar check, the entries of C generate m^2. Away from the augmentation point C* C=2s^2 excludes a common zero for s nonzero. If s=0 then a bar(a)=1 and C=bar(a)dd^T, forcing d=0 at a common zero. At the augmentation point the leading quadrics are the trace reversal of the six independent quadratic monomials, an invertible change since 2 is a unit. Nakayama's lemma gives the local equality, and the support argument gives the global equality. Thus the scalar cokernel has one constant and up to three linear generators. Subtracting the two ranks gives the stated k. This calculation uses algebraic closure for the support argument, not positivity over a finite field.

This many logicals are a liability for storage. The script exhibits a divergence-free outer product of a local curl with itself, outside the scalar stabilizer span on every tested lattice. It has weight 26 at L>=3 in the tests. The two logical degrees per generic momentum are exactly what the propagating linear field needs.

## Completing the checks changes the physics

Enlarge the scalar checks to all six symmetric pairs of curls, the discrete Saint-Venant double curl. This is related to the [elasticity complex](https://arxiv.org/abs/2604.24424) and to size-dependent phenomena in [rank-two codes](https://arxiv.org/abs/2204.07111). The enlarged code has

    k_complete = 6 if p does not divide L
                 18 otherwise.

To see this, before imposing periodicity use the free complex of ranks 3,6,6,3, from symmetric gradient to double curl to divergence, all at the same formal variable v (transpose shifts for adjoints). For v nonzero, the three maps have ranks 3,3,3, even for isotropic v. Indeed cross product by v has rank two, and the induced map on its symmetric square has rank three. All consecutive products vanish. The rank-three minor ideals therefore have grade three, so the Buchsbaum-Eisenbud exactness criterion gives a free resolution of the divergence cokernel M above, terminating at M. This puts every Laurent-polynomial divergence-free column, including the scalar check, in the span of the double curls.

The middle homology at divergence after imposing periods is Tor_1(M,periodic ring). Compute instead with the Koszul complex on the three independent period relations acting on M. When p divides L all three actions vanish because m^2 M=0, giving 3 times dim M=18. Otherwise use Fourier decomposition over the algebraic closure: only the zero momentum contributes and its six coordinates survive.

For p coprime to L there is a distance argument as well. Work in a cellwise adapted tensor basis with divergence using primitive differences. The completed code has distance L in that basis for L>=3. Both kinds of nontrivial logicals have nonzero zero-frequency component. For a divergence-free tensor whose ij entry has nonzero total, summing the ith divergence over planes normal to j forces a nonzero plane sum at every slice. A periodic diagonal string attains weight L. In the dual sector a double-curl-free strain is constant plus symmetric gradient by Fourier exactness. For a nonzero constant component choose a primitive axial or two-axis diagonal direction u with nonzero quadratic evaluation. For an axial direction sum the projected strain along each line. For u=e_i+e_j use the Laurent vector w=e_i+z_i e_j so w dot (z-1)=z_i z_j-1, choosing the shift convention of that gradient. Contract the strain on both indices with w. Each of L^2 parallel line sums kills the gradient and keeps the constant. At most three shifted components enter, so at least L^2/3 cells are needed. The original basis is related by an invertible cellwise change, preserving the cell support and giving linear distance up to a constant in physical qudit weight. These bounds do not address the divisible case.

| L | p | Physical | Four-check k | Completed k |
|---|---|---|---|---|
| 2 | 3 | 48 | 20 | 6 |
| 3 | 3 | 162 | 64 | 18 |
| 3 | 5 | 162 | 58 | 6 |
| 4 | 3 | 384 | 132 | 6 |
| 5 | 5 | 750 | 260 | 18 |
| 5 | 3 | 750 | 254 | 6 |

All six rows were computed by modular elimination including the extra mixed curls. The enlarged stabilizers remove the local gravitational waves as well as the exposed local logicals. A protected memory and a propagating field require distinct roles for these operators.

## Nonlinear tests

1. In the original free lattice Hamiltonian let Q be the symmetric tensor with Fourier coordinates Vh. Add tr(Q^3)/3 and (tr Q^2)^2/4 locally. The identity VD*=0 makes Q invariant under longitudinal gauge shifts. The interaction has no momentum dependence. It therefore commutes with all four linear constraint families, including the scalar one. On a 5^3 torus, the gauge variation and divergence of both forces are below 1e-13. These are higher-spatial-derivative interactions with an Abelian algebra, not Einstein self-coupling.

2. For a separate vacuum Einstein initial-data test choose the flat conformal transverse traceless seed A=e diag(b-c,c-a,a-b)/sqrt(2) with (a,b,c)=(cos x,.7 cos y,.4 cos z). Each mode also passes the FCC constraints. Put F=|A|^2 and 2 tau^2/3=mean(F). Solve -8 Laplacian(psi) + (2 tau^2/3) psi^5 - F psi^-7=0 by preconditioned Newton iteration. This is the constant-mean-curvature [conformal method](https://arxiv.org/abs/0804.0874). With tau=0 a nontrivial seed is obstructed by the integral equation. The nonlinear volume mode matters. At e=2 the normalized volumes at N=61 are .93804037 for the FCC stencil and .93809002 for spectral differentiation. The discrepancy falls approximately quadratically with grid spacing. Maximum collocation residual over all 24 solves is below 1e-10. This is an initial slice, not a nonlinear time evolution.

3. In a diagonal polarized continuum sector depending on x, write the spatial metric as diag(exp(2a),exp(2b),exp(2c)). The code uses canonical logarithmic momenta and expands the exact Hamiltonian through total degree two, three and four. It tests the smeared lapse bracket against the momentum constraint at shift exp(-2a)(NM'-MN'). At amplitude .1 and 65 sites the spectral absolute errors are .002634, .0001046, .00000482, then below 1e-15 for the untruncated expression. Halving amplitude gives the expected perturbative orders. Centered differences leave a 3.95e-5 error even without truncation. See [lattice product rule limitations](https://arxiv.org/abs/0810.2360). This test does not establish the full nonlinear constraint algebra on FCC.
