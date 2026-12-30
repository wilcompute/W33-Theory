# Multiple-orbit extension and commutation criterion

The finite subgroup refinement obstruction in mckay.md points toward group-equivariant meshes with multiple regular orbits. A tractable first comparator takes m regular copies of G with central-convolution coupling between copies. With class convolutions C_c and Hermitian orbital coefficients R_c, define
$
A=\sum_c C_c\otimes R_c.
$
For simplicity use inverse-symmetric real class combinations so A is Hermitian. The spin twist is applied identically to all orbit copies. Joint *projectors* from the McKay decomposition survive, but the scalar eigenvalues have become m×m Hermitian matrices A_i=Σ_c λ_ic R_c. On E_ij⊗C^m, K acts by A_i and B by A_j. Hence
$
\operatorname{spec}(B-K)=\bigsqcup_{ij}\operatorname{spec}(A_j-A_i)^{[d_iN_{ij}d_j]}, \quad
\|[K,B]\|_{HS}^2=\sum_{ij}d_iN_{ij}d_j\|[A_i,A_j]\|_{HS}^2.
$
In particular K and B commute if and only if every adjacent pair of orbital blocks commutes. This is a genuine new constraint: group-equivariant growth with more than one orbit can preserve the exact exceptional representation graph and signed Dirac spectral pairing while breaking the commuting scalar Wilson regulator. Simultaneous diagonality of all R_c is a simple sufficient condition, not necessary.

The numerical comparator uses two regular 2O orbits, R=diag(1,2) multiplying the nearest shell, and S=[[.3,r],[r,.6]] multiplying the second shell. For four choices r=0,.125,.5,1., the full 192-dimensional Hermitian B−K spectrum agrees with the 2×2 McKay-block prediction within 2.49e−14. Commutator squared norms are 0, 96.706494, 1547.303905, 6189.215618; the direct-versus-block formula residual is at most 8.64e−11 (relative about 1.4e−14 at nonzero r). The signed spectrum remains symmetric in every case because reversing the edge sends A_j−A_i to its negative.

The result is an algebraic extension, not yet the actual geodesic spin transport on a many-orbit spatial mesh. Vertices g q_o with independent offset q_o generally do not have the same scalar central-convolution form across orbits. It identifies the narrower class where exact McKay structure survives and a sharp criterion for reusing the regulator. Replay `OPENBLAS_NUM_THREADS=1 python mckay_orbits.py` alongside mckay.py (NumPy/SciPy). The function executed in the extended standalone script with all assertions passed; no actual sphere-mesh continuum limit is claimed.
