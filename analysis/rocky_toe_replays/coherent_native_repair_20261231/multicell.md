# Native affine cell as an exact two-mode fermion Fock space
## Purpose

The previous transport rank theorem gave arbitrary sign-selective projected odd-CAR transitions at degree five. This pass uses them to obtain a genuine many-cell Hamiltonian with mobile charge, pair creation, and the physical CAR, and separately proves a volume-independent finite-time bound for local observables under unprojected bounded interactions and the stationary penalty. The exact implementation uses endpoint projectors; the approximate theorem removes their need for bounded local observables, not for global code fidelity.

Related established mathematical tools are the [local Schrieffer–Wolff expansion](https://arxiv.org/abs/1105.0675), [prethermalization in closed quantum systems](https://arxiv.org/abs/1509.05386), and [Lieb–Robinson locality for lattice fermions](https://arxiv.org/abs/1705.08553) and [time-dependent quasi-locality bounds](https://arxiv.org/abs/1810.02428). The native affine code and quintic rank are specific to our previous packet.

## 1. Four protected-sector states encode two genuine physical CAR modes

Choose four orthogonal states in one nine-mode affine code cell:

    |00> : hole syndrome i=0, direction d=2, physical N=2
    |10> : neutral direction d=0, physical N=3
    |01> : neutral direction d=1, physical N=3
    |11> : interstitial syndrome i=0, direction d=3, physical N=4.

The occupation of the effective electron modes, n=n1+n2, satisfies

    N_phys=2+n,  q=N_phys-3=n-1,  (-1)^N_phys=(-1)^n.

This last equality matters: it means local odd operators anticommute across cells with the *ordinary physical fermion grading*, with no added Jordan–Wigner spin approximation.

Let W embed these four normalized states into the full local 512-dimensional Fock space. Define the ordinary two-mode lowering matrices a1 and a2 on the four-state basis, including the minus sign a2|11>=-|10>. Then

    B_j = W a_j W†,  P4=WW†,
    {B_i,B_j†}=δ_ij P4,
    {B_i,B_j}=0,
    [N_phys,B_i]=-B_i.

The displayed identities hold on the complete Fock space, not just expectation values in particular states. Orthogonal complement states are annihilated. Exact realization exists as finite ordinary physical CAR matrix units: |s><t| is the product of the creation string for determinant s, vacuum projector ∏(1-n_j), and annihilation string for determinant t in reverse order. This supplies an exact expression with high local body order; no spatially nonlocal term is needed.

A less arbitrary implementation uses the preceding full-rank quintic transition map. Select the two joint hole/interstitial targets for a1 and a2 and solve the 288-row linear system on the 3,357 odd monomials. The compressed target residual is 4.54e-15; each coefficient l1 norm is 5.69234. The underlying attainable exact target follows from the prior modular rank 288. With the exact algebraic solution, P4 A_j P4=B_j. The verifier tests the exact rank-one formulation numerically on all 512-dimensional local operators and the actual quintic transition matrix independently. The CAR residual is 2.22e-16, charge-commutator residual 1.11e-16 and parity residual zero.

Any finite graph of such cells now carries two physical effective fermionic modes per cell with a stationary parent H0=ΔΣ(I-P_x), where P_x may be the full native-sector projector or the selected P4. The B_j preserve the selected sectors exactly, so for arbitrary real times the parent remains active and the dynamics leaves the tensor-product image invariant. The total charge transfer from any bilinear B_i† B_j is one physical microscopic electron, and attaching the ordinary unitary link shifter makes it commute with local Gauss constraints. Local pair terms involving orbital conversion conserve total charge automatically. With P4 insertions this exact construction needs high local-body interactions; it is not a claim that unprojected quintic operators have no leakage, or that the charged sectors correct arbitrary further physical loss.

## 2. Actual interacting many-cell pair dynamics

Use an open chain of L cells, each with two effective fermion modes. The neutral initial state is one occupied valence orbital per cell. Supply a conventional two-band Wilson comparator

    h_onsite=(m+1)σz,
    T=(-σz-iσx)/2, m=.3,
    H=Σ_x c_x† h_onsite c_x + c_x† T U_(x,x+1)c_(x+1)+h.c.
      + g Σ_l E_l².

Because the chain is open with fixed zero exterior fields, Gauss sets E_l=Σ_{x≤l}(n_x-1), and the physical sector at total electron number L has dimension C(2L,L). This is a gauge-field energy, not an independently inserted matter potential. Pair creation occurs when an occupied valence mode hops into an empty orbital in a neighboring neutral cell. Its origin becomes a genuine physical N=2 hole and its destination a physical N=4 interstitial. Repeated motion permits multiple pairs and their annihilation; no conserved positive/negative particle *counts* were artificially enforced.

The verifier explicitly constructs the fermionic many-body matrix, all canonical signs, and updates every oriented electric link at every offdiagonal hop. Exact gauge checks: L=4:480, L=6:10,080, L=8:192,192; all 202,752 pass. At zero field energy it additionally checks positive/negative *native physical defect* occupation probabilities against independent Slater determinant correlations, not merely conduction band occupation. All 9 tests agree to ≤4.31e-15. At nonzero electric coupling this is genuinely interacting Fock evolution, not a one-particle approximation. No state truncation beyond the exact encoded sector is made.

For L=8, total electronic half-filled sector dimension 12,870, time 3:

| g | positive defect density = negative defect density | expected sum E² |
|---|---:|---:|
| 0 | .1135376 | 2.6311899 |
| 1 | .0792759 | .7850312 |
| 4 | .0272900 | .2211700 |

The pair density is suppressed by about 4.16 times, and electric excitation by about 11.9 times in this finite quench. This confirms reciprocal backreaction on mobile matter under gauge-conserving evolution. All lengths, times, and electric coefficients are modeled controls, not constants selected by geometry. Compact magnetic fluctuations are absent on the open chain. The exact encoded-sector simulation is a rigorous reduction of the supplied high-body physical projected Hamiltonian, not a brute-force replay of the entire 72-physical-mode Fock space.

## 3. Three-dimensional Wilson propagation and signed physical charge

Combine two affine subcells per coarse spatial cell. Each subcell carries one conduction and one valence orbital; a permutation orders the four orbitals with both conduction first. At the coarse vertex, physical charge equals n_total-2. With the usual anticommuting matrices α_j=τ_x⊗σ_j and β=τ_z⊗I, choose link and onsite coefficients producing

    h(k)=Σ_j α_j sin k_j + β[m+rΣ_j(1-cos k_j)].

The preceding exact local embedding makes this a finite-range physical fermion Hamiltonian on every such graph. Gauge links can attach to the total charge at each coarse vertex; the two subcells' internal orbital exchanges are neutral under that coarse gauge action. This is not a derivation of the coarse graph or of the coefficients. Free propagation has precisely the continuum Dirac quadratic form to leading order about k=0, and Wilson regulator lifting of the other seven corners.

On a 24³ torus (13,824 coarse vertices, 27,648 affine subcells), m=.3 and r=1, the corner gaps are .3, 2.3 threefold, 4.3 threefold, 6.3. The exact dispersion-squared matrix identity is verified over the entire Fourier mesh with residual 7.11e-15.

Starting with a bare valence-filled product, adding one localized conduction electron gives a rank-one positive difference of one-body covariance. Removing one valence electron gives the corresponding rank-one negative difference. Their signed *excess physical charge* spreads with identical normalized mean squared radii, independently of the evolving background:

| t | positive / negative charge radius² |
|---:|---:|
| 1 | 1.450040 |
| 2 | 5.444068 |
| 4 | 21.372684 |
| 6 | 47.944107 |

The charge wave fronts are ballistic over the tested times. The bare valence product is not an energy ground state and develops conduction occupation even without the added/removed excitation; measuring the excess covariance cleanly subtracts that time-dependent background. The conduction occupation is not itself a measurement of native local hole/interstitial counts; those counts were explicitly computed in the interacting chain above. This is a free 3D regulator, not a full quantum-photon or mirror-decoupled chiral field theory.

## 4. Local-observable strong-parent limit independent of total volume

The earlier global bound 4||V||/Δ loses strength with system size. A different statement applies to local observables without requiring endpoint projection. Consider

    H=Δ N+V, N=Σ_x Q_x, Q_x=I-P_x.

Each Q_x is an on-site projection, all commute; V is a sum of bounded on-site and nearest-neighbor interactions of norm ≤J on a bounded-degree graph. Work in the interaction picture of ΔN. Every local V_X(t)=exp(iΔNt)V_X exp(-iΔNt) retains its original support and norm, independent of Δ. Its Fourier decomposition contains only m=-2,-1,0,1,2. Define V_0 by time averaging. It preserves total violation number N, and in the zero-violation sector its action is exactly PVP.

First restrict to a finite region R. Write v_R=||V_R|| and suppress R in the following. For the oscillatory remainder W(t)=V(t)-V_0 choose primitive

    F(t)=Σ_(m≠0) [(exp(imΔt)-1)/(imΔ)] V_m.

Because each Fourier coefficient has norm ≤v_R, ||F||≤6v_R/Δ. Duhamel's formula compares the exact interaction-picture propagator U with exp(-itV_0). Integrating by parts once, using ||V(t)||=v_R, ||V_0||≤v_R and unitarity, gives

    ||U(t)-exp(-itV_0)|| ≤ (6v_R/Δ)(1+2v_R|t|).

This finite-region bound is nonperturbative in time and does not require a separated global spectrum. An independent finite-chain comparator with explicitly non-number-conserving interactions tests it at 2–5 region cells, 3 penalty strengths and 2 times (24 tests); e.g. five cells, Δ160, t=1, error .0116452 below bound .3194523.

To make the result independent of total volume, take any local observable A supported in X and R the radius-R ball around X (write B_R for this ball). Compare full exact and truncated dynamics, first for the ΔN interaction picture and then for V_0. Standard finite-range time-dependent Lieb–Robinson bounds apply uniformly in Δ because all interaction-picture interaction terms preserve support and norm. In a D-dimensional lattice with bounded degree, there are constants c,C depending only on J, lattice connectivity, D and X, not on Δ or total volume, such that each truncation error is at most C||A|| exp(c|t|-R). This follows by summing the LR commutator bound over boundary terms in Duhamel's formula, absorbing polynomial boundary growth by choosing a larger fixed LR spatial exponent. This is a standard LR bound used here, not a newly proved optimal velocity.

Combining the two truncation errors with the finite-region propagator estimate yields

    ||τ_t^(Δ)(A)-τ_t^(avg)(A)||
      ≤2C||A|| exp(c|t|-R)
       + (12 v_B/Δ)(1+2v_B|t|)||A||.

Here τ_t^(avg) is generated by ΔN+V_0, and v_B≤J(1+z)|B_R|. Rotating A by the removed on-site parent is harmless, since it leaves A's support and norm unchanged. For every fixed t, choose R=ceil(c|t|+2 log Δ) in fixed dimension lattice units (Δ measured relative to a fixed interaction scale). Then v_B grows at most O((log Δ)^D) and the observable error goes to zero at the explicit order O((log Δ)^(2D)/Δ), uniformly in total system size.

In particular, start anywhere in the global native zero-violation space. The averaged dynamics leaves it invariant. For local Q_x, the above bound controls the actual leakage probability at x over every bounded time interval uniformly in system volume. This is a different theorem from global fidelity or uniform lifetime: infinitely many small leakage probabilities can accumulate, and the bound degrades with time. It also assumes bounded interactions. A compact unbounded electric E² term must be treated separately; the theorem as stated is not a volume-uniform estimate for unbounded dynamical rotors. The exact projected implementation of sections 1–3 commutes with the local native projectors even with an unbounded electric energy on its proper domain.

## Replay

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python multicell.py`. NumPy and SciPy. The frozen results include the local 512-dimensional CAR witness, the actual joint quintic coefficient solve, full encoded interacting many-body chain results, 3D Fourier propagation, and finite-region averaging controls. The graph, native parent, selected active directions, Wilson and electric coefficients remain physical modeling inputs. No claim of a completed TOE is made.
