# Exceptional autonomous history clocks: the E6/E7 recursive frontier and its exact combinatorial repair

The previous Ferrers gauge-record cascade had local parent-mark and child-unmarked conditions, yielding a rectangular order-ideal graph and an exact coherent rank rotation. Here we develop the general causal-order criterion, derive two exceptional clocks from the same order-ideal recursion, discover a sharp failure of the simplest local-amplitude law after E7, and repair that failure with an exact reversible history-count probability law.

## 1. General autonomous event eligibility

Let P be a finite poset of R irreversible-in-the-forward-description elementary events. A configuration is the order ideal I⊆P of completed events. Event e is forward eligible when e∉I and all its immediate predecessors are completed; its Hermitian inverse is allowed when e∈I and all its immediate successors are uncompleted. Both directions are included in a static Hamiltonian; the language of predecessors does not insert an absolute time direction. These controls can be implemented as local-in-the-Hasse-graph binary mark exchanges. One physical comparator is the previous binary dual-rail gauge transfer: make each elementary event a paired gauge-compatible mark swap, conditional on neighboring marks. Controlled exchanges commute with the diagonal energy when the two record states are degenerate. This work tests the abstract ideal Hamiltonian rather than rerunning the full gauge hardware compilation for every exceptional event. A multi-exchange physical event would require retaining its intermediate states.

Let E be raising by one eligible event, with positive amplitude sqrt(c_e) determined by the event alone. Let F=E† and H_z|I>=(R−2|I|)|I>. Then

    [F,E]_(I,I) = Σ_{addable e}c_e − Σ_{removable e}c_e.

Every off-diagonal element cancels identically. Two equally ranked ideals connected by raising and lowering differ by swapping incomparable events e,f; both two-step routes exist and each contributes sqrt(c_e c_f) with opposite sign. This is the exact autonomous square-closure statement, not a continuum approximation.

The remaining criterion for a full rank-spin algebra is therefore

    Σ_{addable e} c_e − Σ_{removable e} c_e = R−2|I|, for every ideal I.

We derive an explicit necessary and sufficient **cut test**. Sum the equation over all ideals excluding event e. Every contribution from other events cancels between its two endpoints, whereas an e-addition crosses that cut once. Consequently any event-only solution is unique and must equal

    c_e = [Σ_{I:e∉I}(R−2|I|)] / #{I:e addable}.

Compute these rational coefficients, verify positivity and check every diagonal equation. If all pass, the spin algebra closes exactly. Its time-independent Hamiltonian g(E+F) rotates the empty rank to the full rank at T=π/(2g) with amplitude (−i)^R. The probability of rank r at time t is C(R,r) sin^(2r)(gt) cos^(2(R−r))(gt). Twice T reverses all records. This is a geometry-constrained comparator, not a derivation of cosmic time.

Known mathematical context includes Proctor's [sl(2) representations on posets](https://doi.org/10.1137/0603026) and [minuscule distributive lattices](https://doi.org/10.1016/S0195-6698(84)80037-2). The event-only cut criterion and its reciprocal autonomous interpretation are the contributions here. We independently enumerated every naturally labeled transitive order through six events, not just selected examples.

| Events | Naturally labeled orders | Rank symmetric | Exact event-only clock |
|---:|---:|---:|---:|
|1|1|1|1|
|2|2|2|2|
|3|7|5|5|
|4|40|22|16|
|5|357|125|57|
|6|4824|1162|239|

The naturally labeled census is not an unlabeled classification. Rank symmetry is already insufficient at four events. For predecessor masks [0,0,3,1] the symmetric rank profile is (1,2,2,2,1), the unique cut coefficients are (3,2,3,2), but six of eight histories violate the drift equation, with maximum error one. Thus counting equally many forward and reverse-looking histories is not sufficient to identify a physical rotation law.

## 2. Recursive Pascal geometry generates the actual D5/E6/E7 minuscule history algebras

Start with the six-event rectangle [2]×[3] and iterate J(P), the poset of all ideals of P, ordered by inclusion. The first level is the A4 minuscule rectangle. The subsequent levels are not mere cardinality matches: we independently construct the Weyl orbits of the relevant minuscule fundamental weights, then extract their join-irreducible event posets and check full directed-order isomorphism against the recursively generated event orders.

| Recursive level | Events | Histories | Root-system weight graph | Maximum local control degree | Exact complete histories |
|---|---:|---:|---|---:|---:|
|0|6|10|A4 fundamental|2 each side|5|
|1|10|16|D5 spinor|2 each side|12|
|2|16|27|E6 fundamental|2 each side|78|
|3|27|56|E7 fundamental|2 each side|13,110|
|4|56|232|no identification asserted|—|—|

The general recursive minuscule correspondence is known (see for example [Rush and Shi, On Orbits of Order Ideals of Minuscule Posets](https://dmtcs.episciences.org/en/articles/12804)); here we implement the explicit Weyl-to-event map and an autonomous exchange interpretation with no external clock.

We use integer Dynkin labels, reflecting a weight w by w→w−w_i A_i for the simple-root column A_i. Minuscule orbits contain only labels −1,0,1. Lowering each +1 label gives a simple-root edge. Extract join-irreducibles as vertices with one lower cover, and map each weight to the set of its join-irreducibles beneath it. The code certifies all ideals, edges and their event colors exactly. For a simply-laced Cartan matrix A, the principal spin coefficients solve A c=2·1; these also agree *exactly* with the independently computed event cut coefficients.

For E6, in our coordinate convention the coefficients are (16,30,42,30,16,22), and either of its two conjugate minuscule fundamentals yields the same 16-event poset and the 27-dimensional weight graph. For E7 they are (34,66,96,75,52,27,49). The 27-event structure from the third recursion yields the entire 56-dimensional history graph. The full bracket and all unequal-rank transitions are controlled by fixed event weights, not independently specified schedules. Maximal predecessor/successor counts are two at all successful recursive levels.

At the next level, the history graph contains **232** states, not the 240 roots of E8. Its rank profile is still palindromic and unimodal, but 212 of its 232 ideal drift equations fail the unique cut weights (largest discrepancy 410/3). That is an exact obstruction to the event-only sl(2) law, not a proof that every possible Hamiltonian on this graph fails transfer. We also check the actual E8 240-root Weyl orbit. The highest root has height 29, and root-only simple unit lowering reaches exactly the 120 positive roots without reaching the negative highest root: the missing zero-weight space interrupts the simple minuscule-type graph. A full adjoint representation includes eight zero-weight directions; treating it as a minuscule distributive-history graph would discard essential internal algebra.

## 3. Exact repair: couplings from reversible counts of possible pasts and futures

Instead of adding arbitrary tunable weights after E7, derive them from the count of possible histories. For every ideal I define

    a(I) = number of legal paths from ∅ to I,
    b(I) = number of legal paths from I to P,
    Z = a(P)=b(∅).

For a uniformly sampled complete legal history, the probability of visiting I on rank r and the probability of traversing edge I→J are exactly

    p_r(I)=a(I)b(I)/Z,
    w(I,J)=a(I)b(J)/Z.

They satisfy the two exact marginals: outgoing flow sums to p_r(I), incoming flow to p_{r+1}(J), and each rank sums to one.

Define a reversible pair of rank-normalized jump rates,

    k(I→J)=(R−r)b(J)/b(I),
    k(J→I)=(r+1)a(I)/a(J).

The rates have a direct interpretation: choose the future outgoing step in proportion to the number of legal completions it retains, or choose the past inverse in proportion to the number of compatible previous histories. The outgoing totals are R−r and r respectively (total exit rate R). The entire classical process obeys exact detailed balance with

    π(I)=2^(-R) C(R,r) a(I)b(I)/Z.

Symmetrization of minus its reversible generator gives the positive Hermitian Hamiltonian R·I−A. Its off-diagonal matrix element, with sign removed, is the geometric mean of reciprocal rates:

    A_(I,J) = sqrt(k(I→J) k(J→I))
            = sqrt((r+1)(R−r) a(I)b(J)/(b(I)a(J))).

The resulting coupling is determined by the geometry of admissible pasts and futures, not by a separately fitted energy or clock. The pure stationary ground is sqrt(π), as required by detailed balance. This derivation does assume the uniform complete-history prior and full extension counts; an implementation that computes these global counts via nearby exchanges remains unresolved. Unlike the earlier event-only weights, the repaired couplings may depend on the entire current ideal.

Here is the decisive exact operator identity. For each rank let

    |v_r> = Σ_|I|=r sqrt(p_r(I)) |I>.

The marginal equalities imply

    E|v_r> = sqrt((r+1)(R−r)) |v_(r+1)>,
    F|v_(r+1)> = sqrt((r+1)(R−r)) |v_r>.

For example the coefficient on |J> after raising is the sum of w(I,J)/sqrt(p_(r+1)(J)), multiplied by the common spin ladder factor. Summing over inverse predecessors produces exactly sqrt(p_(r+1)(J)). Hence there is an invariant spin-R/2 representation on the R+1 rank vectors **for every finite poset**. Perfect empty-to-full transfer, binomial exchange-count dynamics and full recurrence follow. Full-operator spin closure on the remaining history directions is not guaranteed; the construction is a rank-coherent repair rather than a universal algebra identity.

When an event-only clock exists, this history-flow coupling simplifies to the original constant event weights exactly. One proof: the positive spin ladder amplitudes from the empty and full ranks respectively count all shortest histories multiplied by the product of fixed event amplitudes. Their product yields the uniform chain measure a(I)b(I)/Z, forcing the same geometric-mean weights. The verifier checks this equivalence at every edge of every successful order in the census through six events.

## 4. Numerical controls on the repaired frontier

The 56-event/232-history next-recursion system is repaired exactly on its 57-dimensional invariant rank subspace. For 46 of its 56 event types, different history contexts require different squared amplitudes (as many as 27 distinct contexts per event). This explains precisely why locally constant event couplings fail. Maximum squared amplitude is 260, and normalizing maximum physical hop to one gives full deterministic transfer at T=25.32833. All 232-state sparse evolutions pass the binomial-rank and unit-amplitude completion identities. The full-operator commutator still has a nonzero mismatch (~64.66), so the repair is not an unnoticed restoration of the entire old rank algebra.

The invalid event-only cut weights nevertheless achieve endpoint probability .994805 at their nominal time; our obstruction must not be misread as proving poor approximate transfer or forbidding every other Hamiltonian. The history-dependent construction converts that approximation into an exact theorem. The asymmetric three-event V and the minimal symmetric four-event counterexample likewise have exact repaired rank transfer; both had failed the event-only condition.

The repaired positive Laplacian has numerically evaluated unnormalized gap 2 in each explicit case and all 5231 naturally labeled posets through six events (smallest observed 1.999999999999992). The rank representation guarantees that eigenvalue 2 occurs for every finite poset, but we have not proved that hidden history directions cannot have a smaller gap in general.

The verifier tests integer Weyl orbits and isomorphisms, exact event-cut rational weights, off-diagonal square-balance, local-closure census, complete-chain counts, detailed-balance identities and normalized rank-vector intertwiners. The true E8 and recursive 232-history obstruction are distinct. All provided mathematical and numerical checks are replayable via:

    OPENBLAS_NUM_THREADS=1 python history.py > history.json

Dependencies NumPy, SciPy and SymPy only. No physical weak-field gravity, chiral Standard Model, free creation of records or irreversible spontaneous orientation is claimed. The most interesting route forward is to derive the uniform history prior and its compatibility counts as actual local reversible quantum exchanges, rather than imposing them as global combinatorial inputs.
