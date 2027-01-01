# One recoverable symbol per move

## Conditional theorem

Let d>=3 and q>=2 be integers. Insert a vertex into one d-simplex, then flip k distinct old boundary facets by admissible 2-to-d moves, 0<=k<=d, retaining one child for continuation. Assume the opposite vertices across those facets are distinct. The newly inserted vertex has l=d+1+k spokes. A 2-to-d flip creates the missing diagonal and deletes no old edge for d>=3. Hence each such move adds one spoke. The admissibility hypothesis is nonempty in each dimension, for example on a facet of the boundary of the cross-polytope. For d=3 the construction in [growth.py](../exchange_volume_20261231/growth.py) also supplies repeatable blocks.

Take cyclic q-valued edge potentials modulo vertex gauge. Hold the previous connected graph fixed, choose an old spanning tree gauge and fix the first spoke to zero. There are l-1 free spoke variables x, hence a Hilbert space of dimension q^(l-1). Old gauge-invariant information is side information in this one-block theorem. Physical changes of gauge can add fixed phases to the operators below without changing their span.

A record must correct an unknown single spoke phase D_i, including coherent linear combinations. On the computational basis D_i(x)=exp(2 pi i x_i/q) with x_0=0. These are unitary multiplication errors. They include identity. This choice comes from an amplitude linear in the transported spoke phases, as derived in [flux.md](flux.md). It does not include arbitrary single-edge noise, all powers of D_i, independent errors on several spokes or arbitrary erasure of one spoke.

The maximum number of **whole logical q-level systems** recoverable under this condition is

    m(q,l) = l-1-ceil(log_q l).

The maximum complex dimension need not be a power of q. We make no exact dimension claim between powers.

### Upper bound, including degenerate codes

Let W be an encoding isometry of dimension K. For exact correction W* D_i* D_j W = G_ij I by the Knill-Laflamme condition. Write r=rank(G). The error images of a logical basis span dimension Kr by their block Gram matrix. A vector in ker(G) gives a linear combination of the D_i annihilating every codeword. Thus on the union of their computational supports all phase tuples u=(1,omega^x1,...,omega^x(l-1)) obey l-r independent linear constraints. They lie in an r-dimensional complex linear subspace. The constant coordinate is nonzero, so it can be included among r independent coordinate projections on this subspace. At most q^(r-1) tuples are possible. All errors are diagonal and leave that support invariant. Therefore

    Kr <= q^(r-1),     K <= q^(r-1)/r <= q^(l-1)/l.

The last ratio is monotone for q>=2. This closes the possible loophole of using overlapping error spaces. Taking whole q-level systems gives the claimed upper bound.

### Attainment and decoder

Let b=ceil(log_q l). Assign distinct labels a_i in (Z/q)^b to spokes starting with zero and the b unit vectors. Use Fourier states with frequencies c in (Z/q)^l obeying

    sum c_i = 0,       sum c_i a_i = 0  (mod q).

The first equation is neutrality, equivalently the unused zeroth coefficient is fixed by all others. The remaining b equations solve for the b pivot entries because the pivot minor is the identity. This works for composite alphabets too. There are q^(l-1-b) words. A D_i error translates a Fourier label by e_i-e_0 in neutral coordinates. Taking the second sum returns a_i exactly. A coherent permutation extracts i and subtracts its shift, leaving the logical state independent of the error environment. Arbitrary channels with Kraus operators in this span are corrected. Equivalently this construction can be used as an isometry with a transport environment, as in flux.md.

With b fixed, append a new nonpivot label per flip. Previously recorded words extend with new coefficient zero. A new symbol uses that coefficient and adjusts only the pivot entries and the reference. This gives a nested encoding. It requires a choice of reference and labels. It does not derive this choice from a symmetric vacuum.

### Why (3,3) is special

Require the maximum number of whole symbols to equal the number of forward moves, k+1, **for every prefix**. This is equivalent to b=d-1 at both endpoints, hence

    q^(d-2) < d+1,          2d+1 <= q^(d-1).

At d=3 these require q<4 and q^2>=7, giving q=3. At d=4 the first permits only two, which fails the second. For d>=5, 2^(d-2)>=d+1 already, by induction. Thus only (3,3) works in this family. The proof excludes d=2 because a 2-to-2 move removes an edge.

For d=q=3, each block adds 3+k tetrahedra and 1+k protected trits. On a connected closed three-manifold E=U+T, so the graph phase count E-U+1 equals T+1 and the protected block sum is

    sum m = change(T)-2 change(U) = change(E)-3 change(U).

This recovers the [older stress clock](../exchange_volume_20261231/README.md) from a different criterion. Two extra phase variables per insertion are precisely the syndrome overhead. The sum refers to independently encoded blocks under the specified per-block errors. A single global error model has different overhead. The ratio of protected records to tetrahedra depends on the mixture of moves. Tetrahedron count measures physical volume only with additional metric assumptions.

### Negative controls and ways to disprove the physical interpretation

* If only the longest two sizes k=d-1,d are required, the search d,q through 29 also admits (3,4), (3,5), (5,2). At d=3 the previous residual scheduler actually ends blocks only at k=2,3. Observability at the intermediate prefixes matters.
* Without error correction there are l-1 symbols. Imposing flatness on every face leaves no new topological symbols. Requiring arbitrary local errors would need another bound.
* In the doubled orientation representation a channel that may independently choose the conjugate spoke phases can exceed the specified span. A known branch can instead use the conjugate decoder. Simultaneous unknown signs require their syndromes to be handled jointly.
* A law permitting only consecutive growth is assumed. Deleting a block can remove records. No unsigned activity counter or thermodynamic entropy production follows from counting a single slice.

The calculation gives a design principle conditional on an error algebra and a capacity equality. It is not evidence that nature maximizes this capacity, a proof of physical spacetime dimension, or an identification with the finite W(3,3) incidence structure.

## Stronger test: can the recorder ignore which direction the cycle ran?

For q=3, allow an unknown phase or its inverse on one independent coordinate, without a sign flag. Set n=l-1. The error list is I and both nontrivial characters on each of n trits. The exact whole-trit optimum becomes

    n-ceil(log_3(1+2n)).

Proof. Use the same error-image rank argument. On the union of the code support, let r be the rank of the evaluated functions. It is also the rank of the error Gram matrix since linear combinations annihilate the code exactly when they vanish on its support. Include the constant first. Let j_i in {0,1,2} be the rank increase when the two characters on coordinate i are added. For any fixed earlier coordinates, the possible values of that coordinate give at most 1+j_i choices. Indeed the three points (omega^x,omega^(-x)) are affinely independent and the linear relations from earlier coordinates constrain them to an affine subspace of dimension at most j_i. Thus

    K <= product_i(1+j_i)/(1+sum_i j_i) <= 3^n/(1+2n).

Increasing one j_i cannot decrease the ratio. Equality in whole trits follows by choosing b=ceil(log_3(1+2n)) check rows, using distinct nonzero columns up to sign and including a basis. Their signed syndromes distinguish all errors.

| Spokes | Forward moves | Known orientation | Unknown orientation |
|---|---:|---:|---:|
| 4 | 1 | 1 | 1 |
| 5 | 2 | 2 | 2 |
| 6 | 3 | 3 | 2 |
| 7 | 4 | 4 | 3 |

Both block sizes used by the previous residual scheduler therefore lose exactly one whole trit if a local reversal must be corrected as well. This is a capacity cost of accommodating a larger noise set. It favors access to a reference if the target rate is imposed. Both global signs work equally well. The proof does not cover a shared unknown sign learned from many blocks, or establish a dynamical preference for one handedness.
