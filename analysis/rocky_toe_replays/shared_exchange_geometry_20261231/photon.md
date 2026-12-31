# Compact electromagnetic energy current as exact local-clock-order curvature

## Scope and literature

This is a microscopic bridge, independent of the preceding Euclidean Villain scaling argument. It uses the standard [Kogut–Susskind compact Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395) on an open strip and the [multi-time consistency condition](https://arxiv.org/abs/1309.1103) (Petrat–Tumulka). The repo-scoped GitHub commit search for "multi-time clock curvature" returned no hits; that is not proof of absence. Previous packet t's local energy-budget clocks and protected relative phase are complementary: they supplied no dynamical electromagnetic energy density. Here the actual compact electric and plaquette terms provide it. This is pure gauge U(1), not an autonomous quantum-gravity construction.

## 1. A gauge-invariant microscopic clock curvature

On an open strip of N adjacent squares there are exactly N independent cycle fluxes n_i∈Z. Link fluxes are their oriented plaquette boundaries, E=B n, so Gauss holds identically. Horizontal edges have E=±n_i, interior vertical edges E=n_i−n_(i+1), and outer vertical edges E=±n_i. Let S_i raise n_i by one, and e,K>0. The actual compact gauge Hamiltonian decomposes into local positive-electric and magnetic energies H=Σ_i H_i,

    H_i=D_i−K(S_i+S_i†)/2,
    D_i=e/2 [2 n_i² + L_i + R_i],
    L_i=n_i² at the left end, otherwise (n_i−n_(i−1))²/2,
    R_i=n_i² at the right end, otherwise (n_i−n_(i+1))²/2.

An additive K per plaquette makes each magnetic term nonnegative without changing any result. Each shared-link energy is split equally. No weak-field approximation to cos is used. All formulas hold on the finite-support rotor core; the numerical replay uses gauge-exact open flux truncation, not wrapping or a unitary finite rotor.

The Heisenberg local energy continuity equation is exact:

    dH_i/dt = Σ_(j adjacent i) J_(j→i),
    J_(j→i)=i[H_j,H_i]=−J_(i→j).

This is a gauge-invariant lattice energy current (a Poynting-type operator, not yet a relativistically normalized stress tensor). Suppose independent canonical clock momenta p_i commute with all H_j, and propose stationary local-clock constraints C_i=p_i+H_i. Then [C_j,C_i]=[H_j,H_i]=−iJ_(j→i). Any joint solution must be annihilated by all these currents, so arbitrary physical flux states cannot be represented. The two-clock path-dependence is exactly the current, not an unrelated phenomenological curvature.

For two plaquettes, [H_2,H_1] has the oriented matrix element

    ⟨0,1|[H_2,H_1]|0,0⟩=eK/8.

It comes entirely from [−K S_2/2,D_1] with D_1(0,1)−D_1(0,0)=e/4. Thus the prepared gauge-physical state ψ=(|0,0⟩+i|0,1⟩)/√2 has ⟨J_(2→1)⟩=eK/8. The clock-order rectangle

    W(t)=exp(+itH_2) exp(+itH_1) exp(−itH_2) exp(−itH_1)
        = I + i t² J_(2→1) + O(t³)

is an operational phase-sensitive current discriminator. A Ramsey control of the two schedules reads Im⟨W⟩/t²→eK/8. With e=1,K=.8,M=2 the current expectation is .1 and at t=.003125 the measured ratio in ED is .0999993811. Setting e or K to zero nulls it. The negative pulses and Ramsey ancilla are supplied controls, not autonomously implemented exchanges. Phase contrast is gauge invariant even at finite cutoff.

## 2. Exact long-support repair cost, not just a locality guess

There is a flat but order-chosen multi-clock repair. Define U(t_1,t_2)=exp(−it_2 H_2)exp(−it_1 H_1) and A_i=i(∂_i U)U†. Then A_2=H_2, A_1=exp(−it_2 H_2)H_1 exp(+it_2 H_2), and ∂_2 A_1=−i[H_2,A_1]. Hence C_i=p_i+A_i, with p_i=−i∂_i, commute; the derivative terms cancel the current commutator. This is an explicitly selected ordering/connection, not a physical lapse principle. For N clocks the same ordered-product construction makes A_1 conjugated by every later factor.

The following propagation formula quantifies the resulting operator growth. Define Q_2=[H_2,H_1], Q_r=[H_r,[H_r,Q_(r−1)]] for r≥3. Then

    ⟨0,1,1,…,1 | Q_N | 0,0,…,0⟩ = (eK/8)(−eK/4)^(N−2).

Proof: the shift on site 2 in Q_2 has coefficient c_2(n)=K[D_1(n+e_2)−D_1(n)]/2, independent of n_3, and c_2(0)=eK/8. The other shift direction and site-1 shifts cannot contribute to the stated final shift vector, since no later H acts by shifts on sites 1 or 2. Inductively the relevant branch of Q_(r−1) is S_2…S_(r−1)c_(r−1)(n), independent of n_r. In its first commutator with H_r, the D_r difference at fixed n_r contains −e n_r/2 from the shared edge (n_r−n_(r−1))². Its first commutator with V_r vanishes in that branch. In the second commutator only V_r's positive shift acting on that linear coefficient can generate the required new +1 shift. The finite difference contributes exactly −eK/4 times the previous coefficient, still independent of n_(r+1). Other branches cannot alter already fixed shift directions. This proves the formula on the infinite-rotor finite-support core; it also holds for the tested open truncations because the target shifts and the contributing matrix elements stay within the cutoff.

The coefficient of the chronological connection A_1 in the mixed Taylor monomial t_2 ∏_(r=3)^N t_r² is therefore (−i)^(2N−3)Q_N/2^(N−2). Its specified vacuum-to-flux matrix element is nonzero at arbitrary N. No uniformly strictly finite-support description of this particular exact conjugation repair can hold for all clock offsets and chain lengths. Operator propagation is a high-order effect; analyticity does not assert instantaneous measurable signaling, and this proof does not rule out a different local geometric/constraint repair with additional degrees of freedom.

Sixteen sparse chain tests N=2…6, cutoffs M=1,2, and two positive coupling pairs agree to 1e−10; all link incidence and Gauss identities pass exactly. Four ED current/holonomy tests include electric-only and magnetic-only null controls. Time derivative of the flattened connection also matches commutator transport (finite-difference residual <1e−7).

## Consequence for shared metric and clock program

The same compact flux Hamiltonian produces electromagnetic dynamics, energy continuity, and a clock-order holonomy. Thus heterogeneous local tick schedules need a dynamical ordering/connection resource if they are to support arbitrary propagating electromagnetic states. In a continuum metric theory the analogous hypersurface deformation algebra should supply spatial displacement generators, not simply demand commuting scalar constraints. The explicit microscopic operator derived here supplies a current target for constructing those displacements; it is not yet the full ADM structure function. Clock momentum, canonical time, the strip geometry, coupling e,K and controls are supplied. No independent-clock flatness, unique spacetime metric, fixed-coupling 3+1 acoustic pole, universality of gravitational coupling, or native W33 mapping follows. Next test is a local auxiliary shift/geometry field whose generator absorbs the current without suppressing it and whose commutators close beyond first order.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
