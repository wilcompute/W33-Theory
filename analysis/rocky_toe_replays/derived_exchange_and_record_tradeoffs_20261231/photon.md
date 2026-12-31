# Physical polarization memory from the same gauge-electric exchange: topology, Fibonacci response and acoustic bounds

## Scope and relation to previous results

Jan01l proved a nonperturbative all-frequency acoustic sandwich for elementary magnetic dipole hopping when an independent physical integer polarization record r has supplied charging energy μ||r||²/2. This pass constructs that physical cost using the *same gauge-electric kinetic term as the photon*, from ordinary local charge transfer and Gauss constraints. It also identifies a Fibonacci hierarchy of electrostatic memory stiffness, and a pure-gauge obstruction. This is a supplied local enlarged architecture, not a derivation of the common electric stiffness U itself or a derivation of the observed constants.

Background: [Kogut–Susskind, Hamiltonian formulation of Wilson lattice gauge theories](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.11.395); [Doyle and Snell, Random Walks and Electric Networks](https://www.cs.cmu.edu/~15859n/RelatedWork/DoyleSnell.pdf) for Thomson's established energy-flow principle; [Sulejmanpasic–Gattringer Villain formulation](https://arxiv.org/abs/1901.02637) for integer gauge fields. Repo searches "capacitor", "effective resistance polarization", "integer flow memory", "Gauss penalty" found no directly matching prior capacitor proof. Latest substantive parallel 10da6748 Life v0.140 incorporates elementary-dipole acoustic bounds and protected charged matter; Pass13167 90aca0f is reserved. We retain the distinction between this enlarged Hamiltonian and ordinary compact cosine or the original gauge-equivalent Dirac-sheet model.

## 1. Physical local capacitor realizes polarization and its energy exactly

At each primal face introduce a small auxiliary charged gadget: one compact U(1) link with integer electric flux z, two endpoint charge rotors with N_s,N_t integer. Orient Gauss constraints

    N_s=z, N_t=−z.

The physical basis is J|r>=|N_s=r,z=r,N_t=−r>. A local gauge-invariant charged transfer (product of an endpoint raising, compact link raising, opposite endpoint lowering) changes (N_s,z,N_t)→(N_s+1,z+1,N_t−1). Thus on the physical subspace it is exactly integer record shift T:r→r+1. Couple the face lifted magnetic field to this gauge-invariant physical flux,

    b=Cx+2πz.

Use the same primitive quadratic electric term U/2 E² on every bulk/auxiliary electric link. Then its restriction is

    J† (U z²/2) J = U r²/2.

The full local neutral-sector Hamiltonian is exactly the Jan01l physical polarization model with μ=U, no separate polarization coefficient:

    H=U||E_T||²/2+K||Cx+2πr||²/2+U Σ_p r_p²/2−h Σ_p(T_p+T_p†).

A local actual unit charge transfer simultaneously changes magnetic charge on adjacent cubes by ±1. The earlier acoustic bounds therefore apply at all hopping amplitudes with

    K_eff=KU/(U+4π²K).

In particular for ν=s√λ there is positive volume-uniform electric response at fixed U,K,h. The Wilson influence functional sandwich also applies. The capacitor has an observable gauge-invariant electric flux and endpoint charge; it is *physical memory* rather than a gauge-equivalent Dirac sheet. No penalty imposed directly on r is needed under the stated shared electric stiffness assumption.

The price is explicit: the auxiliary compact rotor has unbounded integer electric spectrum, extra local charge degrees and a supplied coupling of flux z to the magnetic face. The quadratic electric term itself is a modelling choice (the U(1) quadratic Casimir is natural but gauge invariance alone does not forbid other functions). The equality of auxiliary/bulk U is a primitive common-law assumption, not discovered here. Restricting nine flux levels r=−4..4, the direct 729-state product census yields nine Gauss physical states and all 16 outward-allowed signed single-transfer checks preserve Gauss and the exact flux energy. Boundary clipping is a finite test, not the unbounded theorem.

## 2. Any local capacitor graph: geometry determines the effective penalty, with a quantized charging staircase

Let an auxiliary fixed finite connected graph have terminals s,t and interior Gauss constraints zero. Its integer oriented electric flux z obeys

    G z=r(e_s−e_t).

In a spanning tree gauge choose p a unit terminal path and Z an integral fundamental-cycle basis. Then z=r p+Z n, n integer; this is a bijection of physical integer flows (the chord entries recover n). Write F=[p Z], u=(r,n), Q=F^T F. The sole electric term is U u^T Q u/2. The graph need not be a tree. In continuous flow relaxation, fixed record r costs exactly

    min_n (U/2)||r p+Z n||² = (U/2) R_st r²,
    R_st=(e_s−e_t)^T(GG^T)^+(e_s−e_t)
        =1/[(F^TF)^-1]_(00),

Thomson's effective resistance. The quantum record geometry dictates the coefficient, not a new adjustable μ per face.

Allow bounded local translations T_v of u arising from terminal Wilson paths and internal electric flux loops, with nonnegative hopping magnitudes. Their Trotter kernel is the Fourier coefficient of exp[2δ Σ_v h_v cos(v⋅θ)] and is nonnegative, positive definite on the integer increment group. Thus precisely the Jan01l weighted-Gaussian Poisson proof applies on the full integer flow lattice, including cycle coordinates. Integrating continuous variables in the proof minimizes the auxiliary quadratic form over extra coordinates, producing

    K_eff = K U R_st/(U R_st+4π²K).

For arbitrary translation strengths h_v, the same two acoustic propagators bound χ_E and the same Wilson-current inequalities hold with this K_eff, even though the exact integer energy need not be a quadratic function of r. The proof is uniform for fixed finite gadgets of bounded shape/size; a family with R_st tending to zero loses its bound.

Examples, exact rational values verified by independent Laplacian/Schur inversions on eleven graph controls:

| Capacitor | R_st=μ_eff/U |
|---|---:|
| One link | 1 |
| Two-link and three-link chain, frozen interiors | 2 and 3 |
| Triangle | 2/3 |
| Diamond (two length-two paths) | 1 |
| Three length-two paths | 2/3 |
| Tetrahedron K4 | 1/2 |
| Császár skeleton K7 | 2/7 |
| Szilassi skeleton Heawood, adjacent pair | 13/21 |
| Heawood, same bipartite side | 6/7 |
| Heawood, cross-side nonadjacent | 19/21 |

The tetrahedron's exact two-terminal capacitance value lies between the Császár complete-vertex skeleton and the Szilassi adjacent-face-dual skeleton. The latter resistance is 13/6 times the former (and the tetrahedron is not their arithmetic mean). This is an actual common electric-energy functional applied to the user's complementary toroidal geometries; not a proof that one polyhedron physically oscillates into the other. Symmetry selects R once geometry/terminal orbit are supplied.

For m parallel paths each of length ℓ, integer Gauss allocations distribute r into m nearly equal integers. If r=m a+b, 0≤b<m,

    min ||z||² = ℓ(m a²+2ab+b)
              = (ℓ/m)r² + (ℓ/m)b(m−b),

with binomial(m,b) minimizing flows. Hence the integer charging law has an exactly periodic shell correction to its continuous geometric quadratic. This supplies a direct binomial/Pascal count of degenerate electrostatic memory arrangements, without treating the degeneracy as a new fundamental constant. The diamond and three-path cases were verified for all r=−6..6 plus exact integer minima of simpler capacitors. Exact positive-Gaussian controls include the link, triangle and diamond with six two-time integer-flow simulations (up to2401 paths), 48 dynamic Wilson bounds.

A long path translation is a composite Wilson string, not automatically a primitive nearest-edge operation. If all interior charges are forced zero, no individual edge hop changes the terminal record on a path of length>1 while remaining in the physical restricted subspace; the verifier explicitly checks this for two links. One needs a local charge-transfer sequence with interior charge storage or a supplied path interaction. The next construction uses actual local storage and avoids this growing support.

## 3. A local exchange chain with mobile interior charge produces an exact Fibonacci penalty

Instead of requiring each interior charge zero, give each interior node its own local charge storage, implemented as a one-link auxiliary capacitor to a charge reservoir. For ℓ main edges z_1,...,z_ℓ, Gauss fixes the interior storage fluxes to z_i−z_(i+1) (up to sign). Use the same electric stiffness U on both main and storage capacitors:

    H_mem=U/2 Σ_(i=1)^ℓ z_i²
             +U/2 Σ_(i=1)^(ℓ−1)(z_i−z_(i+1))².

This is a positive local electric-memory graph with no extra stiffness coefficient, under the same-electric-law assumption. The physical magnetic polarization is the first main flux r=z_1. Every z_i is an independent integer coordinate with exact Gauss embedding into neighboring charge-storage states. A unit z_i shift updates its adjacent stores and endpoints; it is local of fixed support at most one main link and two storage stubs, independent of ℓ. One may realize it by a fixed-support gauge-invariant product of Wilson charge transfers between reservoirs. We do not assert this composite equals one bare edge hop without synchronizing its local storage checks; no path-length-dependent body order is needed.

Let Q_ℓ=I+D_chain^T D_chain. Define m_ℓ=1/(Q_ℓ^-1)_(11), the continuous normalized charging coefficient of r. Eliminating the last ℓ−1 fluxes by local quadratic minimization gives the exact recurrence

    m_1=1,  m_(ℓ+1)=1 + m_ℓ/(1+m_ℓ) = (1+2m_ℓ)/(1+m_ℓ),

hence

    μ_eff/U=m_ℓ=F_(2ℓ)/F_(2ℓ−1) → φ.

The first exact coefficients are 1,3/2,8/5,21/13,55/34. This is a nontrivial appearance of the Fibonacci/golden-ratio hierarchy from minimizing a local gauge-constrained exchange-memory energy, rather than inserting φ directly or matching a number. The continuum minimizing profile also obeys the interior difference equation 3z_i−z_(i−1)−z_(i+1)=0, so for a semi-infinite chain z_i/r=φ^(−2(i−1)). The same geometry selects a memory attenuation scale and its effective polarization coefficient. Neither is asserted to equal a measured physical coupling.

All integer charging coordinates remain dynamical. Positive-definite local shift kernels on this full integer flux lattice give the same Gaussian-domination proof and hence

    K_eff(ℓ)=K U m_ℓ/(U m_ℓ+4π²K),

at arbitrary shift amplitudes of fixed finite ℓ. Thus the golden-ratio limit is an exact response bound of a supplied recursive physical memory. The bound is uniform in spatial volume and chain depth (m_ℓ≥1); this is not yet an infinite-chain Hamiltonian construction.

Verifications: exact inverse and Fibonacci formula through ℓ=16, 96 integer minima for r=1,2,3,5,8,13 via dynamic programming. Clamping all z into [0,r] cannot increase either absolute energy or differences, so that finite DP is a global integer minimum for r≥0. At ℓ=16,r=13, exact minimum norm squared 274, continuous 273.447744..., one optimal integer profile (13,5,2,1,0,...). Six full two-time positive-definite shift controls through ℓ=3 (15625 paths at ℓ=3) verify another 48 Wilson sandwich tests. These finite controls support the exact analytic theorem, not a substitute for it.

## 4. Matching the supplied magnetic matter loop to the same electric memory

Previous dart-matter work induces a triangular Wilson stiffness from six-step circulation. For a massive six-dart loop with Δ mass and hop t,

    E_6(φ)=−Σ_(k=0)^2 sqrt(Δ²+2t²+2t² cos((2πk+φ)/3)),
    K=E_6''(0).

At small t, K=3t^6/(8Δ^5)+O(t^8/Δ^7). We recomputed the exact second derivative at five t with Δ=1. For the illustrative common stiffness U=Δ, using one auxiliary link gives K_eff/K=1/(1+4π²K/U) and relative lower acoustic cone scale sqrt(K_eff/K). At t=.1 exact K≈3.569617e−7, relative lower .999992954; t=.5 K≈.002250215, relative lower .95833859; t=1 K≈.03004854, relative lower .67631373. Thus a weak induced magnetic term plus same electric memory gives a quantitatively tight acoustic spectral-response sandwich without selecting an independent polarization coefficient. It does not keep the *absolute* photon speed fixed as t decreases (bare sqrt(UK) tends to zero), does not derive K/U or nature's unit conventions, and does not equate the static dart loop with a microscopic real-field Hamiltonian beyond the supplied model. The relevant research target is selecting the primitive electric scale and matter hopping jointly.

## 5. Pure gauge obstruction and finite-memory limitation

There is an exact reason the extra physical capacitor matters. In the prior pure Dirac-sheet representation (a,n)~(a+2πm,n−Cm), the gauge orbit of flat b=0 contains arbitrarily large n=Cm while Dn=0. Any gauge-invariant energy is constant along this orbit; it cannot be coercive in ||n||² on these representatives. In particular μ||n||² inserted directly is not gauge invariant, and μ||Dn||² cannot bound exact-sheet polarization fluctuations in the needed norm. No purely local penalty of that prohibited gauge-dependent kind resolves the old nonperturbative proof. Extra physical electric/charge storage makes r separately observable and removes this precise obstacle. This is a no-go for that route, not proof that pure compact gauge cannot have a Coulomb phase.

There is also a useful resource bound for any fixed capacitor gadget. Let H0 contain the oscillator part, magnetic field and electric memory, and V all path/loop shifts with aggregate amplitude H_sum per face (sum of positive hopping magnitudes). For each fixed integer record the shifted Gaussian photon has ground energy at least E_γ0 (any residual magnetic flux adds energy). Thus H0≥E_γ0+(UR_st/2)Σ_p r_p², while the bounded shifts have V≥−2P H_sum. The zero-record oscillator-vacuum trial has energy E_γ0, since nonzero shift operators have zero expectation in that record. Hence in the exact ground,

    (1/P) Σ_p <r_p²> ≤4H_sum/(U R_st),
    (1/P) Σ_p Prob(|r_p|≥M)≤4H_sum/(U R_st M²).

This is a volume-uniform *local record overflow density* bound at fixed hopping, not global quantum fidelity or spectral error for a finite truncation. It provides a conservative starting budget for simulating physical memory with finite encoded qudits. The positive-definite integer Trotter proof uses unbounded translations; blindly clipping the record or wrapping it mod a finite d is not covered. A finite-qutrit implementation with uniform acoustic response is still open.

The physical penalty can now arise from a local conserved electric memory and its geometry under one common stiffness. Pure gauge strings cannot carry that penalty merely by choice of representatives. The full charged-matter dressed cone, ordinary compact cosine universality, derivation of underlying electric law, and TOE remain unresolved.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photon.py > replay.json. All artifact inputs self-contained; no independent publication by subagent.
