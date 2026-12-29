# Full 3-primary exponent profile from temporal-copy invariants

Read current LU obstruction packet at [1dd4ddd9](https://github.com/wilcompute/W33-Theory/blob/1dd4ddd94cc27b1b554c8680c14c24660179f945/analysis/rocky_toe_replays/compact_binding_local_factor_20261229/lu_invariant.md). It distinguished rank of the 3-primary group but not higher exponents, while giving a complete p≥5 family. Here is the missing all-exponent ternary construction.

Let G be any finite abelian group of odd order D, and |A_G>=D^(-1) Σ_(a,j) |j,a+j,a−j,a> the previous group-label AME state. For n copies take independent copy permutations at the four parties, with first party fixed. Such tensor contraction expectation is invariant under arbitrary party-local unitaries (they commute with the copy permutations); no local Clifford or monomial restriction. This uses standard multiple-copy polynomial invariants, with related AME equivalence work in [Local unitary equivalence of absolutely maximally entangled states constructed from orthogonal arrays](https://arxiv.org/abs/2411.04096).

## Uniform ternary witness at all exponents

Take n=3^s (s≥1) and T the cyclic shift of n replica coordinates. Choose fourth-party shift 4, second-party shift 3, third-party shift 6, first identity (each modulo n). For the expectation, bra and ket variables satisfy exactly the prior constraints

    (T^4−T^3)a + (1−T^3)j=0,
    (T^4−T^6)a − (1−T^6)j=0.

Write L=T−1 and S3=1+T+T². First equation is L(T³ a−S3 j)=0, so a=T^(-3)S3 j+constant (D choices). Substitute in the second, constant cancels, leaving

    (T³−1)(T−1)²(T+1)j=0.

The last factor T+1 is invertible on G^n because n odd and multiplication by 2 is invertible on G: inverse is half the alternating cyclic sum (1−T+...+T^(n−1)). Therefore L²j must be 3-periodic, with entries h=(h0,h1,h2) repeated q=n/3 times.

For a cyclic vector y, existence of y=L²j is equivalent to sum y_i=0 and weighted sum Σ i y_i∈nG. Proof: solving Lw=y requires sum y=0; w is then determined up to constant, and the sum of one w equals the weighted sum of y up to sign/index convention and a multiple of n, by discrete summation by parts. A constant shift of w allows sum w=0 iff that weighted sum belongs to nG. Then L j=w is solvable. In our repeated vector h these conditions become qH=0 and qV∈nG, with H=h0+h1+h2 and V=h1+2h2: the remaining weighted sum term 3q(q−1)H/2 vanishes since qH=0 and q is odd. The map (h0,h1,h2)↔(H,V,h2) is unimodular, so independent.

Define G[q]={g:qg=0}. The number of possible H is |G[q]|, possible V is |G[q]|·|nG| (because nG⊂qG and the q-map fibers have |G[q]| elements), and h2 has D possibilities. Each such y has |ker L²|=D·|G[n]| preimages j: L j=constant g∈G[n], with D choices of an integration constant. Finally a has D choices. Multiply and use |nG|=D/|G[n]|, obtaining the exact solution count

    D⁴ |G[3^(s−1)]|².

The normalized permutation expectation is therefore **I_s = |G[3^(s−1)]|² / D^(2·3^s−4)**. This is a genuine higher-copy invariant, not a numerical coincidence. The 3-primary Smith factors for s≥2 are 1 with multiplicity 2n−6, 3^(s−1) twice, and four free zeros, because the formula holds against all cyclic 3-power test alphabets. At s=1 the two unit groups merge and the free directions remain four.

## Complete classification for the specified AME group-label family

Take s=2,3,..., with known D. Multiplying I_s by D^(2n−4) and taking the positive square root reads |G[3^(s−1)]|. Ratios between successive sizes give 3 to the number of elementary cyclic factors of exponent at least the new order. Thus the whole 3-primary partition is determined, including pairs of groups of equal total order and equal 3-rank. Example G=C27×C3 versus H=C9×C9: both have D=81 and |G[3]|=|H[3]|=9, so every rank-only witness agrees. At 27 copies the invariant ratio is (27/81)²=1/9 since the 9-torsion sizes differ.

Combine this construction with the prior p≥5 all-exponent family: for finite abelian groups of **any odd order**, not merely relatively prime to six, these invariants recover every elementary divisor of the label group. Conversely, an isomorphism G≅H gives a computational-basis relabeling at each party, trivially mapping |A_G> to |A_H>. Thus within this group-label AME family, LU equivalence holds iff G≅H. By the previous critical-state product-map proof (all one-party marginals maximally mixed at both endpoints), invertible local filtering gives no stronger equivalences: exact full-state SLOCC conversion is impossible between different label groups, even allowing postselection and classical coordination without nonlocal resources. We do not infer a general classification of all AME states or all physical channel processes.

Operationally the product of copy permutations is a tensor product of local unitaries. Each party can spectrally measure its permutation on its own copies and communicate the complex unit-magnitude outcome; their product is an unbiased estimator of I_s on independent prepared copies, requiring no quantum link between parties. This is a diagnostic resource, not a conversion protocol; relative sampling precision becomes extremely expensive when I_s is tiny, and no optimality of copy count or measurement efficiency is claimed. Conversely nonzero exact AME-to-AME conversion between inequivalent groups requires some nonlocal resource (shared entanglement or quantum communication) by the prior LOCC obstruction; amount or minimum dimensions under arbitrary assisted channels not determined here. In the qutrit process language a ternary exponent partition is therefore an operationally testable multipartite resource invariant beyond bipartition entropy and 3-rank.

Run node dec29m_temporal.mjs. Verifier uses exact modular unit-pivot elimination over Z/(3^e), extracts valuations for s=1..5 (n=3..243), and independently brute-forces raw contractions at three copies for cyclic alphabet D=3,9. Modulus precision is s+2; zero-at-that-precision entries verified as free by the all-group analytic count, not inferred from truncation alone. Exact partition signature census through total exponent 10 (all partitions) confirms injectivity; the proof by successive ratios covers all sizes. Primary reference and previous repo report consulted; no claim of literature priority beyond this independent constructive result.

