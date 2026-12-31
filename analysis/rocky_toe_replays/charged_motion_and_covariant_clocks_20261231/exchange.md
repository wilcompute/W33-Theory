# Genuinely charged transport with protected affine information, confinement and magnetic response

## Prior work and new distinction

The Jan01k packet built a protected affine excitation walk and derived its Bloch dispersion and interacting bound-state comparator. The excitation was necessarily neutral under the microscopic Gauss constraint because every memory node retained the same total physical charge. This pass adds a real mobile charged degree of freedom and couples its gauge-invariant transport to the protected information. The important advance is an exact intertwining of charged motion and protected logical transport, and the important caveat is that the charge carrier itself is supplied rather than derived from affine memory alone.

The local affine syndrome lift and force-mediated comparator are from Jan01j/Jan01k. Standard dynamical compact U(1) lattice gauge constructions and confinement have established precedent, including [Quantum simulation of a lattice Schwinger model](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.3.041018), [Real-time dynamics in U(1) lattice gauge theories](https://journals.aps.org/prx/abstract/10.1103/PhysRevX.6.011023), and [U(1) Wilson lattice gauge theories in digital quantum simulators](https://iopscience.iop.org/article/10.1088/1367-2630/aa89ab). Error-transparent evolution precedent is [Vy, Wang and Jacobs](https://arxiv.org/abs/1210.8007). Here the novel construction is the explicitly protected charged payload and its exact physical-sector intertwining, not a new discovery of the lattice electric string mechanism.

## 1. Actual mobile charge and local Gauss law

On a directed graph, place compact integer electric links E_l∈Z and fermionic mobile carriers f_(x,s), with charge s=+1 or −1. In the worked sector there is one positive and one negative carrier, distinguishable conserved species. Each vertex also has two fixed-particle-count affine memories, one for each species, with equal and opposite static background charge neutralizing the memories. Their internal physical occupations are not the mobile charge. Loss from a memory into a co-located charged reservoir preserves this neutralization.

The charge density is rho_x=n_(x,+)−n_(x,−), and the constraint is outgoing minus incoming E equals rho. Let U_l lower E_l by one on an oriented link x→y. Then a positive charge moving x→y must lower that link's electric field by one, and a negative charge must raise it by one. The gauge-covariant hopping is

    T_(l,s) = f_(y,s)† U_l^s f_(x,s).

It preserves Gauss exactly. The example uses both charge signs and integer links; not merely a neutral logical occupancy color relabeled as charge. Fermionic ordering signs in the selected one-particle-per-species sector are constant positive for nearest-neighbor hopping within each species (each bilinear preserves species number). General many-particle exchange signs must be retained in extending the model beyond this sector.

## 2. Error-transparent memory SWAP and exact charged-payload isometry

For each memory let C be the affine code isometry on q selected directions. With an initially empty retained reservoir, define F_i=r_i†c_i, the site/flavor-tagged transfer. The normalized code/loss basis consists of

    V_(d,none)=C|d>,
    V_(d,i)=sqrt(q) F_i C|d>.

The previous affine-line KL identity makes these mutually orthogonal, including different reservoir records. The latter vectors occupy exactly the same total point-line pattern as their parent, with one point in the reservoir. No charge has escaped. Extended logical SWAP on two memories is the fixed physical operator on this specified code+loss subspace

    SWAP_ET: V_(a,i) tensor V_(b,j) -> V_(b,i) tensor V_(a,j).

The loss syndromes remain at their *physical* nodes as the protected labels move. This is a unitary Hermitian involution and can be extended by the identity on the orthogonal complement. It preserves total local charge, active count, and reservoir labels. It obeys the exact single-transfer intertwining on an unhit input block, even when the other memory has one retained loss. One can alternatively implement this same action with the completed force-contact and local ET controls of Jan01k (complete elementary segments return the code or its single-loss syndrome to the relevant isometry). The direct operator need not be microscopically low-body.

Now attach it to genuine mobile hopping:

    T_dressed_(l,s) = T_(l,s) tensor SWAP_ET_(x,s;y,s).

The SWAP does not alter Gauss, so the whole hop is strictly local on its graph edge and the two memory nodes and preserves Gauss exactly. Define the encoded payload map J by placing the protected internal label d_s at the node occupied by mobile charge s, and vacuum label zero in the other memories for that species. The mobile position and electric-link registers are unaltered. Separate species use separate memory blocks so both mobile charges can occupy the same site. Each dressed hop takes the internal label to the destination of the real charge. Thus on the one-carrier-per-species sector

    H_dressed J = J (H_gauge tensor I_internal).

This is an exact invariant-subspace identity, including any gauge-only electric or plaquette operator. It also includes arbitrary entanglement between the internal labels of the two charges. For an arbitrary single retained transfer in each original memory block, at any time, the corresponding loss map intertwines each dressed hop and the gauge-only terms. Hence the error can be moved to the end of the evolution and the same product decoder recovers the internal information at the actual destination of the mobile charge. The loss syndromes need not move with the payload or be read during propagation. This is an exact operator theorem for the stipulated code/loss subspaces, not an exhaustive general circuit-fault threshold.

The verifier reconstructs the actual signed line determinants and normalized retained transfer images for q=3,5, obtaining 30 and 130 local code+loss isometry columns. It checks 27/125 exact local retained-loss configurations, 900/16,900 extended-SWAP basis identities, and 1,620/32,500 loss-SWAP intertwining basis identities. In the chosen charge-position sector we additionally verify actual memory label arrays under every allowed hop, including logical label zero.

## 3. Realizing the dressed hop by local charge-controlled operations

On one bond and one species, define W=P_(n_y=0) tensor I+P_(n_y=1) tensor SWAP_ET, with n_y the mobile charge occupation at y. On the one-carrier bond sector, W conjugates bare gauge-covariant hopping into dressed hopping exactly. With no mobile charge on the bond the hopping is zero. Thus a dressed link propagator can be implemented using controlled memory SWAP before and after the bare link propagator. For many overlapping edges use the corresponding bond-Hamiltonian decomposition or finite alternating/Trotter layers; the full sum of direct dressed terms is itself a local model, while a physical gate compilation can incur time/energy overhead.

A charge-controlled memory phase can itself be generated by a closed force cycle. For affine direction d, let

    B_d = [Σ_{unordered p,p' of direction d} N_p N_p'] / binom(q,2).

On every code/loss support this equals the direction projector P_d, since all occupied point pairs in a line have its direction and total active-plus-reservoir N_p preserves the line pattern. The verifier checks this support identity exactly. Couple a neutral oscillator to g1 B_d+g2 n_y. After one full period 2pi/Omega the oscillator returns and applies phase

    exp[i(2pi/Omega²)(g1 B_d+g2 n_y)²].

On the code/loss space B_d²=B_d and n_y²=n_y. Cancel the two local self-phases using the exact local ET diagonal controls and a local mobile chemical phase; the remaining phase is exp[i(4pi g1 g2/Omega²) n_y P_d]. This realizes a charge-conditioned phase without changing mobile charge or reading it. Both signs are available by choosing g signs and the oscillator remains bounded below because the occupation source is bounded. This is a supplied two-body memory-density source coupled to a neutral oscillator, not solely the earlier linear single-density source.

The previous finite Radon projector identity, now multiplying by the charge occupation n_y, synthesizes charge-controlled arbitrary two-memory diagonal phases using unconditional SUM and these local charge-conditioned phases. Taking a controlled CZ and conjugating by unconditional local Fourier gives controlled SUM; when n_y=0 these conjugate factors cancel. The standard three-SUM sequence with local negation, now charge-conditioned, implements controlled SWAP. Local negation may also be implemented in its eigenbasis with charge-conditioned direction phases. This gives a constructive finite local-gate path, not an assertion that the dressed hopping arises autonomously from a unique fundamental force. Controlled SWAP, conjugated hop and Radon identities are replayed, with exact zero residual for the swap/hop matrices. The closed oscillator phase has a finite-cutoff numerical residual below 4.2e−15 on five initial oscillator levels; its ideal return is analytic and independent of oscillator state.

## 4. Genuine reciprocal electric-string motion and confined mesons

On an open 1D chain with zero boundary flux and one positive/negative pair at positions x,y, Gauss fixes E_l uniquely to the cumulative charge to the left. Thus E_l=0 outside the interval between the charges and E_l=±1 inside. The electric energy

    H_E = sigma Σ_l E_l² = sigma |x−y|

is a linear separation energy following exactly from the supplied local electric term. It is not a pair potential independently put into the matter Hamiltonian. When a charge hops, the corresponding physical link changes, and the new field energy affects subsequent motion. The quantum electric state is a superposition of the actual field strings, not a prescribed background. In this neutral sector the resolved position basis represents all allowed electric strings; there is no independent transverse magnetic mode in 1D.

In a 17-site open chain the complete Gauss basis has 289 position states. We check 1,088 oriented physical hops and 9,792 internal payload isometry identities. Starting with coincident charges at the central site, after time 6 at hopping t=1, increasing string tension sigma from 0 to6 reduces mean separation from 7.006 to .132534 and increases coincidence probability .121204 to .879425. Center variance remains 5.733 at strong tension, so the bound pair is not an immobile defect. Norm and energy are conserved to better than 9e−14. The diagnostic entropy across matter-position and electric-string registers is also calculated in the supplied extended Hilbert space basis; it is not asserted to be a choice-independent regional gauge entanglement entropy.

On the infinite chain, Fourier transform the center coordinate to K. The relative site r=x−y is now a signed integer, with Hamiltonian

    H_K = −J_K (S+S†) + sigma |r|,    J_K=2t cos(K/2).

For sigma>0 the diagonal rises without bound, so the relative Hamiltonian has compact resolvent: relative states are confined. The ground relative band is nonflat, giving a propagating composite. For J_K>0 it has a strictly positive ground eigenvector and the derivative of its energy with respect to J_K is negative by the hopping expectation. At K=pi, J_K=0 and the ground energy is zero; at K=0 it is negative by a two-level variational state. Thus the center dispersion is an exact property, not only a perturbative estimate.

For strong tension, in the even relative sector the r=0 state couples to the symmetric r=±1 state with matrix element sqrt(2) J_K. Continued-fraction expansion gives

    E_0(K)=−2 J_K²/sigma +3 J_K⁴/sigma³ + O(J_K⁶/sigma⁵).

At leading order the center dispersion is −4t²(1+cos K)/sigma. Expansion near K=0 gives inertial mass sigma/(4t²) in the chosen lattice units. This is a genuine confined composite of moving physical charges; it is not a relativistic rest mass or a derivation of a measured hadron mass.

A rigorous finite-coupling bound follows from the Schur complement. For sigma>2|J_K| the relative complement H_Q on |r|>=1 is bounded below by sigma−2|J_K|, with coupling norm sqrt(2)|J_K|. Hence

    −2 J_K²/(sigma−2|J_K|) <= E_0(K)
      <= [sigma−sqrt(sigma²+8 J_K²)]/2.

The upper bound is variational on r=0 and the symmetric |r|=1 state. The min-max gap satisfies E_1−E_0>=sigma−2|J_K|−E_0. Moreover E_0>=sigma <|r|>−2|J_K|, so <|r|><=2|J_K|/sigma. The verifier uses a relative chain of radius 100 at five momenta and five tensions, checks these bounds, and compares the two expansions. At sigma=32,K=0 the numerical energy is −.24855330 versus the fourth-order −.24853516. The difference is 1.81e−5 in supplied units.

A single isolated charge with a fixed opposite source in an infinite 1D electric theory is likewise bound by a growing string energy at fixed nonzero tension; the bare free Bloch carrier dispersion is recovered only when that electric energy is removed. The present model omits pair creation, screening and 3D Coulomb physics, so it must not be used to claim physical confinement of real electromagnetic charges.

## 5. Magnetic link fluctuations: a real compact U(1) plaquette comparator

To ensure that the construction is not limited to fixed classical strings, take a four-site oriented plaquette with both mobile charges. Fix the final-link integer flux n as winding coordinate. For every position pair the other links are

    E_i = n + Σ_(j<=i) rho_j.

Each hop changes the one traversed link by the correct unit; crossing the final bond changes n. The plaquette loop operator shifts all four links by a common ±1, preserving Gauss, with magnetic energy −K(P+P†)/2. The electric energy is Σ E_i². This is a genuine quantum magnetic component that changes the field configuration independently of either charge. The memory-dressed hops continue to satisfy the exact payload intertwiner, including this plaquette term. We use a finite n cutoff, deleting moves outside the truncation while retaining exact Gauss and Hermiticity; this truncation is not claimed to retain a unitary shift at its artificial boundary.

At cutoff |n|<=4 there are 144 allowed Gauss states, 560 oriented matter hops and 256 oriented loop hops. All transitions have exact zero Gauss violations. Starting with coincident mobile charges and zero flux at time zero, after time 3 increasing K from 0 to1.5 changes the electric energy .960158 to1.086201 and loop cosine −.147644 to .207470. The coincidence probability changes .634977 to .613460, with nonzero matter-field entanglement in the extended basis. Cutoffs 2,3,4 are compared; cutoff3→4 electric-energy difference stays below 9.55e−6 in the tested cases, and the largest cutoff4 boundary probability is 2.21e−8. This supplies an actual reciprocal quantum gauge-field response, not merely an interacting classical background. It is a one-plaquette benchmark, not a continuum or thermodynamic deconfinement theorem.

## 6. Mobile-charge leakage and its precise spatial-information obstruction

Memory losses remain exactly transparent as above. To model loss of the mobile carrier itself without charge disappearing, add a co-moving reservoir color r_(x,s) of the same charge and let the entire hopping plus memory SWAP be identical for both colors; the electric term and local charge controls depend on total mobile occupation. The orbital-scalar transfer sum_x r_x† f_x commutes with this color-blind Hamiltonian, because it transforms only the common color, leaving position, field and payload unchanged. It is a true charge-retaining branch, not escaped charge.

A site-tagged mobile transfer r_x† f_x, in contrast, is the projector onto physical position x together with a color flip. It commutes with the payload factor but not with hopping. If the environment learns the site, tracing its record dephases the carrier position in the physical Gauss basis. The internal affine payload is still recovered exactly, and the reservoir carrier can subsequently move with the same dressed dynamics, but an arbitrary unknown *spatial superposition* is not protected by this internal code. For a carrier maximally entangled with a spatial reference of dimension L the tagged channel produces a separable state across reference/system; every system-only recovery has entangled-state fidelity at most 1/L. The replay at L=5 gives exactly .2, versus unit fidelity for the coherent scalar transfer. This is a precise distinction between protected transport of internal information and protection of the spatial wavefunction itself. Protection of arbitrary charge-position losses would require an additional spatial encoding or erasure recovery; freely escaped charge is not addressed.

## Reproduction and limitations

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python exchange.py > replay.json. NumPy/SciPy only. The code independently reconstructs local affine transfer supports, exact controlled logical gate identities, physical Gauss-resolved charge/link transitions, finite open-chain and plaquette real-time trajectories, relative meson spectra and rigorous finite-tension bounds, and the position-dephasing witness. The charged memory intertwining is an exact theorem for the supplied spatially local dressed operator. The mobile charged species, memory neutralizing background, electric/magnetic coefficients, controlled operations and charge-retaining reservoir are supplied. We do not derive their existence or numerical physical coupling from a primitive exchange law, nor claim chiral matter, 3D long-range electrodynamics, relativistic observed masses, arbitrary particle creation or a fault-tolerant decoder threshold.
