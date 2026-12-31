# A force as a syndrome-likelihood gradient, and a ternary three-charge correction law

## Scope and novelty

The prior repair analysis established that cyclic resetting needs a record reservoir and that correlated syndrome verification changes the economics of protected correction. Life's prior independent-repair and compact Rokhsar–Kivelson (RK) comparator also warns that the positive static repair price does not automatically become a zero-temperature physical force. Here we give a different, exact finite-temperature construction: a physical ensemble of local ternary flux variables whose static charge potential is exactly the surprisal of an ordinary error syndrome relative to the vacuum. A mobile source obeys the resulting equilibrium bias when an explicit local detailed-balance dynamics is chosen. It also produces a nonpairwise three-charge term.

This connects established flow expansions of the Potts model and the statistical mechanics of error correction, rather than claiming either original as a mathematical technique. Primary references: [Essam and Tsallis, The Potts model and flows. I. The pair correlation function (1986)](https://doi.org/10.1088/0305-4470/19/3/022) (bibliographic reference for the flow expansion; the derivation below is independent); [Dennis, Kitaev, Landahl, Preskill (2002)](https://arxiv.org/abs/quant-ph/0110143) (error correction and disorder); [Beffara, Duminil-Copin (2012)](https://arxiv.org/abs/1006.5073) (square lattice random-cluster critical point).

## 1. Exact error-syndrome / source-free-energy isomorphism

Let G=(V,E) be any connected finite oriented graph, B its signed vertex-edge incidence over F3. Supply independent link errors e_l in F3: P(e_l=0)=1-p and P(e_l=±1)=p/2, 0<p<2/3. The error syndrome is q=Be, with sum q_v=0. Now consider instead a supplied classical electric Hamiltonian H(e)=J sum_l 1[e_l !=0], conditioned on a static source q. Set x=exp[-J/(kT)]=p/[2(1-p)]. The exact partition sum is

    Z_q(x)=sum_{e:Be=q} x^wt(e).
    P(Be=q)=(1-p)^|E| Z_q(x).
    V(q)/(kT)=-ln(Z_q/Z_0)=-ln(P(Be=q)/P(Be=0)).

The identification uses equal prior link-error costs, a supplied temperature and a Gauss constraint; it is not a derivation of these inputs from a unitary record law. Nevertheless it ties the free energy of charges to the full syndrome probability, including degenerate errors, rather than to the chosen shortest correction chain.

Fourier-transform each divergence constraint using the characters of F3. For spin labels s_v in F3 the factor on edge uv is 1+2x when s_u=s_v and 1-x otherwise. Equivalently (after dividing by 1+2x) the factors are 1 and 1-r, where r=3p/2. Expand each factor as (1-r)+r 1[s_u=s_v]. The selected bonds A have random-cluster measure proportional to r^|A|(1-r)^(|E|-|A|)3^k(A), with k(A) the number of connected components. Summing the character of the total source over the constant label on each component gives zero unless that component's total source is zero mod 3, and otherwise gives 3. Hence

    Z_q/Z_0 = Prob_FK[every component of A has neutral sum of q].

For a +1,-1 pair at a,b, this is C_ab=Prob_FK(a connected b). For three +1 charges a,b,c, neutrality requires all three in the same component: C_abc=Prob_FK(a,b,c connected). Three like charges are globally neutral in this finite group. A nonnegative energy penalty V follows from the probability interpretation. This is not evidence for physical QCD or baryon formation; the gauge group is abelian Z3.

The FKG positive association of random-cluster edge events (q=3>=1, ferromagnetic r) supplies exact nonperturbative bounds. Since the three-way connectivity event is a subset of each pair event and is the intersection of any two pair events covering the three vertices,

    max(V_ab,V_ac,V_bc) <= V_abc <= min(V_ab+V_ac,V_ab+V_bc,V_ac+V_bc).

Neither inequality fixes V_abc to half the sum of the three pair potentials. All 364 native triples obey these inequalities at all four computed noise/temperature settings.

## 2. Low-temperature geometry selects a Steiner tree, not a pair sum

For a pair source, every component of the support of a valid flow must be neutral, so the terminals must lie in one connected component. The minimum possible support is a shortest connecting path: a unique ±1 oriented flow along each path realizes the bound. Thus the leading coefficient of Z_q at x=0 counts shortest paths, and V_ab=J d(a,b)-kT ln N_shortest+O(kT x).

For three +1 charges, the same support argument forces all three into one component. A minimum Steiner tree containing all terminals supplies a unique nonzero ternary flow: the current across a tree edge is the sum of sources on one side, and a minimal tree has no terminal-free dangling branches. Each cut therefore contains one or two of the terminals on either side, so this current is nonzero. Consequently

    minimum weight = min_v [d(v,a)+d(v,b)+d(v,c)] = Steiner distance of the triple.

The last equality holds for three terminals because the branches of a minimal tree meet at one median vertex; conversely three shortest routes through any candidate median give a connected union with at most that many edges. There is exactly one flow per minimum Steiner tree. V_abc=J d_Steiner -kT ln N_Steiner+O(kT x). This proof holds for arbitrary finite connected graphs, not only native geometry.

The executable certificate reconstructs the cubic Heawood incidence graph from {0,1,3} mod 7, its rank-eight ternary cycle space by tree elimination, and the entire 6561-element flow coset for each 91 pair and 364 triple configurations. It verifies every minimum support. On Heawood the pair census (distance, minimal paths): (1,1):21; (2,1):42; (3,3):28. Triple census (Steiner distance, number minimal trees): (2,1):42; (3,1):182; (4,1):84; (4,3):56. The tetrahedron control exhausts all 27 flows per syndrome, and verifies the exact random-cluster equality on all six pairs and four triples at three rational p values by an independent 64-subset bond census (30 exact rational tests). On Heawood, the identities follow algebraically, and the flow enumeration is independent of the random-cluster theorem.

## 3. Dynamical repair bias from local coupled charge/flux moves

A move of a slow negative charge from u to v along the oriented link e changes that link flux by +1; this changes Be by +delta_u-delta_v, the required change from a negative charge at u to one at v. The reverse subtracts 1. Let the local move rate be nu min(1, exp[-(H(e')-H(e))/kT]) (a supplied Metropolis bath, with symmetric attempt frequency nu). Every basis move is a bijection of the two syndrome sectors. If the flux record equilibrates conditionally on the instantaneous charge position, the coarse rates are sums over the corresponding Gibbs weights:

    Z_q R_{q->q'} = nu sum_{e:Be=q} min(x^wt(e), x^wt(e')).
    Z_q R_{q->q'} = Z_q' R_{q'->q}.

So R_forward/R_reverse = exp[-(V(q')-V(q))/kT]. A local repair move displaces a charge and updates its matching record; the apparent attraction is precisely the gradient of the syndrome likelihood. This is conditional time-scale separation, not coherent unitary gravity. In particular a Hamiltonian chosen to have a zero-energy RK state in every sector can share the same stationary conditional probabilities but lack any ground-energy source potential. Energetic physical dynamics still must be specified.

On Heawood, with a positive reference charge at vertex 0 and negative charge moving along every edge not touching 0, the minimal inward/outward rate ratios at p=.05,.2,.4,.6 are 12.6840, 2.74478, 1.20061, 1.000094. Maximum weighted detailed-balance residual is <9e-16. Pair potentials V/(kT) by distance 1,2,3:

    p=.05: 3.637582, 7.272398, 9.812738
    p=.20: 2.077262, 4.094104, 5.103804
    p=.40: .968041, 1.636486, 1.819317
    p=.60: .007870, .008821, .008915

For the full 364 triple set the excess over half the three pair potentials has min/max:

    p=.05: +.001241 / +2.514157
    p=.20: +.016469 / +.889378
    p=.40: -.075423 / -.016852
    p=.60: -.000121 / -.0000389.

The sign flips for every triple between the last two regimes. This directly rules out a single fixed pairwise additive force law for this model. Changing the noise prior alters the emergent free energy without changing incidence geometry.

## 4. Thermodynamic screening and what it does not prove

In the infinite square-lattice classical comparator, the exact critical random-cluster bond parameter is r_c=sqrt(3)/(1+sqrt(3)), and therefore the syndrome likelihood potential changes from the disordered-connectivity regime (exponential decay of distant connection probability, linear asymptotic pair free-energy scale) to the ordered-connectivity regime (nonzero long-distance connection probability, bounded cost) at p_c=(2/3)r_c=1-1/sqrt(3)≈0.42265. This follows from the standard ferromagnetic Potts/random-cluster theorem, not from finite Heawood data. It is an annealed syndrome-likelihood transition, not a fault-tolerance threshold or full gauge Coulomb phase; actual logical maximum-likelihood decoding conditions on a measured syndrome and compares separate homology classes, and statistical random-bond disorder matters. The code family, noise and dynamical assumptions cannot be omitted.

At p=2/3 all ternary link errors are equiprobable and all neutral source syndromes are equiprobable, so V=0 exactly on any connected graph. At p->0 the minimal correction support sets a linear energy scale. The same local flux Hamiltonian interpolates continuously between these limits. There is no inverse-square force calculation here, no isolated photon, no independently derived temperature or non-Abelian charge dynamics. The more meaningful next test is to couple this flux-update process to coherent quantum records and physical clock degrees of freedom without treating the heat bath, the source kinetic term, and the geometry as free external inputs.

Replay: OPENBLAS_NUM_THREADS=1 python force.py > force.json (NumPy). Exact integer support assertions, rational FK controls, and floating-point weighted rate evaluations. No previous data files needed. 
