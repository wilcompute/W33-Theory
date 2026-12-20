# What the twelve modes encode

20 December 2026. Builds on [Theta twelve](THETA_TWELVE.md). See [physical tests](EXCHANGE_AND_PACKET.md) for symmetry breaking, the mass ratio, composite partners and gravity. Run each linked script in this directory with NumPy, SciPy and SymPy. Redirect stdout to the corresponding JSON. Run polar_frame before polar_eight before eta_glue.

## A geometric origin for the cubic power

The signed ruling gives a smooth elliptic curve E with two projections of degree two. Write L=O(1,1)|E, of degree four. After an origin choice L=O(4O). The twelve-dimensional space is H⁰(E,L³). It is a complex space of amplitudes on one elliptic curve. A separate space of twelve incidence labels appears below.

There is a reason to study this power independent of the desired flux. In the coordinate chart of ruling_torus, v²=x⁴+6x²+1 and 2y=v−1−x². Use the holomorphic differential dx/v, dual to D=v∂x+2x(x²+3)∂v. Take the Wronskian of the four sections (1,x,y,xy), with rows D^j for j=0,1,2,3. Its zeros mark the hyperplanes with fourth-order contact. In the notation of [descent_twelve.py](descent_twelve.py), exact polynomial reduction in [ruling_wronskian.py](ruling_wronskian.py) gives

    W = 12 l h j k.

The coefficient depends on normalization. The divisor does not. There are sixteen points with 4P equivalent to L, namely E[4]. Each of the four eigenforms has degree four and its zeros are stable under the free E[2] action, hence form a single orbit. The four orbits are disjoint. Equivalently the singular quadrics of the diagonal pencil determine the four coordinate directions. The product of the corresponding linear forms is a natural ambient quartic representative of W.

Its four partial derivatives are the four complementary products, with degree twelve on E. This uses the split ambient representative. A derivative of an arbitrary lift differing by the curve ideal need not agree. The four derivatives alone span only four dimensions. It is their magnetic translates that fill all twelve. Among L^m for m>0, m=3 is also the first power admitting translation by the full E[3], since the translation kernel is E[4m]. These are geometric motivations. A microscopic action still has to couple to this section or its modes.

## The eta state

Omit the section vanishing on E[2], choosing the origin accordingly. The complementary product vanishes precisely on E[4] minus E[2]. In the zero-characteristic level-12 basis the unit vector is, up to phase,

    z=(|1⟩−|5⟩−|7⟩+|11⟩)/2.

Indeed the coefficient at n is half the real Dirichlet character (12/n). With q=exp(2πiτ) the holomorphic sum is

    (1/2) Σ_n (12/n) q^(n²/24) exp(2πinz)
      = (η(τ)/2) ϑ₁(τ,4z)/ϑ₁(τ,2z).

This is [Watson's quintuple product](https://www.ihes.fr/~vanhove/Lille2014/talk_PDF/Skoruppa_Lille2014.pdf) with doubled elliptic argument. At zero the ratio tends to two, recovering η. The divisor determines a section up to scale. The norm of physical Landau waves also includes a Gaussian and normalization. [eta_seed.py](eta_seed.py) tests the products, zero locus and translates at four moduli. The square-torus grid residual for the cubic is below 3×10⁻¹⁵. In the positive Fourier convention Fz=z and Tz=exp(iπ/12)z. Their simultaneous eigenspace for these eigenvalues has dimension one.

The CRT index n=9r+4s mod 12 exhibits this vector as

    (|1⟩−|3⟩)/√2  ⊗  (|1⟩−|2⟩)/√2.

The factors are the odd states at levels four and three. Their product is even under total inversion. The first factor singles out the triplet from the previous paper. The second is the standard [Hesse SIC fiducial](https://arxiv.org/abs/1412.1099). These statements use a marking. Translating the origin can exchange the four seeds.

## Four sets of nine states

[polar_frame.py](polar_frame.py) reconstructs all four complementary products from level-four waves, resolves their coefficients in the level-12 basis and applies X₁₂⁴ and Z₁₂⁴. In each triplet the nine translated rays have squared overlaps 1/4 for distinct rays. Their projectors sum to three times the triplet identity. Between triplets the overlaps are zero. The full frame has rank 12 and the projectors span 36 dimensions of block-diagonal operators. Cross-sector coherence is invisible to these measurements alone.

Each set of nine rays has twelve dependent triples. Every pair lies on one triple, yielding the affine plane of order three. This second twelve counts lines. Magnetic translations on amplitudes have a nontrivial central character, while permutations of those lines do not. Identifying the two as the same representation would be wrong.

## From the incidence test to exceptional algebra

The starting algebra is the project's [Pass 11681](../../analysis/PASS11681_E8_FROM_TWO_QUTRITS.md) construction sl₉ ⊕ Λ³9 ⊕ Λ³9*. For each measured triple L take α_L = Σ_{i∈L} e_i − (1/3)Σ_i e_i in the usual zero-sum hyperplane. The Gram entry is |L∩M|−1. Each parallel class gives three roots at mutual inner product −1, summing to zero. Different parallel classes are orthogonal. Including negatives gives 24 roots of A₂⁴.

[polar_eight.py](polar_eight.py) checks root closure against all 240 roots. The other 216 roots form eight connected sets of 27 under subsystem root steps. Each set is trivial on one factor and has three weights on each other factor. With eight Cartan directions this gives 248=32+8·27. This uses the E8 root model as input. It does not infer all of E8 solely from the curve.

[eta_glue.py](eta_glue.py) recovers the ternary glue by taking the difference of the two simple-root pairings in each A₂ modulo three. With the program's ordering and signs (+,−,+,−) it is exactly

    C={(a,a+b,a−b,b) : a,b in F₃}.

Contract the normalized code tensor (1/3)Σ_{c∈C}|c⟩ with the qutrit factor of our eta state on the last index. The result is ε/√18, with probability 1/3 and normalized output ε/√6 up to overall sign. This explicitly supplies the input of [Pass 12885g](../../analysis/explore_pass12885g_e8_tetracode_injection.py). [Pass 11680](../../analysis/w33_pass11680_heisenberg_cubic_tensors.py) independently identifies the odd Weil line with the alternating invariant. The antisymmetric coupling still needs distinguishable factors or another antisymmetric index in a physical action.

For another check assign a coordinate constant on each of the three lines of the fourth direction, taking values 0,1,2. The diagonal quadratic phase on the nine labels gives phase 1 on those three line trivectors and ω² on the other nine. With the determinant-one lift used here the E8 grade dimensions are 86,81,81 including the Cartan. The 78 fixed roots split into rank six with 72 roots and rank two with six roots, giving E₆+A₂. Compare [the earlier dictionary](../../analysis/w33_pass11687_11691_two_qutrit_e8_dictionary.py). The three-versus-nine partition here acts on line trivectors. A constant nonzero continuous Cartan weight on a parallel triangle is impossible since its three roots sum to zero. Only the phase comparison survives.

## An interaction with four degenerate choices

[eta_order.py](eta_order.py) measures commutant dimensions on the twelve modes.

| generators | commutant dimension |
|---|---:|
| F,T | 4 |
| F,T plus the magnetic H27 | 2 |
| magnetic H27 alone | 16 |
| F,T, H27 and the basic level-12 shift | 1 |

F and T preserve the two separate parities. The four blocks have dimensions 6,3,2,1. Their four independent projectors exhaust the commutant. The qutrit translations join these to 9 and 3. The larger translation group erases even that splitting. Modular transformations are operations on the level structure, not automatically symmetries of an interaction at fixed τ.

Consider a positive one-particle density matrix of trace one invariant under the two commuting half translations and H27. It must be Σ p_i P_i/3, with the four probabilities summing to one. Write ρ_i for its four pure-sector position densities. For a trial attractive contact energy −g∫(Σp_iρ_i)² with g>0, the four vertices are exactly the minimizing choices. The densities are translated copies with equal norms and are distinct since their axial Fourier coefficients have differing signs. The excess above the minimum is g Σ_{i<j} p_i p_j ||ρ_i−ρ_j||². No particular vertex was selected in this functional.

The density-induced potential in a chosen vertex has square-torus gap 0.00032285017 for unit potential strength. At twice the aspect this falls to 2.65×10⁻⁸. The unrestricted control matters. Without the half-translation constraint a localized state averaged over H27 has squared density integral 1.03626 versus 1.00032 for a vertex on the square. It wins under attraction. Repulsion instead favors the uniform mixture in the constrained model. This is a conditional selection mechanism. It does not derive the sign, admissible ensemble or a vacuum from the full earlier scalar action.
