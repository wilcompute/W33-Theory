# Equal-time Fisher criterion for a compact finite-mass photon

Extends chord_information_20261230/photon.md, reviewed from master; parallel record_polar_20261230 scalar hitting-time geometry concerns a different reversible generator. This result avoids dynamical spectroscopy for a sufficient infrared criterion. All results below are for the supplied finite-gap neutral oscillator plus fully compact gauge model at fixed eps,K,Omega>0 and g, not a microscopic derivation of that Hamiltonian.

Use the previous notation H=||E-gX||²/(2 eps)+K Σ(1-cos CA)+(||p||²+Omega²||X||²)/2, neutral integer Gauss D E=0. Let C f=sqrt(lambda)b, C^T b=sqrt(lambda)f with normalized transverse f,b and lambda>0, e=f·E. Let d_n=E_n-E_0>0, w_n=|<n|e|0>|², m_j=Σ d_n^j w_n, cbar=Σ b_p²<cos(CA)_p>. We assume finite-volume unique vacuum, cbar>0. The previous exact Ward identity gives m_1=K lambda cbar/2, and the compact twist theorem gives m_-1=chi_e(0)/2≤eps_eff/2, eps_eff=eps+g²/Omega². No matter or flux sectors are discarded.

## 1. Exact static-structure-factor criterion and full frequency envelope

Cauchy on w_n with opposing factors gives

    m0² ≤ m1*m_-1 ≤ K lambda cbar eps_eff/4.

At positive Euclidean frequency nu, the spectral representation and Cauchy give

    chi_e(i nu) = 2 Σ d_n w_n/(d_n²+nu²)
                ≥ 2 m0²/(m1+nu²*m_-1)
                ≥ 4 m0²/(K lambda cbar+nu² eps_eff).

For the matching upper bound, define magnetic static probability dmu_m=d_n w_n/m1, equivalent to the static sine-field measure by Ward. Set y=d_n^-2. The increasing concave map y/(1+nu² y) gives by Jensen

    chi_e(i nu) ≤ 2 m1*m_-1/(m1+nu²*m_-1)
                ≤ K lambda cbar eps_eff/(K lambda cbar+nu² eps_eff).

Also chi_e(i nu)≤m0/nu because 2d/(d²+nu²)≤1/nu. Define

    rho=2 m0/sqrt(K lambda cbar eps_eff), 0≤rho≤1,
    L(nu)=K lambda cbar eps_eff/(K lambda cbar+nu² eps_eff).

Then the entire Euclidean response obeys the two-sided envelope

    rho² L(nu) ≤ chi_e(i nu) ≤ min(L(nu),m0/nu).

This is a uniform-in-frequency nonperturbative bound, including finite oscillator mass and coupling. It converts the previous outstanding scaled-frequency lower bound to a single equal-time observable. Along any sequence lambda→0 with cbar bounded above and bounded away from zero, and fixed s>0,

    liminf chi_e(i s sqrt(lambda))>0
    if and only if liminf Var(e)/sqrt(lambda)>0.

The upper bound on m0 is already exact. Thus the required equal-time electric structure factor has precisely square-root(lambda) scaling, not a constant or a lambda scaling. Via the previous Ward measure bound this condition guarantees nonzero visible soft magnetic weight at energies O(sqrt(lambda)); it does not alone guarantee a sharp pole. A gapped model obeys m0≤m1/gap=O(lambda), so the criterion distinguishes gapped behavior. Conversely it does not exclude an invisible gapless excitation whose electric residue vanishes.

## 2. Saturation certifies a single sharp pole

More surprisingly, the same static number rho→1 is sufficient to determine the pole completely. Set x=d_n/sqrt(lambda), v=sqrt(K cbar/eps_eff), and use normalized equal-time electric probability dmu_e=w_n/m0. Then

    E_e[x]=v/rho,
    E_e[1/x]≤1/(v rho),
    E_e[(x-v)²/x]≤2v(1/rho-1).

Magnetic measure dmu_m=x*dmu_e/E_e[x]. For any eta>0, on |x/v-1|≥eta, x≤((1+eta)/eta)² (x-v)²/x. Therefore

    mu_m(|x/v-1|≥eta) ≤ 2 ((1+eta)/eta)² (1-rho).

Hence if cbar→cstar>0 and rho→1, the complete magnetic static spectral probability concentrates at vstar=sqrt(K cstar/eps_eff); the Euclidean response is uniformly squeezed by the above same Lorentzian. The lower bound on the velocity in the previous report becomes equality. This saturation criterion is sufficient, not necessary: a sharp pole at a renormalized higher velocity could have rho<1. For that case use the measured chi0 rather than its upper bound, rho_actual=m0/sqrt(m1*m_-1), v_actual=sqrt(K cbar/chi0). Identical derivations yield a Lorentzian sandwich with rho_actual² and a tail bound with rho_actual. If chi0 has a positive limit and rho_actual→1, it certifies a sharp pole at the measured-static renormalized speed instead. None of these sharpness statements follows merely from a positive lower bound rho>0.

## 3. Direct information-geometric criterion

This equal-time observable is an actual directional classical Fisher information of the exact quantum ground density, not an assigned parameter. From the previous exact completed-square shear conjugate H to

    H' = E²/(2 eps_eff)+Hosc(Omega_L)+K Σ(1-cos(CA+c Cp)),
    c=g/(eps Omega_L²), Omega_L²=Omega²+g²/eps.

In rotor coordinate and oscillator momentum representation, this is a real scalar Schrödinger operator on the physical quotient torus times Euclidean momentum space: both Laplacians have positive coefficients, the oscillator kinetic is -(Omega_L²/2)Δ_p, and the potential is real bounded plus p²/2. The ground vector can be chosen real positive by positivity improving heat evolution (on a connected finite complex and full neutral physical torus). The shear leaves e invariant. Write its normalized probability density pi(A,p)=psi(A,p)². Then, with the derivative along physical f,

    I_f(pi)=∫pi (∂_f log pi)² = 4∫|∂_f psi|² = 4 Var(e).

No marginalization over oscillator momentum is implied. Therefore the precise necessary-and-sufficient criterion for visible scaled-frequency electric response is I_f(pi)=Theta(sqrt(lambda)). Saturation I_f(pi)/(2 sqrt(K lambda cbar eps_eff))→1 certifies the sharp pole and its speed. This connects a computable equal-time information metric, exact compact geometry and a dynamical infrared prediction under the given Hamiltonian.

For any periodic smooth real witness phi(A,p), integration by parts and Cauchy (equivalently Robertson) imply

    I_f(pi) Var(phi) ≥ |<∂_f phi>|².

A witness with derivative expectation bounded away from zero and Var(phi)=O(1/sqrt(lambda)) suffices to prove the infrared lower bound without calculating a frequency spectrum or Fisher derivative directly. Example phi=b·sin(CA+c Cp)/sqrt(lambda) has derivative expectation cbar and Var(phi)=Var(b·sin(CA+c Cp))/lambda. Thus a magnetic equal-time variance upper bound of order sqrt(lambda) suffices, but local cos concentration by itself does not imply this scaling because high-energy magnetic noise may contribute. A nonlocal periodic phase corrector reducing this noise is a concrete next target. This does not yet prove the required fixed-coupling structure-factor estimate; pure compact weak-coupling proofs cannot simply be assumed to extend to the anisotropic Hamiltonian and finite polarizable environment.

## 4. Numerical verification

Run OPENBLAS_NUM_THREADS=1 python photon.py. Full compact square neutral gauge sector, physical loop E=2m integer with m truncation 8 or 10; one neutral oscillator retained with 28 or 32 Fock states. Eight distinct finite settings, lambda=4, full diagonalizations. Tested 48 frequency inequalities, including Lorentzian lower ratio and upper envelope, and 40 magnetic-tail inequalities. Each passed. This is fixed finite-square verification of identities and bounds, not thermodynamic scaling. Example eps1.4,g.9,Omega1.3,K1.8 has rho=.89316691 and at scaled s=1 susceptibility .64220385 bracketed by [.59186760,.67783803] (including m0/nu). K6 gives rho=.92556509 and s=1 response 1.17364322 lower bound 1.16843151. Larger K15 yields rho=.90894928: finite-frequency optical weight remains even if chi0 nearly saturates eps_eff. The square's lambda is fixed, so this is not evidence that rho tends to one as lambda→0. Several tail estimates exceed one and are simply uninformative; proof is not numerical.

Primary literature context: Vettorazzo and de Forcrand, electromagnetic flux and helicity modulus (https://arxiv.org/abs/hep-lat/0311007), establishes the relevance of flux response to pure compact confinement; this manuscript's transverse electric Fisher envelope is a distinct observable. Hamer et al., Hamiltonian compact U(1) weak-coupling expansions including photon dispersion and velocity (https://doi.org/10.1103/PhysRevD.48.4435). The pure-model weak-coupling context is not a fixed finite-mass proof. All inequalities above are derived algebraically from the prior compact twist bound and exact Ward identity.

No CI or hardware test. Main unresolved physics: prove positive infrared equal-time Fisher coefficient (and test saturation) at fixed finite mass and coupling in a native spatial lattice. The resulting criterion gives a cheaper computational and analytical target than solving the entire spectral problem.