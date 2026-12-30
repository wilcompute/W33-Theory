# Active record curvature: population-only Wilson reconstruction on a bipartite graph

## Context and scope

The incoming Pass 13147 (cd7c9645e50dfe5f476d8c7e41a2dc4230aca8db) derives a length-clock relation in a supplied Einstein comparator, and reports that a sign-ring modification does not preserve the desired spectrum. Earlier repository work on oriented modular records (and the packet `oriented_record_momentum_coupling_20261229`) established that passive entropy observables can miss orientation. Here a different active, single-particle construction recovers an entire Abelian connection from local population probabilities, despite complete passive indistinguishability of opposite magnetic orientations.

Background primary literature: Biamonte and Turner, [Topological classification of time-asymmetry in unitary quantum processes](https://arxiv.org/abs/1703.02542), establishes bipartite site transport symmetry and graph gauge potentials. Szigeti et al., [Short time behavior of continuous time quantum walks on graphs](https://arxiv.org/abs/1905.03914), develops shortest-path asymptotics. Lu et al., [Chiral Quantum Walks](https://arxiv.org/abs/1405.6209), demonstrates local coherent controls for breaking time symmetry. The contribution here is the explicit phase-tagged **connection reconstruction**, its integral native cycle certificate, dephasing test and extrapolation; no claim that phase cycling or graph gauge invariants themselves are new.

## Exact passive obstruction

Let H be a Hermitian weighted adjacency matrix with zero diagonal on a connected bipartite graph, Gamma the diagonal sublattice sign. Then Gamma H Gamma = -H. With U_H(t)=exp(-itH),

    U_(H*)(t) = Gamma U_H(t)* Gamma.

Every population transfer probability agrees exactly for H and its complex conjugate, for every t. By composition, all histories built only of complete projective position measurements and such propagation intervals have the same probabilities. Yet conjugation reverses every U(1) Wilson phase. This is not remedied by passively recording more position outcomes. The conclusion concerns complete position measurements; it does not claim arbitrary coarse-grained/interfering observations are powerless.

## Exact active cross term

Prepare |i>, evolve time t, apply two local phase tags D(alpha,beta) at distinct vertices k,l, evolve time s, measure population at j. Put A_m = U_H(s)[j,m] U_H(t)[m,i]. Then

    p(alpha,beta) = |sum_m A_m + (exp(i alpha)-1)A_k + (exp(i beta)-1)A_l|^2.
    C_kl = (1/9) sum_(a,b=0..2) p(2pi a/3,2pi b/3) exp(2pi i (b-a)/3)
         = A_k conj(A_l).

The last identity follows by Fourier orthogonality: all frequencies in each variable are -1,0,1; only the ordered k,l cross term has frequency (+1,-1). Nine ordinary final-population probability settings suffice, without measuring output amplitudes or intermediate path outcomes. Local gauge rephasing H -> D_g H D_g^dagger multiplies all A_m by the same endpoint phase, so C_kl is exactly gauge invariant. On the bipartite model H -> H* sends C to C*, giving an orientation-odd imaginary component.

If the phase-tag layer includes full position dephasing with probability delta, then p_delta=(1-delta)p+delta sum_m |A_m|^2 and C_delta=(1-delta)C. Thus actual coherent records, not just the classical schedule of phase labels, are required for the recovered flux.

## Native Heawood hexagon reduction and complete reconstruction

Use the Heawood graph on vertices 0..13, edges (i,7+j) for j in {i,i+1,i+3} mod 7. For a simple six-cycle c=(i,k,a,j,b,l), take opposite endpoints i,j. The first branch i->k->a->j and second i->l->b->j each have length three. Girth six ensures the length-two k->j and l->j paths are unique (two such paths would make a four-cycle). Take s=2t. If P_A=H[j,a]H[a,k]H[k,i], P_B=H[j,b]H[b,l]H[l,i], Taylor expansion and bipartite parity give

    A_k = 2i t^3 P_A + O(t^5),
    A_l = 2i t^3 P_B + O(t^5),
    C_kl/(4t^6) = P_A conj(P_B) + O(t^2).

This limit is the oriented weighted Wilson product along the cycle. Divide by the product of link magnitudes to obtain its unit phase. Edge existence and magnitude follow from lim_(t->0) p_(i->j)(t)/t^2 = |H[j,i]|^2 (i != j). The overall energy scale requires calibration of elapsed t; dimensionless tick data alone do not set it.

The graph is connected with cycle rank 21-14+1=8. Lexicographic Kruskal tree gauge fixes 13 tree edge phases to zero. The remaining eight chord phases form Z^8 cycle coordinates modulo 2pi. Enumerating the 28 simple hexagons, the 28x8 integer cycle-incidence matrix has Smith diagonal (1,1,1,1,1,1,1,1). More strongly, the chosen 8-row minor is unimodular and its exact integer inverse is frozen in the JSON. Therefore measuring these eight hexagonal Wilson phases specifies all chord phases modulo 2pi, not merely a rational span that could hide finite torsion. This includes the two global harmonic holonomies after selecting a flat toroidal cellular embedding: six independent facial cycles plus two independent noncontractible cycle coordinates (not a claim that all 28 are faces simultaneously). 72 probability settings at each sufficiently short t suffice for complete Abelian phase reconstruction, plus edge magnitudes.

## General simple cycles

For a simple cycle of arbitrary length L, select two endpoints, distinct internally vertex-disjoint paths A,B of r and s edges, r+s=L. Use n=max(r,s) evolution steps, pad the shorter path with stays at the start, and apply two independent site phase tags at every intermediate layer (one at each designated path site). At each layer the sites differ because the paths are internally disjoint and the longer path does not revisit the start.

The Fourier coefficient with frequency (+1,-1) at every layer in a 3^(2(n-1))-setting population experiment identifies exactly one ordered pair of discrete path histories. Its value is the product of the n corresponding U entries along A times the conjugate product along B. Since U[j,i](t)=-it H[j,i]+O(t^2) on an edge and U[i,i]=1+O(t), the leading term is (-i)^r i^s t^L P_A conj(P_B). This works with diagonal potentials as well (which are not reconstructed by this leading coefficient). On a connected simple graph with nonzero edge weights, any spanning-tree fundamental-cycle basis gives complete phase calibration. Exponential tagging cost in L is not claimed minimal. Heawood's 9-setting shortcut uses its girth.

## Sampling limitation and acceleration

The bipartite Heawood expansion is even after division by t^6. If f(t)=C/(4t^6), then [4f(t/2)-f(t)]/3 = W+O(t^4). In the five simulated random weighted fields, this reduces worst relative Wilson product errors from 0.0354055 at t=.06 to 0.00218987, and from 0.00895623 at t=.03 to 0.000141918.

For finite Bernoulli shot noise, opposite endpoints have distance three. Even under either local phase tag, each phase setting's transition probability is O(t^6): each contributing path uses at least three off-diagonal hops. With N shots per setting, the variance of the Fourier estimate is O(t^6/N); recovering the normalized cubic-path product requires root-mean-square error O((N t^6)^(-1/2)). The leading bias O(t^2) balances this at t of order N^(-1/10), error N^(-1/5); Richardson cancels leading bias but increases constants. This is an asymptotic variance estimate at fixed graph and nonzero edges, not a universal lower bound or hardware measurement.

## Executable evidence

Run `OPENBLAS_NUM_THREADS=1 python extra.py` (NumPy, SciPy, SymPy). No external data. Five independently seeded weight fields, all 28 loops, three times (.12,.06,.03), ordinary, gauge-rephased, conjugate and two dephased controls: 18,900 calculated probability settings (not lab shots). Maximum passive conjugation residual zero, gauge invariance 5.46e-20, conjugate cross term 3.91e-20, dephasing 1.79e-20. Largest unextrapolated complex Wilson relative errors .135145,.0354055,.00895623; worst reconstructed chord phase error .001665 radians at t=.03. Arbitrary simple cycles length 3–7 (including onsite potentials) verified using 9 to 729 settings each.

## Implication and falsification boundary

This provides a constructive distinction between data that merely chronicle where a quantum excitation has been and interventions that recover oriented transport. A coherent temporal exchange record can reveal a complete gauge curvature that is rigorously invisible to an unrestricted number of passive classical position records. It does not derive a physical connection, Yang–Mills dynamics, gravitational curvature or time calibration from a microscopic exchange law. The hopping Hamiltonian, external phase tag, phase reference, and single particle preparation are supplied. A future test should derive the two controlled phases from a battery-accounted protected clock and extend this protocol to non-Abelian Wilson matrices with internal matter polarization and gauge-covariant preparation/readout.
