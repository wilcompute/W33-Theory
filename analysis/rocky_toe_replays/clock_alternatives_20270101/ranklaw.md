# A support theorem for the Pass 13198 texture

[Pass 13198](../../toe_pass13198_texture.py) reported a correlation in 2,798 sampled versions. Here is a finite proof by exhaustion of monomial supports with unrestricted coefficient values. It also strengthens the hypotheses that can be dropped.

## Statement

Use four slice variables of weights 1,2,3,4 modulo five. Let R be their polynomial ring modulo cubics f1,...,f4,f0 of weights s−1,...,s−4,s and an invariant quintic F. Require

* sum x_i f_i = 0 over i=1,...,4,
* all four pure fifth powers in F have nonzero coefficients,
* the degree-six pieces of weights 2s+2a and 2s−2a both vanish (no triplet channels).

Here a is nonzero and h is a or −a, the two allowed doublet choices after excluding the triplet weights. The pure powers keep the coordinate fixed points off the projective quintic. Use the multiplication prescription of toe_pass13197_higgs.py. Write R(d,t) for degree d and weight t.

Take ANY nonzero linear functional λ on R(6,2s+h). Suppose λ annihilates the products of R(3,s−3a) with R(3,s+h+3a) (neutrino). Then the pairing λ on R(3,s+a) times R(3,s+h−a) (up) has **rank exactly one**. In fact in the full cubic monomial lists all its nonzero entries share a single row or a single column.

The upper bound requires no pure-power hypothesis. Neither bound requires one-dimensional doublet sectors, a genericity assumption, a particular symmetry pattern, or a bound on the neutral sector. This is about the holomorphic multiplication in this specific ring. It does not establish an experimental relation between neutrino and quark masses.

## Proof and certificate

A functional on a quotient pulls back to a functional on polynomials annihilating the ideal. Its up matrix on the full monomial lists has the same rank as on the quotient since the two lists map surjectively to the two cubic spaces. Vanishing of the neutrino matrix forbids every sextic that is a product of the indicated neutrino monomials. Enumerate every nonempty subset S of the remaining sextics as the exact support of λ. No sextic values are sampled.

An up matrix with nonempty support and no two disjoint edges has all entries on a common row or column. This follows by fixing one edge and noting that an edge meeting it only on the left cannot coexist with an edge meeting it only on the right. Such a matrix has rank exactly one. The remaining patterns either have two disjoint edges or give the zero matrix.

For each remaining pattern start with all generator coefficients live. In each coefficient equation of sum x_i f_i=0 and each equation λ(m f_j)=0 or λ(m F)=0 of the correct degree and weight, discard terms whose sextic is outside S where applicable. Whenever just one live coefficient remains, it must vanish because its multiplier is nonzero. Repeat to a fixed point. This procedure only deduces necessary zeros. Extra cancellations cannot invalidate them.

Build the matrix with columns the sextics of a triplet weight and rows the possible multiples of the five cubics and quintic. Place an allowed edge where the corresponding generator coefficient remains live. For any subset of columns with fewer neighboring rows than columns, these columns must be linearly dependent even if all surviving entries could be chosen independently. This contradicts absence of that triplet. All failed patterns are excluded by such a witness or by forcing a required pure power to vanish.

| Exhaustive cases over 40 charge triples | Count |
|---|---:|
| Nonempty single-row or single-column support | 528 |
| Could support rank ≥2, triplet obstruction | 1960 |
| Empty up support, triplet obstruction | 36 |
| Empty up support, pure power forced out | 12 |
| Total | 2536 |

ranklaw.py checks the integer counts and constructs the Hall witnesses. ranklaw.json gives [s,a,h,mask,flag,weight,deficiency,column indices] or the missing pure-power variable. Monomials are sorted tuples of variable numbers, in lexicographic order. Mask bit zero refers to the first allowed sextic. The listed column subset itself certifies the contradiction, independently of how the matching was found. The 528 count includes possibly unrealizable supports. They need no exclusion for the implication.

## Consequences

An invertible kinetic normalization preserves rank. At this exact texture two up singular values vanish. The three-family commutator determinant for quark CP therefore vanishes too, even with complex coefficients. The orthogonal two-dimensional light subspace has a basis freedom. Apparent individual light mixing angles in it are not predictions.

For more than one Higgs direction the subspace of directions killing the neutrino product maps injectively to up matrices. Its nonzero elements have rank one and must share a common left or a common right factor, because a sum with two independent factors on both sides would have rank two. Thus adding more individually neutrino-silent doublets alone cannot generate charm. A viable correction must change the multiplication, lift a forbidden channel, or leave the exact neutrino-zero locus. Approximate zeros require a separate conditioning bound. No theorem about the separate alignment versus proton-decay observation is implied.
