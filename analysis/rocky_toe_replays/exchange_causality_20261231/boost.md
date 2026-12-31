# A temporal exchange from two spatial exchanges and opposite boosts

Independent route: previous research showed that integer ticks can have
identical positive local Hamiltonian branches H and H+2πQ/τ. Can energy be
selected using spatial information alone? Within a supplied ordinary
Poincare representation, yes, if calibrated boosts are also available.

Set c=hbar=1 for notation. On the affine 1+1 group let B(eta) be the
rapidity boost, T(a) a spatial displacement (0,a). Then

    C(eta,a)=B(eta) T(a) B(-eta) T(-a)
            = translation (a sinh eta, a(cosh eta−1)).
    C(eta,a) C(-eta,a)^(-1) = translation (2a sinh eta, 0).
    C(eta,a) C(-eta,a)      = translation (0, 2a(cosh eta−1)).

These are exact group identities, not a small-rapidity approximation.
Thus a fixed nonzero spatial step and variable calibrated rapidity
generate every temporal displacement by a doubled exchange commutator.
In a strongly continuous unitary representation, with phases calibrated
against a common reference, the phase on a simultaneous E,P eigenmode is
exp[-2ia sinh(eta) E]. This determines the temporal generator H by
Stone uniqueness; two different logarithms of one tick cannot both
realize the same continuously calibrated spatial and boost operators.
For a branch H'=H+2πQ/τ, a half-tick echo distinguishes sectors with
odd integer Q by a phase π (unitary chord distance 2). A state-independent
global phase is not observable without a coherent reference. Energy zero
and the physical representation still need calibration. No boost
symmetry is derived from a finite lattice here.

Even without time translation as a primitive, the generator identity
is H=[B(-eta) P B(-eta)†−B(eta) P B(eta)†]/(2 sinh eta).
The sum similarly recovers P by division by 2 cosh eta. The invariant
mass shell H²−P² follows in the supplied representation. This is
a sharper conditional resolution to the integer-branch ambiguity than
merely fitting energies to a dispersion: the boost composition chooses
the translation generator. It neither derives the mass values nor
establishes their gravitational equivalence. Compare established
Poincare representation background, W.P. Polyzo(u), *Relativistic
invariance in Euclidean formulations of quantum mechanics*,
https://www.physics.uiowa.edu/~wpolyzou/papers/euc_gen.pdf
and Giulini, arXiv:quant-ph/9508002 for the distinct Galilei central
extension/mass-superselection question.

## Exact finite-register restriction and local repair

Suppose a finite-dimensional (or bounded-generator) Hilbert space
realizes all integer powers of a nonzero boost with exact covariance
of the self-adjoint E,P generators. The conjugates of P and E would
have hyperbolically expanding combinations E+P and E−P, yet every
unitary conjugate preserves operator norm. Thus both vanish. Even
just the two opposite covariance identities for positive E in a finite
matrix algebra imply zero E by taking traces. If both energy
covariance identities are approximate with operator-norm error ≤epsilon,
averaging traces gives epsilon ≥(cosh eta−1) Tr(E)/dim. This exact
inequality is independent of how the boost is compiled.

For a constructive controlled approximation, use an equally spaced
finite grid of massive rapidities r, E=m cosh r, P=m sinh r and the
reversible cyclic shift by k sites as B(kh). All formulas are exact
on the safe basis states at least k sites away from the wrap seam.
Outside safe support the covariance may fail badly; the finite cutoff
cannot stand for global continuous Lorentz symmetry. For an arbitrary
input vector the echo difference norm is at most twice the norm of
its seam-support component. The two opposite shift paths are returned
to their initial label; the retained diagonal phase implements the
time echo on the safe subspace. This is an explicit reversible
clock construction in a supplied representation, not an independent
physical time derivation.

300 affine group identities and 72 finite-grid controls (17–129 points,
three masses and variable shifts) verify the generator and echo
formulas: safe phase residual 9.44e−12 (large rapidity roundoff),
group residual 8.0e−15, half-tick branch chord distance exactly 2.
No hardware, continuum or gravity claim. Reproduce with
OPENBLAS_NUM_THREADS=1 python boost.py.
