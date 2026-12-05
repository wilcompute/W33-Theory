# Shared charged matter completes the Casimir channel, with a graph-dependent obstruction

Base: the [equal-gap single-square Casimir computation](https://github.com/wilcompute/W33-Theory/blob/6a4c9e9bfb76ce5c78dc83585f728e18b887e358/analysis/TOE_20261204_SERVER_COHERENT_CASIMIR.md) and the [gauge-preserving carrier results](https://github.com/wilcompute/W33-Theory/blob/62b67a4fd3b949fb2879ca9368aaa4e621eb7151/analysis/rocky_toe_replays/gauge_carriers_and_3d_membranes/README.md). This constructs an actual shared onsite matter model, not a claim that W33 selects it. The effective-Hamiltonian convention is [Bravyi–DiVincenzo–Loss](https://arxiv.org/abs/1105.0675), using a direct rotation of the vacuum band.

## A local parent with four matter levels per vertex

Use spin S on each directed link, with electric operator E, and set K=S(S+1), u=1/K. Each vertex has a vacuum |Ω⟩ and three orthogonal excited states |q⟩ for q=−1,0,+1. The three excited states, including the neutral one, cost the same onsite Δ; they are shared by all incident links. Their U(1) charges are q. Define the matter transitions F(q)=|q⟩⟨Ω|+|Ω⟩⟨−q|, including q=0, so F(q)†=F(−q). Vertex Gauss charge is incoming flux minus outgoing flux plus onsite matter charge. On a link e from v to w take perturbation −h times

    S_+(e) F_v(+1) F_w(−1) / sqrt(K)
  + S_−(e) F_v(−1) F_w(+1) / sqrt(K)
  + sqrt(2/K) E(e) F_v(0) F_w(0).

Each term commutes with each exact integer Gauss generator: changing link flux by +1 is accompanied by source +1 and target −1. No finite-field wrap is used. Unlike charge labels put on independent links, this matter can annihilate when successive edge operations meet at a common vertex. The vacuum band is the divergence-free link sector with all vertices in Ω. One hop costs 2Δ regardless of channel. On a simple graph, returning in two steps must use the same edge, with sum of squared amplitudes S_−S_+/K+S_+S_−/K+2E²/K=2I. Hence H₂=−(|edges|/Δ)I, in units of h². Bipartite graphs have no odd-order terms: every hop toggles excitation parity at exactly one vertex of either chosen sublattice, giving a unitary sign change of h that acts as identity in the vacuum band.

## Full fourth order on every simple bipartite graph

Coefficients below are in units h⁴/Δ³. The diagonal term is a sum of three local contributions, evaluated on any divergence-free assignment m_e:

| Object | Contribution |
|---|---|
| An edge | 1/2 |
| Incident distinct pair e,f | u(m_e²+m_f²)−u² ζ m_e m_f−3u² m_e²m_f² |
| A simple 4-cycle | −10u² times the product of its four m_e |

Here ζ=+1 if the oriented pair is a directed chain through its shared vertex, and ζ=−1 if both edges point in or both out. In the sum over pairs, Gauss gives Σ ζ m_e m_f = Σ m_e², since each vertex's incident signed sum vanishes. The resulting harmonic electric coefficient per link is u(deg(v)+deg(w)−2)−u², or 10u−u² on the degree-six cubic lattice.

This follows by organizing the fourth-order irreducible return paths by even incidence. A repeated same edge cannot appear in an irreducible four-step excursion by itself, leaving the +1/2 folded contribution. A disjoint pair cancels its folded term. An adjacent pair has four admissible orderings, with all three intermediate costs 2Δ. Its channel weights are W_±(m)=1−u m(m±1), W_0(m)=2u m². Opposite incidence convention matches q on the two edges in a chain, and reverses q for equal incidence: the pair term is 1−½Σ_q W_q(m_e)W_(ζq)(m_f). A 4-cycle has 16 histories with adjacent first two links and 8 with opposite first two. Its denominators sum to 16/(2³)+8/(2·4·2)=5/2 in units Δ⁻³. The three circulation channels are two charged rings plus the all-neutral diagonal loop above. The charged offdiagonals are exactly −5/2 times the product of the four normalized S_± matrix elements with orientation matched to the loop. No other fourth-order offdiagonal is possible by integer Gauss conservation.

For a square oriented cyclically with uniform flux m the diagonal becomes 2+(8u−4u²)m²−22u²m⁴; the m→m+1 coefficient is −(5/2)[1−u m(m+1)]². The previous independent neutral-ancilla model has a different diagonal even though its charged ring coefficient agrees. Exact symbolic/rational path sums verify the formula through S=40; independent graph replay verifies irregular shared squares and an open cube, including nonuniform and signed flux. Direct diagonalization in the physical 152-dimensional S=1 and 292-dimensional S=2 square sectors independently checks fourth-order energies, with rescaled errors decreasing approximately quadratically in h, as required by the surviving sixth order.

## Charge conjugation detects odd geometry, and a local repair

For fixed graph orientation and factorized onsite/link charge conjugation preserving onsite vacuum and excitation energies, E must go to −E, and charges ±1 are exchanged. The single neutral excited state's transition F(0), shared identically by all incident edges, can only acquire a real endpoint sign if the neutral link terms are to be preserved. Its endpoint signs must multiply to −1 on every active edge. Such an assignment exists exactly for a bipartite graph. This statement assumes a single shared Hermitian neutral transition and a factorized charge-conjugation action at fixed geometry; it does not rule out nonlocal actions, edge-dependent complex quadratures, or additional matter.

A triangle witnesses the consequence directly: six allowed three-step orders give normalized coefficient −3/(2Δ²) in units h³ for a charged circulation's matrix-element product. The same coefficient multiplies the all-neutral product (2u)^(3/2) times the product of the three m_e; that diagonal term is odd under m→−m. It is a third-order term absent in the bipartite calculation.

A five-state repair uses two neutral excited states with opposite charge-conjugation parities, both at energy Δ. Use the even transition on outgoing ends and the odd transition on incoming ends. The onsite conjugation now preserves every link term on any oriented graph. The single-edge Casimir sum, and all charged simple-cycle histories, are unaffected. A neutral cycle can return to vacuum only if both incident edges use the same neutral port at every vertex, which forces alternating source/sink orientations and excludes odd cycles. This is an explicit low-local-dimension repair, not a proof that all arbitrary spin/geometry couplings need five levels.

The equality of the three assigned onsite gaps and the relative neutral matrix-element factor are model inputs. U(1) Gauss symmetry alone does not select them, and the constructed charge conjugation only equates the two charged channels. No realistic matter spectrum, native geometry selection, continuum photon pole, or gauge coupling prediction is inferred.

Replay with SymPy and NumPy:
\`\`\`sh
OPENBLAS_NUM_THREADS=1 python shared_vertex.py
python graph_check.py
\`\`\`
