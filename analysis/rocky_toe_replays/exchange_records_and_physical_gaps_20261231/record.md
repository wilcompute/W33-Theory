# Physical record capacity is not a count of created vertices

This extension connects the actual flat Csaszar×circle scalar finite-element
refinement of the preceding packet with independently measurable quantum
records. Prior repo searches across "coherent oscillator record", "Feynman
Vernon", "refinement spectral weight", "Helstrom clock energy" and
"oscillator distinguishability" located the Dec 1 FCC positive-memory
transfer (analysis/2026-12-01_fcc_positive_memory_transfer.md, already
gives two-pole driven-source inclusive recovery), Dec 2 canonical
refinement dynamics, constraint_records_20261231/extra.md and
lapse_records_capacity_20261231/birth.md (exact nonlocal preparation and
local approximation for oscillator birth), and earlier Helstrom metric
comparators. The new feature here is a depth-independent bound for
record formation in the actual flat triangulation, including a thermal
counterexample to equating decoherence with a readable record.
General Gaussian influence functionals are established; see Feynman and
Vernon (1963), https://doi.org/10.1016/0003-4916(63)90068-X.
No claim of new general oscillator theory or cosmological dynamics.

## Exact common spectral measure

On the previous flat refinement in a supplied positive metric, let
q be a prescribed coarse boundary history and x the mass-normalized
interior eigenmodes. The dynamic cross coupling is c_j^T qdot xdot_j,
where c_j=B u_j, B=P^T M E, and u_j are M_I-orthonormal interior modes.
Integrating by parts gives the force -c_j^T qddot on oscillator j.
Take hbar=1, an initially factorized interior vacuum (not the coupled
quantum ground state), and a boundary history with zero endpoint
velocity. Then exact forced-oscillator theory gives coherent amplitudes

 alpha_j(q) = -i exp(-i omega_j T) / sqrt(2 omega_j)
              integral_0^T e^(i omega_j t) c_j^T qddot(t) dt.

The sign is conventional and does not affect norms. The **same**
positive matrix measure

 dSigma(omega)=sum_j c_j c_j^T delta(omega-omega_j)domega

sets both the imaginary-frequency Schur response
nu^4 integral dSigma/(omega^2+nu^2) and the quantum record overlap.
For two histories q_1,q_2 the interior squared fidelity is

 F = exp[-sum_j |alpha_j(q_1)-alpha_j(q_2)|^2].

Neither an ordinary static metric nor the number of interior modes
fixes this fidelity. The full frequency-dependent response determines
the visible positive measure uniquely (finite poles/residues, or
Stieltjes uniqueness); modes completely invisible to the assumed
source are not inferred. Thus within this Gaussian model the memory
record and retarded response are not independent constitutive laws.

## A uniform record bound, independent of refinement depth

For antipodal histories q_±=±a s(t) with equal zero endpoints,
the two interior energies coincide, while the coherent displacements
are opposite. Define N=sum_j |alpha_j|^2, E=sum_j omega_j |alpha_j|^2.
Then F=e^(-4N) and the optimal equally likely binary error is
P_e=(1-sqrt(1-e^(-4N)))/2.

Every original tetrahedron has vertical width one and Dirichlet
interior functions, so omega_j≥pi; the Gram bound from the preceding
packet is sum_j c_j c_j^T ≤ M0. It follows exactly that

 N ≤ E/omega_min ≤ E/pi,
 N ≤ (a^T M0 a)/(2 pi) [integral |s''(t)| dt]^2.

The second inequality is independent of the number of previously
created interior modes and remains valid at every nested depth.
For any target error epsilon < 1/2, the first gives an unavoidable
energy cost E ≥ -(omega_min/4) log[4 epsilon(1-epsilon)].
This is an energy cost of a specific coherent record, above the
interior vacuum, not a universal thermodynamic Landauer cost.
It does not bind an architecture with arbitrarily soft modes or
independently directly addressable new registers.

Take s=(1-cos(2 pi t/T))/2 on [0,T], returning to zero. Then
integral |s''|=4 pi/T, and slow pulse record capacity goes to zero at
least as T^-2 uniformly in the raw refinement count. An ideal coarse
cycle returns the boundary configuration and velocity; an actual
hidden quantum record can retain its sign with exactly the same
energy in either history. This extends the distinction between
scalar histories and oriented information already made in Life.

Actual seed: 21 vertices, 126 tetrahedra, volume 18.1865334795;
uniform refinements 147 and 651 vertices, 126 and 630 bubble modes.
36 controls for three fixed source vectors, six durations, two layers.
For uniform source and T=1, the two layers give optimal binary error
5.09e-6 and 5.69e-7; at T=8 they give 0.483502 and 0.498569.
The longer supplied pulse leaves very little information despite the
larger refined geometry. Four actual separate tetra-bubble controls
independently integrate the classical canonical oscillator, calculate
the Fourier integral and exponentiate a 40-dimensional truncated
Fock displacement; all agreement errors below 8.4e-13.

## Thermal decoherence can grow while readable records disappear

For each mode in a thermal state with inverse temperature beta, the
two displaced thermal states still have the same energy. Their squared
Uhlmann fidelity and the corresponding conditional displacement
coherence visibility are exactly

 F_beta=exp[-4 sum_j |alpha_j|^2 tanh(beta omega_j/2)],
 V_beta=exp[-2 sum_j |alpha_j|^2 coth(beta omega_j/2)].

These are standard displaced Gaussian fidelity/characteristic
function identities. Their exponents coincide up to a factor two
only in the vacuum limit. By Cauchy-Schwarz,
(-log F_beta)(-2 log V_beta) >= (4N)^2.
As temperature rises, fidelity increases (the records become less
distinguishable) while visibility decreases (more coherence lost).
A phase-damping channel by itself is consequently not evidence of
readable environmental history or effective quantum error correction.

Ten independent 120-dimensional Fock thermal controls compare
trace-norm fidelity and the displacement trace with both closed
forms to 2.82e-12. E.g. alpha=.5-.3i, beta omega=.25,
F=0.8444075 and visibility=0.00421838, versus F=0.256895 and
visibility=0.506386 at beta omega=8. Conditional event records,
accessible information, entropy growth, and forces must be
distinguished, not inferred solely from loss of coherence.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python record.py.
This is supplied Gaussian dynamics with a controlled source, not an
autonomous microscopic event rule, dynamical geometry, or the TOE.

## Exact finite-mode erasure, and a continuum obstruction

A second consequence of the shared spectral measure is that a finite set
of visible frequencies can all be made exactly deaf to the same
nontrivial compact boundary pulse. Let s_0 be the preceding compact
pulse with zero endpoints and velocity, and convolve it with normalized
box functions of widths 2 pi/omega_j, one per distinct visible frequency.
The Fourier transform of s'' is the old transform times phase factors
and sinc(omega pi/omega_j). Each visible mode has an exact zero. Thus
the final hidden amplitudes all vanish (up to a common state phase),
while intermediate excitations can be nonzero; this is a
frequency-selective echo, not undoing the microscopic schedule.
Only supplied linear control with known frequencies is asserted.

The actual one-layer uniform-source spectrum sees 2 distinct frequencies
across 126 visible eigenvectors, the second sees 7 across 462 visible
eigenvectors (counts of eigenvectors within degenerate eigenspaces
depend on basis; the distinct spectral support count does not).
The filtered pulse has duration 1.772437 and 2.532624 instead of 1,
respectively; the unfiltered energy 42.57284 and 50.02708 falls below
1e-30 at stored numerical precision. A 1% common box-length error
leaves 3.77e-5 and 4.32e-6 energy. No exact physical pulse compiler is
supplied.

If in a genuine continuum limit the positive scalar source spectral
measure has support with a finite accumulation point, a nonzero
compact-duration pulse cannot reset every visible oscillator exactly:
the Fourier transform of the compactly supported integrable s'' is
entire, and zeros with a finite accumulation force the entire function
to vanish identically. Hence s''=0 and the compact pulse is zero.
This does not apply to an unbounded discrete spectrum with no finite
accumulation, direct controls of the hidden oscillators, or general
interacting dynamics. A physical continuum clock that accumulates
records in such a bath can require information retrieval from the
hidden modes themselves rather than an exact finite-duration
boundary-only reset.
