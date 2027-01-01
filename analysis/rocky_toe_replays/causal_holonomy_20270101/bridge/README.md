# Complementary exchange holonomy: independent frames, and the toroidal Hodge split

Previous December 16 cycle-holonomy work (analysis/TOE_20261216_CYCLE_HOLONOMY.md) controlled the cycle space with two phase masks. The December 31 quantum tree/forest records derived the Fisher/Berry data of the filled state. Here the object is instead the **simultaneous non-Abelian Kato transport of every complementary band**, including independent real amplitude control. We neither identify a scalar Berry phase with gravity nor assume an independent frame control per band.

Let B be any reduced oriented incidence matrix of a connected graph, D=diag(exp x_e), P=(BD)^T[(BD)(BD)^T]^-1 BD, Q=I-P. Apply also U=diag(exp i theta_e) to both projectors. Their ranks r=n-1,s=m-n+1 stay fixed. For the coordinate projector E_e, at zero phase:
 
    partial_xe P = P E_e Q + Q E_e P
    partial_thetae P = i[ E_e,P ].

The curvature of the induced connection on each subspace is P[dP_e,dP_f]P and similarly for Q. With X=P E_e Q E_f P and Y=Q E_e P E_f Q, the combined real-real curvature is X-X^T+Y-Y^T, and the real-phase curvature is i(X+X^T-Y-Y^T). The former lies in so(r)+so(s), the latter in the real symmetric part of s(u(r)+u(s)); the total trace vanishes. By the Ambrose-Singer theorem, the span of pointwise curvatures is contained in the restricted holonomy algebra. Parallel transport around contractible loops preserves both bands and has unit determinant, or in the real case lies in SO(r) x SO(s).

For the six equal-weight K4 edges, the real curvature has exact rank 6, the full sum so(3)+so(3), without any complex phase. Six pair curvatures are independent. The stored rational combinations synthesize a pure cut or cycle rotation at leading order with zero other-band curvature. Exact Kato ODE integration for four decreasing rectangle scales gives first-order scaled convergence and band mixing below 4e-16. A single heterogeneous weight makes the mixed imaginary symmetric curvature reach rank 11; hence the holonomy of the full complex family is exactly S(U(3) x U(3)). At equal weights the mixed pointwise rank is 9, which does not bound global holonomy because out-and-back paths transport curvature from unequal weights.

Modular exact linear algebra on cube, octahedron, Heawood, Petersen and K7 shows the same maximal real and mixed spans at heterogeneous positive integer amplitudes. For Heawood, r=13,s=8: SO(13)xSO(8) real and S(U(13)xU(8)) complex already at equal weights. For K7, equal-weight curvature alone is rank deficient; unequal weights reach both upper bounds. Nonzero minors modulo 1000033 certify rational lower bounds, and structural dimension gives the matching upper bound. All integer intermediate products are reduced below signed int64 overflow.

## The actual Csaszar/Szilassi toroidal dual pair

Choose the first flat Heawood rotation system with seven six-dart faces using the explicit local cyclic rule. Let F be six independent facial-boundary rows; BF^T=0. The 21 edge modes split into mutually orthogonal cut, face and harmonic records:

    P_c = projector onto row(B D),
    P_f = projector onto row(F D^-1),
    P_h = I-P_c-P_f.

Their ranks are 13,6,2. Every pair of the seven hexagonal faces shares exactly one edge; their dual graph is K7, and its triangular faces correspond to the 14 original vertices. This is the dual cellular Szilassi/Csaszar pair, not a proof of a particular Euclidean embedding. Under duality D→D^-1, cut and face projectors swap and harmonic is unchanged (consistent edge orientations). Both the full projector family and therefore geometric transport intertwine exactly, including the harmonic winding band.

With real weights the derivative of P_c has the positive sign above; the derivative of P_f the negative sign; P_h differentiates as minus their sum. A common phase conjugates all three. For each pair of coordinates compute the sum of the three projected commutators. At both equal and heterogeneous weights the real-curvature rank is 94=78+15+1; mixed rank is 114=91+21+3-1. These saturate the dimension bounds and prove the simultaneous restricted groups

    SO(13) x SO(6) x SO(2),
    S(U(13) x U(6) x U(2)).

In particular an arbitrary harmonic two-mode rotation can be performed in the geometric holonomy while identity acts on both exact-gradient and face-boundary bands; adding phases upgrades the harmonic subgroup to SU(2), with a relative U(1) phase constrained by total determinant. This is NOT an autonomous protected toroidal processor: the weights and phase controls are supplied, the actual physical band transport must suppress relative dynamical phases, the graph and rotation system are chosen, finite time and error protection are not established. The unflattened incidence Hamiltonian only couples adjacent edges; flattened projector or counterdiabatic Kato generators can couple disjoint edges (explicit examples). Neither the internal rotations nor the frame rotations are identified with physical Lorentz or Standard Model transformations. The connection shows that separate transported frames can arise from the same set of exchange controls without requiring direct independent frame addressability.

Replay (Python numpy, scipy, sympy):
    python tree_transport.py
    python rank_graph.py
    python toroidal_flag.py

Prior work: analysis/TOE_20261216_CYCLE_HOLONOMY.md; analysis/rocky_toe_replays/quantum_tree_records_20261231/forest.md.
Primary precedents: Ambrose and Singer (1953), https://doi.org/10.1090/S0002-9947-1953-0063739-1 ; Wilczek and Zee (1984), https://doi.org/10.1103/PhysRevLett.52.2111 ; Kato (1950), https://doi.org/10.1143/JPSJ.5.435 .
