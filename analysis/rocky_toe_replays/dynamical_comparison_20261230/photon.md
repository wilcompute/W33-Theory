# Compact, reference-free gauge spectroscopy: pole survives record erasure

Baseline: master 5985483 (Passes 13153/54) and prior dual_dynamics_20261230/photon.md. The preceding result was an erasure obstruction for **translation Fisher information**, not an obstruction to every electromagnetic observable. A local gauge-invariant Wilson-plaquette observable actually retains a sharp one-photon pole at every finite variance in the supplied continuous-extension Gaussian comparator, without retaining any gauge frame. We distinguish this result from a compact Wilson Coulomb-phase proof.

## 1. Observable and exact spectral law

Take the cubic L^3 periodic spatial lattice with harmonic modes omitted, p_j=2 sin(k_j/2), lambda=sum_j p_j^2, and w=sqrt(lambda). The transverse noncompact oscillator vacuum has vector potential covariance alpha P_T(k)/w(k), frequency c w(k), and Euclidean time covariance obtained by multiplying by exp(-c w tau). This is the continuous-extension comparator of the prior packet; we do not assert that the discrete history transfer matrix has precisely this same normalization. Let B_xy be the oriented elementary plaquette curl. Its diagonal component covariance is

    C_tau(k)=alpha (p_x^2+p_y^2)/w(k) exp(-c w(k) tau),   C_tau(0)=0.

The phases associated with positions of the dual plaquettes cancel in this diagonal entry, so the real-space C_tau(x) is real and even. Let v=C_0(x=0), the on-plaquette variance. The observable

    O_xy(x)=exp(v/2) Im product_{e in boundary plaquette} U_e^{orientation}
           =exp(v/2) sin B_xy(x)

is strictly local, bounded at fixed alpha, unchanged by compact vertex gauge rotations, by adding arbitrary link integer lifts 2 pi n, AND by harmonic shifts. It needs neither a supplied frame nor an unwrapped angle readout. The normalization is calculational, not essential to the observable: the original sin has its residue multiplied by exp(-v). Variance can be computed from the known Gaussian law (or inferred from the local real Wilson-plaquette expectation exp(-v/2)).

For the ground-state Euclidean Gaussian process, the characteristic function gives the exact two-point function for all tau>=0:

    <O(x,tau) O(0,0)> = sinh C_tau(x)
                     = C_tau(x) + R_tau(x),
    R_tau(x)=sum_{m>=1} C_tau(x)^(2m+1)/(2m+1)!.

Indeed E sin(X) sin(Y)=exp(-v) sinh Cov(X,Y). Each term in Fourier space is a nonnegative convolution of the individual C_tau(k) factors. The Euclidean spectral measure contains an **exact atom** at energy c w(k), residue alpha(p_x^2+p_y^2)/w(k), and higher odd-particle contributions. For the smallest nonzero momentum k=(2 pi/L,0,0), the first weight is alpha w_min, and every nonlinear contribution has energy at least 3 c w_min, because all participating momenta have nonzero energy. Thus a genuine isolated one-photon line in finite volume. For general k the one-particle atom is still present, but separation from the multiparticle continuum need not be uniform. Both transverse polarizations can be observed using the three plaquette orientations, with rank-two linear covariance matrix. This is an observable theorem in Gaussian oscillator dynamics, not merely a static covariance analogy.

## 2. Volume-uniform isolation at acoustic time scales

Set tau=eta L/c with fixed eta>0. For k=2 pi n/L, representatives n_j in [-L/2,L/2], w(k)>=4|n|/L, w(k)<=2 pi |n|/L. Consequently

    max_x |C_tau(x)| <= (1/L^3) sum_k alpha w(k) exp(-eta L w(k))
                     <= A(alpha,eta) L^-4,
    sum_x |C_tau(x)|^2 = (1/L^3) sum_k |C_tau(k)|^2
                       <= B(alpha,eta) L^-5.

The constants are finite sums of |n|^j exp(-const eta |n|) over Z^3. Here and below a hat or momentum argument denotes an unnormalized spatial Fourier transform. Since |sinh z-z|<=C_M |z|^3 for bounded z,

    |Rhat_tau(k)| <= C_M max_x |C_tau(x)| sum_x |C_tau(x)|^2
                  = O(L^-9).

At k_min the exact pole's Euclidean weight alpha w_min exp(-eta L w_min)=Theta(L^-1). The relative contamination is therefore O(L^-8) at fixed alpha and eta. This estimate uses the full nonlinear sine, not a small-coupling truncation, and retains the physical compact gauge quotient. It explains why measuring gauge-invariant observables at suitable spacetime scales can work even when gauge-erased displacement Fisher is only O(k^2).

## 3. Static cusp and contact-noise cancellation

At tau=0, C(k)=alpha(p_x^2+p_y^2)/w(k) has a Lipschitz extension over the Brillouin torus. Its second derivatives are O(1/|k|) near k=0, with square-integrable singularity in dimension 3. The corresponding discrete first and second momentum-difference quotients have volume-uniform squared normalized sums: away from a ball of radius two mesh steps, bound by the derivative estimates; inside it the second difference is O(1/h), and only O(1) grid points contribute, giving O(h). Parseval identifies the finite-difference norms with weighted real-space square moments, with |sin(pi x/L)| >= 2 dist(x,L Z)/L for representatives. Thus sum_x dist(x_1,L Z)^4 |C(x)|^2 is uniformly bounded. The uniform bound on |C(x)| gives the same fourth and second absolute moments for R(x)=sinh C(x)-C(x).

For the diagonal plaquette structure factor S(k)=C(k)+Rhat(k), symmetry then implies

    S(k)-S(0) = alpha w(k) + O(k^2)   (k along x).

The analytic background can be strongly enhanced at large alpha, though the cusp coefficient is exact asymptotically. A subtraction using only the zero, first and second momentum values cancels this background:

    2[S(k)-S(0)] - (1/2)[S(2k)-S(0)]
       = alpha[2 w(k)-w(2k)/2] + O(k^4).

This follows because 2(cos u-1) - (cos 2u-1)/2 = -(1-cos u)^2. The denominator's leading term is alpha |k|, so the filtered relative error is O(k^3). This is a reference-free measurement of the acoustic coefficient under Gaussian wrapping, rather than a nonlocal reconstruction of the vector potential.

## 4. Computational verification

Run OPENBLAS_NUM_THREADS=1 python photon.py. All 15 lattice/coupling configurations (L=8,16,32,64,128, alpha=.5,2,24) evaluated the full L^3 covariance and exact nonlinear remainder with FFT, for 45 temporal points. The implementation uses a stable Taylor expression below |C|=.01 to avoid cancellation in sinh(C)-C. A randomly wrapped 6^3 link configuration including vertex and harmonic shifts gave gauge-invariance residual 5.995e-15. At alpha=24, beyond the prior conservative gauge-erased Fisher obstruction alpha>21.09, the raw sin's pole residue multiplier is 2.5659e-17, tiny but nonzero. The ordinary static cusp ratio at L128 is 2.01211, while the contact-cancelled ratio is 1.001219775. At alpha=2 it is 1.00000097123. For alpha=24 the direct relative multiparticle contamination at eta=.5 falls from 1.0419513e-5 (L8) to 1.7821163e-15 (L128); the product L^8 times this ratio converges near 128.4. At alpha=2 and L128 the relative contamination is 1.23758e-17. These ratios concern the supplied Gaussian comparator; statistical sampling of the raw bounded observable at strong broadening can be prohibitively expensive. Numerics are standard double-precision FFT calculations, not interval-certified.

## 5. Literature and remaining physical gap

Gauge-invariant plaquette photon operators are established in lattice gauge spectroscopy, e.g. Lewis and Woloshyn, "Photon operators for lattice gauge theory" (https://arxiv.org/abs/1806.11380). Monopole-suppressed compact lattice theory has long been numerically studied (https://arxiv.org/abs/hep-lat/9209023); Guth's rigorous weak coupling nonconfinement result for the four-dimensional Villain action (https://doi.org/10.1103/PhysRevD.21.2291) does not prove its equivalence to our supplied Gaussian lift. Our contribution is the exact sine-plaquette spectral decomposition, the volume-uniform fixed-alpha acoustic-time contamination estimate, and the distinction between gauge-erased Fisher and genuine photon spectroscopy. No native compact integer-electric-field Hamiltonian, fluctuating monopole sectors, dynamical charges or Wilson-vacuum proof was derived. In particular, the Gaussian lift has no independent dynamical magnetic monopole degree of freedom; principal wrapped plaquette angles may exhibit branch defects but the unwrapped curl remains exact. A key next test is to reproduce this local spectral signature in the actual compact interacting native model, in the presence of magnetic-sector tunneling and at fixed coupling, using controlled infinite-volume limits.
