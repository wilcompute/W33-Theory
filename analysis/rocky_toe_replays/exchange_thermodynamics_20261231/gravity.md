# A common Gaussian quantum record for clock and signed five-channel normal shear

The previous mixed-radiation+TT inverse uniquely reconstructs the conformal metric, tensor momentum, and radiation from maximal-slicing lapse α and signed physical normal shear B=−K^i_j, but α alone cannot distinguish even differing mass flux. Here construct an explicit local quantum sensing comparator that encodes both quantities in one pure three-mode record, has an optimal six-direction real tensor frame, and uses actual time-oriented homodyne statistics rather than unsigned energy moments. The encoding and its calibration are supplied: neither W33 nor Einstein dynamics has yet been shown to prepare it. The result is an identifiable quantum target and a serious statistical conditioning warning, not a claim that nature already uses this instrument.

## One state, two kinds of records
With [q_i,p_j]=iδ_ij and ℏ=1, use the normalized pure Gaussian wave function
 Ψ_(s,C)(q)=(2πs)^(-3/4) exp[−q·q/(4s)+i qᵀCq/2],
 where s>0 is scalar clock record, C real symmetric traceless signed shear record. The physical calibration is s=α, C=−B=ψ_conformal^-6 A (opposite normal-shear sign matches preceding code). This is a three-oscillator quantum state of local record variables; they are not the physical coordinate metric. Its covariance is
 Vqq=s I, Vqp=s C, Vpp=I/(4s)+s C².
 It is pure exactly, V J V=J/4. State C and −C have identical q and p marginals, clock, energy of any separate q- or p-only quadratic detector, but opposite cross covariance. All directions of C are accessible with a reference phase. The squared overlap is det(I+4s²C²)^(-1/2): at finite encoding strength it is generally nonzero, so one unknown copy cannot deterministically distinguish both signs.

Implement free readout U(t)=exp(−it p²/2) or equivalently homodyne quadrature q_n+t p_n. Its outcome distribution is exactly normal with zero mean and variance
 V_n(t)=s+t²[1/(4s)+s nᵀC²n]+2ts nᵀ C n.
 Measuring between opposite signed readout times (or calibrated opposite phases) gives
 [V_n(t)−V_n(−t)]/(4ts)=nᵀ C n.
 The readout time/phase sign is essential; averaging both directions erases signed shear. These are distinct preparation copies measured destructively at different settings, not two simultaneous sharp measurements on the same unknown quantum state. Free readout is supplied, unlike physical normal-time evolution; the use of p as phase reference is explicit.

## Optimal five-channel orientation reconstruction
Use six icosahedral antipodal axes n_i=(0,1,±φ),(1,±φ,0),(±φ,0,1) normalized, φ=(1+√5)/2. Their squared pair dot products are 1/5. The traceless dyads Q_i=n_i n_iᵀ−I/3 have Gram entries diagonal 2/3, off-diagonal −2/15, hence eigenvalues 4/5 fivefold plus one zero. They yield the exact reconstruction
 C=(5/4)Σ_i (n_iᵀ C n_i) Q_i.
 This is a rotationally covariant rank-five oriented normal-shear readout; its singular values are all √(4/5). It is optimal in the precise equal-weight Euclidean tensor-frame conditioning sense: every six unit-direction traceless-dyad frame has total squared lengths 4 in the five-dimensional space, thus minimum squared singular value ≤4/5, attained here. Under a common frame rotation both n_i and C rotate and all data remain invariant; the apparatus fixes relative axes, not absolute orientation. The six directions are an actual geometry rather than fitted five coordinate numbers. This is related to the user's prior icosahedral geometry, but not an equivariant W33 carrier derivation.

The pure-state quantum Fisher matrix for s and the five coefficients of C in a Frobenius-orthonormal traceless basis is block diagonal: F_ss=3/(2s²), F_C=2s² I5, cross terms vanish. This follows directly from derivatives of Ψ and Gaussian fourth moments; general background [Šafránek Gaussian quantum estimation](https://arxiv.org/abs/1801.00299). The measurement outcomes have nonzero sampling error; for known zero-mean Gaussian variance v, the mean-square estimator from M shots has variance 2v²/M exactly. Therefore the variance-difference shear estimate at fixed s has variance (V_+²+V_-²)/(8 M t² s²); scalar calibration adds uncertainty. Fisher bounds concern repeated identical states and do not imply compatible simultaneous saturation of all parameters.

## Coupled gravitational inversion under actual quantum statistical samples

Use the previous n21 finite Dirichlet mixed radiation+TT Einstein initial-data fixture. Encode its exact α and signed physical shear into one local three-mode state per node. The noiseless readout reconstructs every tensor component to 1.67e−16 in that supplied calibration. At the strongest node, the two opposite-shear states have squared fidelity .750287697, despite identical unsigned marginals. The previous nonlinear inverse then applies:
 (L diag α+3 diag α L)ψ + α(C:C)ψ⁵/2=(1+3α)b,
 with known unit boundary. Recover A=ψ⁶ C and radiation from the Hamiltonian constraint. Positive conformal solution uniqueness is the previous M-matrix theorem. For noisy quantum data this inverse gives a candidate; it need not satisfy TT and nonnegative radiation.

Numerical Monte Carlo draws exact Gaussian sample variance laws via chi-square random variables (means known zero). Each node uses six t=0 variance settings aggregated for α and six +t, six −t settings with t=.8. Thus 18 times M signal copies **per node**, not one photon or one system run. At M=10⁴,10⁶,10⁸:
- shear relative error .280386,.0279545,.00279028;
- TT tensor relative error .244048,.0242620,.00242056;
- conformal max error .00627425,.000685138,.0000611607;
- radiation relative error 12.1014,1.21126,.122666;
- negative reconstructed radiation-node fraction .46647,.22773,0;
- periodic spectral TT divergence ratio (L2 derivative norm / tensor L2 norm) .940712,.0966202,.00955431.
This is severe elliptic source-recovery noise amplification due spatial derivatives of the reconstructed metric. It is not an experimental forecast for the universe: shot counts, widths, per-node independent state copies and calibration are illustrative chosen units. A proper physical constrained readout would require a prior or regularization enforcing nonnegative matter and TT momentum, and would have to quantify new bias. Naive local shot-by-shot recovery doesn't automatically satisfy constraints. The gravitational field remains the finite-domain mixed spectral TT/FD Hamiltonian comparator, not full discrete ADM dynamics; no asymptotic mass or microscopic quantum gravity prediction is claimed.

Run OPENBLAS_NUM_THREADS=1 python gravity.py. The result integrates a calibrated signed quantum channel with the exact nonlinear constrained inverse; it tells us what a native W33 record must achieve, but explicitly does not show that this preparation or readout is native exchange dynamics.
