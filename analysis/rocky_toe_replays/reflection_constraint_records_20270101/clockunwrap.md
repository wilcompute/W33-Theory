# Proper time from a two-record comparison and positive exchange-clock Hamiltonian

Builds on foamclock.py's honest integer ray durations in the flat d=4 Coxeter null foam and the earlier energy-branch obstruction (tree/exchange and local energy ambiguity reports). Latest parallel Pass 13179 (252d01c7 and corrected PDF c1abe035) keeps the bare time coordinate real in its proposed signature continuation. Nothing below rotates that clock variable or assumes the metric is derived by analytic continuation. We construct a distinct operational, relational interval comparator and a supplied positive Hamiltonian coupling that demonstrably resolves a specific integer-time energy aliasing problem. It is not yet a universal mechanism coupling physical matter to gravity.

## 1. Two null history records determine the timelike endpoint interval

Choose a geometric rest-frame time unit. A finite future null-exchange history consists of unit-tick null steps (1,n_t) with |n_t|=1, including the honest subdivisions of the previously reflected rays. Let T be the number of global reference ticks and X=sum_t n_t the displacement. The endpoint timelike interval is tau=sqrt(T²-|X|²), in units with geometric null speed one. For each tick make a qubit record whose pure Bloch vector is n_t. Its mean density operator is

    rho = (I+(X/T) dot sigma)/2.

Sample two independent copies of this history record (equivalently draw independent uniformly weighted tick labels, with their conditional direction states). The two-qubit singlet projection Q_s has probability

    p = tr[Q_s (rho tensor rho)]
      = (1-tr(rho²))/2 = det rho
      = (T²-|X|²)/(4 T²).

Thus

    tau = 2 T sqrt(p).

The two-tick comparison distinguishes timelike and null displacement despite identical T and makes the lost normalized-state scale explicit: T is needed along with the singlet probability. Neither classical count nor normalized record alone determines tau. This is the familiar qubit purity/swap identity and spinorial determinant rewritten as an explicit history measurement; see Ekert et al., https://doi.org/10.1103/PhysRevLett.88.217901 and standard spinor-Lorentz discussion. It is not a claim to discover the Minkowski determinant or Bell measurement.

In the K4 ray coordinates of the uniform signed null star, G=I_4-J_4, the original spatial directions have pairwise dot -1/3. For any nonnegative integer local ray-count vector m,

    tau²= -(4/3) m^T G m = (8/3) sum_(i<j) m_i m_j.

Under each exact reflected frame F with F^T G F=G, let h_i=sum_a F_ai, x_i=sum_a F_ai n_a. The global clock count is T=sum_i h_i m_i, and the corresponding Bloch directions x_i/h_i have probabilities h_i m_i/T. Although the singlet probability alone varies under boosts, 4 T² p equals the same invariant quadratic form exactly. This is a finite operational model of interval invariance, with actual integer-reference durations. Lorentz covariance of a state normalized as a probability requires its discarded scale to be retained by the count. No independent spin-frame clock can generally set all directional durations equal, as foamclock.py already proved.

This comparator measures the ideal inertial endpoint interval, not the accumulated proper time *along the original null zigzag*. Every microscopic null segment has zero proper length; regrouping the endpoints into a coarse timelike displacement need not preserve segment lengths. For piecewise future timelike displacements A,B, the inverse-triangle relation tau(A+B)>=tau(A)+tau(B) follows from their two-by-two positive matrices or the Lorentz Cauchy-Schwarz inequality, with equality for parallel timelike vectors. The 100 random count-pair checks and collinear controls verify this. Thus a proper-time-of-a-worldline law requires selecting physically relevant blocks or a limiting trajectory; it is not obtained just by measuring global endpoint duration.

The purification used in the replay is a coherent tick-label register and a qubit, compressed into four ray labels with amplitudes sqrt(h_i m_i/T) (identical repeated ticks have the same direction state). The pair lives in 64 dimensions. It can be prepared from the known history distribution; it is not cloning an unknown quantum history, and no automatic autonomous memory-writing provenance is asserted.

## 2. An actual positive Hamiltonian with proper-time clock rate, requiring no sqrt coupling term

Let |Psi> be the prepared pair purification, P=|Psi><Psi|, and Q the qubit-singlet projector tensored with the two label identities. For 0<p=<Psi|Q|Psi><1, form orthonormal bright vectors g=Q Psi/sqrt(p) and b=(I-Q) Psi/sqrt(1-p). The two-dimensional span is invariant under both projectors. A simple supplied sum of two positive comparisons is

    H_c=P+Q.

It is positive on the entire pair Hilbert space. In the active basis (g,b),

    H_c = I + [[p,sqrt(p(1-p))],[sqrt(p(1-p)),-p]].

Its two eigenvalues are exactly 1±sqrt(p). The gap is therefore Delta_c=2 sqrt(p)=tau/T. No square-root coefficient or separate adjustable scale per clock has been put in the Hamiltonian. The two comparison terms have the same unit coefficient, and the gap arises by diagonalizing their noncommuting sum. Repeated application of exp(-i H_c) at the integer reference clock step produces the relative phase N Delta_c. For a straight coarse history with the calibrated invariant velocity, this relative rate gives its proper interval after N reference ticks. At null p=0 there is no splitting of distinct active clock branches, which is consistent with zero endpoint proper time. A finite preparation/reflection cost, identification of the relevant straight coarse motion, and the equal comparison strengths are supplied design decisions; no primitive autonomous assembly of P and Q is proved.

As an independent purely discrete diagnostic, the product (2P-I)(I-2Q) has active eigenphases ±phi with phi=2 asin(sqrt(p)), so tau/T=2 sin(phi/2). This is the usual amplitude-amplification rotation (Brassard et al., https://arxiv.org/abs/quant-ph/0005055). It is not itself a linear proper-time Hamiltonian, which is why the *sum* of positive projectors is consequential here. For the history using two distinct tetrahedral rays once each, p=1/6 gives cos phi=2/3, while the balanced four-ray history gives p=1/4 and phi=pi/3. Their ratio is irrational: if phi/pi were rational then 2 cos phi would be a rational algebraic integer, whereas 4/3 is not. Thus the discrete comparison clocks have no exact common finite period, but finite-dimensional noisy observations cannot resolve arbitrary unbounded history lengths.

There is a metrological cost to invariant interval measurement. At fixed tau and known T, the independent Bernoulli observations of Q have Fisher information I_tau=1/[T²(1-p)]. Large Lorentz boosts dilute p and raise the shot budget for fixed relative precision quadratically with T. The coherent additive-projector gap scales as 1/T, so coherent comparison of that gap likewise needs growing exposure duration or resources. Neither invariant geometry nor the existence of a finite pair register gives a free precise clock.

## 3. Conditional operational energy unwrapping with equal INTEGER global exposures

Take a positive system Hamiltonian H_sys whose local energy eigenvalues E are initially observable only modulo 2pi from the bare one-reference-tick unitary exp(-iH_sys). The prior exact counterexamples remain correct for black-box access to this unitary alone. Add a new supplied reciprocal interaction H_joint=H_sys tensor H_c with the physical comparison clock above. It is also positive if H_sys is positive. On an energy eigenstate its two bright clock branches acquire phases at rates E(1±sqrt(p)); their relative phase after N integer global ticks is E N Delta_c. A coherent equal branch superposition, read in both Ramsey quadratures, yields exp(-i E tau) after N=T ticks. This does not require applying a fractional time evolution of the isolated H_sys. The new interaction is an additional physical resource: it exposes the microscopic energy generator itself, not only its black-box update.

In fact two histories with EXACTLY THE SAME reference exposure T=4 suffice:
    
    m_A=(1,1,1,1): tau_A=4,
    m_B=(2,2,0,0): tau_B=sqrt(32/3).

Their proper interval ratio alpha=tau_A/tau_B=sqrt(3/2) is irrational. If two real energies produce identical complex relative phases for both histories, then (E-E') tau_A and (E-E') tau_B are both integer multiples of 2pi. Irrationality forces E=E'. This proves exact branch identifiability within the supplied coupled model, despite equal integer global exposure times. The actual unitary test evolves the full 64D comparison Hamiltonian against a scalar test-energy eigenvalue and checks both Ramsey quadratures. Even E and E+2pi (exact bare-update aliases) give distinct proper-time signals. This is not an external rescaling of the clock or a chosen log branch of the bare unitary; the pair projectors define a different interaction.

Finite precision restricts that conclusion. Suppose the first complex phase is known and the remaining energy aliases differ by 2pi m/tau_A. The second phase angular separation is delta_m=2pi |m/alpha-round(m/alpha)|. For n=round(m/alpha), the nonzero integer |2m²-3n²|>=1 gives the rigorous lower bound

    delta_m >= pi/[alpha(2|m|+alpha/2)].

For bounded alias index this gives a nonzero margin, but it vanishes with the bound. Exact finite-range census finds minimum separations .00528887 through 1,000 aliases and .0000539737 through 100,000. A numerical decoder using candidates from -1000 to +1000 correctly distinguishes all 120 noisy trials at angular noise below one quarter of the actual minimum pair separation (.00029716 radians). No uniform precision guarantee across unbounded energies is possible: irrational phase windings come arbitrarily close. If only one Ramsey quadrature is available, extra sign ambiguity may also occur.

The supplied energy coupler is the indispensable ingredient. Extra reference clocks, ancillary phases and controlled copies of the original **integer-tick black box** cannot distinguish H_sys from H'_sys whenever their observed step unitaries coincide: every circuit built from identical oracle operators and known operations is identical. Our comparator does not evade that theorem, because H_joint explicitly depends on H_sys before exponentiation. It demonstrates a precise kind of extra physical interaction that could remove the old energy ambiguity if derived from native exchange dynamics. Nothing yet establishes that stress-energy couples universally to this two-record clock, nor achieves an autonomous universal proper-time standard or removes the need for a dimensionful reference energy.

## 4. Replay

Run OPENBLAS_NUM_THREADS=1 python clockunwrap.py. The replay checks 677 exact Lorentz reflection frames through radius six and seven ray-count histories (4,739 invariant interval cases). The largest squared-interval mismatch after numerical singlet reconstruction is reported in the JSON. 100 reverse-triangle cases and collinear controls, full 64D comparator and projected phase identities, 48 actual reciprocal energy-clock Ramsey evolutions (max residual 3.94e-14), exact integer phase-separation bound through 100,000 energy aliases and 120 bounded noisy decoding trials all pass. No complete TOE, cosmological clock arrow, proper-time coupling of interacting chiral matter, physical constants or experimental validation is claimed.
