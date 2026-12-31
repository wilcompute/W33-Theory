# A spectral relation between information, force and induced inertia

The user asks whether the information–curvature tradeoff can derive
gravity, and whether forces are error correction. Prior searches of
"quantum geometric tensor force curvature", "fidelity susceptibility
stress", "error correction force susceptibility", "Berry curvature
error correction Knill Laflamme" and "quantum metric curvature Hessian"
found the following relevant work: Life's shape response section
08zzzi, TOE_20261213_PROTECTED_CURVATURE_LOOPS.md,
force_recovery_20261231/source.md and clock.md. The earlier packets
proved exact leakage/force bounds and finite-code curvature constraints,
not the present full matrix moment bound on native refined toroidal
vacuum stress. The standard adiabatic response and quantum geometric
tensor background is Kolodrubetz, Sels, Mehta and Polkovnikov,
[Physics Reports 697 (2017)](https://doi.org/10.1016/j.physrep.2017.07.001).
This is a new application and certificate, not a claim of new generic
linear-response theory.

## 1. Separate three responses, then relate them by a single matrix

For a smooth gapped Hamiltonian H(x) with a nondegenerate ground state,
let V_i=partial_i H, gap f_n=E_n-E_0>0, and complex vector a_n with
(a_n)_i=<n|V_i|0>. Define real positive moment matrices

    S=2 Re sum_n a_n^* a_n^T/f_n,
    g=Re sum_n a_n^* a_n^T/f_n^2,
    M=2 Re sum_n a_n^* a_n^T/f_n^3.

Here S is the positive virtual softening in the static energy Hessian,
g is the Fubini-Study metric (one quarter of pure-state quantum Fisher),
and M is the leading frequency-squared correction to the symmetric
force susceptibility. By spectral perturbation, the full energy
Hessian is <partial_i partial_j H>−S. The direct term is not
determined by the quantum metric. In an adiabatic low-frequency
effective action the same M is the added inertial response, not a
postulated Einstein kinetic metric.

The block matrix [[S/2,g],[g,M/2]] is PSD: it is the real Gram matrix
of spectral vectors a/sqrt(f), a/f^(3/2). Thus

    M >= 4 g S^+ g,

where the order is positive semidefinite and pseudoinverse handles
directions of zero response (ker S is contained in ker g,M).
In one direction this says S M >= 4 g², with equality when that
direction couples to only one gap. A large information metric at fixed
static softening requires at least a certain amount of dynamical
inertia; information is not freely alterable while holding both fixed.

A stronger finite-frequency matrix bound follows directly. The real,
symmetric susceptibility at imaginary frequency is

    chi(i nu)=2 Re sum_n f_n a_n^* a_n^T/(f_n²+nu²).

Write S=BB^T, M=B diag(f^-2) B^T using real and imaginary components
as independent spectral columns; chi=B D^-1 B^T with
D=diag(1+nu²/f²). The block [[chi,S],[S,S+nu² M]] is PSD by the Gram
factorization using B D^-1/2 and B D^1/2. Schur complement yields

    S(S+nu² M)^+ S <= chi(i nu) <= S.

This is a constructive lower bound without selecting a single
spectral pole, and it is stronger than using only one direction's
scalar ratio S_v²/(S_v+nu² M_v). The two bounds concern the symmetric
response; the antisymmetric Berry curvature is separate.

## 2. Actual Csaszar times circle scalar vacuum

Use the previous native flat torus with 21 vertices and 126
tetrahedra, and its two uniform stellar refinement layers (147 and
651 nodes). Actual physical volume remains 21 sqrt(3)/2 =
18.1865334795 throughout. Supply a real unit-mass-normalized scalar
oscillator Hamiltonian

    H=(p^T p + q^T K(x) q)/2

with positive mass .7 and the finite-element mass matrix used to
whiten the stiffness. Three independent volume-preserving spatial
shears are introduced by the inverse metric
G^-1/2 exp(-sum_i x_i H_i) G^-1/2 with orthonormal tracefree H_i.
The determinant and finite-element consistent mass are constant.
The physical metric and scalar interaction are supplied.

For w_i the mode frequencies and D_a the whitened stiffness derivatives
in the normal basis, all force matrix elements out of the vacuum
are two-phonon excitations: for i<j, D_a,ij/(2 sqrt(w_i w_j));
for i=j, D_a,ii/(2 sqrt(2) w_i). In ordered-pair convention
use D_a,ij/sqrt(8 w_i w_j) with gap f=w_i+w_j.
This explicitly includes all two-phonon transitions even at 651 nodes,
rather than approximating a small low mode subset.

At each refinement, verify full PSD Gram bounds, the 5-frequency
matrix lower and upper bounds, four directional finite-difference
vacuum Hessians and four independent exact Gaussian state overlaps.
Finite-difference errors are controlled by a supplied small strain
.001, not exact derivatives. Twelve Hessian and twelve fidelity
checks, 60 directional dynamic checks and 15 matrix dynamic checks
pass. Results (traces over the three supplied physical strain
directions):

| nodes | bare zero-point E | tr(S) | tr(g) | tr(M) |
|---:|---:|---:|---:|---:|
|21|44.58274|1.886532|.135466|.040883|
|147|1100.64283|8.584547|.226275|.045253|
|651|11763.90375|837.15513|5.443166|.179911|

The Hessian and metric change dramatically in this affine
finite-element UV comparison even though the physical geometry does
not. In particular this is NOT the previous classical constrained
boundary-source experiment (where total spectral weight was bounded
independently of internal refinement count). Quantizing every newly
inserted interior oscillator independently and adding all vacuum
energies makes the refinement physically inequivalent. The mesh is
not asserted shape regular at infinite depth; no continuum divergence
exponent or renormalized stress is claimed from just three meshes.
A representation refinement of the same model must match its
coarse-grained effective action or specify additional UV dynamics.

## 3. The information metric and force do not fix each other

For fixed s>0, H'(x)=sH(x) has exactly the same projectors,
state distinguishability and Berry curvature, but S'=sS,
M'=M/s and the full static Hessian scales by s. Adding a scalar
function of x changes the force and energy Hessian without altering
any transition moments or information metric at all. Hence even
complete local quantum information geometry doesn't fix energy
normalization or scalar vacuum counterterms.

Conversely, compare H=xX+yY+zZ and its complex conjugate, where
Y changes sign. They have identical energies, real metric, symmetric
frequency response and all real moment matrices; their Berry
curvatures are opposite. The two-level moment inequality saturates
since there is only one transition gap. Six controls at three points
check the exact identities. Thus even all *symmetric* force moments
cannot determine oriented information curvature. Antisymmetric
dynamical response can detect it. This is consistent with the
previous modular entropy/orientation counterexamples, and identifies
another missing physical input for a gravity derivation.

The three positive matrices can constrain each other from one
microscopic response, but no step makes the Fubini-Study parameter
metric a spacetime metric, supplies the Hamiltonian, or yields
universal gravitational coupling. No experimental result, vacuum
energy prediction or TOE is claimed.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python response.py.
