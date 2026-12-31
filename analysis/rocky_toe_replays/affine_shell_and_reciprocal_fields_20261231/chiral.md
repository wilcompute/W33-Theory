# Three-dimensional neutral composite fermions: CAR statistics, recovery-mediated repulsion and a repulsive bound band

The preceding full-five-flavor strong-electric chain found two neutral particle-hole triple transport channels at third order. Here isolate one species of those odd composites on a three-dimensional cubic lattice, calculate microscopic exchange signs and derive its leading two-composite interactions. Results are constructive but deliberately restricted: the neutral backgrounds and three active particle/hole channels are frozen, and the actual generated H4 diagonal is retained. The full conversion-active five-charge chiral mirror is not replaced by this comparator.

## 1. Exact odd composite algebra and a three-dimensional bare band gap

Use the two previously selected mode patterns: signed charges (-9,+8,+1) and (+8,-7,-1), with background even neutral Fock occupations B=116 and 202, respectively. The corresponding excited occupations C=357 and410 are odd and neutral. At every site the active modes can be understood as two particles and one hole relative to B. Define F_x† as the ordered product of the three physical creation/removal operators taking B to C (choose a phase so the local matrix element is +1). It is odd in physical CAR. On the two-state neutral subspace, F_x†|B>=|C>, F_x|C>=|B>, their squared operators vanish, and their onsite anticommutator is identity. On distinct sites, each of the nine interchanges of constituent fermionic operators contributes a minus sign, giving exact anticommutation. The composite product Hilbert space, with the even local backgrounds, is therefore a canonical spinless fermion Fock space for this selected internal state. This algebra proves its exchange sign without assuming a statistical rule for composite particles. It is a selected single internal state, not the full spinor multiplet.

In the underlying gauge comparator, retain only these three modes' particle or hole excitations and their number-conserving physical hopping, with all other occupations held fixed. Keep the full generated H4 **diagonal** D(local occupation), but freeze conversion and other offdiagonal interactions. Fix total number M of excitations of each active kind, with M=1 or2 here. A site with a proper nonempty subset S of the three active excitations has nonzero integer charge q(S); only B or C is neutral. The zero-electric-field manifold consists precisely of distinct-site composites. This inference remains true for a cubic lattice with electric loops: all link fields zero implies every site charge zero. Nonzero circulating electric fields are part of the gapped complement; no magnetic term is included.

A useful volume-independent bare separation estimate includes actual diagonal detunings. Define for a partial subset S

 d(S)=D(B xor S)-D(B)-(|S|/3)[D(C)-D(B)], Cneg=max(0,-min_S d(S)).

The linear |S| term cancels in every fixed-excitation-number state. Every defective site is charged, so its number is at most sum_x Q_x². On a cubic lattice the exact discrete Gauss law and Cauchy inequality give sum_x Q_x² <= 2z sum_links E², z=6. Therefore, relative to the zero-electric composite energy,

 Hbare-E_composite >= (kappa-12 Cneg) sum_links E².

Since nonzero integer E fields have sum E²>=1, this provides a bare complement gap lower bound independent of lattice volume (given the numerical diagonal input, not an interval-certified rational detuning). The computed Cneg is approximately 1/24 and1/96 for the two channels, so at kappa=10 the gap lower estimates are 9.5 and9.875. The gauge-shifted single-particle hopping has norm at most z|t| in the one-excitation sector; the fixed-3M active excitations therefore give total hopping norm <=18M|t| independent of volume. For M=2,t=.1 the sufficient min-max separation 2||V||<=7.2 is below both bare gaps. Thus for these fixed excitation counts the composite spectral band is isolated uniformly in system size in the supplied pure-hopping diagonal comparator. This is not a finite-density proof or stability against restoring full local conversion.

## 2. Actual microscopic hopping signs and 3D dispersion

For a composite moving across an edge only all three elementary charge transfers return to the locally neutral occupancy; no proper subset is neutral. The denominators include both recovery field energy and actual onsite diagonal detuning:

 Delta(S)=kappa q(S)^2 + d(S)+d(S^c).

Complete third-order direct transfer is

 J=t³ sum_(six histories) [Delta({pi1}) Delta({pi1,pi2})]^-1

in magnitude. The three distinct charge-transfer bilinears commute, so each chronological order has the same microscopic sign. The verifier computes that sign from actual CAR operations including the reversed particle-hole hopping, not by treating the composite as an abstract particle. For both channels crossing the two sites in the chosen ordering gives the same intrinsic sign -1 for the product of the three bilinears, hence the original -t elementary hopping signs produce +J composite hopping. On the bipartite cubic lattice a local staggered phase maps +J to -J. In the full many-site ordering there is additionally exactly the canonical sign of an odd intersite composite hop.

On a periodic 4×4×4 cubic lattice, place another composite at random spectator sites, and check the full physical occupation bitstring and sign for each of the six chronological histories of 200 random edges per channel (2400 checks total). Every microscopic sign equals the intrinsic link sign times the canonical projected fermionic hopping sign. This explicitly includes long edges in the chosen site ordering and periodic boundary edges. Further, two composites exchanged around one square via four effective hops yield a closed occupation configuration with accumulated sign -1. The same closed path has an even number of intrinsic negative hopping signs, so that sign is exchange statistics, not a staggered hopping gauge choice.

The resulting leading one-species cubic dispersion is

 E(k)=E_shift-2J(cos k_x+cos k_y+cos k_z).

It is reciprocal, not a Weyl cone. The simple scalar single-orbital Bloch eigenvector has zero Berry curvature, and duplicating the same hopping for a putative spin/Kramers doublet supplies no momentum-dependent spinor texture. The earlier odd neutral composite therefore cannot be identified with a chiral Weyl species from statistics or a cosine dispersion alone. It is also gauge neutral, so it does not by itself reproduce charged anomaly transfer in the full five-charge multiplet. Both charged walls and gauge spectral response are separate requirements.

## 3. Leading two-composite interaction is a recovery-mediated repulsion

The same electric virtual hopping that produces third-order motion gives a larger second-order diagonal effect. On a bond with B/B or C/C endpoints the active occupations of every constituent mode are identical, so all physical hops are Pauli blocked. On a B/C or C/B bond exactly three elementary transfers can virtually occur; their second-order return energy is -t² S2 with

 S2=sum_i 1/Delta({i}).

After projecting onto the odd composite subspace, the complete second-order bond contribution is

 -t² S2 [n_x+n_y-2 n_x n_y].

On a regular lattice the first part is a chemical shift, scalar at fixed M. The interaction is therefore an exact positive nearest-neighbor repulsion W=2t² S2. Third order only transfers one complete composite across an unlike bond, giving the same J from the three-hop path sum. On a triangle-free lattice there are no three-hop electric closed loops. The effective leading model after subtracting the scalar chemical shift is

 H_eff = -J sum_<xy> (F_x† F_y+h.c.) + W sum_<xy> n_x n_y + higher orders.

This is a repulsion generated by recovery energy and Pauli blocking, not an independently added phenomenological force. At kappa=10,t=.1 the actual diagonal-dressed parameters are

 (-9,+8,+1): J=5.64990350407e-7, W=.00206220751965, W/J=3649.98715;
 (+8,-7,-1): J=7.24780237525e-7, W=.00206583427113, W/J=2850.29056.

Thus adjacent composites cannot gain the virtual energy available to separated ones. W dominates J by thousands at these parameters. The same original normal transfer rule generates coherent motion and repulsion, at different perturbative orders. This is a scoped model of the user's forces-as-recovery idea, not a derivation of the Standard Model gauge forces.

## 4. Two composites in actual 3D leading effective dynamics

On the 64-site periodic cubic lattice the identical two-species-selected composite Hilbert space has dimension 2016. Construct the full fermionic hopping matrix with exact signs and the nearest-neighbor adjacency penalty. In units J, its free two-fermion ground is -10, independently calculated by filling the lowest two distinct one-body momenta. At W/J=0 the adjacent-pair probability in the computed ground is .03125. At W/J=1 it falls to .0250806; at W/J=10 to .00649234. At W/J=2850.29 it is 2.5385e-7, and at W/J=3649.99 it is 1.5498e-7. Their ground energies approach -9.7409J and -9.74075J respectively, above the free value as required by positivity. This is not an attractive paired ground state. All eigensolver residuals are below 1e-7 in J units.

There is nevertheless an isolated high-energy **repulsively bound pair** band in this finite two-composite comparator. Adjacent unordered pairs correspond to cubic lattice edges, giving 192 states. The two-particle hopping norm is <=12J. By min-max, for W>24J the 192 high levels near W are separated from the remaining scattering levels by a gap at least W-24J. The numerical high eigenvectors have adjacent-contact probabilities at least .9999975 for the physical two parameter points, illustrating repulsive binding in an isolated band, not an energetically preferred bound ground state. Repulsively bound pairs are a known lattice mechanism (https://doi.org/10.1038/nature04918); the new contribution here is that repulsion and hopping arise from the same explicit gauge recovery exchanges of the neutral composite.

Cubic triangle-freeness implies P_adj H_hop P_adj=0: a single hop from an adjacent pair either is blocked or separates the pair. Pair motion within the high band thus starts in second order in J/W. The 192×192 positive matrix P_adj H_hop Q H_hop P_adj in units J² has spectrum from zero to20 (numerical). The leading high-band effective operator in J units is W/J + (J/W) times this matrix, providing a pair bandwidth of approximately 20 J²/W in the leading model. The computed high eigenvalues agree with nearby second-order eigenvalues; because repeated eigenvalues are possible, the code compares to the closest predicted spectral value rather than inferring multiplicities from an iterative eigensolver. This high band has constrained internal motion, but note that J²/W is of order t⁴/kappa³, the same order as omitted microscopic fourth-order terms. Therefore quantitative high-pair hopping is only a prediction of the leading composite model; the large repulsive separation itself is the better-controlled small-t feature. No extrapolation to many-particle lifetime or a physical bound-state mass is warranted.

## 5. Verification and scope

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Standalone full physical endpoint H4 reconstruction; exact microscopic signs for 2400 link histories, one closed exchange, two diagonal-dressed coefficient and gap controls, five low-spectrum controls and two high-band controls on the 2016-dimensional 3D lattice. Primary references include https://arxiv.org/abs/1105.0675 for SW, https://arxiv.org/abs/hep-lat/0211018 for strong-coupling lattice composite context, https://doi.org/10.1038/nature04918 for repulsively bound pairs. The prior all-flavor effective chain and isolated odd composite provided the project baseline; here the exact many-site composite CAR, 3D exchange, induced Pauli-blocking interaction and two-composite spectrum are additional results. The freezing of active mode occupations, local conversion and spectator backgrounds is supplied. The actual five-charge Weyl interface, spinor momentum geometry, neutral/charged mixing, mirror relocation and anomaly inflow remain open.
