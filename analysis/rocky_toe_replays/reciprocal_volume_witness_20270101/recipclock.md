# Reciprocal proper-time comparison from a local history parent and one positive matter exchange

Builds on Life v0.165's clockunwrap packet: the endpoint interval of future-null records can be measured by the singlet probability p=det ρ=(T²−|X|²)/(4T²). The earlier clock used a supplied rank-one projector on a pair of entire histories and the sum of that projector with the singlet projector. Its reciprocal interaction was a separately supplied full H_sys⊗H_clock. Here replace the rank-one history interaction by elementary nearest-address propagation and local direction constraints. The same positive matter bond controls its ordinary excitation energy and comparison branch transfer. This supplies an autonomous finite-dimensional **Hamiltonian comparator**, not a derivation of gravity from a gap.

The path-graph history parent is related to the established Feynman–Kitaev construction (https://arxiv.org/abs/1712.07395); low-sector perturbation background: https://arxiv.org/abs/1105.0675. The singlet invariant itself was already derived in the previous packet. Earlier Life Sec. "Sourced curvature and exchange mass" (08zzzo_sourced_curvature_exchange_mass.tex, L1335) already proves the fully screened clock obstruction: compression of a single constituent swap onto an SU(d) singlet multiplicity is scalar. Our V instead acts on a two-direction singlet and a separate flag; it is not claimed to overcome that obstruction for one ordinary constituent swap, or to preserve a protected logical clock. The earlier tetrahedral reciprocal clock (08zzzs_tetrahedral_clock_reciprocal.tex, L1409–1410) used a cubic signed-volume virtual process rather than an interval measurement. The present construction tests a distinct endpoint-rate mechanism, not a rediscovery of that clock.

## 1. Autonomous record coherence without the history projector term

Let the T input null-step directions n_i be unit three-vectors. Choose U_i∈SU(2) carrying the first basis vector to a pure spinor |n_i>. On the address×spin Hilbert space of a single mobile record, use

    K = ∑_{i=0}^{T−2} (|i+1> ⊗ I − |i> ⊗ V_i†)
                            (<i+1| ⊗ I − <i| ⊗ V_i)
        + ∑_i |i><i| ⊗ (I−|n_i><n_i|),

where V_i=U_{i+1} U_i†. This is positive and involves only successive addressing transitions and onsite direction alignment. In the block-diagonal gauge W=∑|i><i|⊗U_i, one has exactly

    W† K W = L_path⊗I + I⊗|1><1|.

Hence K has a unique exact ground record

    |ψ> = T^(−1/2) ∑ |i>|n_i>,

and gap δ=min(1,2−2cos(π/T)) for T≥2. This realizes the coherence by an autonomous static parent, rather than prescribing an interaction with |ψ><ψ|. Direction spinors and the path itself are specified by the recorded null-step geometry; energetic preparation, initialization and local writing of the history have not been derived. The path acts on one-particle addresses, not arbitrary spatially separated tick registers.

Two independent copies have H_A=K⊗I+I⊗K and unique ground Ψ=ψ⊗ψ. After labeling the two addresses separately, let Q_s be the identity on addresses times the two-spin singlet projector. Introduce a two-state branch flag A,B:

    H0 = Δ ( |A><A|⊗H_A + |B><B|⊗(I−Q_s) ),
    V  = (|A><B|+|B><A|)⊗Q_s.

The physical comparisons require two direction qubits brought together in one local comparator region; shared flag and physical transport of the records are explicit resources. There is no many-history projector term in H0 or V.

The projector onto the zero-energy subspace of H0, however, has exactly one source state AΨ and T² B-sector singlet states. With p=<Ψ|Q_s|Ψ>, and b=BQ_s Ψ/√p, the restriction of V is

    P0 V P0 = √p (|AΨ><b|+|b><AΨ|).

It is zero on all remaining dark directions. Both the source state and its relevant sink combination have thereby been obtained from the two local comparator parents. The gap of H0 on its excited subspace is d=Δδ.

## 2. Controlled accuracy and finite-coupling obstruction

Write H=H0+cV, c≥0. For 2c<d the low group is separated: its k=1+T² eigenvalues are within [−c,c], the rest ≥d−c. In the Schur complement at a low eigenvalue λ the high block D−λ is strictly positive, so its correction to A=P0(cV)P0 is negative semidefinite with norm at most ε=c²/(d−2c). Using inertia under block Gaussian elimination and ordered eigenvalues gives each low eigenvalue a_j in [a_j−ε,a_j], where a_j is the corresponding eigenvalue of A. Thus the extreme low-group splitting obeys

    |Δclock − 2c√p| ≤ c²/(d−2c).

At nonzero fixed p, the two nondegenerate first-order bright eigenvalues have the same second-order shift. Indeed |±>=(AΨ±b)/√2; only the high A sector is reached by V on either state, because Q_s removes the B triplet sector. Their common second-order shift is

    − c²/(2 Δ p) <Ψ|Q_s H_A^+ Q_s|Ψ>.

The equality under branch conjugation H(c)→H(−c) also implies the analytic bright gap has no quadratic correction (fixed finite p>0 and δ>0). This is a genuine perturbative square-root gap with explicitly bounded error, not an exact finite-coupling relativistic law.

Actual dense eigensolves on six histories (up to T=5, 200D clock/flag system; four strengths each) give the above bounds. For T4 balanced tetrahedral directions, c=.02343146, Δ=1: gap .0234313684 vs .0234314575, relative error 3.8e−6. In the first reflected frame with global count T=5 and same invariant τ=4, p=.16 instead of .25; c=.01527864 yields rate gap .0122229244 vs .0122229124. The limit, after multiplying by T/c, gives the same invariant interval in each frame.

The chronology is physical at finite coupling. With the same T4 multiset {0,0,1,1}, p=1/6 regardless of order, but the common second-order coefficient is −.2170138889 for 0011, −.1158234127 for 0101 and −.1319444444 for 0110. At c=.02 the bright gaps also differ, .0163302248, .0163300386, .0163299666. Therefore the local chronological parent does not give exact endpoint-only clock response at finite coupling. With p=0, the prepared AΨ state is **exactly stationary**; other B dark-sector states can nevertheless acquire negative second-order shifts, and their extreme low spectral separation must not be misinterpreted as a null-record clock rate. This is another reason to keep track of the clock preparation, not merely the lowest eigenvalues.

## 3. One microscopic positive bond for excitation and comparison

Use a single dimer matter excitation, H_m=J(I−X_m), the positive exchange bond whose eigenvalues are 0 and E=2J. Instead of independently assigning an energy-dependent clock rate, extend the same bond by a joint transition:

    H_tot=I_m⊗H0 + J(I−X_m)⊗(I+g V), 0≤g≤1.

Everything is positive (V has norm 1), and the energy coefficient J multiplies both the bare transition and the flagged transfer. At E=0 the source state is stationary; at E=2J, the sector is exactly E I +H0+g E V. The bright separation approaches

    Δclock=g E τ/T,

since c=gE. Thus the energy-dependent rate is generated by a single *chosen extended bond* with no inserted sqrt(p), and calibrated g shared between all the tested histories. The choice that the same matter exchange is extended by V, its strength g, and its extension to other operators are still assumptions. This is a local multi-register interaction in a comparator cell, not yet a reduced two-site primitive; an arbitrary matter Hamiltonian need not have this form.

In the full positive 256D matter×clock system at J=.85,g=.01, the independent exact diagonalization equals the two matter-sector spectra within 3.8e−14. The excited branch gap is .01699996598 versus .017. From AΨ the B transfer probability at t=π/(2 c√p)=184.79957 is .99995903 (ideal 1). Starting the matter in an equal coherent superposition of its eigenstates, its normalized off-diagonal coherence magnitude becomes the overlap |<AΨ|U_E(t)|AΨ>|, .00389175 at this exposure (ideal 0), while at t=0 it is 1. This is actual reciprocal entanglement, not treating energy as an external classical signal.

## 4. Geometry backreaction rather than geometry as a passive parameter

Now use a two-state quantum geometry record G, selecting either the balanced T4 history or the two-direction T4 history. Its own Hamiltonian is η(I−X_G) with η=.0003, acting identically on the comparison register. H0 and V act in both sectors, conditioned on the geometry. This gives an actual finite-dimensional Hamiltonian in which the geometry is no longer conserved. It does not model a spatial dynamical metric, and the coherent geometry switch is supplied.

The negative bright branch is shifted by −gE τ/(2T) at leading order. Its backreaction favors the larger invariant interval among histories of equal T. The actual coupled ground state on 256D geometry×clock for fixed E gives:

| E | P(balanced geometry in ground) | uncoupled negative-branch detuning |
|---:|---:|---:|
| .25 | .93981148 | .0002287380 |
| .5 | .98301193 | .0004561922 |
| 1 | .99558774 | .0009072411 |
| 2 | .99887476 | .0017938476 |

The E=0 manifold is degenerate and no unique geometry state is inferred. This is a concrete reciprocal energetic preference, not gravity or a universal sign of a physical source. The positive excited branch has opposite leading response.

For a smooth angle θ between two direction records, τ/T=sin(θ/2). The derivative of the negative bright energy is −c cos(θ/2)/4 at leading order. Actual energy differentiation at θ=.9 gives −.0011250384, −.0022489938, −.0044934043 for c=.005,.01,.02, agreeing within .2% with the respective leading values. The derivative is with respect to a record geometry coordinate, not a metric stress tensor.

## 5. Cost and limitations

The path graph's bare gap scales δ∼π²/T². For fixed nonzero endpoint interval τ when reference count increases (e.g. under boosts), √p=τ/(2T). To certify relative clock-gap error ≤.01 by the Schur-complement norm bound requires, sufficiently,

    c ≤ .02 √p d/(1+.04√p).

For fixed Δ,τ this chosen sufficient interaction scales as T^(−3); one inverse comparison gap (1/(2c√p)) then scales as T^4. At T=128,τ=1,Δ=1, c≤4.70522e−8 and one inverse gap is 2.72038e9. This is a conservative sufficient bound, not an optimal resource lower bound. Higher-connectivity history graphs might improve the gap, but those would require long-range address edges or a different physical record graph. A compressed weighted history may improve resources as well, but requires a different loading mechanism.

Constraints and positivity: the history and singlet constraints are energy penalties, not a common commuting first-class gauge constraint. V does not preserve the H0=0 subspace at finite penalty; the actual spectral projection is the perturbatively dressed one. Their local dynamics cannot be called ADM constraint closure. Neither the microscopic generation of U_i, the external energy scale J, the joint-bond coefficient g, a full reciprocal gauge field, nor a conserved metric stress response has been derived. The actual comparison is an autonomous **finite local-address model with one dressed matter bond**, with clear backreaction and finite-penalty limitations.

Replay: OPENBLAS_NUM_THREADS=1 python recipclock.py . JSON freezes 24 spectral controls, local parent checks, one dimer, actual matter coherence transfer, five geometry energy comparisons, three smooth-geometry derivative controls, six chronology comparisons, and explicit scaling bounds.
