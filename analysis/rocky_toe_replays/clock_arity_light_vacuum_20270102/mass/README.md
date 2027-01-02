# Gauss-neutral mobile light probe of the same autonomous signed-flux vacuum

## Context

Life 0.216 (c29ad8c1, render ab7971b0) established an exact count+edge phase vacuum: total eight fermions per 24-orbital cell chose six in the signed chiral count graph and two in the octahedral spinor graph, with both phases selected at unit primitive couplings. Its Fermi-gate verifier correctly showed that the physical fixed-number Fermi excitation is 2.4232248 rather than the three small chiral singular gaps. Filling all negative count levels at zero chemical potential instead favors flat count flux. Unoccupied chiral gaps cannot simply be called particles in the eight-fermion vacuum.

Here a single conserved-number sector of identical cells with dynamical compact electric links makes these light levels physically probeable, without an independent probe species or chemical-potential adjustment. The same energy-selected phase is retained by a sufficiently large shared-phase background. Gauss neutrality supplies the distinct three extra occupied light modes of a mobile neutral defect. A global actual flag operator probes exactly their paired gaps. The project already has actual Z3 trion dynamics and reciprocal strong-coupling composites; the novelty is tying trion occupation to the SAME phase-selecting mass vacuum, proving a full phase and occupation-sector theorem at fixed nonzero gauge hopping, and finding a symmetry-protected observable rather than designating energy levels afterward.

## 1. Coupled model

Use N identical 24-orbital cells (18 count flag orbitals and six edge orbitals), with common count Z2 sign parameters and edge U(1) phase configuration. Their onsite eigenvalues are epsilon_1<=...<=epsilon_24 and their free filling energy E_n=sum_(j<=n) epsilon_j. This is the same local graph as the previous equal-strength phase selection. Keep total fermion number fixed at 8N+3.

On any connected graph of maximum degree z<=12, supply compact Z3 electric link values E_l in Z3 and link shifts U_l. Gauss's law is

    n_x - 8 = div E_x (mod 3).

Every extra fermion carries the same unit Z3 charge; eight is the fixed local background charge. No separate band-specific charge is introduced. Use local energy K for each nonzero electric link and nearest-link hopping t, with identity transport of the common orbital basis:

    H = sum_x c_x^dagger H_cell c_x
        -t sum_(xy),j (c_yj^dagger U_xy c_xj + h.c.)
        +K sum_l 1_(E_l != 0).

The compact electric links have genuine dynamical quantum matter motion and physical fermionic CAR, not classical hopping probabilities. The global mass/spin flux is a shared static variational variable (not independently fluctuating at every site). As all cells have the SAME orbital basis and inter-cell transport is identity, total occupation N_j in each common onsite eigenmode is exactly conserved: diagonalizing H_cell on every cell leaves hopping unchanged. This is a symmetry of the stipulated transport, not assignment of separate probe species. No magnetic plaquette term is included. The prior native FCC lattice has degree12 and is one valid graph.

We prove a uniform phase and ground-sector result for

    N>=256,  z<=12,  t=1/32768 (fixed positive),  K=3.

These are sufficient explicit control parameters, not physical constants or fitted rates. Neither N nor t is taken to a vanishing-coupling limit.

## 2. Exact all-phase comparator and uncharged defect

Let E8*=-41.532872634456595... denote the prior exact filling8 optimum: count single off-diagonal pi flux (two equivalent orientations), edge spinorial MUB. The count singular spectrum has six heavy gaps and three light gaps

    g_small=.0007449081345,
    g_mid=.0840213150677,
    g_large=.4052023220961.

At this phase there are eleven negative levels: all nine count negative levels and two edge negative levels. Background levels 1,...,8 comprise six heavy count and two edge levels, while levels9,10,11 are the negative light count levels. The eleven-fermion cell energy at this SAME phase is E11*.

If E=0 on every link, n_x≡8 mod3. E_n is convex since its increments are sorted one-particle energies. Hence fixed total8N+3 with n_x≡8 mod3 is minimized by N-1 cells at eight and one at eleven (strict at the selected spectrum). Without local neutral constraints the minimum is N-3 cells at eight and three at nine by the same convex balancing principle.

We re-isolate the actual integer signed count characteristic polynomials using rational intervals, combine them with exact continuous edge spectral sum bounds, and obtain universal E9>=E9min and E11>=E11min over all phases. The rigorous comparator is

    B = 2E8*+E11* -3 E9min <2.142.

It bounds how much any unconfined distribution of three extra particles across any shared phase can gain against the selected neutral-defect trial. The exact wrong-count-sign margin is >.03014 and unselected filling8 allocation margin >.7797. The eleven-filling defect can improve its energy by at most .782801 relative to E11* if allowed to change to any other shared phase. These are rationally certified comparisons, not sampled phase scans.

## 3. Uniform finite hopping theorem

Let D=#holes in lowest eight onsite modes over all cells. Because total number is 8N+3,

    number of particles in modes j>8 =3+D.

For each flavor j, gauge hopping on its fixed-N_j sector has operator norm <=zt min(N_j,N-N_j): in the occupation/electric basis every permitted hop needs an occupied and vacant endpoint, each has <=z neighbors, gauge shifts have unit magnitude, and CAR signs cannot increase the absolute row-sum bound. This remains valid after imposing Gauss. Hence total hopping norm on a D sector is <=zt(3+2D). This uses Pauli blocking of completely filled background bands, rather than bounding by the number of all particles.

Define delta8=E8(phase)-E8*. At arbitrary common phases total energy is bounded below by the unconstrained convex allocation (N-3)E8+3 E9min, minus the maximum hopping zt(3+16N), since D<=8N and electric energy >=0. Compare to a localized charged-neutral trial at optimal phase, (N-1)E8*+E11*, with zero hopping expectation. For delta8>=1/50, the difference is at least

    (N-3)/50 - B - zt(3+16N).

The interval certificate proves this is >1.41748 at N256 and has positive slope in N. Thus all ground phases satisfy delta8<.02, excluding undesired count signs and alternative filling8 allocations. In the good count sign class at filling8, delta8 equals the edge two-fermion spectral deficit delta=4 sqrt(2)-(lambda1+lambda2). The prior exact Gram stability identity for the top-two edge projector P,

    || A-sqrt(2)(3P-I) ||_F²=6 sqrt(2) delta,

implies

    lambda2 >= 2 sqrt(2)-sqrt(6 sqrt(2)/50),
    lambda3 <= -sqrt(2)+sqrt(6 sqrt(2)/50) <0.

The sixth heavy count gap exceeds 4, while every edge eigenvalue is <=4 by row sum. So every near-minimum phase has the same ordering: heavy six and edge two form the first eight, followed by the three negative light levels. Their Fermi margin satisfies

    Delta = epsilon9-epsilon8 >= lambda2-g_large >2.01.

The maximum benefit of putting three extra particles in the lowest unfilled mode on distinct sites, instead of in three distinct light modes, is

    b=(epsilon10-epsilon9)+(epsilon11-epsilon9)
      =2g_large-g_mid-g_small≈.72564.

Each D>=1 sector has onsite cost >=D Delta-b against the localized neutral trial, because one hole removes a level at most epsilon8 and requires a particle at least epsilon9. Add nonnegative electric energy and subtract hopping norm zt(3+2D). The D=1 lower margin is >1.28380 and grows for higher D. Thus **all eight background bands are filled at every cell in the actual ground sector**.

Now D=0 with three extra fermions. A sector with a repeated extra flavor cannot ever have E=0 everywhere: Gauss neutrality would require all three extra particles to be on the same site, impossible for two of the same mode. Its electric energy is >=K in every configuration. The margin over the neutral localized trial is >=K-b-3zt>0. Therefore three DISTINCT extra modes are selected.

For any three distinct extra modes, the restriction of the gauge-CAR hopping is unitarily identical by permutation of orbital labels. Their onsite contribution is just the sum of their three eigenvalues, independent of the gauge state. They therefore occupy the three lowest available modes 9,10,11. The interacting defect ground energy in the near-minimum phase class is exactly

    N E8* + N delta + (epsilon9+epsilon10+epsilon11)
        + E_trion(t,K,graph),

where the last term is independent of phase and selected distinct flavor names. The three negative light energies are the fixed signed count gaps. Since delta>=0, global minimization recovers delta=0: the precise edge MUB phase survives nonzero gauge hopping.

This is an exact full matter-Fock/operator-bound result for every graph in the stated class. It is not a dilute perturbative approximation, though the explicit hopping rate is small. Shared mass/spin phases are static; electric gauge links are quantum. Quantizing the shared phase variables too can use these conditional bounds as a concentration starting point; exact phase and probe line proofs need not survive fluctuations of the common eigenbasis.

### Static finite density

At t=0 in hard E=0, total 8N+3M with M/N<=1/64 yields N-M eight-filled and M eleven-filled cells by convexity. A shared phase with delta8>=1/50 loses per cell at least

    (1-M/N)/50 - (M/N)(E11*-E11min)>0.

The near-minimum argument gives exact signed/MUB phase. We do NOT claim the corresponding extensive finite-density theorem at nonzero hopping, where admitting D holes could compete with extensive rearrangements. The exact nonzero hopping theorem above is the single neutral trion.

## 4. Preexisting flag imbalance gives exactly three protected low lines

The three extra particles occupy the same three negative light modes that were empty in the pure eight-fermion phase-selecting vacuum. This repairs the prior chemical-potential obstruction. They belong to the same original bands, not an independent probe species.

Let Gamma=diag(I9,-I9,0_6), the existing chiral flag imbalance on the count block and zero on edge modes. It anticommutes with the local one-body Hamiltonian. Therefore it maps each negative count eigenvector -g to positive +g with unit matrix element, and no transitions to unrelated eigenvalues. The global uniform probe is the actual flag bilinear sum_x c_x^dagger Gamma c_x.

For orbital eigenmodes a,b the global flavor exchange F_ab=sum_x c_xa^dagger c_xb obeys

    [H,F_ab]=(epsilon_a-epsilon_b) F_ab.

This is exact because hopping is identity in flavor and electric coupling is common; the electric energy and Gauss commute with F_ab. If b is occupied once globally and a empty, the promoted state has norm one from CAR. Promotion preserves total charge and local Gauss charge because it rotates modes within a site.

Consequently the moving neutral defect has exactly three low-energy UNIFORM flag spectral lines in this interacting model:

| pole | excitation energy | matrix-element magnitude |
|---|---:|---:|
| small | .0014898162690 | 1 |
| middle | .1680426301354 | 1 |
| large | .8104046441922 | 1 |

Every promoted state has the same electric and spatial kinetic spectrum shifted by exactly 2g. The six heavy count promotions have energies >=2g_heavy_min and squared spectral weights N. Other low-energy cross-flavor transitions g_i+g_j exist in the wider algebra, but Gamma selects chiral partners only, without programming each orbital projector. A local momentum-transfer probe need not share these uniform k=0 delta lines. For a single defect the line weight per bulk cell vanishes as volume grows; an interacting finite-density theory requires further work.

These are internal neutral trion transitions, not established elementary charged leptons. Their ratio still disagrees with measurements and no absolute energy is derived.

## 5. Moving neutral defect with actual CAR/compact electric controls

The remaining gauge sector contains three distinct additional fermionic flavors, one particle of each. At E=0 the three occupy one site. Moving this neutral cluster across a link takes three elementary unit-charge hops. The 3!=6 shortest sequences have intermediate costs K,K from one nonzero Z3 link, and end with zero flux. The leading intersite matrix element is -6t³/K², with second-order return self-energy -3zt²/K on a regular graph. This is degenerate strong-coupling perturbation theory, not an all-order continuum dispersion. On native FCC the six-voltage cosine sum yields isotropic small-momentum expansion, but the trion kinetic energy is additive and the same for every promoted mode; there is no derived relativistic mass shell.

trion.py enumerates the full three-distinct-flavor CAR and compact electric Hilbert spaces on periodic rings of four, five and six sites (3 L³ states), retaining all electric winding values and checking every Gauss identity. Exact integer Schur coefficients at K=1 are 6I and 6 times ring adjacency (negative Hamiltonian signs restored). Full finite eigensystems at four t values verify cubic transport and high neutral-cluster weight. Direct comparisons reproduce the exact 2g promotion shifts across all electric spectra, residual below 1e-12. The operator theorem covers degree12 graphs; this computational simulation is only 1D.

## 6. Independent signed Gaussian-Pascal comparator and mass ratios

Positive q-Pascal in the previous packet fails to match both charged-lepton ratios for every prime-power q even with one adjustable common rate. Explore a predetermined extension: take the nine actual marked-L orbit incidence, with orbit sizes q^((2-a)b) Gaussian(2,a) Gaussian(2,b). Grade a increase at fixed b has [2-a]_q outgoing edges; grade b increase at fixed a has q^(2-a)[2-b]_q outgoing edges. Apply the four binary plaquette signs to these grade-raising links. This is a signed weighted-incidence comparator, not a derived microscopic CAR/fSWAP operation on finite subspaces.

At predetermined h=1 and amplification1,3 compare the 16 signs by six-fermion top-six singular sums. The normalized matrix is similar to an integer weighted incidence, and its Gram polynomial is calculated exactly through rational diagonal similarity. Root intervals certify the preference.

Unlike Boolean equal orientation, q>1 favors a unique single-offdiagonal sign orientation in the tested fields. This is a real geometric asymmetry, not CP violation. The two distinct predicted mass ratios do not jointly match charged leptons. The separate ratio control compares the scale- and offset-invariant shape (g_mid-g_small)/(g_large-g_small). No tested predetermined signed trio fits both observed ratios even with a common additive offset and scale. Neither q nor amplification is selected with measured data. This is not an all-continuous-rate theorem.

## Primary context and remaining assumptions

- [Quantum circuit for Z3 lattice gauge theory at nonzero baryon density](https://doi.org/10.1103/PhysRevD.111.014510) and [Mass gaps of a Z3 gauge theory with three fermion flavors](https://doi.org/10.1103/PhysRevD.110.045013): compact gauge/trion context; the project-specific theorem is selecting and probing the same light modes via Pauli-filled autonomous phase and Gauss-constrained total charge.
- [Spin-helix Larmor mode](https://pmc.ncbi.nlm.nih.gov/articles/PMC5823951/): analogous protected global raising symmetry; the native flag chiral probe is the specific mechanism here.
- PDG 2026 [lepton summary](https://ccwww.kek.jp/pdg/2026/tables/rpp2026-sum-leptons.pdf): comparison only, never input to graph construction.
- Prior Life 0.216 autonomous_clock_mass_rank packet, Fermi gate and positive Gaussian-Pascal no-go; earlier reciprocal trion / native FCC work. The present model does not derive the separate exchange-induced clock force, but supplies actual moving and spectrally probeable neutral excitation energy for coupling tests.

The shared phase architecture, count/Fano selection, total number, identity orbital transport, compact Z3 Gauss background and electric coupling, and spatial graph are supplied. The significant advance is coexistence of autonomous internal phase and actual neutral light excitations in a controlled interacting model. No measured mass prediction, finite-density nonzero-hopping theorem, absolute gravitational coupling or complete physical TOE is claimed.

## Replay

Python 3, NumPy, SymPy. Run python -B verify.py. Copied spatial.py, flux.py, spin_lift.py, joint_vacuum.py and its exact frozen JSON are standalone dependencies from the preceding verified packet. New scripts generate their own JSON outputs.
