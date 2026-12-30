# A sign theorem for the conformal filled sea, and its oscillator dual

Parallel Pass13147 (cd7c9645) reported a positive gradient coefficient, whereas
the desired static Einstein conformal term is negative. This is not a numerical
accident on A15. The following result applies to every finite Hermitian matrix,
including all Wilson parameters, disorder and arbitrary positive site factors.

Let H be the flat one-particle Hamiltonian, N>0 the local inverse scale
(the parallel rule is N=exp(-phi)), and H(N)=sqrt(N) H sqrt(N).
Write H=H_+ + H_- with H_+>=0 and H_-<=0. The filled-sea ground energy is
E_f(N)=Tr H(N)_-. By the variational principle,

    E_f(N) = min_{0<=P<=I} Tr[P sqrt(N) H sqrt(N)]
           = min_{0<=R<=N} Tr(HR)
           >= Tr(H_- N).

The subtracted response C(N)=E_f(N)-Tr(H_- N) is nonnegative and convex:
the convex combination of two minimizers R_i is feasible for the corresponding
convex combination of N_i, so E_f of that combination cannot exceed the
weighted sum. For invertible H, equality requires the two sign subspaces
to be orthogonal under N: positive and negative congruence summands must
have orthogonal ranges. Equivalently [N,P_-]=0. The inequality itself does
not require invertibility.

For N=I+epsilon F, F=F†, let occupied eigenvalues be -a and empty ones b
(a,b>0). H'= {F,H}/2 and H''=FHF/2-{F²,H}/4. Summing the ordinary
eigenvalue second derivatives, terms within the occupied subspace cancel.
The remaining direct contribution (a+b)/2 and virtual contribution
-(a-b)^2/[2(a+b)] combine to give

    C''(0) = sum_{a,b} 2ab/(a+b) |<b|F|-a>|² >= 0.

Same for N=exp(epsilon F) after subtracting the local linear functional
Tr(H_-N). Translation-invariant systems with smooth band projectors hence
have a positive-semidefinite leading q² gradient form (if it exists).
The conclusion is about the subtracted static conformal energy, not a
full relativistic metric variation. No number of such filled bands can
supply the desired negative gradient sign.

## Relation to the dielectric susceptibility

The same occupied-empty transitions determine the static scalar potential
susceptibility chi_F=2 sum |<b|F|-a>|²/(a+b). If m<=|H|<=M,
then exactly

    m² chi_F <= C''(0) <= M² chi_F.

This is an operator-response relation, not an equality between physical
electric and gravitational constants. Gapless cases lose the lower bound.

## Bosonic oscillator opposite sign

On the same graph introduce real canonical coordinates, or realify complex
H(N) (then divide paired oscillator count by two), and choose the positive
oscillator Hamiltonian 1/2(P²+X^T H(N)² X). Its mode frequencies are
|eig H(N)|, and the ground energy is E_b(N)=Tr |H(N)|/2. For real H and
N>0 this is exact with one oscillator per matrix dimension. Thus

    E_b(N)+E_f(N)=Tr(HN)/2,
    C_b(N):=E_b(N)-Tr(|H|N)/2 = -C(N).

The bosonic local-subtracted conformal response is the exact opposite of the
fermion's. Matched copies cancel identically or reverse the sign according
to multiplicity. H(N)² has at most twice the range of the original
finite-range operator. No negative frequency or negative-norm oscillator
was introduced. This supplies a tractable possible escape from the
specific wrong-sign problem but also shows the sign is not fixed by
one-particle frequency magnitudes. The oscillator stiffness law and
species multiplicities remain supplied; the trace term is not a derived
cosmological cancellation, and the dynamic spin-two action, lapse
constraint, universal source coupling and Newton constant remain open.

## Replay

sea.py implements 120 random gapped Hermitian systems (dimensions 2--20),
convexity, equality for commuting scale operators, exact oscillator energy
identity and the spectral derivative. All pass; maximum finite-difference
Hessian residual 5.60e-7. The 108-directed-bond A15 floor is reconstructed
from the prior acoustic and Pass13144 coordinate convention. Twenty
Bloch response configurations use Wilson r=1,.5, L=8,12,16,24,32 and two
momenta, with the same transverse twists as Pass13147. The L=32 lowest
q curvature coefficients are .00832818 and .01143337; the four direct
supercell Hessian checks (including both signs of the deformation) have
max residual 2.20e-8 per site. The oscillator sign is exactly opposite;
numerical values are not a continuum gravitational prediction.

Background: M. Visser, [Sakharov induced gravity](https://arxiv.org/abs/gr-qc/0204062)
reviews relativistic induced-action coefficients; those involve a different
metric regulator. Prior repo Pass12821 uses supplied heat-kernel coefficients;
the present finite-congruence sign theorem resolves the particular
Pass13147 numerical concern.
