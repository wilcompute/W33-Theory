# Quiet growth: exact nonlocal covariance response to one local birth

Complement to parallel pass 13158 (478bfd52), which reports state-independent
canonical births using a quiet twin and finite-radius advice. The following is
a **harmonic comparator**, not a replay of its Regge-world code. It distinguishes
exact vacuum preparation from approximate low-noise preparation.

Take H=(p^T p + q^T V q)/2, V=A direct-sum b, where A is a positive definite
connected weighted graph Laplacian plus positive diagonal potential (or a
Dirichlet Laplacian) and b>0 is a newborn oscillator's stiffness. Attach the
newborn to old site a by a positive spring g: W=V+g zz^T, z=e_a-e_new.
In units hbar=1 the vacuum position covariance is X=V^(-1/2)/2.
The resolvent integral and Sherman-Morrison identity give exactly
```
X-X_new = (g/pi) integral_0^infty r(t) r(t)^T/(1+g z^T r(t)) dt
r(t)=(V+t^2 I)^(-1)z.
```
The integrand is positive semidefinite. On every old site i,
r_i=(A+t² I)^(-1)_{ia}>0: the inverse of an irreducible positive definite
M-matrix is strictly positive (e.g. choose c >= max diagonal, expand the
inverse in powers of the nonnegative cI-A with spectral radius <c).
Thus every single old position variance strictly decreases, even outside an
arbitrarily large neighborhood of the new site. This is a vacuum response
identity, not superluminal physical signalling; actual local evolution cannot
prepare the target vacuum instantly.

Any deterministic trace-preserving birth operation supported inside a finite
neighborhood leaves all remote marginal states invariant. This follows by
acting with its unital adjoint on a remote observable. No such operation can
prepare the exact new vacuum, regardless of its ancilla or local non-Gaussian
resources. A finite-range depth-D circuit whose changes propagate from the
birth location has the same obstruction outside its lightcone. This restriction
does not apply to simultaneously supplied global geometry-dependent control
or to postselection. Measuring a single untouched q_i furthermore gives a
quantitative necessary bound on squared global fidelity:
F <= 2 sqrt(X_ii Xnew_ii)/(X_ii+Xnew_ii).
This follows from fidelity monotonicity and the squared Bhattacharyya
coefficient of centered Gaussian distributions.

There is an explicit state-independent exact global repair,
S=W^(-1/4) V^(1/4), q'=S q, p'=S^(-T) p.
It is canonical and maps both old extended Gaussian covariances
(X,P)=(V^-1/2,V^1/2)/2 exactly to the new vacuum, but cannot be restricted
to a finite neighborhood in a connected graph. This is a distinct issue
from the choice of a quiet-twin reference or state-dependent feedback.

## Verification

80 resolvent integrals over ring sizes 8..128 and four masses; 1176 old
site checks on random weighted connected trees. Absolute integral error
7.48e-14, canonical residual 2.23e-15, exact map covariance residual 7.65e-14.
For a 64-site ring of mass .03, at distance 32 the variance decreases
from .93384719 by .06639600 after a unit spring is added. Local operations
not reaching that site have squared global fidelity at most .99932044.
The strict response persists for Dirichlet mass-zero chains of sizes
16..256: midpoint response .0017854 to .000130624. These numbers are
finite model controls, not a uniform causal-rate or continuum theorem.

Relevant established background: Banchi, Braunstein and Pirandola,
*Quantum fidelity for arbitrary Gaussian states* (2015),
https://arxiv.org/abs/1507.01941 (our squared-fidelity convention stated above).
The integral theorem requires a supplied positive harmonic Hamiltonian;
no nonlinear Einstein dynamics, matter energy law or native graph-growth law
has been derived.
Replay: OPENBLAS_NUM_THREADS=1 python birth.py > birth.json
