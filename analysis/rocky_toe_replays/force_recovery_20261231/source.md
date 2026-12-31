# Force as reversible recovery: protected logical response, syndrome-work identity and geometric inertia

The user asks whether physical force could arise from information correction itself. We construct a reversible quantum error-subspace Hamiltonian with actual reciprocal mechanical force, then separate three distinct mechanisms: energetic penalties for violated constraints, coherent virtual error excursions that produce a binding energy, and momentum/geometry effects of a moving code projector. We also test code-distance protection of a shared mechanical response. This does not duplicate a supplied linear minimum-norm corrective flow; all forces here follow from an explicit Hamiltonian, with energy or work accounting. The essential limitation is that error correction alone does not prescribe an attractive conservative potential, physical stress-energy, or universal gravity.

Primary context: [Samuel, Born–Oppenheimer and geometry of ray space](https://arxiv.org/abs/2208.03001) describes geometric/adiabatic scalar and vector forces; [quantum geometric tensor and exact factorization](https://arxiv.org/abs/1506.09193) explains metric contributions to slow dynamics. These established principles are not claimed new. The project-specific construction is their realization within an exactly factorized correctable code subspace, an exact force–leakage inequality, recoil/work controls, and the distance-order prediction for logical force differences. Repo searches find earlier recovery, frame and force-residue work, but these controls are distinct from the parallel linear minimum-norm correction.

## 1. Exact fixed-spectrum penalty obstruction

Let P(x) be a differentiable orthogonal code projector, Q=I−P its syndrome complement, and H_pen=Δ Q(x) with constant positive Δ. For an arbitrary normalized physical state ψ, let p=<Q> be syndrome population. Since Q²=Q, differentiation gives Q Q' Q=0 and P Q' P=0, so Q' has only cross-block terms. The reciprocal mechanical force from this penalty is

    F=−Δ <Q'>,
    |F| <= 2 Δ ||Q'|| sqrt[p(1−p)].

This is exact, by splitting ψ into its P,Q components and Cauchy–Schwarz. In particular a perfectly satisfied moving code constraint p=0 has exactly zero static force from a **fixed-spectrum** penalty. Force cannot be obtained merely from the existence of an error-free code or from differentiating a projector while silently staying in its kernel. A nonzero force requires an off-diagonal coherent component, an energy eigenvalue depending on geometry, a nonadiabatic inertial term, or a different interaction. For a degenerate ground subspace a Berry force under motion is possible; that is not a static gradient force.

We checked 200 random Bloch-state controls in the two-level moving-subspace specialization Q=(I−n(x)·σ)/2, n=(0,sin(kx),cos(kx)). The bound becomes |F|<=Δ |k| sqrt[p(1−p)], and the code vector n gives F=0 exactly. This is a general operator inequality; the controls are illustrative.

## 2. A correctable-subspace Hamiltonian with genuine conservative force

Use the three-qubit bit-flip repetition code

    |0_L>=|000>, |1_L>=|111>,
    S1=Z1 Z2, S2=Z2 Z3.

Define Q_i=(I−S_i)/2. The sector S2=+1 has basis |0_L>,X1|0_L>,|1_L>,X1|1_L>; it is exactly logical tensor syndrome. The isometry W into the eight-dimensional Hilbert space obeys

    W† X1 W = I_L ⊗ X_s,
    W† Q1 W = I_L ⊗ (I−Z_s)/2,
    Q2 W=0.

Supply two mechanical coordinates x_1,x_2 with separation coordinate r=x_1−x_2, masses and scalar coupling g(r). In the correctable sector use the full Hamiltonian

    H = P1²/(2M1)+P2²/(2M2) +Δ Q_s+g(r) X_s.

This is exactly identity on the logical factor for all r. It preserves arbitrary logical information, including entanglement with an isolated logical reference, during the full evolution. The physical state can have nonzero syndrome population. A final ideal coherent recovery sends |logical,s> to |logical,0>⊗|s>_anc and necessarily retains the syndrome somewhere, not erased for free. This code protects the named bit-flip error model, not arbitrary single-qubit Pauli errors. The implemented 100 full 8×8 unitary controls verify exp(−it H_spin)W=W[I_L⊗exp(−it H_s)] through the entire correctable subspace.

The exact two syndrome eigenvalues are E_±=(Δ±sqrt(Δ²+4g²))/2. On the lower branch the virtual binding energy relative to uncoupled code vacuum is

    E_−=(Δ−D)/2 <0,  D=sqrt(Δ²+4g²),
    p_s=(1−Δ/D)/2,
    F(r)=−dE_−/dr= 2g g'/D.

In particular g(r)=g0 exp(−r²/(2ξ²)) produces attraction for r>0 on the ground branch and repulsion for the excited branch. The gauge/code structure does not select attraction by itself; occupation and coupling function matter. There is an exact local force relation

    |F|=2|g'| sqrt[p_s(1−p_s)].

For small g/Δ, E_−=−g²/Δ+O(g⁴), p_s≈g²/Δ², force≈2gg'/Δ. It is possible for the logical state to remain **perfectly preserved** although the physical syndrome has coherent virtual occupation and produces an attractive mechanical force. Perfect preservation of logical data is not equivalent to zero leakage into a *correctable* syndrome.

12 exact-form Hellmann–Feynman eigenstate controls check this relation. A pure fixed-spectrum penalty cannot produce static force on its code kernel, but this actual interaction changes the eigenvalue and hence produces binding. Choosing g(r) Gaussian is supplied, not a derived Newtonian potential; it decays exponentially in r².

## 3. Reciprocal work and conservative versus dissipative correction

The full quantum operator above is a conservative two-body Hamiltonian (kinetic positive and spin potential bounded below). For actual recoil simulations use classical reduced mechanical coordinates with quantum syndrome Bloch s, reduced mass μ. The exact hybrid equations for the supplied model are

    rdot=p_r/μ,
    pdot_r=−g'(r) s_x,
    sdot=2 b × s,   b=(g(r),0,−Δ/2).

Total mechanical plus syndrome energy

    E=p_r²/(2μ)+Δ(1−s_z)/2+g(r)s_x

is exactly conserved, and the two bodies have equal/opposite forces by translation invariance (total center momentum independent). The energy derivative of the spin subsystem is g'(r) s_x rdot and cancels mechanical work, without assuming the syndrome stays in its instantaneous lower eigenstate. This is a self-consistent classical–quantum conservative benchmark, not a simulation of a quantized evolving metric.

12 numerical recoil trajectories include three reduced masses, two penalty gaps and both initial branches. Energy drift max 2.47e−11; the lower and upper branches exhibit opposite initial force signs. The finite-duration trajectory may leave its initial branch; population leakage is recorded. This is important because a recovery mechanism driven quickly need not be adiabatic.

Compare instead normalized imaginary-time descent of the syndrome, with the same mechanical force and an added Bloch gradient term

    sdot=2 b × s −2[b−(b·s)s].

The last term preserves pure-state norm and drives toward the lower-energy orientation. It yields the exact total-energy rate

    Edot=−2(|b|²−(b·s)²) <=0.

Thus convergence toward the code by a gradient flow is generally **not** autonomous conservative mechanics. It requires a reservoir, work storage, or some other accounting for the missing energy. Four controls integrate the heat sink explicitly; unitary cases conserve energy, whereas gradient cases discard 2.4822087 or 1.4566321 energy units over the tested trajectories, with first-law residual near roundoff. Mere syndrome minimization cannot stand in for a conservative field equation without this additional channel.

## 4. Moving code projector yields geometric inertia without a static binding potential

There is another way a perfect-energy constraint can affect geometry: kinetic coupling to the projector's frame. Keep the code-syndrome tensor structure, now use a single quantum geometry coordinate x,P with [x,P]=i, U(x)=exp(−ikx X_s/2), and H_pen(x)=Δ U(x)Q_s U(x)†. The two instantaneous eigenvalues are still zero and Δ at every x; no adiabatic static eigenvalue force exists.

The exact unitary gauge transform of the full geometry Hamiltonian is

    U†[P²/(2M)+H_pen(x)]U=(P−k X_s/2)²/(2M)+Δ Q_s.

On the real line the Hamiltonian is translation-invariant in the transformed representation. A periodic comparator can instead use a period where U is periodic; no boundary twist is silently discarded. The exact two dispersions at momentum p are

    E_±(p)=p²/(2M)+k²/(8M)+Δ/2 ± sqrt[Δ²/4+(kp/(2M))²].

Thus the lower band's static energy offset at p=0 is k²/(8M): the usual projected quantum-geometric kinetic scalar energy in this simple texture. The exact quadratic curvature is

    E_−''(0)=1/M−k²/(2M²Δ).

This renormalizes the geometry inertia even though no static penalty gradient exists. At k²=2MΔ the quadratic dispersion curvature vanishes; for k²>2MΔ, p=0 is locally a maximum and the lower-band minima shift to symmetric finite momenta ±sqrt(k²/4−M²Δ²/k²), with positive full Hamiltonian. This is a change of band structure, not a negative physical bare kinetic energy. The eigenstate there has a syndrome admixture in the local code frame. The result is exact in the supplied translationally invariant two-level texture, not merely a Born–Oppenheimer expansion. 12 direct 2×2 eigenvalue/curvature controls cover both regimes.

This is a second distinction important for the TOE: moving protected constraints can change effective kinetic response through their geometry, without creating a static matter mass source. A static error-free code and an arbitrary geometric connection are not sufficient to derive a universal gravitational force.

## 5. Code-distance suppression of logical-state-dependent mechanical force

A larger code provides another useful structural control. Take the n-qubit repetition code with open-chain ferromagnetic syndrome penalty

    H0=Δ/2 Σ_(i=1)^(n−1)(I−Z_i Z_(i+1)),
    H(g)=H0+g Σ_(i=1)^n X_i.

Ground subspace span{|0^n>,|1^n>}. In the named bit-flip direction the minimum logical flip needs n single-site X errors. The global flip X⊗...⊗X commutes with the entire Hamiltonian and interchanges the basis states. For sufficiently small n|g|<Δ/2 the excited penalty sector stays spectrally separated and the effective code Hamiltonian is analytic in the perturbation. Every Feshbach resolvent term contributing to its off-diagonal matrix element contains a product of local X flips separated by diagonal unperturbed syndrome resolvents. Fewer than n flips cannot map the two codewords into one another, so the off-diagonal term starts at order g^n. The symmetry forces equal diagonal shifts. Implicit dependence on the eigenvalue in the Feshbach effective matrix preserves this order near g=0 because the derivative of the diagonal self-energy is perturbatively small there. The lower-order common energy shift begins at second order and is

    E_common=−g² [2/Δ+(n−2)/(2Δ)]+O(g³)
            =−(n+2)g²/(2Δ)+O(g³),

since edge flips cost Δ and interior flips cost 2Δ. Logical force on a mechanical control of g differs between the two parity sectors only at order g^(n−1) times dg/dr. The common force is already of order g times dg/dr. Thus increasing bit-flip distance suppresses **which-logical-state dependence of the mechanical force**, not necessarily the absolute binding itself. This is distinct from the earlier protected gate and decoding calculations.

Nine direct parity-sector exact diagonalizations with Hellmann–Feynman force measurements test n=3,5,7 and g=.04,.08,.16 in units Δ=1. At g=.04 the common force with respect to g is .200198, .280289, .360353 for those n, whereas the absolute parity-force split is .0379905, .000405930, .00000363982, respectively. Relative split drops from .189764 to .00144826 to .0000101007. The normalized split/ g^(n−1) is roughly constant at small g for each n as predicted. Larger displayed g values are comparison controls, not the sufficient small-norm perturbation bound. This is only protected sameness *within a logical family*; different code sizes and penalty scales carry different common responses. It does not derive universal gravitational coupling across particle species. It is not a general distance-n quantum code against arbitrary Pauli fields.

## 6. Energy-response condition and physical limitations

For the two-level binding magnitude |E_−|=2g²/(Δ+D), the exact logarithmic sensitivities are

    ∂log|E_−|/∂logΔ = −Δ/D,
    ∂log|E_−|/∂log|g| = 1+Δ/D,

summing to one. Hence a universal common redshift of both penalty and corrective coupling scales the entire binding energy exactly, while independently straining penalty or interaction does not. This is a useful parallel to our prior hierarchical mass response. The code-protected common mechanical force does not explain why an actual metric redshifts both coefficients, geometry kinetic energy, reservoirs and all other binding contributions together. That condition must be imposed or derived from a more complete variational law.

The strongest constructive lesson is that exact logical information preservation can coexist with a real conservative reciprocal force through coherent excursions into a correctable syndrome. The strongest negative lesson is that correction as gradient descent removes energy; a perfectly satisfied fixed-spectrum penalty has no static force; and moving frame inertia, virtual binding gradients and dissipative recovery are distinct physical effects. None is automatically curvature or a universal gravitational charge. This is a small supplied quantum-mechanical comparator, not a full QEC gravitational action, tensor field, autonomous many-error corrector, or derivation of G.

## Replay

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python source.py. The JSON records 100 exact-form 8D code-isometry evolution controls, 12 static force/leakage identities, 12 full reciprocal motion simulations (max energy drift about 2.47e−11), four conservative versus dissipative work-accounting comparisons, 200 force-bound controls, 12 moving-projector exact dispersion controls and nine force-blindness parity-sector diagonalizations. Analytic identities and perturbative order statements are tested independently of numerical rank guesses. No physical hardware or full repo CI ran.
