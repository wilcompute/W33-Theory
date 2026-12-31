# A single gauge price is not a single information threshold

Parallel Pass 13163/13164 simulates a 4D classical Euclidean lattice with a
single Wilson weight on the full S(U(3)xU(2)) glue. Its reports are encouraging
but finite-volume; it does not yet derive physical coupling ratios. We test
the same group and weight in an independently soluble 1+1D planar model.
The global Standard Model quotient is an experimental question, not fixed
by the Lie algebra alone (D. Tong, https://arxiv.org/abs/1705.01853).
The standard character expansion is reviewed in
https://doi.org/10.1017/9781009402705.006.

Parametrize the compact group as (A,B)=(z^-2 U,z^3 V), U in SU(3),
V in SU(2), z in U(1), modulo the sixfold kernel. The central determinant
is z^6. Set w=exp(beta Re Tr(A+B))/Z. For each irrep r, the central
convolution transfer eigenvalue is lambda_r=E_w[chi_r/d_r]; the
rectangular Wilson loop on a simply connected 2D lattice is lambda_r^area
by elementary axial gauge and Schur's lemma. For every finite beta>0,
0<lambda_r<1 for all seven tested irreps: positive Fourier coefficient
from the tensor-power character expansion, strictly below unity because
the Haar density has full support and the representation is nontrivial.
Consequently all are area-law in this **two-dimensional** comparator.
This is not a test of the four-dimensional Coulomb phase.

The explicit Weyl integration quadrature independently integrates the
SU(3), SU(2) and central angles, using the Vandermonde densities and
conditional factorization. At small beta, lambda_A=beta/6+O(beta^2),
lambda_B=beta/4+O(beta^2), lambda_detB=beta^2/8+O(beta^3). The determinant
thus begins more strongly suppressed than either fundamental despite being
the central charge. At large beta, Laplace expansion gives
-2 beta log lambda_r -> C_r in trace metric. In order A,B,det B, A tensor B,
adj A,adj B,A tensor B*, the Casimirs are 14/5,9/5,6/5,21/5,6,4,5. This
follows from SU(n) trace-normalized Casimir (n^2-1)/n and the normalized
central generator diag(-2,-2,-2,3,3)/sqrt(30). We obtain crossings of the
determinant eigenvalue with A and B at beta=1.3434519643,2.6144998603,
respectively, in the specified numerical brackets. No uniqueness claimed.
At beta=64 the inferred Casimirs differ from the limit by <0.062.

A second use of precisely the same positive group distribution is a
random-unitary information channel on the centered tetrahedral space
C^3 direct-sum C^2 (Life v0.124). Its two within-block traceless operator
multipliers are the adjoint transfer eigenvalues a,b; off-diagonal
multipliers are c=lambda_(A tensor B*). Identity on each block is fixed:
the block label is an exact classical memory for every beta. The two
block-restricted depolarizing channels are entanglement breaking when
a<=1/4 and b<=1/3, respectively. Crossings in the tested brackets occur
at beta=2.7602545006 and 2.3046695447. These do not coincide with the
Wilson determinant crossings. Moreover, the full five-dimensional Choi
partial transpose has six cross-block pairs with eigenvalues +/-c/5.
Since c>0 at every beta>0 (A tensor B* occurs in the Taylor series), the
joint channel is NPT even when both restricted channels are EB.
The normalized negativity equals
3 max(0,(4a-1)/15)+max(0,(3b-1)/10)+6c/5.
All 14 full Choi matrices were checked explicitly. At beta=0 the channel
is the block-measure/prepare twirl, EB; at large beta it tends to identity.

This is a clean mathematical distinction between three notions of repair:
a retained classical charge label, survival of entanglement within a
sector, and the tension of a Wilson line. The same gauge price can
separate their thresholds, so symmetry and a single price by themselves
are insufficient to identify physical interactions with quantum error
correction. The NPT observation is not a quantum capacity lower bound.
The channel and 2D Wilson model are supplied interpretations of a shared
positive weight, not a claim of a universal physical noise field.

Replay: python glue.py > replay.json; NumPy, SciPy. The larger quadrature
uses 96 nodes per SU eigenangle and 384 on the central circle; compared
against 72 and 288. The maximum numerical difference in the certificate
is below 2e-6; thresholds and finite-beta values are numerical.
