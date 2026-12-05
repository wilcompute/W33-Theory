# Two-ball erasure theorem in binary Pascal incidence CSS codes

**Theorem.** On the middle-dimensional subspaces of F₂^(2m), with ternary CSS checks given by lower and upper adjacent-rank incidence, the union B(U) ∪ B(V) of any two closed radius-one Grassmann balls is an exactly correctable erasure for m ≥ 4. Here B(U) contains W with dim(W∩U) ≥ m−1. The kernel of lower incidence restricted to that union is precisely the span of upper incidence columns indexed by (m+1)-spaces through either center. These stars are independent except for counting a common star only once. The same conclusion and kernel dimensions hold after adjoining the polynomial Singer propagation orbit.

The mod-3 CSS identity follows because an (m−1)-space contained in an (m+1)-space has three intervening m-spaces. Thus each described upper star is a supported lower-incidence kernel vector. It remains to show it spans.

## Affine layer and uncontaminated equations

Let a be a kernel vector and S an (m+1)-space containing U. Fix x ∈ S\U. Each W in S other than U corresponds to an affine hyperplane H(ℓ,b) in U, by intersecting W with x+U and translating by x. Here ℓ is a nonzero binary linear form and b ∈ F₂. An (m−1)-space L in S not contained in U corresponds to an affine codimension-two plane D, specified by a two-dimensional normal space T = ⟨ℓ,j⟩ and offsets b,c. The only cofaces of L in B(U) are the three from the same layer S=L+U, indexed by (ℓ,b), (j,c), (ℓ+j,b+c). In particular, if dim(L∩V) ≤ m−3, none is supplemented by any coface from B(V). Call this a safe equation.

When all four offsets are safe for T, let the two values of any one hyperplane direction be decomposed into constant and sign parts over F₃. The three sign parts multiply the distinct characters (-1)^b, (-1)^c, (-1)^(b+c) on F₂², and vanish separately. The remaining constants obey c(ℓ)+c(j)+c(ℓ+j)=0.

Two facts used below:

* If these constant relations hold for every two-plane of a binary vector space of rank at least three, the constants on all nonzero vectors coincide. For independent x,y,z, calculate c(x+y+z) via (x+y)+z, (x+z)+y, and (y+z)+x; this sets c(x)=c(y)=c(z). Extend any independent pair to a triple.
* For a subspace P of forms and two distinct nonzero quotient directions u,v, if all two-planes formed by lifts of u,v have safe offsets, constants are constant within each of the three fibers u,v,u+v. Indeed, after choosing additive reference lifts on their two-plane, the relation is f(p)+g(q)+h(p+q)=0 for p,q∈P. Subtracting translates shows h minus its value at zero is an additive map P→F₃, hence zero; so f,g are constant too.

## Every exclusive coefficient in a layer agrees

Write K=S∩V and k=dim K. If V⊂S, every hyperplane W of S is in B(V) and there are no exclusive coefficients to fix. Otherwise k≤m−1.

1. **k≤m−3**: all equations are safe, so the first fact gives the result.
2. **k=m−2**: put P=(K∩U)^⊥ in the dual of U. It has dimension 2 or 3. Every two-plane T not contained in P is safe for all offsets: its direction kernel cannot contain K∩U and hence L cannot contain K. There is at least one nonzero quotient direction. All normal directions occur in these safe equations, so they have offset-independent coefficients. In any nonzero coset a+P the equations for a+p,a+q (p≠q) give
   f(p)+f(q)+c(p+q)=0.
   Setting q=0 and comparing gives f(p)+f(q)=f(0)+f(p+q) for p≠q. For distinct nonzero p,r, apply this relation to (p,p+r) and (p+r,r) and subtract to obtain 2f(p)=2f(r). All nonzero arguments therefore have the same value u, and applying the relation to p,r gives 2u=f(0)+u, so u=f(0). Thus all lifts in each coset have one value, and every nonzero form in P has that same value, tying the cosets together.
3. **k=m−1, K⊂U**: let P be the one-dimensional annihilator of K. All T transverse to P are safe for all offsets: D's direction has only an (m−3)-dimensional intersection with K. The two hyperplanes of the nonzero normal of P are precisely the nonexclusive ones. The second fact gives constant values on the nonzero quotient fibers; these satisfy every two-plane relation in the quotient, whose dimension is m−1≥3. The first fact gives agreement.
4. **k=m−1, K not contained in U**: let P be the two-dimensional annihilator of K∩U and let C=(K∩(x+U))−x be its affine translate. All T transverse to P are safe at all offsets because the intersection of the directions then has dimension m−4, and even a nonempty affine intersection adds at most one to dim(L∩K). The second fact yields offset-independent constants on each nonzero quotient fiber (quotient dimension m−2≥2). For any nonzero p∈P and any ℓ outside P, set T=⟨p,ℓ⟩ and choose b_p opposite to p(C). Then D misses C, and its direction intersects K∩U in dimension m−3, making both choices of ℓ offset safe. These equations set the exclusive hyperplane coefficient H(p,b_p) equal to the common value of the ℓ and p+ℓ fiber, since −2=1 in F₃. This ties all nonzero quotient fibers together and fixes the exclusive P directions too. The other offset for each p contains C and is nonexclusive.

Now subtract the common exclusive value times the upper star at each S through U with exclusive off-center sites; do the same for V. A star through V has no support on an exclusive U site and vice versa. For distinct centers, U or V can itself be exclusive (distance≥2). In that event, after these subtractions any lower (m−1)-space in U not contained in V and with dim(L∩V)≤m−3 kills the remaining U coefficient, when such an L exists. For distance≥3 every L in U works. For distance two, take L not containing U∩V, which has dimension m−2. The same works for V.

## Intersection residue

Let d=m−dim(U∩V). If d≥3 the balls are disjoint. If d=2, every W in the intersection contains C₀=U∩V: the two (m−1)-spaces W∩U and W∩V span W and intersect in C₀. Take a lower L in W not containing C₀. Any other supported coface would have to contain L+C₀=W. Thus the residue is zero.

If d=1, put S₀=U+V and C₀=U∩V. Every W in the intersection is inside S₀ or contains C₀: if W does not contain C₀, W∩U and W∩V are distinct hyperplanes that span W inside S₀. For W outside S₀ use a lower L outside S₀ in W; then L+C₀=W gives a private equation. The residue is therefore supported on hyperplanes of S₀. Lower rows give three-point equations in the dual projective geometry of S₀, forcing the residue to be constant by the first fact. It is the one common upper star.

For coincident centers the same safe-layer argument without the second center fixes every off-center coefficient, and an inside lower check fixes the remaining center value.

## Dimension, polarity, and scope

Each center has 2^m−1 upper stars. For distinct centers a star through U other than the common star (when d=1) has a private exclusive off-center site in B(U), by the same layer classification (at most the hyperplanes containing K can fail exclusivity, where dim K≤m−1). Thus the kernel dimension is 2(2^m−1)−[d=1]. A polarity interchanges lower/upper checks and sends the union to the balls about the polar centers, so the upper kernel is spanned by lower stabilizers. Both Pauli parts of an erased logical are therefore stabilizers. This is exact erasure correctability, not an assertion about circuit faults, analog dynamics, or three-ball unions. At m=3 the quotient in case 3 can have dimension two, and case 4 can have dimension one; neither argument extrapolates, consistent with the rank-six two-ball logical.


## Full Singer orbit augmentation

For the polynomial Singer orbit R = {g^j span(1,g,…,g^(m−1))}, the [previous orbit theorem](https://github.com/wilcompute/W33-Theory/blob/418b92cfe816ab557fcda2f9b2aa36c8f12ae4e7/analysis/TOE_20261204_SINGER_INTERFACE_DECOUPLING.md) exhibits exactly three shared lower hyperplanes per orbit site in the binary case. This follows directly from the contact classification: if a(g)/b(g) translates a center into a Grassmann neighbor, the reduced polynomials a,b have maximum degree one. For completeness, a nonzero pair u,v of polynomials of degree <m with u(g)=h v(g) gives h=u(g)/v(g). For any other solution, cross-multiplication is a polynomial identity because each product degree is at most 2m−2, strictly below the degree 2m of the minimal polynomial. Reducing a/b, solutions are (u,v)=(af,bf) with deg f < m−max(deg a,deg b). To obtain intersection dimension m−1, the maximum degree must be one. Over F₂ the three possible nonzero polynomials of degree at most one are 1, x, x+1, and each numerator determines one shared hyperplane. Thus each orbit W has 2^m−4 lower hyperplanes private within R.

If W∈R lies outside B(U), it has dim(W∩U)≤m−2. A lower hyperplane L≤W can only meet a coface in B(U) if dim(L∩U)≥m−2. If W∩U has dimension m−2, the only possible L contain that intersection, and there are exactly three; if the intersection dimension is smaller, none are possible. Hence two balls can contaminate at most six private rows of an exterior orbit site. For m≥4 this leaves at least 2^m−10 private rows in the enlarged region. Lower-kernel coefficients at all exterior orbit sites are individually forced to zero. For the upper kernel, the dual argument applies because the trace polarity from the prior orbit theorem preserves R setwise and maps arbitrary centers to polar centers. This proves all ranks m≥4, including all center separations, with the full propagation orbit.

The same isolation step works with t arbitrary ball centers if 3t < 2^m−4. This does not assert the t-ball part is correctable: it shows that adding the full polynomial orbit cannot change its two punctured kernels in this range. At m=4 it applies through t=3; at m=5 through t=9.

## Reproduce

Run `python verify.py` and compare with `results.json`. The verifier independently enumerates the closed balls for GL-normalized center pairs of each distance in ambient ranks 6, 8 and 10, with and without the one chosen polynomial Singer orbit, and computes lower nullities over F₃ by bit-packed elimination. The unaugmented representative exhausts each distance class by GL invariance; the orbit is fixed in the augmented check, so the augmented numerical checks are examples only. The proof above handles arbitrary positions. Upper nullities follow by polarity rather than a second numerical elimination. At rank six the adjacent lower nullity 15 exceeds the 13 displayed stars; that test alone does not distinguish logicals from other supported global stabilizers.

## Sparse clusters and the fixed-code dynamical consequence

If centers from two groups have pairwise distance at least four across groups, no lower check touches both groups' ball unions. In fact, such a shared lower check L would have intersections of dimension at least m−2 with one center in each group. Inside the (m−1)-space L the two intersections would overlap by dimension at least m−3, contradicting the center separation. Polarity gives the same separation for upper checks. Thus any collection of balls whose center graph (distance at most three) has connected components of size at most two is jointly correctable for m≥4. Under the private-row bound above, the whole propagation orbit may be adjoined without changing this. This is a sparse separation result, not a theorem for three nearby centers.

By [stabilizer cleaning](https://arxiv.org/abs/0810.1983), choose logical Pauli representatives outside any such certified erased region. They exactly commute with every interaction supported only in the erased region and auxiliary registers. Adding these interactions at arbitrary finite strength to the original commuting CSS Hamiltonian cannot induce an encoded logical operation. This does not constrain protocols that dynamically change the checks or reach outside the certified region.
