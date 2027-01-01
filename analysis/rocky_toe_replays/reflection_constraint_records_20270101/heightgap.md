# Exact all-copy survival threshold and vanishing gap

Continuation of parallel [Pass13179](https://github.com/wilcompute/W33-Theory/commit/252d01c7f5a1045979c3b096c2e35d4b2aa01f77). We use its symmetric bosonic Hilbert space `Sym^N(L⊗R⊗F)`, three qutrit label factors, averaged pair transpositions and averaged family three-copy alternating projector. This is not a model of spacetime geometry. See [Etingof et al., Introduction to Representation Theory, sections 5.17–5.18](https://math.mit.edu/~etingof/representationtheorybook.pdf) for the hook/double-centralizer identities.

## Exact minimization without any Kronecker multiplicity census

Let `p=(a,b,c)` be a Young shape of N, with a≥b≥c≥0. The transposition coefficient and the triple alternating projector are

    s(p)=[a(a−1)+b(b−3)+c(c−5)]/[N(N−1)],
    A(p)=(a+2)(b+1)c/[N(N−1)(N−2)].

The first is the content sum divided by the number of transpositions. The second is f^(p−(1,1,1))/f^p by restricting to S3×S_(N−3) and the vertical Pieri strip; the hook ratio yields the expression above. For c=0 it is zero. The verifier independently computes the two normalized characters of transposition and 3-cycle and verifies 270 shapes through N=18.

On the total symmetric sector, the pair-swap identity in Pass13179 implies

    E ≥ −α + (γ−α)s(p_F)+κ A(p_F)           (α≥0).

Unlike a mere lower bound, this is **always attained for each family shape**: take p_L=(N), p_R=p_F=p. The Kronecker multiplicity is one since the trivial representation tensor the Specht module is that module, and real Specht modules are self-dual. Thus reduce the entire ground-energy optimization exactly to a scalar scan of at most O(N²) shapes, even arbitrarily entangled copies. For η=γ−α>0, among two-row shapes the unique family-energy minimizer is p0=(ceil(N/2),floor(N/2),0). The exact finite-N threshold is

    κ/η > max_{a≥b≥c≥1; a+b+c=N} [(s(p0)−s(p))/A(p)].

This criterion is necessary AND sufficient for every ground state to have p_F=p0 (ties at equality). It does not assert that all saturation states have the same left/right shape. For N=2 no three-row competitor exists. The energy is exactly −α+η s(p0) in the selected region.

## Sharp uniform 9/2 theorem

Write a=c+v+u, b=c+v, u,v≥0, c≥1. Let δ=N mod 2. Then

    S(p0)−S(p)=N²/2−(a²+b²+c²)−u+3c+3δ/2,
    S(p)=N(N−1)s(p).

To upper bound the ratio, use δ≤1 and multiply by the positive denominator. With c replaced by c+1 in the resulting difference, the polynomial

    9(a+2)(b+1)c − 2(N−2)[S(p0)−S(p)]

is bounded below by a polynomial with 15 strictly positive coefficients (see JSON). Hence all finite N satisfy κ/η≥9/2 sufficiently to select p0. The ratio for perfectly balanced p=(N/3)^3, N divisible by 6, tends to 9/2, making the all-N constant sharp. The verifier enumerated exact ratios through selected N=1000 (max 4.4775494), and the balanced example at N=6000 gives 4.49625187.

## Ground family selection is not a uniform excitation gap or an erasure code

The explicitly attainable next two-row family p'=(ceil(N/2)+1,floor(N/2)−1,0) always has an energy larger by

    ΔE = 2η(2+δ)/[N(N−1)].

Consequently the actual positive gap of this **normalized** law is at most that value, even if other excitations are lower. Multiplying the averaged all-to-all Hamiltonian by N makes the energy extensive but still yields a gap upper bound O(1/N). E.g. N=1000, η=1, extensive bound .004004004. An isolated finite cell remains possible; a size-uniform gap cannot follow from this family law alone. The ground-space dimension is at least 2 dim_3(N) dim_3(p0)^2 from the two distinct branches, where dim_3(a,b,c)=(a−b+1)(a−c+2)(b−c+1)/2. At N=1000 this lower bound is 15,860,785,569,631,002, not a unique selected gauge vacuum.

The entire ground manifold cannot correct one carrier erasure. Keep the same R,F invariant Specht pairing and vary the fully symmetric L label between |0>^N and |1>^N. A lost carrier distinguishes the two exactly; the two environmental reduced states have trace distance one. The N=2 explicit 729-component vectors verify this. One could select a protected subcode within the manifold, but the positive costs do not select it. This theorem strengthens, rather than replaces, the earlier familycode and orientationcode work. It also leaves the microscopic origin of the costs unresolved.
