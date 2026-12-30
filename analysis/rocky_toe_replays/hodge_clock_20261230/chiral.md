# A local weak-doublet mirror atom with an exact full-Fock gap, and a protected gauge-covariant reduced network

**Intake and scope.** The preceding marked-record/chiral packet established net S³ winding index binomial(2I+2,3) and a neutral six-crossing-mode pump. The newest parallel winner_exchange packet (2443697) addresses partner generation, source stresses and phase coupling, rather than microscopic fermion mirror interactions. We now undo the crossing-only reduction in one important direction: the complete spin and weak components of all six weak doublets in the proposed E6 27 branching. This builds a genuinely local invariant interacting onsite atom rather than a selected-mode projector. It does NOT supply the remaining weak singlet sector, a full chiral representation boundary, or 3D mirror decoupling.

## 1. A complete local quartic for the four chiral weak doublets

Let Q_a,u denote the creation operator of one color a∈{1,2,3} and a combined spin/weak index u∈{0,1,2,3}; let L_z be the fourth (negative-hypercharge) weak doublet. There are 16 independent CAR modes, with integer 6Y equal to 1 for Q and −3 for L. Let ε=[[0,1],[-1,0]] and M=ε_spin⊗ε_weak. The tensor

    T_uv wz=(M_uv M_wz + M_uw M_vz + M_vw M_uz)/3

is symmetric in the three colored internal indices (in fact the four), and invariant under the separate spin and weak SU(2) groups, as every M is an invariant bilinear tensor. Form

    A† = Σ_(u,v,w,z) T_uv wz Q_1,u† Q_2,v† Q_3,w† L_z†,
    H4 = −g4 (A†+A).

The antisymmetry of the CAR operators together with this symmetric tensor gives the fully antisymmetric color determinant when the three colors are transformed simultaneously. Thus A† is a color singlet, a spin singlet, a weak SU(2) singlet, hypercharge neutral, and even. Fermion number is deliberately not conserved. This is the onsite version of the familiar gauge-invariant QQQL channel, supplied as a local interaction, not derived from an instanton amplitude. The full Hamiltonian is not a Lorentz-invariant continuum action.

The normalized spin-isospin singlet u0=vec(ε)/sqrt(2) obeys u0^T M u0=1. Contracting all four tensor indices with u0 gives exactly one. Consequently its projection onto the four continuum crossing spinors gives precisely the preceding QQQL pump coefficient, before spatial-normalization effects.

Only 36 tensor entries are nonzero. We constructed all 65,536 Fock states and the full sparse matrix H4/g4, with 294,912 nonzero entries. Its graph partitions into 7,825 components, maximum size 214. The full numerical lowest two energies are

    E0/g4 = −5.8878405775519
    E1/g4 = −4.949619267265367
    gap/g4 = .938221310286533.

This is not merely a projection. It includes every occupation of all sixteen chiral weak-doublet modes at one cell.

### Exact integer gap certificate, without reliance on eigensolver tolerances

The matrix K=3 H4/g4 is integer and symmetric. For each connected component obtain an approximate orthogonal eigenbasis V numerically solely to propose an integer matrix Q=round(2^20 V). Independently compute two exact integer congruences,

    S1 = Q^T (K+15 I) Q,
    S2 = Q^T (5K+87 I) Q.

At every component both S1 and S2 are strictly diagonally dominant in absolute values: |S_ii|>Σ_(j≠i)|S_ij|. Interpolate off-diagonals from zero to their actual values; nonsingularity follows throughout by strict diagonal dominance. Therefore each S has exactly the inertia of its diagonal. Also Q must be invertible since S is nonsingular, and Sylvester's law of inertia identifies S's inertia with the original shifted matrix. Integer arithmetic bounds are explicitly checked at each multiply and absolute row sum, with maximal intermediate bound 4.12515e16, safely below signed-int64 overflow. There is no floating-point assumption in the final sign test.

The aggregate number of negative pivots is exactly one for both matrices. The minimal exact dominance margins are respectively 166150583746 and 1446769988638, so strictness is verified. It follows that exactly one eigenvalue of H4/g4 lies below −5.8, exactly one below −5, and no eigenvalue equals either threshold:

    ground unique, exact gap > .8 g4 for g4>0.

The lowest-energy component consists exclusively of even hypercharge-zero states. Since unique, its ground is invariant under the connected semisimple color, spin and weak transformations; a one-dimensional representation of each such group is trivial. The ground is also hypercharge zero, explicitly checked. Replacing all c_i by −c_i† under the unitary product of all sixteen Majorana operators exchanges A and A† (four reversed factors have even sign), hence the invariant unique ground has particle-hole occupancy one half on every mode. The numerical occupancy residual is below 7e−16.

The local atom breaks common fermion number by four, but does not supply all other weak singlets of E6, their chiral propagation or their interactions. In particular the weak-doublet subset alone cannot be assumed to cancel every anomaly of the complete 27. There is no conflict between a finite onsite singlet and continuum anomaly constraints.

## 2. Complete the exotic weak doublet pair analytically

For positive- and negative-hypercharge extra doublets, use the neutral spin/weak invariant pairing B†=Σ_(u,v) M_uv H+_u† H−_v†. Since M is an orthogonal symmetric 4×4 matrix, change basis on one species to obtain four independent pairing pairs. On each two-mode Fock space H2=−g2(B†+B) has energies −g2,0,0,+g2. Thus its full eight-mode ground is unique, neutral, spin/weak invariant and separated by gap g2. This can be ordinary vectorlike mass pairing, not symmetric mass generation of a chiral species.

The complete six-doublet atom of 24 fermionic modes has the tensor-product spectrum of the interacting 16-mode H4 and the independent 8-mode H2, since even sectors commute. It has a unique gauge singlet ground with **rigorous** gap at least min(.8g4,g2), and at g4=g2=1 the actual numerical gap .9382213103. No 2^24 dense diagonalization is needed because these are exactly independent factors.

## 3. A bounded-degree interacting finite quantum gauge network with a volume-independent gap

Place the complete atom on each vertex x of any bounded-degree graph, with ground projector P_x and Q_x=I−P_x; shift local energy to zero. Add a finite group quantum link with basis indexed by G and electric Hamiltonian J(I−|uniform_G><uniform_G|) on each edge. G can be a product of a finite hypercharge subgroup and the project's protected 2T weak frame (color can also be included using its representation, or retained globally for this comparator). Uniform group vectors are invariant under both left and right actions, and onsite atoms transform in singlets. Hence the product ground is exactly Gauss-invariant and unique. Let Δ0=min(.8g4,g2). The supplied onsite H0 satisfies

    H0 ≥ Δ0 Σ_x Q_x + J Σ_e Q_electric.

Now introduce actual gauge-covariant matter hopping T_xy, controlled by the quantum link representation on each of the 24 matter components. For a fixed link label the Hermitian two-cell quadratic hopping matrix is an off-diagonal unitary block; after second quantization its norm is at most 24|t| (one positiver-energy eigenvalue per component and a paired negative one). The same norm holds with quantum link labels. Exact endpoint gauge covariance is the usual link transformation rule. Instead of adding unmodified hopping, add its locally excited projection

    Q_xy=I−P_x P_y,
    T'_xy=Q_xy T_xy Q_xy.

This is still gauge invariant and spatially supported on exactly the edge and its two cells. The elementary projector is supplied and many-body. Since |T'_xy|≤24|t|Q_xy in quadratic-form sense and Q_xy≤Q_x+Q_y, the full H=H0+Σ T'_xy on maximum degree d obeys

    H ≥ (Δ0−24d|t|) Σ_x Q_x + J Σ_e Q_electric.

The same product ground remains exact, and every orthogonal state has energy bounded below by min(Δ0−24d|t|,J), uniformly in graph volume. Restricting to the physical Gauss sector cannot reduce this gap. At g4=g2=1, J=.9, t=.001 and d=6, the rigorous bound is .656; at d=12 it is .512. This is a real quantum-link Hamiltonian, albeit no huge interacting lattice diagonalization is claimed.

The hopping is nontrivial on excited sectors, not a zero operator: at identity link and for one component, normalized c†|g> at one cell and |g> at the other has a corresponding transfer matrix-element magnitude |t|<g|cc†|g>=|t|/2, because the ground half-occupancy was established. The projections leave these one-excitation states untouched. A single colored charge is not itself a physical closed-graph state; physical charged excitations must be joined to conjugate charges via link flux, so this local matrix element alone is not a physical dispersion. Finite protected spin controls from the previous packet can represent the local 2T transformations, but the physical gate synthesis and fault tolerance of this entire many-body network remain open.

Crucial limitation: projecting Q_xy explicitly removes vacuum pair creation. This is an exactly gapped *reduced excited-sector transport model*, not a dynamical chiral vacuum-polarization model and not a derivation of the supplied projectors. If one instead adds bare hopping, a conservative finite-volume Weyl estimate gives gap ≥ min(Δ0,J)−48 M_edges |t| when positive; this bound is not uniform in volume. Passing from the projected network to an ordinary interacting chiral slab requires substantially more.

## 4. Quantify a new obstacle to using one winding-mode pump as a bulk mirror gap

Consider the free slab mirror orbital with uniform tangential volume V (site count), normal decay r^z, and f(z)=r^z/sqrt(Σ_z r^(2z)). The amplitude of a single normalized crossing mode at boundary (x,0) is f(0)/sqrt(V), times its normalized internal singlet. If the onsite quartic interaction of section 1 is applied to every site of the mirror wall, its exact coefficient on the four **isolated** crossing modes is

    g4,projected = g4 V (f(0)/sqrt(V))^4 = g4 f(0)^4/V.

The analogous pair coefficient is g2 f(0)^2, independent of V. More generally for nonuniform mirror spatial modes of shared profile, quartic coefficient is bounded by g4 times the inverse participation ratio Σ_x |f_x|^4. Reversing the normal profile places a physical-mode amplitude at the mirror boundary smaller by r^(L−1), so any mixed local matrix element with k of its four fields on the opposite-wall orbitals is suppressed relative to the all-mirror matrix element by r^(k(L−1)) in this supplied envelope model. These are direct projection coefficients, not bounds on all components of an interacting effective Hamiltonian. Independent orthogonal physical/internal modes can carry the opposed chiral branch.

For r=.5 and L=32, the one-remote coefficient is down by 4.657e−10 and the four-remote coefficient by 4.702e−38. Yet the desired isolated quartic itself falls from .0140625 g4 at V=40 to .000171494 g4 at V=3280. Increasing slab thickness can suppress the unwanted physical-wall overlap, but it cannot repair the tangential inverse-volume loss of a single crossing-mode interaction. This is the reason the prior finite crossing gap cannot be interpreted as a thermodynamic mirror mass at fixed local strength. The full onsite atom supplies a contrasting finite density of interactions with volume-independent atomic gap. Whether its ordinary hopping interpolation yields the desired single chiral surface without node relocation must still be tested. This gives a precise numerical and analytical discriminator for the next full slab calculation.

## Sources and replay

- D. M. Grabowska and D. B. Kaplan, [A nonperturbative regulator for chiral gauge theories](https://arxiv.org/abs/1511.03649).
- [Symmetric mass generation for domain-wall fermions](https://arxiv.org/abs/2608.29963), actual domain-wall numerical precedent in two Euclidean dimensions.
- M. Golterman and Y. Shamir, [Constraints on the symmetric mass generation paradigm for lattice chiral gauge theories](https://arxiv.org/abs/2505.20436); elementary and composite interpolants must both be tested.
- D. Yarotsky, [Ground states in relatively bounded quantum perturbations of classical lattice systems](https://arxiv.org/abs/math-ph/0412040), established weak product-phase stability context; we used a direct bound for the supplied projected network rather than invoke it for an unproven ordinary slab.
- [Electroweak vacuum angle and explicit QQQL operators](https://arxiv.org/abs/1507.00654).

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Full script executed successfully. Integer dominance and symmetry assertions passed. No complete chiral slab simulation, all-mode gauge anomaly elimination, thermodynamic unprojected hopping theorem or hardware/CI is claimed.

