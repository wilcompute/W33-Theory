# Addendum: necessary harmonic constraints and sharp E8 radius bounds through degree 26

This extends TOE_20261212_POSITIVE_EXCEPTIONAL_DISPERSION.md. The server and workstation ran the exact rational certificate independently.

## Necessity, not just sufficient cancellation
For each relevant even harmonic degree h, use the homogeneous zonal harmonic Z_h(a,v)=(|a||v|)^h C_h^3((a.v)/(|a||v|)), where C is the Gegenbauer polynomial. This polynomial is harmonic in v in dimension eight. The first two E8 shells are enumerated directly in doubled integer coordinates. Four center vectors (e1, e1+e2, e1+e2+e3, e1+2e2+3e3) suffice. For h=8,12,14,16,18,20,22,24,26, the ranks of the resulting first-coefficient matrices are respectively 1,1,1,1,1,2,1,2,2, equal to the dimensions of S_(4+h)(SL2Z). Hence the weighted theta map is surjective in every relevant degree through 26. Vanishing cusp spaces in the remaining positive even degrees need no constraints. A common scaling of lattice coordinates does not affect rank.

The modular coefficient rows now give necessary as well as sufficient conditions for isotropy of all Taylor moments through t. Their basis is Delta times the monomials E4^a E6^b with 4a+6b=h-8, multiplied at coefficient m by m^j when h+2j<=t. Rational elimination certifies that the first r columns are independent for r equal to the number of rows. Consequently no nonzero shell-constant stencil supported in S1 union ... union Sr achieves the target, even with signed weights.

| Taylor degree | rank r | minimum maximum shell (signed) | minimum maximum shell (positive) |
|---:|---:|---:|---:|
| 8 | 1 | 2 | 2 |
| 10 | 2 | 3 | 3 |
| 12 | 4 | 5 | 5 |
| 14 | 7 | 8 | 8 |
| 16 | 11 | 12 | 12 |
| 18 | 16 | 17 | 17 |
| 20 | 23 | 24 | 24 |
| 22 | 31 | 32 | 32 |
| 24 | 41 | 42 | 43 |
| 26 | 53 | 54 | 54 |

At degree 24 the 42-column kernel is one-dimensional; orienting its last entry positive gives 38 nonpositive entries. No nonzero nonnegative vector exists there. For 43 columns set the last weight to one, let the penultimate weight be x, and eliminate the other 41 weights. Strict positivity becomes finitely many linear inequalities over the rationals, with a nonempty interval certified in the script. A rational midpoint gives an integer positive solution. Thus 43 is the sharp maximum-shell bound. The 54-shell degree-26 solution has 574,358,400 displacement vectors. These are radius bounds, not minimum support cardinality allowing arbitrary nonconsecutive shells or angular weights.

## Physical limits
A finite Fourier sum with a nonzero displacement coefficient cannot be O(d)-invariant on an open neighborhood of zero for d>=2: analyticity extends rotational invariance globally; uniqueness of the finite exponential sum then requires the finite support to contain the entire continuous rotation orbit of each nonzero displacement, which is impossible. Hence exact continuum rotational symmetry is impossible for a nontrivial finite stencil; the finite-order hierarchy does not evade this theorem. Nor does isotropy imply relativistic dynamics: the positive quartic radial correction remains, and lattice rank eight is not identified with spacetime dimension. At degree 26 the normalized quartic magnitude is approximately 0.3234. No empirical prediction, physical energy scale, or geometric law selecting the weights follows from the cancellation alone. Large shell populations also make the highest-order stencils poor naive microscopic local architectures. A factorized or dynamical realization is open.

Sources: prior report; standard weighted theta modularity and the level-one ring M=Q[E4,E6]. No priority claim. No full CI and no full semantic reading of all weekly commit diffs. Local changes outside the new files preserved.
