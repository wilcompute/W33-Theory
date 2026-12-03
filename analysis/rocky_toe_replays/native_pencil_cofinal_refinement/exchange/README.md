# Universal fall with coherent species change: a positive control and a symmetry obstruction

Take signature (-,+,+,+), units c=1. Couple the two-level matter sector only
to the Jordan metric gJ=A(chi)^2 g, with common positive A. A concrete
field realization is a complex two-component Klein–Gordon field with
canonical Jordan kinetic term and squared mass matrix H0^2,
H0=a I+b sigma_x, a>|b|>0. Add any covariant healthy Einstein-frame
scalar sector for chi. Species A/B labels are the eigenstates of sigma_z
(e.g. selected at preparation/readout), not the propagation eigenstates.
The mass mixing breaks the two separate number symmetries to common U(1);
for j_i^mu=-i(Phi_i* grad^mu Phi_i-cc) in Jordan variables,
div j_A=4ab Im(Phi_A* Phi_B)=-div j_B exactly by the KG equation. This
is coherent population conversion, not two separately conserved fluids
and not an estimate of an incoherent reaction rate.

The two propagation masses are m_±=a±b, both positive. In the point-probe
limit each component can be launched with the same 4-velocity and follows
the same Jordan geodesic, giving a common semiclassical trajectory when
the packets overlap. The equivalent Einstein-frame point actions are
-∫ A m_± ds; normalized acceleration is independent of the propagation
mass:
    a_±^mu = - d(log A)/dchi (g^mu_nu+u^mu u_nu) grad^nu chi.
The phase is mass times elapsed Jordan proper time; on the common trajectory
the flavor transition probability is sin²(b ∫ A ds), provided coherent
preparation and readout. Equal momentum would not mean equal velocity, and
spreading/decoherence are not included. In a rolling test background
chi=v s and A=exp(k chi), the replay checks the exact two-state evolution
on the trajectory and gives P(B|A)=0.769254173370 at a=2,b=1/2,k=1/3,v=1/5,s=2.
This trajectory control does not solve coupled FLRW equations.

With dynamical g and chi, diffeomorphism invariance on the matter equations
gives div T_m=(d log A/dchi) T_m grad chi, balanced by the opposite scalar
source; T_m includes the mixing stress. Thus gravitationally identical
test-body acceleration allows nonzero Einstein-frame transfer between the
scalar and matter, and permits genuine coherent conversion inside matter.
Exact probe universality here does not imply equal self-gravitating body
sensitivities or quantum protection under arbitrary UV interactions.

## Why species exchange alone cannot protect it

With chi exchange-even, sigma_x conjugation leaves both I and sigma_x
invariant. Hence the swap allows independent functions of chi on the two
parity eigenchannels, including the counterexample
    H(chi)=exp(k chi) [a I+(b+chi) sigma_x].
Restrict chi near 0 so both masses remain positive. Since the eigenspaces
are fixed, the normalized scalar charge of branch ± is
    alpha_±=k±1/[a±(b+chi)],
with splitting 2a/[a²−(b+chi)²]. The script verifies 16/15 at chi=0 with
the same a,b,k as the positive control. Swap is **unbroken** in this
counterexample and chi is even. Acceleration difference is minus this
splitting times the projected gradient, measured at equal velocity.
A swap that also flips chi permits chi sigma_z, another independent
loophole; no spontaneous breaking is needed in either construction at
the action level.

More generally let a unitary internal symmetry act with chi a singlet.
If it permits a Hermitian mass generator H0 with distinct eigenvalues
and coherent flavor oscillation, it permits each spectral projector of
H0 (a polynomial in H0). Therefore terms f_j(chi) P_j are also invariant
and need not share their logarithmic derivatives. This holds for any such
linearly realized flavor symmetry, not just swap; a single irreducible
multiplet enforces H0 proportional to I instead, removing stationary
mass-driven oscillation within that multiplet. To protect universality
while keeping this mixing mechanism, one needs a further principle linking
the chi dependences, such as a fixed single Jordan metric. Within the
fixed-eigenbasis ansatz, equality of charges on a connected chi interval
is *equivalent* to fixed mass ratios: d log(m_j/m_i)/dchi=0. Symmetry of
interaction vertices and composition-dependent radiative corrections
need their own audit in more general models.

Primary benchmarks: [Damour and Esposito-Farèse on the matter metric](https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/DAMOUR/1988-1993/P_91_93/P_91_93.pdf);
[WKB phases in gravity](https://arxiv.org/abs/gr-qc/0010077).
The scalar doublet is a constructive continuum check, not a W33 derivation.
Run `python exchange.py` (SymPy); expected output in exchange.txt.

The replay also verifies full flavor-B conversion directly in the exact
constant-background zero-spatial-momentum KG solution
Phi(t)=exp(-i H0 t)(1,0)^T, with positive-frequency initial derivative
-i H0(1,0)^T. At t=pi/(2b) the A field amplitude vanishes. The two-state
positive-frequency evolution is the unitary
representation used above (the time derivative of the A amplitude itself
need not vanish). This separates existence of mixing from the rolling
trajectory approximation.
