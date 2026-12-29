# A two-channel matter mediator and ring-corrected protected mixed carriers

Baseline Life v0.15 (a3063354) paired pulse on the selected
X9^3=1 rank-nine code. This pass tests a physical origin for its
equal-weight sum and builds an outer carrier error-correcting
code, separating mixed-isometry control from logical control
after ternary gauge reduction.

## One degenerate mediator generates both exchange directions

Let X and Z be the previous high X9 and low Z3 operations,
on separate factors of the 27-state carrier. Introduce one
auxiliary three-state system with ground and two equally gapped
excited channels. Define C1=I+X, C2=I+Z and A stack(C1,C2).
A single coupling g and gap Delta give the supplied microscopic
star Hamiltonian
 H = [[0,-g A†],[-g A,Delta I]].
Its bright singular space has A†A=4I+H_pair exactly.
In the ground-connected band the exact energy operator is
 (Delta-sqrt(Delta²+4g²(4I+H_pair)))/2.
The equal cosine coefficients at leading order follow from
degenerate orthogonal mediator channels, not separately chosen
logical dwell times. The coupling structure and degeneracy are
supplied, not derived from an exceptional gauge vacuum.

The selected code's H_pair spectrum is -2,1,4, with
bright weights 2,5,8. Set g²=2990, Delta²=12561 in dimensionless
units. Then the three exact squared splittings are
191²,269²,329² and the ground-band energy gaps are 39,30.
At dwell T=2pi/9, their relative phases are both omega (modulo
2pi). Thus the entire dressed band realizes the previous
paired logical Clifford pulse exactly, not merely at second
order. Construct F from the two-state bright eigenvectors
for each of the nine logical basis states and check H F=F E.
Numerical matrix evolution residual 8.81e-15, dressed leakage
5.03e-15. The rational tuning is a constructive control, not
a unique choice or a parameter-free derivation.

Important limitation: the blank auxiliary is not the dressed
ground-band embedding. With a bare blank auxiliary the same
dwell has mean survival only .741374. Exact clean revival
of a common-detuning two-level branch gives only relative
signs (+/-), not arbitrary ternary phases. One must supply
a coherent dressing/undressing or a suitable control path;
the explicit F is an isometry, not a compiled autonomous
preparation protocol.

## Correcting a mixed-radix stabilizer mistake

Naively applying the usual ternary three-share self-dual CSS
code with u=(1,1,1) to the high Z9 system fails because
u·u=3 not equal to zero mod9. Replace
 u=(1,1,4), v=(1,-1,0).
Now u·u=18, u·v=0, v·v=2. For computational group
G=Z3 x Z9, define
 |j_L> = |G|^(-1/2) sum_a |u_1 a+v_1 j, u_2 a+v_2 j, u_3 a+v_3 j>.
Every pair of shares determines (a,j): the 2-by-2 determinants
are -2,-4,4, units mod9 and mod3. Every single share is
maximally mixed independent of j, and its off-diagonal
cross-reduction between distinct j vanishes. Thus this is a
three-carrier perfect erasure code on the dimension-27
mixed carrier. It is the analogous odd-ring modification
of the prior ternary secret-sharing code, not a claim that
the uniform qutrit construction applies at composite dimension
unchanged.

The stabilizers are centered mixed Weyl strings with
coefficient pattern u, since 18 annihilates the commutator
modulo nine. The logical v-pattern carries the original
pairing times 2, an invertible rescaling. A centered
mixed-module Clifford applied identically to all three
carriers preserves the stabilizer exactly. Transversal
displacements need separate coefficient checks, since
sum u=6 not zero mod9. Concatenate to nine carriers; the
four stabilizer patterns and logical pattern are explicit
in protected.json, with logical pairing multiplier 4.

For each of 512 erased subsets test the exact CSS
projection inclusion conditions separately mod3 and mod9:
the erased projection of the logical column belongs to
the random-column span, while every nonzero logical shift on the retained projection does
not. Unit-pivot elimination followed by divisibility and a
residual mod3 solve is exact, and all 1024 results satisfy
recursive recovery (at least two good inner three-share
blocks). All erasures of size <=3 correctable; a size-4
logical witness exists, so distance is exactly four in
carrier units, arbitrary single-carrier error correctable.
The full 27-state code preserves centered mixed isometry
returns transversally but need not preserve the
filtration-breaking paired pulse transversally.

## Protecting the full paired control AFTER gauge reduction

Alternatively first restrict each physical mixed carrier to
its rank-nine ternary code. Treat each pair of logical qutrits
as a nine-state alphabet F3². Use the same three-share
construction reduced mod3, so u=(1,1,1) and every two-qutrit
Clifford maps the stabilizer span to itself when applied to
all three carriers (its Pauli phases cube to one). The
concatenated nine-carrier code again has distance four. Its
full paired-control and centered cubic logical Cliffords
act transversally; the induced logical symplectic action is
conjugated by the known pairing scale, without restricting
the generated group. This is a different protected encoding
than encoding the entire 27-state carrier first. The two
encodings must not be identified via per-site gauge projection.

Using a local physical mediator at each carrier, dress each
carrier independently by F, evolve the static star for the
same dwell on each, then undress. Since an intermediate
physical unitary or isometry acts independently on each
carrier, its moving encoded space retains the outer
carrier distance exactly. A single arbitrary local fault
on a carrier and its own mediator is confined to that
carrier even after subsequent local evolution and undressing.
Ideal outer recovery corrects it (including local leakage
after return/decoding if the full carrier Hilbert space is
retained). This is a bounded fault-spread statement under
independent carrier locations, not a noisy syndrome circuit,
correlated control noise assessment or hardware threshold.
It does not contradict Eastin-Knill: continuously variable
logical pulses need not preserve the same outer codespace;
only the specified final Clifford endpoints do.

Primary context: https://arxiv.org/abs/1210.8007 (error-transparent
evolution); https://arxiv.org/abs/0904.2714 (Eastin-Knill);
Gottesman CSS code survey https://arxiv.org/abs/0904.2557 .
Project-specific contribution is the mixed-order isotropic
pattern, verified modular erasure extension and paired
dressed mediator. No universal native interaction or
experimental TOE claimed.

Replay python mediator.py (NumPy/SciPy) and python protected.py
(standard Python exact modular arithmetic).

Repository distinction: TOE_20261206_NATIVE_AUTONOMOUS already
contains the ternary (1,1,1), (1,-1,0) recursive code and its
512 mask census. TOE_20261213_PASCAL_RG_FRACTON extends its coherent
noise/erasure RG; those results are prior work. The new code
modifies the isotropic vector at modulus 9 and certifies that
the same access structure holds on the non-field composite
mixed carrier and at the separate ternary gauge reduction.
No new claim for the existing ternary recursive threshold.
