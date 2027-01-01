# A recursive ternary Lorentz tower is an expander, not a local spacetime

Prior Pass 11831–11833 constructs the finite Lorentz tangent space and the
81-vertex Brouwer–Haemers null graph. We extend this particular graph by
lifting the quadratic equation, rather than merely replacing its field by
a larger field. The new groups are (Z/3^m Z)^4, not F_(3^m)^4. This is a
natural recursive-digit/Pascal information comparator, not a derived
physical spatial lattice.

Let N=3^m, Q(x)=-x0^2+x1^2+x2^2+x3^2. Allow every *primitive* null step
Q(x)=0 mod N, x not zero mod 3, with equal probability. The cone has
D_m=20*27^(m-1) vectors: each nonzero mod-three null vector has exactly
27 lifts per level because the derivative 2Gx is nonzero. The adjacency
is convolution. If a Fourier mode k is divisible by 3, its normalized
eigenvalue is inherited from the preceding level.

For primitive k and m>=2, the unnormalized Fourier eigenvalue is exactly

    A_m(k) = (-1)^m N c_N(Q(k)),

where c_N is the Ramanujan sum, equal to 2N/3 for Q(k)=0 modulo N,
-N/3 for Q(k)=0 modulo N/3 but not modulo N, and 0 otherwise.

Proof: impose Q(x)=0 with the additive character sum over multiplier a
mod N. Nonunit a gives zero since at least one coordinate of k is a
unit. The four complete one-dimensional quadratic sums, after completing
the square, multiply to (-1)^m N^2 times the character with argument
-(4a)^(-1)Q(k), since the metric determinant is -1. The 1/N projector
factor and sum over units yield the formula. Removing nonprimitive x
does not change this coefficient: write x=3y and sum the last ternary
digit of y, which gives zero for primitive k. At m=1 remove the origin
instead and recover the known spectrum 20, 2, -7.

All primitive nonzero modes at depth m>=2 therefore have normalized
absolute value at most 3^(2-m)/10. Inherited modes include exactly the
base extrema. For all m the normalized absolute spectral gap is exactly
13/20 and ordinary gap is 9/10. The newly created degrees of freedom
become *less* wave-like with depth, despite the exact null constraint.
At m=3 there are 531441 vertices; depth 4 has 43046721. FFT of every
mode through depth 3, with integer spectra and actual primitive
Fourier identity, plus all 80 primitive residue types at depth 4
tested against the analytic identity.

This directly falsifies the natural hypothesis that uniform congruence
null exchanges acquire a continuum acoustic branch merely by increasing
ternary resolution. The primitive jumps are nonlocal in any ordinary
integer-coordinate interpretation. The graph is undirected, not a causal
partial order; this is not a no-go for weighted, oriented, coherently
interfering walks or local real-integer null rays. The arithmetic hierarchy
instead provides an exactly mixing internal memory candidate.

Literature: the general quadratic Gauss-sum method and Ramanujan sums
are classical; see Albis and Carvajal, *Exponential sums, number of
solutions* (2010), https://dialnet.unirioja.es/descarga/articulo/6550560.pdf .
The actual project predecessor is
analysis/PASS11831_11833_FINITE_ADS4_OF_TWO_QUTRITS.md.
