# Chiral winding across representations and an error-transparent continuous gauge frame

**Intake.** The preceding `chord_information_20261230/chiral.md` established a single fundamental S³ winding crossing on the finite positive quadrature regulator, forcing compensating flow elsewhere. Its `gauge.md` established exact 2T covariance but leakage during continuous transversal rotation. Incoming `record_polar_20261230/anomaly.py` concerns hidden-axis incidence geometry rather than fermion anomalies; parallel Pass 13152 (cfe4c9c) advances relational clock/gravity dynamics, not chiral spectral flow. We extend both prior obstacles, while distinguishing a positive controlled mechanism from genuinely local interacting gauge dynamics.

## 1. Exact S³ winding index for arbitrary SU(2) representation

Let orbital spin j=n/2, gauge isospin I=m/2, spin Pauli σ. The same winding-one continuum comparator in a left-invariant frame is

    D(s) = 3/2 + 2σ·J + 2sσ·I,   0≤s≤1.

At s=0 decompose J with spin 1/2: energies n+3/2 (multiplicity (n+2)(m+1)) and −n−1/2 (multiplicity n(m+1)). At s=1 first decompose J+I into k/2, k=|n−m|,|n−m|+2,...,n+m, each once by Clebsch–Gordan; each k contributes k negative states. Include the untouched regular-representation index of dimension n+1. The net downward spectral crossing count in this entire orbital block, which is exactly the difference in negative inertia between endpoints, is

    ΔN_−(n,m)=(n+1) max(m−n,0).

Indeed for n≥m, the endpoint sum of negative states is n(m+1); for n<m it is m(n+1). The endpoint spectra are both invertible. Summing over all n gives

    SF_down(I)= Σ_(n=0)^(m−1)(n+1)(m−n)
              = binomial(m+2,3)
              = (2/3) I(I+1)(2I+1)=2T(I).

This is exact **net** spectral flow, not necessarily the individual signed crossings for each representation; high orbital blocks cannot add net flow. The sequence 1,4,10,20,35,56,84,... is the tetrahedral/Pascal sequence, now appearing as a representation index rather than a count coincidence. There are infinitely many orbital blocks but only finitely many nonzero net contributions for any fixed representation. Direct diagonalization of 286 endpoint spectra for 0≤m≤10, 0≤n≤12 agrees with exact angular-momentum predictions, maximum residual 1.155e−13. This index is established by anomaly theory; the project extension is its elementary derivation and replay in the same S³ orbital architecture. The relevant winding is π3, not the π4 global gauge-anomaly test.

Anomaly compatibility does not imply zero **unweighted** spectral flow. For the project's trinification branching 27 of E6, the weak SU(2) sees six left doublets: three colored Q with 6Y=1, two colorless negative-hypercharge doublets 6Y=−3 and one positive-hypercharge doublet 6Y=3. The remaining fifteen dimensions are weak singlets. Therefore one background winding pumps six crossings in the same direction, with zero weighted hypercharge and even parity; the mixed SU(2)^2 U(1) anomaly cancels while the common number current is anomalous. A finite-dimensional continuous *number-conserving* one-particle Hamiltonian path with gauge-equivalent invertible endpoints still has net zero flow, regardless of mixed-anomaly cancellation. A weak SU(2)- and hypercharge-preserving quadratic regulator for this specified 27 must supply net six compensating upward crossings, or fail endpoint equivalence or intended continuum flow. This is an extension of the previous one-fundamental diagnostic, not a universal interacting chiral no-go.

## 2. A neutral interacting crossing comparator needs only quartic terms

Take the six crossing modes with integer hypercharges q=(1,1,1,−3,3,−3), labeled c1,c2,c3,c4,c5,c6. These are the three color copies and one negative lepton-type doublet, plus an exotic vectorlike pair. Let A=c1† c2† c3† c4† and B=c5† c6†. Both preserve hypercharge and fermion parity; A is a color determinant, B a color singlet. The algebraic crossing Hamiltonian is

    H(E)=E(N−3)−g4(A+A†)−g2(B+B†).

The two even terms have disjoint supports and commute. On each r-mode group, r=4 or 2, the vacuum/full subspace has eigenvalues ±sqrt((rE/2)^2+g_r²); all intermediate states are untouched, with energies E(k−r/2). Thus the full six-mode ground is unique, neutral, even and has a rigorous gap

    Δ(E)=min(sqrt(4E²+g4²)−|E|, sqrt(E²+g2²))
        ≥ min(sqrt(3)g4/2,g2).

The gap is uniform for all real E. As E changes from large positive to large negative the occupations change from nearly empty to nearly full. The four-mode block is minimally quartic for this task: no proper nonempty subset of charges (1,1,1,−3) is neutral, and a parity-preserving quadratic neutral term cannot change the number of the three colored Q modes (none has an opposite charge in the six-mode register). Number-conserving terms cannot change the total charge-neutral occupation between the empty and full states without a ground crossing. The quartic comparator avoids this by relinquishing common fermion number, precisely the conservation law the continuum spectral flow violates. The pair sector can change by a quadratic neutral term. This realizes the required selection rule in an exactly solvable finite Fock subspace.

For g4=.7 and g2=.9, all 401 full 64-dimensional Fock spectra agree with analytic energies and gaps to 7.55e−15. Minimum gap sampled .6062257748, exact bound .6062177826. The unique ground neutrality/parity residuals are below 7e−16, and all eight color generator commutators vanish to numerical precision (matrices here have integer/Gaussian-integer entries). The familiar continuum 't Hooft QQQL interaction suggests the color/weak/Lorentz invariant local field contraction for the quartic channel; however the *projected crossing-mode* construction is not a local regulator on a 3D lattice. This explicitly supplied pump is a useful mirror-sector target because it preserves residual color/hypercharge while absorbing the six-mode number change. Weak gauge transformations generally move the background and its mode basis; exact gauge covariance on the full lattice, anomaly inflow with dynamical links, unwanted higher modes, gauge endpoint equivalence of the full many-body problem and actual microscopic generation of the pump remain open. A direct fundamental QQQL interaction could also affect baryon stability, so its physical origin/rate cannot simply be assumed.

## 3. Exact protected continuous SU(2) frame using all error sectors

The earlier exact five-qubit 2T frame leaks under ordinary one-body rotations. Instead of trying more transversal gates, use the perfect code's **entire** 32-dimensional Hilbert space. With codespace projector P, standard logical Pauli L_i=X^⊗5,Y^⊗5,Z^⊗5, and the 16 error representatives E=I and all 15 single-site Pauli operators, write

    M_i = Σ_E E L_i P E.

The sixteen rank-two subspaces E P E are mutually orthogonal and exhaust the physical Hilbert space. On each one the indicated generator acts exactly like the original logical Pauli, with the same orientation: M_i E P=E L_i P. Consequently M_i M_j=δ_ij I+i ε_ijk M_k, and continuous SU(2) rotations act identically in every correctable syndrome.

This is stronger than static code preservation. Suppose a one-site Pauli E strikes at an arbitrary time during H=n·M/2. Evolution before and after satisfies the exact identity

    e^(−i(θ−φ)n·M/2) E e^(−iφ n·M/2) P
      = E e^(−iθ n·L/2) P.

Standard ideal syndrome recovery exactly removes that fault, independently of its time. Any one-site error in the linear span of I,X,Y,Z is handled by linearity and recovery. Concatenation is not necessary for this finite protected frame. This is not ordinary transversal covariance; the Hamiltonian is an explicitly supplied multispin interaction.

The generator has an unusually sparse exact expansion. For P=(1/16)Σ_(s∈stabilizer) s, a Pauli word W=L_i s of weight w is conjugated by E with total sign 1+3(5−w)−w=16−4w. Therefore

    M_i = Σ_s (1−weight(L_i s)/4) L_i s.

Each axis has exactly ten weight-three and six weight-five signed Pauli words, with coefficient +1/4 for w=3 and −1/4 for w=5 (the sign convention includes stabilizer word phases). The weight-five terms are unavoidable under this strong transparency condition: any alternative H with the same logical action in every syndrome, up to possibly distinct scalar energies per syndrome, differs by Σ_E a_E E P E. This span is exactly the stabilizer algebra, with no logical-coset Pauli words, so the six weight-five coefficients cannot be canceled. A weight-three-only encoded logical rotation can preserve the zero-syndrome code yet need not be transparently correct after mid-rotation faults.

All 256 syndrome-projector pair tests and full generators are exact in ordinary binary floating arithmetic because entries are dyadic/Gaussian-dyadic. Direct Pauli expansion confirms each multiplicity. 1,200 interrupted rotations (five axes, three angles, five fault times, sixteen errors) recover the desired logical rotation with maximal residual 4.91e−17. Thus the obstruction to exact continuous gauge-frame protection is not absolute: a finite frame can realize arbitrary SU(2) and have perfect single-fault transparency, at the cost of genuine five-body controls. This does not protect gauge link-label errors, faulty syndrome extraction, errors during a synthesis of these many-body Hamiltonians from smaller pulses or multiple faults. It supplies a concrete control target, not derived Yang–Mills dynamics from information exchange.

## Sources and replay

Primary sources:
- F. R. Klinkhamer and C. Rupp, [Sphalerons, spectral flow, and anomalies](https://arxiv.org/abs/hep-th/0304167).
- K. S. Babu, B. Bajc and V. Susič, [Trinification from E6 symmetry breaking](https://arxiv.org/abs/2305.16398).
- [Electroweak vacuum angle and explicit QQQL operators](https://arxiv.org/abs/1507.00654).
- R. Laflamme et al., [Perfect Quantum Error Correcting Code](https://doi.org/10.1103/PhysRevLett.77.198).
- B. Eastin and E. Knill, [Restrictions on transversal encoded quantum gate sets](https://arxiv.org/abs/0811.4262).

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Script body executed successfully with frozen JSON. No full CI/hardware. All supplied paths, representation choices, strengths and projectors are explicitly modeled, and no experimental TOE or local chiral regulator is claimed.
