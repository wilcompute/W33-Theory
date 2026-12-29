# Magic equals surviving pair negativity in the native protected carrier

Previous work classified cyclic-versus-split group-label perfect tensors by multipartite invariants and supplied coherent conversion gates. This pass finds a different operational observable. It uses the actual three-share encoding, arbitrary input density operator (not just stabilizer basis labels), and a two-share reduced state. It does not equate a temporal Choi reference with a simultaneous physical particle.

## Exact operator theorem

For a finite odd-order abelian group G, n=|G|, the encoding is
 V|j> = n^(-1/2) sum_a |a+j,a−j,a>.
For logical density ρ, trace the third share, giving
 R12(ρ)=n^(-1) sum_{a,j,k} ρ[j,k] |a+j,a−j><a+k,a−k|.
Each individual share is maximally mixed, but the remaining pair is not necessarily separable. Partial transpose on the second share gives
 T=R12(ρ)^{T2}=n^(-1) sum_{a,j,k} ρ[j,k] |a+j,a−k><a+k,a−j|.
It preserves the coordinate difference s=j+k. On the n-dimensional block with basis |x,x−s>, the matrix entries are
 T_s[x,y]=ρ[(s+x−y)/2,(s−x+y)/2]/n.
These are circulant for any G. Let χ range over all characters; the vector b_(s,χ)=sum_x conjugate(χ(x))|x,x−s>/sqrt(n) is an eigenvector. Its eigenvalue is
 W_ρ(s/2,χ)=n^(-1) sum_d χ(d) ρ[s/2+d/2,s/2−d/2].
This is precisely the normalized odd-group discrete Wigner function, up to momentum-sign convention. Thus the **entire partial transpose spectrum equals the discrete Wigner distribution**, with a state-independent eigenbasis of maximally entangled vectors. In particular,
 ||R12(ρ)^{T2}||_1 = sum_{x,χ}|W_ρ(x,χ)|,
 E_N(R12(ρ)) = log ||R12(ρ)^{T2}||_1 = mana(ρ)
using the same logarithm. This holds for all mixed states, no approximation. Every Wigner-negative logical state becomes an NPT entangled pair, after the third share is erased. Every Wigner-positive logical state gives a PPT pair; PPT alone does not generally prove separability for mixed states.

This is a code-specific, basis-fixed identity between two resource measures, not a general equivalence of entanglement and magic. The three-share encoding is supplied and globally nonlocal; it does not imply creation of entanglement by local operations. It concerns the first two shares in this basis, not all pairs of every possible AME encoding. The Wigner function and mana are established mathematics (Gross, and Veitch et al.); the surviving-pair operator diagonalization is the project-specific link.

## Operational readout without performing an unphysical partial transpose

For each s,χ define B=|b_(s,χ)><b_(s,χ)|. The measured quantity Tr(R12 B^{T2}) is exactly W_ρ(s/2,χ). For a maximally entangled b, n B^{T2} is a unitary Hermitian involution, a locally conjugated SWAP, so measuring the two eigenvalues ±1 gives mean nW. This is an ordinary two-share observable; it does not require implementing the non-completely-positive map T2. It supplies a direct resource witness across a protected pair, and on the qutrit its nine outcomes in separate measurement settings reconstruct the logical phase-space distribution. This does not allow a lone temporal photon to access two physical shares without an actual memory/interface.

## Pure-state classification and counting
For a pure ψ, positivity of W at each center implies
 |ψ(x+y)ψ(x−y)| ≤ |ψ(x)|²
because the inverse Fourier transform of a nonnegative distribution is bounded by its mass. The nonzero support is closed under taking midpoints. Translate it to contain zero; closure under halving (a bijection on this finite set) then implies closure under doubling, addition and inverse, hence the support is a coset of a subgroup H. On H the log-modulus is midpoint-concave; summing the inequalities along each finite cyclic line forces equality and hence constant modulus. The ratio g(x+y)/g(x−y), with g unit phases, now has unit magnitude for every y∈H. Equality in the triangle inequality of its inverse Fourier representation forces it to be a single character of y. Remove the linear character at x=0 to make g even (division by two on H is valid); then the ratio is symmetric in x,y and a character in each. It is a symmetric bicharacter B(x,y), and g(z)=B(z/2,z/2) after normalizing g(0)=1. Conversely each such uniform coset quadratic phase has a nonnegative Wigner function. This is the finite-odd-group Hudson theorem in the present notation; it is included explicitly for the counting argument.

For a pure logical Wigner-positive input the surviving pair is actually separable. By local relabeling take support H; each a-coset supplies a block. Remove quadratic and linear phases using two local diagonal half-phase factors (quadratic polarization makes their product equal to the input phase times a global a-dependent phase). The block is a uniform mixture over a∈H of sum_j |a+j,a−j>/sqrt(h). Fourier transformation of the two labels converts it to a mixture of h orthogonal product character pairs. Hence pure input magic iff the selected surviving pair is entangled iff it is NPT. No claim for arbitrary mixed PPT separability.

The number of rays with PPT surviving pair is intrinsic to the code and invariant under product local unitaries with arbitrary logical relabeling. For each subgroup H with invariant factors d_i there are n/|H| cosets, |H| independent linear characters, and product_(i≤j) gcd(d_i,d_j) symmetric bicharacters. Therefore
 N_PPT(G)= n sum_{H≤G} product_(i≤j) gcd(d_i,d_j).
For cyclic p^r this equals p^r(1+p+...+p^r). For C_p^r it equals p^r product_(j=1)^r(1+p^j), the established stabilizer count. Thus at n=9 cyclic label gives 117 PPT pure rays whereas split two-qutrit label gives 360; an independent operational LU obstruction. At n=27, cyclic, mixed and fully split give three distinct classes. This counts actual rays rather than only supports. The script enumerates subgroups, symmetric bicharacters, characters and cosets, checks uniqueness and verifies every Wigner array for the examples.

## Sources and checks
Primary: Gross, Hudson's theorem for finite-dimensional quantum systems, https://arxiv.org/abs/quant-ph/0602001; Veitch et al., The resource theory of stabilizer quantum computation, https://arxiv.org/abs/1307.7171. General LCA Hudson theorem: https://arxiv.org/abs/2507.13154. The repository's forty_points/sec03_selfentangle.tex already considers magic and Bell tests, but the present pair-reduced spectrum result addresses a different encoding problem. Replay python magic_pair.py with NumPy. It independently constructs every matrix, verifies eigenvectors against the Wigner array for mixed and pure inputs, counts PPT rays, and tests exact threshold predictions for the ninth-root phase resource mixed with I/3. No hardware or experimental physical TOE claim.

## A stronger mixed-state result: bound magic becomes bound entanglement
The pure-state conclusion does not extend to Wigner-positive mixed states. Searching actual encoded mixed states produced the following strictly positive rational certificate:
  ρ = (1/100) [[53,22,20],[22,24,4+13i],[20,4−13i,23]].
Its leading principal minors before division by 100 are 53,788,2239, hence ρ is positive definite. Its Wigner array is exactly (rows, scaled by 300):
  (61,49+13√3,49−13√3), (64,4,4), (67,1,1).
Every entry positive, minimum 1/300. Thus the logical state has zero mana and its surviving pair is strictly PPT.

Nevertheless that pair is entangled. In Hilbert-Schmidt orthonormal Weyl bases on both shares, the realignment singular values are |c_v|/n, c_v=Tr(ρ W_v). This follows by expanding ρ in Weyl operators: R12 is the conjugation of I/n⊗ρ by the invertible linear map (a,j)→(a+j,a−j); a logical shift becomes simultaneous opposite shifts and a logical phase becomes simultaneous opposite half-phases. The physical Weyl labels are locally bijective. Hence the coefficient matrix is diagonal up to permutation, with singular values |c_v|/n. Every separable state has realignment norm ≤1 by convexity and the product-state Hilbert-Schmidt norms ≤1.

For the rational input above, the squared magnitudes of the four representatives of the eight nonzero Weyl coefficients are
  871/10000, 457/2000, 461/10000−13√3/5000, 461/10000+13√3/5000.
Their magnitudes exceed 295/1000,478/1000,203/1000,224/1000, respectively, certified using 1.732<√3<1.733 by exact rational squaring. Thus the realignment norm is strictly larger than (1+2(1.2))/3=17/15. Numerical SVD gives 1.134698855. The pair is **PPT bound entangled**, even though negativity and logical mana vanish exactly. In particular this proves the input lies outside the convex hull of pure stabilizer rays: all those rays have separable encoded pairs and mixtures preserve separability. It is a Wigner-positive nonstabilizer (often called bound magic; no claim about distillation under more general supplied resources). The code exposes this otherwise hidden resource by ordinary two-share entanglement. It distinguishes the pair negativity identity from a claim of total entanglement/magic equivalence on mixed states.

The initial random search and refinement were exploratory; bound_magic.py is a deterministic rational certificate with independent floating spectral/SVD check. Realignment criterion precedent: O. Rudolph, https://arxiv.org/abs/quant-ph/0202121 and K. Chen, L.-A. Wu, https://arxiv.org/abs/quant-ph/0205017. All resource claims apply to the given code, not the physical universe.
