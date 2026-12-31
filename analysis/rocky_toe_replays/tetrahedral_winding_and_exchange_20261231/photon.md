# Reciprocal compact 3D gauge-force dynamics: quantum repair-path interference and an all-graph electrostatic sandwich

## Scope and source comparison

Pass13162 (8bcb7c74) treats classical conserved-repair price lists and separate Euclidean Wilson groups. Packet b established that their RK completion need not have a quantum source force or acoustic pole; packet c showed an actual non-Abelian local coherent screening-time bottleneck in 1D. Here we derive a different exact quantum-time relation on arbitrary spatial graphs, test an actual 3D compact U(1) cube, and extend the single-cycle static source bound of packet w to arbitrary graphs. Primary context: [Kogut–Susskind compact Hamiltonian](https://doi.org/10.1103/PhysRevD.11.395), [Zohar–Reznik compact electric strings](https://doi.org/10.1103/PhysRevLett.107.275301), and [local gauge-matter interactions and loop methods](https://doi.org/10.1103/PhysRevA.88.023617). Repo-scoped commit search "virtual matter plaquette induced photon" returned no matches, not proof of novelty. This packet does not claim that induced Wilson interactions themselves are new or that finite-volume interference proves a photon.

## 1. Exact reciprocal charge and gauge path-sum in physical Hamiltonian time

Let a static opposite charge at vertex x and a mobile unit charge initially coincident with it form a local neutral pair. Use a gauge-preserving Hamiltonian H=H0−hΣ oriented hops T_(ab), where H0 preserves mobile charge position (it can contain the full electric, magnetic, mass and position-dependent potential terms), and T_(ab) moves the mobile charge a→b and acts by the corresponding oriented compact link operator. In non-Abelian SU(N) the initial color pair is a singlet and T transports the mobile fundamental index. For target y at graph distance d, denote the shortest directed paths P from x to y and their ordered products U_P.

The exact leading short-time transfer amplitude is

    (⟨y|⊗I) exp(−iHs)(|x>⊗ψ) =
       (ihs)^d/d! Σ_P U_P ψ + o(s^d).

A path of fewer than d hops cannot reach y. For arbitrary normalized physical input (even with unbounded H0), prove this using the interaction-picture Dyson series: the hopping is bounded for a finite graph with one mobile charge and compact unitary links, and its interaction-picture translate is strongly continuous. The first nonzero ordered integral is at order d and tends to s^d/d! times the sum of exactly these ordered shortest path operators. Terms with more hops are bounded by the ordinary Dyson norm tail; final H0 evolution is block diagonal in position and strongly tends to identity. No expansion in the field coupling or assumption of weak curvature is needed.

Tracing the gauge field, and the mobile/static color registers for the SU(N) color singlet case, gives the leading physical success probability

    Prob(y,s)=(hs)^(2d)/(d!)² Σ_(P,Q) ⟨W_(Q^-1 P)⟩ + o(s^(2d)),

where W is the Wilson operator closing the two routes (the normalized color trace for SU(N)). Its sum is real nonnegative, being a Gram norm. This derives a quantum repair *rate/amplitude* dictated by the actual loop coherence of the field, not the minimum classical cost. The reciprocal field update conditioned on successfully finding the charge at y is proportional to Σ_P U_P ψ, not a classical mixture of repaired strings. Thus the same elementary gauge-matter operation makes the field affect matter and the selected matter transition alter the field.

For a compact electric vacuum (all links in trivial electric representation), different shortest paths yield orthogonal final open flux strings via Haar orthogonality of a link occurring in one but not the other. Its leading coefficient is the number of shortest paths divided by (d!)². In a flat-holonomy coherent field limit the path vectors align and the coefficient is the number squared divided by (d!)². Intermediate or negative loop coherence can modify the interference. These are limits of a finite-path response, not an independent photon dispersion law. A controllable relative route phase in a two-path interferometer converts the cross term into an estimator of the complex Wilson expectation.

For opposite corners of a cube, d=3 and there are six shortest paths, one for every direction permutation. Of fifteen unordered pairs, six close four-edge loops and nine close six-edge loops. Writing their respective mean normalized real Wilson expectations as W4,W6, the exact untruncated coefficient of (hs)^6 is

    1/6 + W4/3 + W6/2.

When lattice symmetry does not make individual loop values equal, these are simply the six-pair and nine-pair averages. This equation provides a physical source-propagation observable measuring two classes of gauge fluctuations without inserting Wilson loops directly in the measurement.

## 2. Exact nonperturbative compact U(1) static-source sandwich on any finite spatial graph

Orient graph edges and let G be the vertex-link incidence (tail +1, head −1). With fixed neutral charge vector q, compact integer electric states satisfy GE=q. Let E_L=G†(GG†)^+q be the unique minimum-norm real solution with no transverse part. Any integer source sector can be parameterized as E=p+B n, n∈Z^r, with an integer particular solution p and an integer cycle basis B (e.g. from a spanning tree). Write p=E_L+B α with real α. Exact orthogonality gives

    ||E||²=||E_L||²+(n+α)^T(B^T B)(n+α).

For the standard compact electric energy e||E||²/2 and a real magnetic potential V(θ) built from closed Wilson loops, cycle angles θ form a compact r-torus; the source Hamiltonian becomes the neutral magnetic potential with twisted kinetic derivative n+α and added e||E_L||²/2. Let ε(α) denote its lowest twisted rotor energy. On this multi-dimensional torus the diamagnetic inequality gives ε(α)≥ε(0): taking the modulus of a wavefunction reduces the covariant kinetic form for the positive metric B^T B and leaves the magnetic expectation unchanged. The neutral ground can be chosen real, hence its mean integer electric flux is zero. Shifting this ground wavefunction by the particular integer p gives a trial state with energy increased by exactly e||p||²/2, preserving all closed magnetic shift terms. We obtain the uniform, nonperturbative bound

    (e/2) q^T(GG^T)^+q ≤ E_ground(q)−E_ground(0)
                        ≤ (e/2) min_{E integer,GE=q} ||E||².

No weak-field or small-magnetic-coupling expansion is used. For opposite unit charges the upper is e/2 times graph distance: every integer flow decomposes into paths and closed cycles, its squared norm is at least the sum of absolute link values and hence at least the shortest path length; a single path attains it. The lower is the graph effective-resistance Coulomb energy. Interactions or topological boundary restrictions may modify the available electric sectors; here all integer cycles are included. This sandwich alone does not prove deconfinement, linear response lower bound, or approach to the Coulomb lower bound on growing lattices.

At zero magnetic coupling the upper string cost is attained. For nonzero magnetic fluctuations the static force is selected by an actual compact Hamiltonian, unlike the zero-ground-energy RK completion of packet b. This is the same type of electrostatic source observable as packet w, now proved for arbitrary graph cycle metrics and multiple independent plaquettes.

## 3. Actual three-dimensional compact cube calculation

The finite cubic graph has eight vertices and twelve links. Its cycle rank is five; all six elementary face Wilson shifts are included, with their single linear dependence. Choose a spanning tree and encode physical states by five integer cycle fluxes n plus the charge-dependent integer path p_x. Thus E=p_x+B n and Gauss holds identically; each hopping term adds exactly the oriented link flux and changes the charge position. The neutral/full charged Hamiltonians use e=1, H_E=e||E||²/2 and H_B=−K Σ_p(S_p+S_p†)/2. The mobile hopping is −hΣ(T+T†), h=.4. All operators are explicit sparse matrices in physical flux coordinates.

The numerical truncation has n_i∈[−M,M], dropping outward shifts (no cyclic wrap). Cutoffs M=1,2 and a higher M=3 control are used; the last gauge Hilbert dimension is 7^5=16807. This open cutoff is not a unitary infinite compact rotor, and the exact all-graph analytical bounds are for the untruncated theory. The finite tests agree with the bounds, but that numerical agreement is not a proof for every possible truncation.

For distances 1,2,3 from the source, the graph Coulomb lower prices are 7/24=.291667, 3/8=.375, 5/12=.416667; string upper prices are .5,1,1.5. The K=0 exact electric ground achieves the upper values. At M2,K2 the compact source prices are .304382,.399957,.449298. At M3,K8 the opposite-corner cost is .4450196, close to but above .4166667; M2,K8 gives .5814854 and M1,K8 .9412688, explicitly warning that strong magnetic coupling needs increasing cutoff. These are finite-cube values not an infinite-volume Coulomb law.

The actual six path vectors and their Gram matrix are calculated from the neutral compact ground state. K=0 gives exactly coefficient 1/6; at M2,K=.5 coefficient .28113757; at M2,K2 coefficient .64173681; at M3,K8 coefficient .81481465. Thus the same geometry and identical local charge-eligibility rule give almost a fivefold increase in leading opposite-corner repair probability between the electric and strong magnetic finite-cube examples.

At M2,K2, the six-pair four-loop path Gram average is .65831095, and the nine-pair six-loop average .51558047; mean squared path norm .98705752. At M3,K8 those averages are .82895155,.74606204, and path norm .99279865. The direct closed-Wilson comparator differs from the path Gram by at most .00517 at M3,K8 because the open cutoff can discard intermediate strings; the exact equality is for unitary untruncated links. No numerical discrepancy is hidden.

The full coherent charged Hamiltonian is evolved for s=.1,.05,.025 where tested (up to eight charge sectors ×3125 cycle states). At M2,K2,s=.025, the scaled probability Prob/(hs)^6=.64168712 versus predicted .64173681. The fidelity of the actual conditional gauge state to the coherent path-sum prediction is .99989705. At K=0 the corresponding coefficient .16664516 agrees with 1/6 and conditional fidelity is essentially one. Full dynamics for seven cutoff/coupling cases passes and all nine static/Gram calculations pass. The direct finite-cube Wilson fluctuation mean spectral frequency also changes (M2 K0:2, K2:3.65356, M3 K8:6.99973). The increasing equal-time path coherence is not by itself a soft spectral pole.

## 4. Physical interpretation and remaining time law

The static Coulomb/string sandwich proves a genuine gauge energy cost, while the short-time route interference proves reciprocal coherent charge/field dynamics. Together they separate three previously conflated statements: permitted repairs, their static cost, and the actual amplitude/timing of quantum repair. The group representation additionally determines the trace-interference observable and screening options; the SU(N) early-time formula is exact with fundamental matter but the numerical cube is U(1), not an SU(3) simulation.

A static Wilson visibility or near-Coulomb finite-volume source energy is not sufficient evidence for an acoustic photon. The natural experimental extension is a delayed path interferometer measuring a two-time Wilson response under the actual gauge Hamiltonian, rather than only the equal-time Gram matrix. Its spectral weight can then be tested against the nonzero-normalized transverse-pole criteria of prior packets. A genuine volume-uniform acoustic pole at fixed compact coupling, dynamical matter screening in a thermodynamic 3D non-Abelian model, physical bath, native exchange-rule selection of H, and gravity remain open.

Replay: OPENBLAS_NUM_THREADS=1 python photon.py
