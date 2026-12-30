# Autonomous finite non-Abelian gauge records, and the cost of a protected orientation reference

Baseline b5620ead and previous physical_discriminators_20261230/records.md. The parallel chord_exchange packet constructs a geometric orientation comparison and autonomous relaxation on supplied spherical graphs; it does not yet derive a dynamical gauge coupling. We use the graph connection, protected carrier, and free-group/three-trace distinctions of the preceding records packet. Here is an exact finite-group autonomous comparator, not derived Yang–Mills or a native physical particle claim.

## 1. A protected finite orientation carrier, and a continuous-time obstruction

The 24 unit Hurwitz quaternions are the binary tetrahedral group 2T, embedded into SU(2) by q=a+b i+c j+d k -> a I-i(b X+c Y+d Z). Encode a logical spin using the [[5,1,3]] perfect quantum code with generators XZZXI, IXZZX, XIXZZ, ZXIXZ, logical X=XXXXX and Z=ZZZZZ. Let the encoding be V, with the standard +Z codeword and its logical-X partner. Then for EVERY g in 2T,

    g^{tensor 5} V = V g.

This is the actual fundamental representation, not merely projective action. For the quaternion unit generators -iX,-iY,-iZ the tensor power phases equal the original phase, because (-i)^5=-i. For g=(I-i(X+Y+Z))/2, which cyclically permutes the axes, substitution into the stabilizer and explicit codewords gives the exact displayed identity; these elements generate the 24 Hurwitz units. All group products and all intertwiners checked using half-integer entries, with zero observed residual. The 16 single-error operators (identity plus 15 one-site Pauli operators) satisfy all 256 Knill–Laflamme products, with zero observed residual. Thus this five-share magnetic reference admits exact single-site-error correction AND exact finite gauge frame transformations.

But interpolation to the full continuous SU(2) group by ordinary one-body controls does not retain protection. Set A(theta)=c I-i s (X+Y+Z)/sqrt(3), c=cos(theta/2), s=sin(theta/2). Expanding all 4^5 physical Pauli words and projecting to the code, the signed counts by weight are: identity at w0; -10 of each logical axis at w3; 15 stabilizers at w4; +6 of each logical axis at w5; all others sum zero. Hence

    V† A(theta)^tensor5 V =
        (c^5+5 c s^4/3) I
        -i (10 c² s³/(3 sqrt(3))+6 s^5/(9 sqrt(3))) (X+Y+Z).

Its success probability in the original code is independent of the input:
    
    p(theta) = 1 - 5 z (4z-3)^2/9, z=sin²(theta/2).

At the halfway point theta=pi/3 of the protected cyclic gate theta=2pi/3, p=4/9: 55.56% leakage. Checked 121 angles, max residual 2.45e-15. More generally every one- or two-spin operator has scalar projection by distance three. A continuous Hamiltonian that acts by a sum of terms of spin support <=2 while preserving this fixed code at all times cannot rotate the protected spin. Nontrivial rotations require higher-support logical terms, a time-dependent code, excursions, or an alternative fault model. This is an explicit finite reference realization of the established Eastin–Knill obstruction, not a new universal no-go theorem. It also forbids assuming that an encoded controlled link gate is protected against corruption of the *control*: one link-label error can choose another valid logical gate, invisible to the spin syndrome.

## 2. A graph need not reveal non-Abelian orientation autonomously

In prior records.md, eight rooted Heawood hexagons freely generated the graph's fundamental group, and a controlled sequence of three Wilson traces detected quaternion handedness invisible to all singles and pairs. Here take the simpler exact two-state spin hopping model H_{ba}=U_ab, H_{ab}=U_ab†, H Hermitian. All link magnitudes are one. Compare opposite quaternion triads g_i=-i sigma_i versus h_i=+i sigma_i. They have identical single and pair normalized traces, but the ordered product g3 g2 g1 has half trace +1 instead of -1.

First place the three holonomies in triangular petals attached to one common root (seven sites). Root-to-petal edges are identities and each inner edge is g_i. Eliminating the two internal vertices of each petal by Schur gives the root self-energy

    (2 z I + g_i + g_i†)/(z²-1)
       = (2z + Tr g_i)/(z²-1) I.

Thus the complete spectrum, every root-return amplitude and every root-local correlation determined by this resolvent depend only on individual traces, not relative internal orientations. This holds for arbitrary SU(2) matrices on these petals, not merely the chosen triads. The petal graph can therefore never operationally distinguish the oriented triple by the unassisted root propagator; topology and readout together matter. Numerically the two spectra agree within 6.67e-16 and all 41 root propagators within 4.93e-15.

Now move to the actual K4 tetrahedral graph with 0 the root, all three radial links identity, the chords 1->2->3->1 carrying g1,g2,g3. Denote the two Hamiltonians by H_+,H_-, using the opposite triads, and let m_j=Tr[(H^j)_{00}]/2. The length-five root walks 0->i->j->k->i->0 (three rotations and both orientations) expose the full ordered triangular chord product. Every walk with at most two chord traversals has equal normalized trace. Thus Delta m_j=0 for j<5, and Delta m_5=12 exactly. At eps=0 the root population nevertheless remains blind: H_-=-S H_+ S, S=diag(1,-1,-1,-1) tensor I, so the return amplitudes are adjoints and their norms identical. A phase-sensitive reference could read the t^5 amplitude term.

There is a simple autonomous escape requiring only one static root onsite energy eps, not a sequential phase tag. With identical eps in both configurations, the length-six difference is Delta m_6=2 eps Delta m_5, since the only additional nontrivial walk inserts the onsite step at root before or after the length-five walk. The root return block is scalar (SU(2) time-reversal quaternionic symmetry and real hopping magnitudes). For an initially unpolarized spin, its return probability is the squared amplitude. Combining the t^1 and t^5 cross term with the t^6 amplitude gives

    P_+(t)-P_-(t) = (eps Delta m_5/90) t^6 + O(t^8)
                  = (2 eps/15) t^6 + O(t^8).

Evenness of the probability in t gives the indicated remainder. Tested onsite eps=0,0.4,1 and t=.1,.07,.04,.02. At eps=1 the scaled contrast at t=.02 is .13327013 versus exact limit 2/15=.13333333. At eps=.4 it is .05330979 versus .05333333. Independently applied 24 local gauge transformations, unpolarized root populations invariant within 2.56e-15. This realizes a time-independent spectral orientation discriminator with a static local readout-energy reference. The K4 chord triangle itself is an additional gauge-invariant face: its trace differs already at length three, and the experiment does not assert that every Wilson loop trace agrees. It distinguishes the three originally compared trace records without supplied moving phase tags. It is not a measurement of a physical spacetime orientation, nor an assertion that all graphs share its coefficient. The energy parameter eps and graph are supplied.

## 3. The fully quantum finite-group connection actually backreacts

Use two vertices with two parallel oriented links 0->1 and group-valued link basis |a,b>, a,b in 2T; a mobile fundamental spin and a stationary fundamental reference at root. Local gauge transformations h_0,h_1 act on link labels as (h_1 a h_0^-1,h_1 b h_0^-1), on mobile spin by the frame at its occupied vertex, and on reference by h_0. A lone fundamental on a closed graph cannot satisfy Gauss: the simultaneous central -I leaves all links unchanged but negates that spin. A pair admits a singlet; this charge-neutral arrangement is essential.

The supplied time-independent Hamiltonian is

    H = j T + J E + K V,
    T = - |1><0| tensor (rho(a)+rho(b)) + adjoint,
    E = sum_links (I - |uniform_G><uniform_G|),
    V = 1 - W,
    W = Re Tr[rho(a)† rho(b)]/2.

T is controlled multiplication with actual quantum links, not a classical probe hopping through one measured configuration. It commutes with Gauss by the endpoint transformation law. E is invariant under both left and right regular action on each link because the uniform group vector is invariant. V is a class function of a^-1 b. All three therefore preserve the full exact physical space, and the group transformation can be replaced on the spin by the protected transversal 2T representation above. The resulting block-local controlled hop is a supplied multi-share coupling. It is neither a demonstrated fault-tolerant whole-lattice circuit nor derivation from nearest-neighbor two-body interactions.

The full model has 24²*2*2²=4608 dimensions. Fix the first link to the identity and leave w=a^-1 b. Residual simultaneous conjugation averages the pair spin representation. Burnside's character formula gives physical dimension per head position

    (1/24) sum_h |C_G(h)| |Tr rho(h)|² = sum_(classes [h]) |chi(h)|² =12.

The two central classes contribute 4 each, the four order-three/order-six classes contribute 1 each and the order-four class contributes zero, so the physical space has exactly 24 dimensions. The explicit embedding back to the full 4608-dimensional basis averages over the first link label and gauge-rotates the spin when it is at vertex 1. All 48 local gauge checks have residual <2.82e-15; Hamiltonian closure residual <6.37e-15; full sparse commutators with tested gauge generators vanish exactly. The compressed electric–matter commutator has Frobenius norm 2sqrt(2), which shows that the electric fluctuations and head transport are not simply independent.

Prepare the invariant flat-holonomy state and a root singlet. Compare identical electric and magnetic couplings J=.7,K=.9 with j=0 or 1. The initial energy is 1.34166667 in each case. At time 3, the mean Wilson observable is .67758084 without mobile hopping and .76895950 with mobile hopping, a difference .09137866 with conserved total energy. At time 1 the mobile position probability is .82345824. This is actual reciprocal quantum dynamics with noncommuting link updates, not merely a passive background transport measurement. It does not demonstrate confinement in 3D, a continuum SU(2) gauge theory, spontaneous generation of the Hamiltonian, or a native time schedule.

## Sources and replay notes

- Perfect five-qubit code: Laflamme et al., https://doi.org/10.1103/PhysRevLett.77.198 ; cyclic Clifford transversality is discussed in https://arxiv.org/abs/1805.08227.
- Eastin and Knill, https://arxiv.org/abs/0811.4262 ; covariant correction bounds: Faist et al., https://arxiv.org/abs/1902.07714.
- Group-element lattice gauge Hilbert spaces and exact local Gauss law: Zohar and Burrello, https://arxiv.org/abs/1409.3085 ; local nonlocal-observable measurement schemes: https://arxiv.org/abs/1911.11156.
- The project-specific calculations here are the exact spin-lift convention, interpolation leakage, articulation blindness versus autonomous K4 orientation response, and concrete finite reciprocal test. The background lattice gauge construction and five-qubit code are established.
- Execute OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gauge.py. All assertions passed, frozen gauge.json is actual output. No full repo CI or hardware test. The prescribed interactions and finite gauge group are candidate mechanisms, not a claim of the real electromagnetic field or an autonomous derivation of physical gravity.


## 4. Recursive protected frames amplify the continuous interpolation obstruction

Concatenate this code to level L: 5^L physical qubits, exact distance 3^L, and U^{tensor 5^L} V_L = V_L U for every U in 2T, by induction on the single-block intertwiner. For a uniform cyclic-axis rotation, write its compressed matrix as a I - i b(X+Y+Z) with real coefficients. Its next-level compression is exactly

    a' = a^5 + 15 a b^4,
    b' = 10 a² b³ + 6 b^5.

This follows directly from the signed Pauli enumerator, and is homogeneous of degree five. If r=b/a for a normalized intermediate block, the ratio is r'=(10r³+6r^5)/(1+15r^4). Positive fixed points in [0,1] are 0,1/3,1; the middle corresponds exactly to the halfway physical rotation theta=pi/3, and separates flows toward 0 and 1. At that point the normalized output has the same ratio and each normalized block projection succeeds with probability 4/9. Homogeneity yields the exact full success probability

    p_L(pi/3) = (4/9)^((5^L-1)/4).

At L=2 (25 physical qubits, distance 9), survival is .00770735; L=3 (125 qubits, distance 27) is about 1.21e-11, despite exact endpoint covariance and greater error protection. For any fixed interior theta between 0 and 2pi/3, p_L <= p_1^(5^(L-1)), so success vanishes exponentially with physical qubit number. The verifier directly tests all 24 normalized recursive block steps through L=6, including the midpoint formula; it uses logarithmic probabilities to avoid underflow and does not construct 15,625-qubit vectors. The recursive distance follows from the standard concatenated lower bound and substitution of a weight-three logical representative. This separates finite group covariance from a fault-protected continuous orientation dynamics at arbitrarily high code distance. It does not preclude introducing weight-three or higher native interactions, code deformation, measurement-assisted recovery, or an admitted approximation.
