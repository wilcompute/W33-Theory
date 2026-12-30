# Paired vacuum: supersymmetric parent and a full-frequency gravity obstruction

Baseline 136acf3f (Life v0.69), reviewed Passes 13148–13151 and the prior sea.md (1f31f5e). Parallel 13148 finds its supplied mixture's zero-point response is not gravity; 13149 constructs a four-dimensional Regge comparator; 13150–13151 develop conditional geometric entanglement balance, and the last pass also supplies a successful relaxation rule. Here we derive a different, fully specified finite operator result. It does not negate those conditional constructions.

## 1. Exact symmetry-enforced pairing

Let H be any real symmetric, invertible finite matrix; N>0 diagonal. Use canonical bosons x,p, CAR fermions c, and H_N=√N H√N. Define D=p−iHx and the odd charge Q=c†√N D. Since H is symmetric the D_i commute, hence Q²=0. Because [D_i,D_j†]=2H_ij and D†ND=pᵀNp+xᵀHNHx−Tr(NH), the CAR/CCR identity gives

    ½{Q,Q†}= ½(pᵀNp+xᵀHNHx) + c†H_N c − ½Tr(NH).

Thus the previously proposed B oscillator and filled sea, with precisely the local trace subtraction, have a common local supersymmetric quantum-mechanical parent. For finite-range H and on-site N, the charge is a sum of local odd terms and the stiffness range is at most twice that of H. This is the quadratic member of standard supersymmetric mechanics (Witten, https://doi.org/10.4310/jdg/1214437492); new here is its explicit relation to the project's paired lapse proposal.

Use x=√N y, p=N^(-1/2)π and diagonalize H_N by real orthogonal rotation. For signed eigenvalues λ_i with ω_i=|λ_i|, the total Hamiltonian is Σ ω_i[n_b + n_f] for λ_i>0 and Σ ω_i[n_b+1−n_f] for λ_i<0. Unique zero-energy ground, fermionic sea filled exactly in negative modes, excitation gap min ω_i, Witten index (−1)^(#negative modes). Every positive-energy eigenstate is paired by Q/Q†. This exact frozen cancellation is independent of all values of N and H while a spectral gap persists. No derivation of this supersymmetry from the native exchange law or of its physical particle content. In particular complex H cannot be naively counted as half a realified oscillator set.

Eight direct CAR/Fock-matrix comparisons on interior oscillator input columns (avoiding top two artificial cutoff levels) give max nilpotence residual 1.34e−15 and anticommutator residual 1.78e−15. Exact identities themselves use the full canonical algebra.

## 2. Lapse and strain decouple at every frequency despite static cancellation

Let N=I+ε F, H→H+δ G, real symmetric F,G (diagonal F in site basis). Work in signed eigenbasis of H. For one occupied λ=−a and empty λ=b, a,b>0, the normalized transition amplitudes induced by F,G are

    fermion:   v_f=(b−a)F_ba/2 + G_ba,
    oscillator: v_b=−√(ab)F_ba+(b−a)G_ba/(2√(ab)).

The oscillator amplitude follows by substituting x_i=(a_i+a_i†)/√(2ω_i), p_i=−i√(ω_i/2)(a_i−a_i†) into the derivative of B. For same-sign distinct oscillator pairs there is no lapse vertex, while the strain vertex is (λ_i+λ_j)G_ij/(2√(ω_i ω_j)). Diagonal two-boson states use this latter formula divided by √2. Fermions have only occupied–empty transitions. Both mixed terms at each occupied–empty energy cancel exactly: (b−a)/2 − (b−a)/2=0. The summed squared strain vertex at opposite signs is (a+b)²/(4ab)|G_ba|², exactly the same formula as same-sign distinct pairs. The positive-frequency dynamic quadratic kernel is spectral response after static subtraction (linear source, no additional derivative source terms):

    K(iν)−K(0)=2 Σ Δ |v|² ν²/[Δ²(Δ²+ν²)].

The full static energy equals zero after subtracting ½Tr(NH), including simultaneous lapse and strain. Consequently

    K_FF(iν)=ν² χ_F(iν)/4,
    χ_F(iν)=2 Σ_(a occupied,b empty) (a+b)|F_ba|²/[(a+b)²+ν²],

    K_FG(iν)=0,

    K_GG(iν)= (ν²/4) Σ_(i,j)
        (ω_i+ω_j)|G_ij|²/[ω_iω_j((ω_i+ω_j)²+ν²)].

The strain frequency kernel includes all ordered pairs, with proper half weight on the normalized diagonal two-boson states. It does not depend on signed eigenvalues beyond their magnitudes in a fixed eigenbasis. Its quadratic form is strictly positive for every nonzero G at ν≠0. The lapse form is positive semidefinite, vanishing exactly iff F commutes with the occupied projector. Polarization gives the matrix bilinear extension for multiple source profiles. In the low-frequency limit, the strain inertia is ¼ Σ |G_ij|²/[ω_iω_j(ω_i+ω_j)], positive. Uniform strain G=H has a nonzero inertia ⅛Σ 1/ω_i; uniform clock change F=I does not induce transitions. Static or equal-spectral agreement therefore cannot enforce a constrained gravity kinetic term.

Consequence: the exact pairing is a useful vacuum cancellation mechanism, but NOTHING in this bare matched sector produces a spatial static stiffness, and its lapse–strain kernel vanishes, including the cross term required to enforce the linear Einstein scalar curvature constraint. Its unconstrained strain inertia cannot generate an indefinite DeWitt kinetic form. This does not rule out auxiliary constraints, shifts, derivative couplings, unmatched sectors, or genuine gravitational SUSY; it does rule out promoting the frozen-pair cancellation alone to the complete Einstein action. Kubo https://doi.org/10.1143/JPSJ.12.570 supplies the response framework. Stress/strain contact terms and Ward identities in a physically different setting are discussed in https://arxiv.org/abs/1811.08443.

The direct finite-oscillator Fock calculation used 32 random systems of 2–5 signed modes, 128 frequencies, without relying on the closed expression for vertices. Max spectral sum residual 3.55e−15, mixed kernel 2.22e−16, comparison to all-positive H strain kernel 3.55e−15, simultaneous finite static cancellation 3.11e−15.

## 3. A shift Ward identity that can actually be enforced

Let O(t) be a time-dependent real orthogonal basis, K=dot O Oᵀ skew. Transform N→ONOᵀ, H→OHOᵀ and transform both boson coordinates and fermions. The instantaneous matter Hamiltonians are unitarily equivalent, but using those Hamiltonians alone generally creates particles. For exact moving-frame covariance, add iK to the fermionic one-particle H_f and pᵀKx to B; each equals i dot U U† on its many-body Hilbert space. This yields the exact evolution U(t) exp(−it H_0) U(0)† when the underlying static canonical Hamiltonian H_0 is fixed. For a closed pure basis-motion pulse, no excitation is generated. Infinitesimally a rotation O=e^(sA) has strain G=[A,H], hence nonzero bare positive strain kernel; the derivative shift cancels the excitation amplitude because its full vertex in the interaction picture is a total temporal derivative. This is an internal-frame Ward completion, not a proof of the ADM lapse/shift algebra.

Numerical check H=diag(−1,1.7); O(t) rotation angle .3 sin²(π t/3), t in [0,3]. Without shift, fermion excitation probability .1152557806; with shift 1.77e−12 (numerical norm). Oscillator without shift .00922609514 (cutoff ten), with shift 4.41e−15; cutoff 6/8/10 shows convergence. In the exact Fock space shifted excitation vanishes analytically. This is a decisive control for any proposed emergent time-frame dynamics.

## 4. Separate Lorentzian observer test from Euclidean average

Parallel 13151 fits Euclidean S⁴ areas and argues all observer balances imply Einstein. A finite Lorentz-invariant probability on the unit future hyperboloid does not exist; a positive average u⊗u cannot equal the indefinite Lorentz metric, since any null covector has strictly positive squared contraction with timelike u. Its Euclidean area experiment is therefore a different statement. The every-observer route is conditional (Jacobson https://doi.org/10.1103/PhysRevLett.116.201101).

For real symmetric tensor S in signature (−+++), use rest contraction p0=S00, six axial probes p_i± at u=γ(e0±ve_i), and three pair probes p_ij at u=γ[e0+v(e_i+e_j)/√2]. Exact inversion:

    S0i=(1−v²)(p_i+−p_i−)/(4v)
    Sii=((1−v²)(p_i++p_i−)/2−p0)/v²
    Sij=((1−v²)p_ij−p0−√2v(S0i+S0j)−v²(Sii+Sjj)/2)/v².

If all ten are C then S=−Cg. If all differ from C by at most ε, errors satisfy |δS00|≤ε, |S0i|≤(1−v²)ε/(2v), |δSii|≤(2−v²)ε/v², |Sij|≤(2+√2)(1−v²)ε/v². The off-diagonal bound follows by canceling p0 and expressing Sij in terms of p_ij minus the quarter sum of the four axial probes, plus the axial odd parts. Small v gives poor conditioning. Inverting 96 arbitrary tensors at four speeds gives residual 1.09e−14; noisy controls stay within bounds. A non-tensor contamination .9 v²(v²−.4²) vanishes on all ten v=.4 calibration probes (including rest) but shows .14553 mismatch at v=.7. Fit at one speed therefore never suffices; nonparallel moving sources and independent boost speeds must be checked. No actual discrete Lorentzian ball-entropy operator was supplied by 13151, so this is a reconstruction diagnostic, not a derivation of that operator.

Replay `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python vacuum.py`. All numerical certificates passed. No full repository CI, real hardware, continuum Newton constant or new physical gravity claim.
