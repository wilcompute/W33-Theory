# An analytic QQQL obstruction on the aligned two-zero branch

Scope: the shift 1, a=h=2 branch in [Pass 13198](../../toe_pass13198_mix.py), in the slice prescription of [Pass 13197](../../toe_pass13197_quartic.py). This result treats a nonempty open set of the specific two-zero family, not all aligned models. The statement concerns a tree-level cohomological product. It does not establish a proton lifetime or a nonzero coupling on four light external states.

Use variables a,b,c,d of weights 1,2,3,4 (here a denotes the first variable). Write f1,...,f4,f0 for the five cubics of weights 0,4,3,2,1 with af1+bf2+cf3+df4=0. The other generator is the invariant quintic F with nonzero pure powers. Impose the two zeros of the parallel example, dropping the a² term of A13 and a²d of f0. Thus f1 has no a²c and f3 no a³. The syzygy already forbids d³ in f4.

Denote the following coefficients by capital letters.

    f1 = ... + B b d²
    f2 = P a² b + R a d² + ...
    f4 = D a b d + E a c² + ...

Assume D,E,R are nonzero, that the two Higgs outputs have dimension one and that the triplet channels vanish. The following functionals on sextics are specified by their entire possible supports.

* λ4 has values U,V at a⁵d,d⁶. Choose U nonzero and V so λ4(dF)=0.
* λ0 has values L,M,N at a⁴bd,a⁴c²,a³d³. Choose L nonzero, M=−DL/E and N=−PL/R.

Direct monomial inspection kills every multiple of the cubics. The only potentially nonzero evaluations for λ0 are f4 a³ and f2 a²d, exactly the two equations used above. There is no weight-zero linear multiplier for F. In particular the two rank-one products are aligned: only H=a³ in the Q list sees either output. The other Q monomials acd, b²d, bc² are light in that sense. The neutrino product vanishes. The three light monomials are a spanning list with a cubic relation, not necessarily an independent basis.

## A detector for a nonzero quartic

On a weight-4 BCC vector in the previous notation define

    Φ(v)=L λ4(v1) − U λ0(v2).

Koszul and quintic boundaries vanish componentwise. In the g relation (a,b,c,d,0) times a quintic, only the multiplier a⁴d contributes, and its two evaluations cancel. Thus Φ is well defined on the quotient. Multiplying any degree-three lift by a light Q gives zero under Φ, by the support lists above.

For two Q monomials i,j let β(i,j) be a lift of their product through the ideal. The tested polarized differences are

    β(i,j) H − β(H,j) i,    i light.

Consider this particular linear combination of their inputs:

    X = D f1 a²d − B f4 a d².

The offending a²bd³ cancels. Every remaining monomial of X is a product i j with i light and j in the Q list. The displayed lift has first entry D a²d and fourth entry −B a d². After multiplication by H, its value under Φ is D L U, nonzero. The subtracted terms all have a light factor and disappear under Φ.

To check lift independence the weight-one degree-six relation matrix has 21 generators and 17 monomials. Surjectivity gives four independent ambiguities. They are the two Koszul relations from (f1,f0) and (f2,f4) and the linear syzygy multiplied by ad and bc. Independence follows from the f0 slot, then the f3 slot (assuming f3 nonzero), then the remaining Koszul relation. Their products are boundaries. This argument is unaffected by changing representatives of Q by f3, since a lift along slot three has zero Φ and the Koszul relation implements the representative change.

## Rational replay

proton.py builds a specific rational example on the Fermat slice. It checks all five degree-six dimensions, the absence of projective base points, the Yukawa ranks and the dual ambiguity annihilator. It solves with independent pivot lifts. In the saved functional normalization Φ gives exactly 2. The number is basis dependent. Its nonvanishing is the invariant result. With D,E,R nonzero and both Higgs outputs fixed as above, the same argument applies under continuous parameter changes.

This leaves other charge patterns, other supports and coefficient degenerations open. The detector explicitly uses a heavy external direction. A projection to the physical light generations requires more information. For general vanishing issues see [higher-order heterotic couplings](https://arxiv.org/abs/2406.19191).
