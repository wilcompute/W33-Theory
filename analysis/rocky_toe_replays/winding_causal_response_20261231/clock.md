# Backreacting relational clocks: isospectral compensation, causal-event obstruction and dynamical rotor geometry

Baseline: the previous P2/P4 graph clocks generate incommensurate hopping frequencies J,phi J from one primitive scale; prior conserving matched-bank and edge-decoration pass (clock.md in activation packet) proved that if both local hopping strengths remain fixed, keeping the full independent-clock spectrum forces two autonomous gate involutions to commute. It left open whether geometric backreaction could retune strengths while retaining the same spectral clocks, and whether identical spectra would then imply identical proper-time events. Here we solve a nontrivial exact comparator, then give its closed quantum rotor dynamics. All chosen matter couplings and moment of inertia remain supplied. The new theorems give explicit consistency/failure tests, not a derivation of physical gravitational geometry.

## 1. Exact compensation of spectral holonomy has a finite angular limit

Work in the two Perron-stage subspaces of the native P2/P4 clocks (the preceding pass proves the corresponding graph edge-decoration intertwiners). Let X_A,X_B be the two stage flip Pauli matrices, and let the matter carrier be a supplied additive-charge-degenerate qubit. Choose two noncommuting Hermitian involutions U=X_m and V=cos(theta) X_m+sin(theta) Z_m. The static interacting clock Hamiltonian is

    H=A X_A U+B X_B V.

A,B are adjustable positive strengths, fixed once theta is supplied. It commutes with both original bare clock energies (proportional to X_A and X_B) and additive matter charge. The spectrum in the simultaneous X_A=s, X_B=t sectors (s,t=±1) is ±R_(st) where

    R_±²=A²+B²±2AB cos(theta).

Thus noncommuting gates generally shift the original independent frequencies a=J,b=phi J. To *exactly* restore the entire independent spectrum (four eigenvalues ±a±b, each with multiplicity two) while keeping a nonzero oriented matter turn theta in |theta|<pi/2, require

    A²+B²=a²+b²=S,
    AB cos(theta)=ab=P.

These are necessary and sufficient. Since AB<=S/2, a solution exists iff cos(theta)>=2P/S. For b/a=phi, this simplifies exactly to

    cos(theta)>=2/sqrt(5),
    |theta|<=arctan(1/2)=26.565051177... degrees.

Within this range choose the ordered branch A<=B,

    A²=(S-sqrt(S²-4P²/cos² theta))/2,
    B²=(S+sqrt(S²-4P²/cos² theta))/2.

At the maximal turn A=B, and beyond this threshold no real positive weights in this model recover the original spectrum. The independent-clock history holonomy, from the two elementary gate decorations, is U V U V (or its inverse depending orientation). Its nontrivial turn survives spectral compensation, because the matter commutator is nonzero for theta nonzero. Exact spectral matching can therefore be engineered, but it is not a proof of physical calibration of events.

## 2. Isospectral backreaction still erases exact causal event crossings

Start both clock-stage registers in |00>, with arbitrary possibly mixed matter state rho. Define Z_A,Z_B as their occupation-stage readouts, and put

    c_a=cos(2a t), c_b=cos(2b t),
    d=(B²-A²)/(b²-a²).

Under exact compensation on the golden-ratio branch, d²=1-4 tan²(theta), with 0<=d<=1. The exact clock expectations are

    <Z_A>=(1+d)c_a/2+(1-d)c_b/2,
    <Z_B>=(1-d)c_a/2+(1+d)c_b/2,
    <Z_A Z_B>=c_a c_b.

These are **independent of the matter initial state**. Proof: expand initial stage |00> as uniform superposition of joint X-clock sectors. In each sector the matter unitary is cos(R t) I-i sin(R t)(s A U+t B V)/R. Flipping the first X-sector sign in a Z_A matrix element couples the R_+ and R_- propagators. The real trace of their product is cos(R_+ t)cos(R_- t)+(B²-A²)/(R_+R_-) sin(R_+ t)sin(R_- t); Pauli-vector imaginary terms cancel under Hermitian expectation. R_+±R_- equal 2b and 2a respectively. Flipping both sectors reverses their matter Hamiltonian and gives mean cos(2R_+ t),cos(2R_- t). These yield the displayed identities. The same arguments hold for mixed matter.

Consequently at nonzero turn 0<=d<1, neither marginal can reach -1 at any time: it would require both cosines equal -1, impossible for irrational b/a. Even the same scheduled isolated half-cycle is no longer a certain crossing. At the native slow-clock event t=pi/(2a), the still-blank probability becomes

    p_wrong=(1-d)[1+cos(pi b/a)]/4 > 0.

At maximum compensable turn both clocks have *identical* marginals despite the entire underlying spectrum still containing both distinct original frequencies. Joint parity is blind to all these effects. Exact calibrated full Hamiltonian channels (previous two-time theorem) would distinguish these compensators; spectrum or parity matching alone does not.

There is also a phase-insensitive operational curvature/backreaction witness:

    Cov(Z_A,Z_B) = -(1-d²)(c_a-c_b)²/4
                 = -tan²(theta)(c_a-c_b)².

It is always nonpositive, strictly negative at generic calibrated times when nonflat. The magnitude of the oriented turn is exactly reconstructible from this covariance and the two original frequency calibrations, except at their coincident cosine times. Near zero turn the covariance defect and wrong-event probability start at second order. This is a two-register causal-event distinction from the identical unperturbed clock spectrum, not a metric on an emergent physical manifold.

## 3. Coherent clock readout can additionally detect signed relative orientation

The preceding covariance is even in theta. A distinct calibrated clock observable detects the orientation if matter has a known nonzero Y polarization. In the same setup,

    <Y_A X_B>=-<X_A Y_B>
      = [2AB sin(theta)/(R_+ R_-)] sin(R_+ t) sin(R_- t) <Y_m>.

Proof uses the imaginary Pauli-vector term in the same sector propagator product; it is proportional to VU-UV, with opposite sign for the exchanged clock labels. The coefficient in the short-time expansion is 2AB sin(theta) t². This detects the sign of the noncommutative turn, but no sign can be inferred by this particular observable if the mediator is unpolarized in Y. The covariance alone cannot recover absolute handedness. This complements the prior oriented-glove and modular-curvature work: scalar/symmetric statistics can conceal oriented response.

## 4. Promote the compensated turn azimuth to an actual quantum geometry coordinate

A static spectral fit does not yet backreact dynamically. Rotate the matter axes so U=Z_m and let the azimuth of the vector V about U be a genuine periodic quantum coordinate alpha,

    V(theta,alpha)=cos(theta) Z_m
                      + sin(theta)[cos(alpha) X_m+sin(alpha) Y_m].

Keep theta nonzero in the compensated range and use the same constant strengths A,B from section 1. For every alpha the complete static spectrum is identical: no spectral strain in either frequency. Give the coordinate its own supplied rotor inertia M>0 and angular momentum p=-i d/dalpha,

    H_total=p²/(2M) + A X_A Z_m + B X_B V(theta,alpha).

This is one closed time-independent Hamiltonian, with an explicit dynamical geometry degree of freedom. It is not a prescribed classical time-dependent spin rotation. In each exactly conserved X-clock sector (s,t), put z=As+Bt cos(theta), x=Bt sin(theta). The spinor rotating-frame transformation W(alpha)=exp(-i alpha Z_m/2) takes periodic physical wavefunctions to antiperiodic frame wavefunctions because W(2pi)=-I. The transformed Hamiltonian is

    (p-Z_m/2)²/(2M)+z Z_m+x X_m.

The frame angular quantum number q ranges over half-integers. In physical Fourier modes this is precisely the two-dimensional invariant sector spanned by |q-1/2,up>, |q+1/2,down>; equivalently q is the eigenvalue of conserved total angular generator p_physical+Z_m/2. The exact spectrum is therefore

    E_(q,s,t)^± = (q²+1/4)/(2M)
                  ± sqrt[(z-q/(2M))²+x²].

This is genuine reciprocal spin/rotor spectral backreaction in a supplied model: exact static compensation has not eliminated the dynamical relative rotation. The formula is valid at arbitrary finite positive inertia, not just an adiabatic approximation. Higher rotor Fourier cutoffs preserve all interior q blocks exactly.

## 5. Exact adiabatic geometric connection and its dynamical cost

Let R=sqrt(z²+x²), c_chi=z/R for a given clock sector. At large M and fixed q the exact energies expand as

    E^± = ±R + (q ∓ c_chi/2)²/(2M)
               + (1-c_chi²)/(8M) + O(M^-2).

The shift of angular momentum is the Berry connection in this antiperiodic frame; the positive term is the Born-Huang scalar potential. On taking alpha around a physical 2pi circuit, the corresponding adiabatic matter eigenvector holonomy is

    gamma_± = ∓ pi (1-c_chi) mod 2pi.

This is the standard spin-1/2 Berry phase on a latitude circle, here appearing within the native two-clock gate system even though the entire static spectral data are constant along alpha. Both geometrical terms are fixed by the actual matter eigenvectors, not arbitrary fitted phase corrections. Numerically the direct product of eigenvector overlaps around 2001 azimuth samples agrees with the closed holonomy expression. The exact rotor formula also identifies nonadiabatic corrections rather than silently invoking the adiabatic limit in a fast-moving clock.

A further caution concerning universal proper time follows. In fixed conserved q (clock-only observables commute with this generator), use the positive magnitudes R_+(q),R_-(q) in the s=+ and t=± sectors as two spectral frequency proxies:

    a_eff=(R_+(q)-R_-(q))/2,
    b_eff=(R_+(q)+R_-(q))/2.

At zero rotor motion/infinite inertia these are the original a,b. At first order in 1/M,

    delta R_± = -q(A±B cos(theta))/(2M R_±).

For nonzero q and the allowed nonzero turn, equal fractional shifts delta a/a=delta b/b occur iff A²=B²: multiply through to obtain (A+B cos theta)R_-²=(A-B cos theta)R_+², then S=2A² using AB cos theta=ab. Thus generically even a spectrally compensated clock pair in motion has different fractional changes of these **spectral proxies**. The maximal-turn endpoint A=B is an exceptional first-order equality, not an all-order or observational theorem. Because different transition matrix elements may select different bands, we do not identify these proxies with a physical gravitational redshift or a universal local light cone. At theta=0 the rotor decouples and the choice of fixed combined q also includes a spin orientation label, so treating its shifts as physical backreaction would be misleading; this comparison concerns nonzero turn.

## 6. Verification, prior literature and boundaries

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock.py. Exact formulas checked across seven spectral compensation settings including both zero and nonzero orientations and the maximal turn, 280 population/covariance/orientation tests with independently random matter states, 320 exact invariant Fourier rotor blocks over positive finite inertias and half-integer angular momenta, 32 Berry loops each sampled at 2001 azimuth values, and four finite-inertia spectral-mismatch limits. Numerical tests verify the independent closed matrix formulas; the analytic proofs are not numerical inferences. Primary context: Berry, Quantal phase factors accompanying adiabatic changes (1984), https://doi.org/10.1098/rspa.1984.0023; Simon, Holonomy, the quantum adiabatic theorem, and Berry's phase (1983), https://doi.org/10.1103/PhysRevLett.51.2167. The native compensation threshold, clock marginal/covariance theorem and explicit two-clock quantum rotor specialization are the model-specific advances.

We have an exact distinction among operator identification, spectrum matching, relational event observables, oriented holonomy, and dynamical frame backreaction. Nothing here derives a four-dimensional metric, an Einstein action, Newton's constant, the rotor inertia, or a universal equivalence principle. Those need a native gravitational dynamical law beyond this clock model.
