# Affine contact gate: site-tagged charge retention, recursive protected non-Clifford control, and force mediation

## Research connection

The Jan01i exchange/exchange_syndrome certificates showed an exact two-body support obstruction to the original three-pulse fermionic partial SWAP's unknown-time daughter-sector continuation, even allowing an arbitrary syndrome-only tangent. They also demonstrated an alternative charged-reservoir model in which orbital-scalar transfer commutes with the entire collision, but independently site-tagged transfer does not. Here we avoid the obstructed partial SWAP architecture rather than weakening the error model. An elementary local contact interaction implements a different entangling gate through affine incidence, and commutes with every site-tagged charge transfer. Generalizing beyond the ternary geometry leads to a recursively protected genuinely non-Clifford gate.

The affine fermion code is from the preceding repo work (Jan01d affine E8 memory; Jan01i charge-retaining collision). The three-qutrit secret-sharing code and general threshold coding precedent are [Cleve, Gottesman and Lo, quant-ph/9901025](https://arxiv.org/abs/quant-ph/9901025). Body-order costs of error-transparent gates are discussed by [Vy, Wang and Jacobs, arXiv:1210.8007](https://arxiv.org/abs/1210.8007). For native fermionic loss-protected computation see [Schuckert et al., arXiv:2411.08955](https://arxiv.org/abs/2411.08955). The contact/recursion/force identities below are specific to the present construction.

## 1. Positive two-body interaction directly reads affine direction

Let q be an odd prime, and put q² fermionic modes at the points of the affine plane over F_q. There are q+1 parallel direction classes, each consisting of q disjoint affine lines, each with q points. For each direction d, the normalized logical state is the signed uniform sum of its q line determinants, each having q particles. The sign is the ordinary CAR ordering sign; disjoint determinant support makes the q+1 logical basis states orthogonal.

Two adjacent copies A,B have a local contact Hamiltonian

    H = J Q,    Q = Σ_p N_(A,p) N_(B,p),   J>0.

For the retained-reservoir model below, each N is the *total* occupancy of active and reservoir colors at that physical site/flavor, otherwise the ordinary fermion occupation. In the reachable code each such total occupancy is either zero or one. The product is two-body in matter modes. On an occupied line-pair determinant Q is the intersection size:

* Equal directions: Q=0 or q.
* Unequal directions: Q=1.

At T=2pi/(qJ), every determinant in a fixed logical direction pair therefore acquires exactly the same phase. The induced logical unitary is

    U_- |d,e> = exp[-2pi i [d!=e]/q] |d,e>.

The inverse U_+ can be obtained with positive dwell (q−1)T. The gate returns exactly to the code even though intermediate times can create relative phases among the same-direction line-pair determinants. No orbital splitter, fourth-order density hold, engineered syndrome projector or externally supplied logical gate is needed. It is a time-independent, continuous local Hamiltonian; readout uses a calibrated dwell. It can be repeated at integer stroboscopic times, with no timed switching within one gate. The operation is not the previous partial SWAP and does not enact full arbitrary control by itself.

The code's mean energy is identical in all logical directions, P Q P=I, because every point is occupied with probability 1/q in a direction state. Its second moment differs: P Q² P=q P_eq+P_neq, where P_eq projects onto equal logical directions. Thus the variance is q−1 for equal directions and zero for unequal directions. In a putative spatially dependent coefficient J(r), the mean force −J'(r)Q on the code is likewise proportional to the identity, yet its fluctuations differ with logical geometry. The special revival extracts precisely the distribution of microscopic contact interactions into coherent logical phase. Mean force alone would miss it.

## 2. True charge-retaining local site-tagged transfers commute exactly

For every site/flavor p,s supply an independent reservoir mode r_(s,p), initially empty, of the same charge as the active mode c_(s,p). Define

    F_(s,p) = r_(s,p)† c_(s,p),
    N_(s,p) = c_(s,p)† c_(s,p) + r_(s,p)† r_(s,p).

All F_(s,p) commute with all N_(t,k). In particular each transfer conserves the physical charge *at its site and flavor*, not merely total charge modulo three; it leaves any Gauss-fixed electric link unchanged. It follows directly that every site-resolved transfer commutes with the entire Hamiltonian H, independently of its occurrence time. Arbitrary products of these transfers also commute with H. This is a direct operator identity on the enlarged Fock space (not a postselected trajectory or quantum-clock approximation). Reservoir modes may retain distinct site and flavor records, unlike the previous orbital-scalar leakage model.

At the stroboscopic endpoint, tracing the reservoir converts such a transfer into ordinary active-mode loss, with site/flavor records orthogonal. Therefore the existing single-active-loss decoder can operate on the final logical state without knowing when the loss occurred. More generally any error family correctable at rest remains correctable after arbitrary such transfers during this gate. Noncommuting faults such as active-plus-reservoir charge escape, arbitrary phase noise, or a faulty decoder are not covered.

This is a physical charge-retaining loss model: the charged particle is genuinely removed from the active memory, but it remains in a participating co-located reservoir that continues to contribute to the density interaction until the end. If it escapes that interaction entirely, the commutation claim fails. The reservoir is a supplied resource, not a derivation of all environment dynamics. There is no need to access its recorded site label during decoding; active occupation count identifies how many losses occurred in each block.

## 3. Exact one-loss correction and matching two-loss obstruction

For q>=3, removing any one occupied point from a line leaves at least two points, hence uniquely identifies the original line and the missing point. The loss images of every pair (logical direction, loss mode) are therefore distinct determinants, up to CAR signs. Their squared norms are 1/q. Consequently the exact one-loss KL matrix is I/q. This proves correctability of an arbitrary single active-mode loss in each block. Since the gate commutes with losses at both sites, it also corrects any two independently timed site-tagged losses if one occurs in each block, including on entangled inputs.

Conversely two specified distinct lost points determine an affine direction. Their loss probability is 1/q when that is the encoded direction and zero for other directions. This makes the two-loss Gram on the selected logical space a non-scalar rank-one projector divided by q. Arbitrary two losses in the same base block cannot be corrected on active modes alone. This is an exact matching obstruction, not a decoder-specific failure rate.

## 4. Genuine non-Clifford entanglement for prime q>=5

Choose q of the q+1 direction basis states, label them by F_q. The comparator phase is entangling: its 2x2 phase rectangle for two distinct labels has nontrivial ratio exp(±4pi i/q), so cannot factor into single-register phases.

For an odd-prime qudit the conjugate of a Pauli X under a Clifford must be a Pauli. For U_+, the additional diagonal exponent in its conjugation of X on register A is the discrete derivative of [d!=e] as d increments by one. Along d−e∈F_q its values are +1 at zero, −1 at minus one, and zero at all remaining positions. A Pauli phase must be affine-linear in d−e. This derivative is affine for q=3 (the comparator is a quadratic phase), but not for any prime q>=5 because there are at least three distinct zero positions and at least two nonzero positions. Thus q=5 is the smallest prime in this family giving an intrinsically non-Clifford two-qudit entangling density gate. Full universality is not asserted without the other required logical controls.

## 5. Recursively protected gate and exact loss-distance hierarchy

For each selected q-direction block encode an outer q-level logical state using q share registers:

    |j_L> = q^(-1/2) Σ_a tensor_(t∈F_q) |a+t j>_t.

For a single erased share, its value runs uniformly over F_q as a varies. The complement of at least two distinct shares determines (a,j), so the single-share reduction is maximally mixed and cross-reduced logical states vanish. This verifies one arbitrary share erasure exactly. For q>3 this is **not** a 2-of-q quantum threshold scheme: two erased shares determine the classical logical label and suppress quantum coherence. Only the one-erasure property is asserted.

For two such outer codewords, compare corresponding child labels with the physical affine comparator. If their parent labels coincide, there are either zero or q equal child pairs. If their parent labels differ, there is exactly one equal child pair. Thus the sum of child inequality exponents modulo q is zero for the equal logical pair and −1 for the unequal pair. Transversal U_+ on the children induces U_- on the parents, and vice versa. Alternating sign by recursion depth (using the two positive dwell times) implements a fixed desired logical comparator at every level. The gate remains genuinely non-Clifford for prime q>=5. No extra inter-child gate is required: all contact edges at a depth are disjoint physical block pairs.

Recursively group q child codes and correct independently. A child with more losses than its guarantee can be discarded as a flagged erasure, based on the active particle count; one flagged child erasure is correctable at the next level. Induction yields the guarantee at outer depth ell:

    physical particles per logical register = q^(ell+1),
    physical active modes = q^(ell+2),
    largest guaranteed correctable loss count = 2^(ell+1)−1.

There is a matching weight-2^(ell+1) malignant loss pattern, not just a guarantee. At base level, two specified losses in a line direction labeled zero induce Gram P_0/q. At each outer level, embed a malignant pattern in two distinct child shares (same selected logical direction zero). The projection onto both zero child labels forces a=j=0, so the parent's Gram is again proportional to P_0 with coefficient equal to the product of the two child coefficients divided by q. Thus at depth ell the exact Gram is P_0/q^(2^(ell+1)−1). It is non-scalar. This proof is for active-only decoding and the stipulated loss model, not arbitrary Pauli distance.

For independently lost particles of probability p and ideal recursive flagged recovery, the effective decoder failure map per level is f_q(p)=1−(1−p)^q−qp(1−p)^(q−1). The nontrivial threshold for this particular ideal recursion is its interior fixed point. The code does not correct all larger loss patterns, but many such patterns remain correctable when distributed among children. Correlated losses and imperfect recovery are not captured by the independent threshold. The loss count flag is assumed available.

## 6. Deriving the gate from a closed physical force response

The direct contact interaction need not be independently supplied. Place one neutral harmonic oscillator per physical flavor on a neighboring block pair. Let S_p=N_(A,p)+N_(B,p) include retained reservoir occupations, and use the static Hamiltonian

    H_p = Ω a_p† a_p + g(a_p+a_p†) S_p.

Every fermionic occupation term is linear (one-body density coupling to an oscillator), not a direct two-body contact. For a fixed occupation S, the Hamiltonian is a displaced harmonic oscillator. Completing the square gives, after a complete period T=2pi/Ω,

    exp(-iH_p T) = exp[i 2pi (g/Ω)^2 S^2] I_oscillator.

This identity holds for *any* initial oscillator state, not only its ground state, because a full harmonic period exactly returns the oscillator. The quadratic phase is generated by the reversible force response (the static Hamiltonian is bounded below in the finite fermionic occupation system).

On the code and its retained-reservoir sectors, the individual total occupancies are 0 or1, so

    Σ_p S_p² = 2q+2Q.

Taking (g/Ω)^2=1/(2q) generates U_+ exactly after one oscillator period, with global phase exp(i2pi)=1. The positive coupling-square (q−1)/(2q) generates U_-; equivalently repeat the first period q−1 times. Every site-tagged transfer commutes with S_p, hence with the whole oscillator Hamiltonian, not just its period-end effective contact. Consequently the same exact loss-transparency and recursive correction apply through the continuous force cycle without reading the oscillator or the loss time. The oscillator could temporarily carry information about the force and its source occupation; perfectly harmonic closed evolution returns it and restores logical coherence. Oscillator damping, imperfect period/coupling, or escaped charge could leave which-path records and invalidate the ideal gate. The coupling and oscillator frequency are supplied, not uniquely selected by the geometry.

This is a rigorous example of force-generated protected information dynamics: local one-body forces induce an entangling matter phase, while an error transferring charge between active and retained reservoirs does not alter the force source. It does not derive gravitational or electromagnetic force laws; it distinguishes conservation of an actual source from error correction only within the specified enlarged local system.

## Verification

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange.py > replay.json. The independent verifier enumerates affine line pairs for q=3,5,7 (including excluded direction classes); exact one-loss signed determinant images; all distinct two-point direction witnesses; physical two-site charge-retaining two-transfer CAR identities and arbitrary-time phase telescoping; exact outer single-erasure support checks and all mask/label transversal exponents; matching malignant support coefficients; ideal loss recursion thresholds; and oscillator return phases on the first six oscillator basis states in two numerical cutoff sizes. The general oscillator return theorem is analytic without a cutoff; numerical checks only test finite truncations. The continuous loss commutator proof is exact. The verifier does not claim hardware fault tolerance or a complete physical TOE.
