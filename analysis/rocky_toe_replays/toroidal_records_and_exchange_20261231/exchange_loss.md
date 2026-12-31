# Exact moving-code loss protection in the three-pulse collision

Independent supplement to exchange.py. Intermediate leakage from the
**stationary** affine code was 3/4 on symmetric states and unity on the
antisymmetric sector after the first orbital beam splitter. This does not
automatically imply that the actual evolving code loses its one-mode-loss
correction property. In fact the moving code obeys an exact stronger
property under a specified common, gauge-dressed loss-coordinate model.

## Loss model and gauge resource

Represent the physical six-fermion sector in 18 modes with the two-site
Z3 link fixed by Gauss, E=(N_B-3) mod3. A single annihilation leaves the
five-particle sector. To compare loss operators coherently at either
site, supply a common static charge-one compensator at A (or equivalent
charge-reference record). For loss at A, the link is unchanged; for
loss at B, the compensator at A requires a one-unit link shift so that
the five-particle matter/compensator sector obeys the same Gauss law.
This is a gauge-dressed loss map to a common reference sector: the
fermionic action in the resolved basis is simply c_i, with the
appropriate Wilson shift understood. It is not a model of a truly
escaped charged particle or of an uncontrolled environment preserving
position records. Prior work already distinguishes these cases
(../torus_code_and_local_clocks_20261231/photon.md and photon_binding.md).

For any fixed time, the precisely tested criterion is

    V(t)^dagger c_i^dagger c_j V(t) = delta_ij I16/3

for all 18x18 loss-operator pairs, where V(t) is the moving code
isometry. Thus the 18 single-loss error spaces are mutually
orthogonal, have state-independent squared loss-operator norm 1/3
(before normalization of a chosen loss channel) and carry an isometric copy of all logical information.
This is the standard Knill-Laflamme criterion for arbitrary linear
combinations of the specified mode losses. Since photon/particle
number changes, those sectors also distinguish a loss from no loss
when included in the model; it is not an arbitrary Pauli-error test.

## Exact integer certificate

The two affine code blocks start in the actual prior signed line
superpositions with coefficients +/-1/sqrt3 per block, so the
two-block basis has real integer coefficients divided by 3. The
initial loss Gram matrix is checked by exact integer arithmetic
in the complete six/five-particle bases of dimensions 18564/8568.

The orbital splitter is the individual-species two-site transformation

    (I + i X)/sqrt2.

Expanding six creation operators gives 64 terms for each input
determinant. Every surviving term is signed by the actual CAR
reordering and has a phase which is a power of i. Collisions of
occupied output modes contribute zero. The entire beam-splitter
code has Gaussian integer coefficients divided by 24. The verifier
enumerates 9216 terms across the 16 logical input columns, 5088
surviving terms, and uses sparse integer matrix operations on the
real and imaginary parts separately. All products have magnitudes
well below int64 overflow. In particular, the exact normalization
numerator is 576 I16.

At the first split, the exact 288x288 loss Gram matrix has real
numerator 192 I288 and zero imaginary numerator. Dividing by 576
recovers precisely I288/3. This checks all 324 error-operator blocks
of dimension 16x16, not only selected codewords.

Now let D=diag(exp[-i f(m)]) for ANY real occupancy phase function,
including the entire diagonal hold evolution and arbitrary hold
duration. All same-site products c_i^dagger c_j preserve m, hence
commute with D. Every cross-site product changes m by one. The
verifier computes each adjacent-occupancy cross coefficient separately:

    (c_A Pi_m R C)^dagger (c_B Pi_(m+1) R C)

where Pi_m projects onto the output m slice of the rotated code R C;
equivalently these are the coefficients of c_A^dagger c_B
between the corresponding code projections. Each of six coefficients
(m=-3,...,2) vanishes exactly as a 144x144 Gaussian integer matrix.
There are 124416 separately checked complex entries in these
four-active-plus-two-empty transition ranges. Thus every cross
coefficient is zero before multiplying by arbitrary phase factors,
so all such D preserve the exact loss Gram matrix. This is an
exact finite certificate covering a continuum of hold times, not
numerical sampling.

The first/second splitter legs are site orbital rotations. In the
reachable spin S<=2 sectors the occupancy energy is exactly flat, and
the diagonal hold conserves total S; hence both legs act by the
genuine second quantization of a unitary mixing the 18 modes.
The span of one-body annihilators transforms linearly under such
orbital rotations. A scalar loss Gram matrix is transported to
itself because the mixing matrix is unitary. Consequently the KL
property survives *every instant* of the specified ideal three-stage
gate with this supplied common loss reference. This qualifies (but
does not negate) the earlier large stationary-code leakage warning:
the moving code is exact loss-correctable in this restricted error
model.

This does not establish continuation of the three-stage dynamics on the
five-particle loss sector, a time-independent recovery valid across
unknown fault times, a local/syndrome extraction circuit, charge
replacement, multiple-loss correction, or a joint clock-plus-data
coherent-loss theorem. The existence of exact time-dependent ideal
recovery follows from the orthogonal isometric error spaces, and
requires access to that code and its reference at the relevant time.
No physical hardware result is claimed.

Replay:
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange_loss.py > replay.json
This imports affine_code from the sibling exchange.py and does not run
its main function. Exact arithmetic apart from recovering the known
integer signed-line code by rounding sqrt3 times its supplied floating
normalization, followed by exact initial KL and normalization checks.
