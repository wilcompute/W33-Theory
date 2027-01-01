# Finite replica Hamiltonian defeats its own Hartree vacuum selector

Followup to the earlier tree-next vacuum comparison (vacuum.py, vacuum.md), using its exact product-record maximum S=1/4 and the parallel Pass13176 vacuum failure. In that product-state model, a comparison score selected two independent family heights on a common left row or mirror common right column, with the complementary family ray one of six chirp rays. We now replace the independent-record restriction by a genuine linear Hamiltonian on four identical qutrit-triple records. No negative-energy gauge field, continuum gravity, or external fitted observable enters this test.

Let A2^s(i,j)=(I-Swap_s(i,j))/2 and A3^s(i,j,k)=(1/6) sum_{perms pi} sign(pi) U_pi^s, where s=L,R,F. Let B compare the first two family computational labels for equality and subtract 1/3; let P=(X_1 X_2^dag+X_1^dag X_2)/2 on family registers. The Hermitian four-copy score operator is the restriction to the fully symmetric subspace of

    A2^L(1,2)+A2^R(1,2)-3 A3^L(1,2,3)-3 A3^R(1,2,3)
      -5 A2^L(1,2) A2^R(3,4) - B - P.

More precisely compress this operator by both symmetric projections or equivalently symmetrically average it over permutations of the four entire records. The pair factors in the cross term are disjoint to reproduce the product expectation e2(L)e2(R) exactly. The energy is minus this score times a positive microscopic coefficient. The operators are supplied permutation-based interactions acting on at most four full record slots; in the four-cell system this is all-to-all, not spacetime locality.

This is an exact quantization of the original variational expectation on all identical tensor powers. It does NOT make the two unbiased family contrast estimators mechanically positive on entangled states.

## Exact symmetry-compatible entangled witness

Restrict all L registers to an identical pure vector, leave F,R free. Take rank-two family subspace orthogonal to a selected chirp h and any rank-two R plane; let a_ij^dag create into F=i,R=j in these planes. The normalized state proportional to

    ((a_00^dag a_11^dag - a_01^dag a_10^dag)^2)|vac>

is fully symmetric under interchange of whole record slots. It is invariant under SU(2) on each occupied plane, independently. Four spin-1/2 records in total spin zero have average pair swap zero, hence each R pair antisym probability 1/2; triple antisym vanishes in two dimensions. The reduced F pair is half singlet and half maximally mixed symmetric (triplet), by symmetry. For Q=I-|h><h|, the equality probability is sum_j Q_jj² /6 = 2/9, so B=-1/9. Also Tr(QX)=0 and Tr(QXQX^dag)=1, since the chirp has zero cyclic expectation. Singlet and triplet traces yield P=-1/6. Therefore this explicit state achieves score

    1/2 + 1/9 + 1/6 = 7/9 > 1/4.

This is an algebraic counterexample to the identification of the finite quantum ground state with the Hartree vacuum. It survives numerical replay with score 0.7777777777777777 and needs no global eigensolver to establish the failure.

## Full sparse exact-operator numerical experiment

Use sorted occupation labels, normalize each representative by square root of its number of distinct labeled permutations, expand into the 27^4=531441 labeled basis to apply each permutation and compress back. No truncation of the symmetric subspace. SciPy eigsh estimates largest eigenvalues with actual eigenvector residual checks. Restricted pure-left dimension C(12,4)=495; unrestricted dimension C(30,4)=27405. The highest observed scores were 5/6 and 11/12 respectively (residuals <1e-7; unrestricted ~1.3e-14). These are numerical eigenvalue estimates, not interval certificates excluding a larger eigenvalue. Both beat all products; unrestricted example also beats the highest restricted example found. The reported representative eigenvectors have full-rank one-record marginals on all available axes; no basis-dependent eigenvectors are required for replay.

The unrestricted score-11/12 state gives:

- L pair antisym=1/3; R pair antisym=1/3.
- Both triple antisym and disjoint pair-cross expectation numerically zero.
- B=-1/18; P=-7/36.

In particular an entangled state bypasses the product disjoint-replica penalty. For generator normalization Tr(TaTb)=delta_ab/2, the four-copy collective SU(3) quadratic Casimir on either LR register obeys C2=28/3-12*A2mean. The representative unrestricted eigenstate thus has mean Casimir 16/3 on both, consistent with the Young partition (3,1), rather than a single pure side. The finite Hamiltonian is globally SU3_L x SU3_R covariant and treats both orientations equally; the numerical state cannot be interpreted as a classical Higgs height or SM gauge phase. Indeed four copies of a fundamental or conjugate cannot by themselves form an SU3 singlet (center acts nontrivially); physical Gauss-law construction requires additional degrees of freedom. Neither chiral selection nor a vacuum stabilizer in physical gauge theory follows from this comparator.

## Exact asymptotic connection, not a finite-cell escape

For N>=4 identical bosonic records use the same four-slot bounded score operator symmetrically averaged over distinct record slots. On products the exact Hartree score is unchanged. Quantum de Finetti ([Lewin, Nam, Rougerie](https://arxiv.org/abs/1310.2200), [mean-field ground-state theorem](https://arxiv.org/abs/1303.0981)) implies every subsequential limit of the four-body reduced states as N→∞ is a mixture of pure tensor powers at fixed local dimension 27. Consequently optimal score per normalized comparison tends to the product optimum 1/4: the limsup is bounded by 1/4 by de Finetti and liminf holds by product witnesses. Any maximizing limiting de Finetti measure is supported on prior Hartree maximizers (six missing rays and left/right mirror branches with gauge rotations). This supplies a controlled all-to-all large-record limit, NOT an autonomous bounded-degree three-dimensional mechanism, nor finite-N error rate or spontaneous chirality. Fixed-size positive comparison penalties that remain positive on entangled states, or actual locality with correlations controlled, are the next challenge.

Replay: python replicavac.py. Both full and restricted eigensolvers executed; direct determinant-square witness, product identity, symmetry and top-eigen residual checks passed. The frozen result stores rank diagnostics, not arbitrary degenerate eigenbasis details.
