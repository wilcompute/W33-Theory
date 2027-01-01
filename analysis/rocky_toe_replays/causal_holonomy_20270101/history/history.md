# Gauge-neutral relational clocks: dynamical phase records, exact clock–entanglement defect and covariant transport

The previous two-clock pass used the spinor clock pair β,γ and a shared neutral reference to derive a phase-independent continuum proper-time response. It still supplied a classical chiral mass phase and a prescribed carrier. Here we quantize that phase as a compact charge rotor, test whether its energy obstructs the clock, and use a true reciprocal quantum-link shift to discover an exact entropy identity for clock disagreement. A separate transport theorem establishes when a sequence of local phase references can represent one accumulated clock.

## 1. Removing the external mass phase: conserved quantum rotor

Let τ be the carrier chirality qubit, n_τ=(1+τ_z)/2. Introduce a q-state compact rotor with electric charge N∈Z/q, shift S|N>=|N+1>. The local gauge-invariant directional mass quadratures are

    B=τ_+ S†+τ_- S,
    G=−i(τ_+ S†−τ_- S).

Each changes chirality and rotor charge oppositely, preserving Q=N+n_τ modulo q. They act exactly as Pauli X,Y in any fixed Q sector; no classical rotor angle or coherent phase state is required. This construction follows the conventional reciprocal charge/link logic of compact quantum gauge models (see [Zohar–Burrello](https://arxiv.org/abs/1409.3085)) and the need to retain quantum reference degrees of freedom ([Bartlett–Rudolph–Spekkens](https://arxiv.org/abs/quant-ph/0610030)).

The carrier Hamiltonian in one helicity comparator is

    H_c=p τ_z + m B + E_R(N),
    E_R(N)=U min(N,q−N)^2/2.

The rotor has a genuine positive electric energy. Unlike a prescribed mass phase, its conjugate charge is dynamical under the mass exchange. We now investigate which clock reference can consistently coexist with that energy.

### Charged reference: rest ticking does not guarantee moving ticking

Let a reference qubit r carry charge n_r=(1+r_z)/2 and couple it by the bare exchange
g(τ_x r_x+τ_y r_y). The conserved charge is then Q=N+n_τ+n_r. In the Q=1 sector the rotor charge is 1−n_τ−n_r. For q≥3 the rotor energy becomes exactly

    E_R=(U/4)(I+τ_z r_z).

Thus a finite physical rotor-energy cost induces a carrier/reference reciprocal interaction. Write δ=U/4. At zero clock coupling and definite r_z=±1, the two positive carrier energies are

    E_±=δ + sqrt(m²+(p±δ)²).

At nominal rest p=0 they are degenerate. The projected offdiagonal reference matrix element is g κ, κ=1−δ/sqrt(m²+δ²), for reference initially r_z=+1. Hence the rest clock completes approximately at π/(2gκ) in the weak limit, despite the rotor energy. But when p≠0 and δ≠0, the two branch energies are different. The clock is off resonance and cannot reliably tick in the weak limit, even with perfectly known total charge.

This is not just a short-time observation. The chosen initial positive branch has isolated gap Δ=min(|E_+−E_-|, 2sqrt(m²+(p+δ)²), sqrt(m²+(p+δ)²)+sqrt(m²+(p−δ)²)). The interaction has norm ε=2|g|. For ε<Δ/2, its perturbed eigenvector has orthogonal leakage norm at most ε/(Δ−ε), by solving the complement component of its eigenvector equation. The initial state remains within norm 2ε/(Δ−ε) of its own phase evolution for all t, so probability of changing reference sector is bounded by

    P_transition(t) ≤ 4[ε/(Δ−ε)]².

Consequently increasing the clock runtime does not repair the off-resonant weak-coupling problem. For q=3,U=.4,m=.7,g=.002, the actual rest transfer at T=914.7655 is .999999256. At p=.5 it is .000124136, with all-time bound .00512685; at p=1.2 it is .000020213, bound .00225035. The ideal charged-reference construction with a flat rotor cost U=0 does not suffer this detuning. The obstruction isolates the importance of actual energy cost rather than assuming an arbitrary classical phase is free.

### Neutral reference: dress both clock quadratures with the same mass exchange

Instead give the reference **zero axial charge**, couple via

    H_int=g(B⊗X_r + G⊗Y_r).

The conserved Q=N+n_τ now does not depend on reference occupation. In every fixed-Q sector the rotor electric energy gives only a common constant and shifted directional detuning,

    p_eff = p + [E_R(Q−1)−E_R(Q)]/2,
    const = [E_R(Q−1)+E_R(Q)]/2.

The exact sector isometry therefore maps the full quantum-rotor/reference Hamiltonian to

    const + p_eff τ_z + m τ_x + g(τ_x X_r+τ_y Y_r).

This is precisely the previous autonomous two-reference model with p replaced by its physically dressed detuning. Positive carrier dispersion is E=const+sqrt(p_eff²+m²), current velocity ∂_p E=p_eff/sqrt(p_eff²+m²), and its weak internal rate D=m/sqrt(p_eff²+m²)=sqrt(1−v²). Rest calibration is at p_eff=0, not at an incorrectly imposed common canonical p=0 across rotor charges. The finite-g clock spectrum and its finite-strength corrections are inherited exactly from the previous two-axis model.

Thus the neutral clock coupled to the **same gauge-invariant dressed mass exchange** resolves the moving-clock detuning even with nonzero rotor energy, without a counterterm or a preferred classical mass phase. This is a sectorwise operational result; mixtures of different charge sectors do not automatically define one rest clock. Spin/momentum geometry and the form of the rotor mass interaction are supplied.

The verifier constructs the entire 4q-dimensional rotor+carrier+reference Hamiltonians, checks all modulo-charge matrix elements, exact sector intertwiners and full dynamics. It tests 189 parameter settings, q=3,5,7, multiple charge sectors and positive rotor costs. Largest full-vs-sector time-evolution norm residual 1.10e−11 (long weak-clock times). For the neutral q=3,Q=0,U=.4 and g=.002 examples, transfer at predicted proper-clock completion is .99999999996 at p_eff=0, .999993218 at p_eff=.5 and .999992039 at p_eff=1.2.

## 2. A reciprocal quantum-link shift is not a classical external gauge background

Consider a ring of L sites, one moving charge-one composite carrier, a fixed opposite charge at site zero, and q-level quantum electric links. The exact Gauss law is

    E_{i−1}−E_i = δ_(i,x)−δ_(i,0) mod q.

Every configuration is uniquely determined by x and one winding field, so the physical sector has Lq basis states. Forward translation S_g moves x→x+1 and increments E_x by one. It preserves every Gauss equation and is a genuine unitary permutation of the joint matter/field states. In particular S_g^L increments all winding fields; S_g^(Lq)=I. The field changes reciprocally with matter, rather than being a fixed external link angle.

For n=cos a, μ=sin a, qutrit rotor directional kick δ, and an external comparison twist k, define D_g=exp(−i(k+δ)) S_g. The gauge-coupled Dirac update in the *dressed* directional doublet is

    U_0 = n diag(D_g,D_g†) − i μ( cosδ X + sinδ Y )⊗I_g.

Here the rotor is the internal charge-dressed pair from the previous section, and the transported composite has total charge one; all internal orientations have the same net charge. An onsite rotor kick changes the mass phase and shift phase as shown, while preserving the Gauss sector. The update remains unitary by the exact paired-shift algebra. Unlike a fixed classical link field, S_g acts on the whole quantum position+electric space.

If link electric dynamics is absent, S_g is a conserved reference and diagonalizing it reduces U_0 to the previous two-component dispersion at every shift eigenphase. In its positive quasiphase band, the projected current and the two projected dressed clock quadratures commute and satisfy the exact operator identity (P is the band projector)

    (P V P)^2+(P X P)^2+(P Y P)^2=P.

Here V=i U_0† ∂_k U_0 is the operational twist current. Because the static countercharge defines a reference site, it is a ring current comparator rather than a measurement of continuum group velocity of an isolated relativistic particle.

Now supply actual gauge electric dynamics between ticks:

    U_ε = exp(−i ε H_E) U_0,
    H_E=(1/2) Σ min(E_i,q−E_i)^2.

This preserves Gauss and unitarity but generally fails to commute with S_g. The commutator norm is exactly the largest electric-energy difference under one link increment, since S_g is a permutation. Thus finite electric response is distinct from quantum-superposed pure shift transport. We verify the free-link band identity and its failure under a genuinely reciprocal electric kick in the full physical matter/gauge configuration space.

## 3. Exact clock metric defect equals chirality–gauge entanglement

There is a surprisingly strong result even when U_ε has nontrivial electric dynamics. From the split-shift factorization, differentiation with respect to the twist k gives the exact operator identity

    V=i U_ε† ∂_k U_ε = (Z+U_ε† Z U_ε)/2.

The derivative inserts the forward-direction projector after the update and subtracts the backward-direction projector before it; their difference is the displayed average of Z. The electric kick commutes with Z and is independent of the twist, so it does not alter this identity.

For *every stationary eigenstate* Ψ of U_ε, expectation of U_ε†ZU_ε equals expectation of Z. Therefore

    v=<V>=<Z>,
    c_1=<X>, c_2=<Y>.

The clock quadratures are exactly measurable as quasiphase derivatives of the local dressed onsite perturbations exp(−igX) and exp(−igY). Let ρ_τ be the reduced directional density matrix from this globally pure state. The Bloch purity identity then gives

    1−v²−c_1²−c_2²
         =1−|Bloch(ρ_τ)|²
         =2(1−Tr ρ_τ²).

This is exact even with dynamical electric kicks. The clock metric defect is a precise **entanglement quantity**, not a mysterious coefficient: the scalar proper-rate norm inferred from current fails because the gauge/position reference stores directional information. In pure shift eigenmodes the directional state is pure and the previous metric identity holds; with electric fluctuations it can become highly mixed.

Across 25 full matter+field Hamiltonian-update settings (L=3,4,5; q=3,5,7; ε=0,.02,.1,.4,1), the velocity pre/post operator residual is ≤3.34e−16 and the entropy-defect identity residual ≤2.67e−15 in every quasiphase eigenstate (both branches). The largest physical dimension is 56. Finite-difference tests of the two onsite clock quasiphase derivatives agree to below 1.8e−9. At ε=0 the projected operator identity agrees below 9.4e−14. At L=4,q=7,ε=.1 the worst stationary defect is .955148; at ε=1 it is .994222. These are finite compact quantum-link examples, not continuum gravity or electromagnetic propagation. No identification of the entropy defect with Einstein curvature is made.

## 4. Assisted recovery: retaining the gauge reference restores the coherence coordinate, but disturbs dynamics

Write a pure chirality+gauge state as a matrix A of size 2×N, whose reduced directional state is ρ=A A†. Its Bloch data are (c_1,c_2,z). Put D_0=sqrt(1−z²), c=c_1+i c_2. The mixed state's observed clock norm |c|≤D_0. We can exactly decompose ρ into two equally weighted pure states with the *same* directional imbalance z and phases

    θ_±=arg(c)±acos(|c|/D_0).

Their transverse coherence magnitudes both equal D_0, and their average transverse complex component is c. This is the maximal possible average clock norm over any pure-state decomposition with that mean z, since sqrt(1−z²) is concave.

By the [Hughston–Jozsa–Wootters ensemble theorem](https://doi.org/10.1016/0375-9601(93)90880-9), a coherent measurement in a suitable basis of the purifying subsystem can realize that decomposition. Explicitly form C with columns ψ_±/sqrt2. For full-rank ρ, C C†=A A†, and B=A^+ C has orthonormal columns. The two relevant measurement vectors on the purifying subsystem are their complex conjugates. This is an explicit basis construction, not a postulated decoherence inverse.

One need not discard the outcomes: apply a phase rotation conditioned on that gauge-record basis which aligns both θ_± to arg(c). This unitary disentangles the directional doublet from the gauge reference and restores its pure transverse clock magnitude D_0 while preserving directional z exactly. The clock phase reference captured by the gauge correlations is in principle recoverable.

However, this is not an automatically generated local force: the required measurement/control basis is generally nonlocal in the gauge/position sector. The corrected state need not be stationary or have the same true step current V despite unchanged directional coordinate z. We explicitly verify this cost rather than identifying the recovered coordinate with physical proper time. For 20 nontrivial electric-kick examples, basis orthonormality residual ≤1.71e−14 and recovered purity agrees with one to ≤4.3e−15. In the L4,q7,ε1 worst branch, coherence increases from .053771 to .998555 at fixed z, but actual step current changes from −.053732 to −.0500748 and the single-step return infidelity from an eigenstate is .667227 after correction. Gauge reference recovery is an operational quantum-information resource, not an exact stationary repair of dynamics.

## 5. Transporting a common clock requires an actual phase connection

Suppose an effective neutral reference sees local equatorial clock axes

    H_ref=g D(t)[cosθ(t) X + sinθ(t) Y].

The magnitude D(t) alone does not determine elapsed-clock population: equal intervals about θ=0 and θ=π undo one another even though their durations are positive. A continuous covariant reference transport adds h_z Z with h_z=dotθ/2. In the co-rotating frame R_z(θ)=exp(−iθZ/2), this exactly cancels the derivative term and leaves gD(t) X. In discrete form, between steps j and j+1 use the local reference transporter

    T_(j+1,j)=R_z(θ_(j+1))R_z(θ_j)†.

The total reference update is then R_z(θ_final) exp(−i g ΣD_j X) R_z(θ_initial)†, so its population reads accumulated proper-count magnitude independent of phase history. The transport is another supplied reciprocal control here; a dynamical spacetime connection is not derived.

For two intervals with rotation angles a,b and residual mismatch Δ after any transporter, the exact reference completion probability from |0> is

    P_1 = sin²b cos²a + cos²b sin²a
          + 2 sin a cos a sin b cos b cosΔ.

This equals sin²(a+b) for all angles if and only if Δ=0 modulo 2π. Therefore exact common-clock additivity over arbitrary local intervals requires actual phase alignment. A nontrivial holonomy around a loop makes it impossible to choose one globally parallel reference phase at every link. The statement concerns this equatorial clock protocol, not all possible non-Abelian transport laws.

The transporter can be coherently controlled by quantum phase labels; there need not be classical observation of the phase path. In a two-interval experiment with a=b=π/4 and a quantum mismatch register, after tracing the register the completion is exactly (1+Re <exp(iΔ)>)/2. This is a Wilson-like phase agreement witness. For q=5 and weights (.1,.2,.3,.25,.15), measured completion .381598 equals the expression using Wilson mismatch real part −.236803. Coherent controlled alignment restores completion one. Across 200 random multi-interval paths, covariant transport residual 1.12e−15; untransported error can reach .938969. A scalar completion measurement sees cosine; an oriented phase measurement or second quadrature is needed for its sign.

## 6. Replay and scope

Run `OPENBLAS_NUM_THREADS=1 python history.py > history.json` with NumPy/SciPy. The verifier constructs explicit local charge-rotor sectors, quantum-link Gauss bases, reciprocal shifts, electric kicks, actual eigenphase clock derivatives, entropy/purity identities, assisted reference recovery and quantum phase-transport controls. All tests passed.

The central new result is the exact stationary relation
1−v²−c_1²−c_2²=2(1−Trρ_τ²), which ties a clock-current metric defect to actual entanglement with quantum gauge records in this finite local automaton. A neutral reference dressed by the same mass exchange is compatible with nonzero rotor energy, whereas the naive charged reference can tick at rest yet fail when moving. Reference transport and coherence recovery reveal real additional resources, not freely interchangeable scalar clocks.

The gauge group, supplied local Dirac update, composite charge, external comparison twist, rotor and clock couplings remain model choices. The ring current is not a derived physical spacetime velocity in three dimensions; the electric-link experiment does not establish a photon, continuum deconfinement, gravitational field equation, universal clock coupling, or autonomous production of its reference connection. No validated TOE is claimed.
