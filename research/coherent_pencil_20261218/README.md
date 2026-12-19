# Can two mass matrices come from three points on a sphere?

This checks the effective Hermitian inverse-mass ansatz of Passes 12989 and 12991 at revision 24244a108. Run `python inverse.py > result.json` with NumPy. The saved numbers are dimensionless repository benchmarks. No experimental likelihood or heavy-sector matching is assumed.

## Recover the points before fitting them

Take A diagonal and B = V diag(d) V* in the up basis, where star denotes adjoint. Use signed inverse masses with magnitudes (174000,290,1) and (1000,50,1). A global sign in either sector is immaterial. For the 16 remaining choices ask whether A = W D W*, B = W E W* with real diagonal D,E and columns of W spin-one coherent in a common basis.

Since A B^{-1} = W D E^{-1} W^{-1}, a nonreal eigenvalue excludes this form. For simple real spectrum its normalized right eigenvectors are the only candidates up to phases and permutation. Indeed W^{-1} B W^{-*} commutes with the real diagonal eigenvalue matrix by Hermiticity of A, hence is diagonal. Repeated eigenvalues require a separate analysis. This is the elementary two-matrix case of simultaneous congruence (see https://arxiv.org/abs/2007.14034).

For three independent unit columns put G = W*W and define

    R = |det W|² / [2 product over i<j of (1 - |Gij|)].

**The triple is unitarily equivalent to three symmetric squares of qubits exactly when R = 1.** To see this, take Hermitian entrywise square roots H of G with unit diagonal. Up to sign switches on vertices there are two triangle signs. With a,b,c the three overlap magnitudes and T = G12 G23 G31, the product of the two determinants is

    (1-a-b-c)² - 2(abc + Re T) = 2(1-a)(1-b)(1-c) - det G.

Zero makes one H positive semidefinite of rank two by its principal minors. Factor H as a qubit Gram matrix. The symmetric squares have Gram G, proving sufficiency. Necessity follows by taking the actual qubit Gram matrix. This uses the real part of the triangle invariant in papers/witting_interference/witting_interference.tex and is insensitive to complex conjugation. For spin background see https://arxiv.org/abs/1902.00684.

## A bound for shared corrections

For invertible X let R' use the normalized columns of XW. Put ni = ||X wi||. Minimize ||Xwi - z Xwj||² over unit phases z. Its minimum is (ni-nj)² + 2 ni nj (1-|G'ij|), at most 2 ||X||² (1-|Gij|). Multiplication cancels every ni against the normalized determinant, giving

    R' >= R |det X|² / ||X||⁶.

For X = I + (t-1)P with a rank-one orthogonal projector and t positive, coherence requires t <= R^(-1/2) or t >= R^(1/4) when R > 1. This applies even if P is freely chosen. It does not constrain different filters in the two sectors.

Conversely, align P with any recovered column. As t tends to zero from above that normalized column stays fixed. The other two approach independent rays perpendicular to it with mutual overlap magnitude h < 1. Thus R' tends to (1+h)/2 < 1. Whenever R > 1, continuity guarantees a common compression giving coherence for **each** anchor. Bisection finds one crossing without assuming uniqueness. The anchor stays a coherent point at the crossing. Normalizations are absorbed in the signed weights.

## Numerical checks

Use the standard CKM convention with |Vus|=.225, |Vcb|=.0435, |Vub|=.0039 and delta=arcsin(.91) on the acute branch. Four sign pairs have complex spectrum. The other twelve have minimum R about 9.569632. Hence a positive common axial factor at these inputs must be at most 0.324 or at least 1.758 (outward rounding). A 5 percent common perturbation cannot work. The phase scan varies delta from zero to pi at fixed magnitudes. Rows give zero-based branch, real-spectrum sample count, closest phase and R-1. The smallest sampled R is 4.41706. This grid is not a continuous exclusion or a bound on |Vub|.

The explicit common-filter example has t about .151312, s=t-1 about -.848688. This qualifies the failed common-coupling search in Pass 12991. The correction is large and the signed weights need not obey a hierarchy prior. JSON complex entries are [real,imaginary]. Square each spinor (a,b) into (a²,sqrt(2)ab,b²) to form C. Set P to the projector onto the indicated zero-based column of C. With Y = basis times inverse(X) times C, reconstruct each matrix as Y diag(weights) Y*. The script checks absolute spectral errors against the original matrices. |Vtd| follows as .008911, distinct from the extra .0092 fit target. Matching the four CKM coordinates is a construction, not a prediction. No neutron EDM follows from this test.

As a separate control the nine Hesse SIC rays yield 12 dependent triples and 72 with R=1.5. The 12 single-qutrit stabilizer rays give 36 dependent triples and independent classes of sizes 4,108,72 with R approximately .5,.933013,2.207532. Neither finite set contains an independent coherent triple in any common unitary basis. These are numerical enumerations. No assertion about general Clifford orbits follows.
