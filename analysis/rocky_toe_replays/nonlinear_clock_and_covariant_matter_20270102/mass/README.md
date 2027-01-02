# Mobile neutral trions: exact CAR exchange, physical momentum and charged-source gate

Continuation of Life 0.218's shared signed-flux vacuum (`clock_arity_light_vacuum_20270102/mass`). The preceding construction forced eight filled one-particle levels per background cell and, for one neutral defect at total (8N+3), occupied the remaining three negative light levels. The native values of their absolute energies are 0.4052023221, 0.0840213151 and 0.0007449081. Equal gauge-covariant hopping preserves the exact neutral promotion spectral lines (2g_j). The new question is whether those lines are actual particle rest masses, and whether a charge-carrying elementary mode can coexist with the same vacuum.

Repository search at d128f73b8cf3970df39f3260c0c49a172c83af7e covered trion CAR, neutral trion, relativistic mass hopping and electric confinement. Prior `complex_completion_autonomy_20261231/trionrel.md` already constructed an ordinary staggered Dirac comparator for a different attractive trion model and found strong-binding contact. This pass instead uses the actual compact electric penalty of the shared light vacuum, derives the composite exchange sign from the full microscopic CAR rather than treating spatially distinguishable particles as bosons, and tests the exact three light lines as physical momentum-carrying spectral branches. The original strong-electric/string mechanism is related to [Kogut–Susskind's Hamiltonian formulation](https://doi.org/10.1103/PhysRevD.11.395); the flat magnetic control is analogous to the commuting constraint limit in [Kitaev's quantum-double construction](https://arxiv.org/abs/quant-ph/9707021).

## 1. Two moving trions are fermions, not bosons

Let there be three extra fermion flavors, with each flavor conserved and two particles per flavor, on a simple graph with oriented Z3 gauge links. Take

    H = K sum_e 1(E_e != 0) - t T,
    T = sum_{<xy>,a} c^dagger_{ya} U_xy c_xa + h.c.

The full Gauss constraint is div(E)=n_extra (mod 3) after subtracting the filled background. At t=0, in the zero-electric subspace (P), each site is empty or holds all three distinct flavors. Thus one has two hard-core trions, with odd fermion number. No phenomenological composite hopping or pair interaction is inserted.

Every primitive hop changes one flavor and increments a link electric register. At second order a return to P must undo the same link; there are three permitted hops per occupied-empty edge, each virtual energy K. At third order (with simple graph and zero electric field), every affected link must have net charge transfer a multiple of 3. The only nonzero three-hop process returning to P moves all three flavors over a single link in the same direction. Any triangular single-flavor circulation leaves electric flux and is excluded. There are (3!=6) shortest histories, both intermediate energies K. Hence exactly to third order,

    H_eff = -(3t²/K) sum_edges [n_x(1-n_y)+n_y(1-n_x)]
            -(6t³/K²) sum_edges (b^dagger_y b_x + h.c.)
            + O(t⁴).

On a z-regular lattice the first term equals (-3zt² M/K + 6t²/K Σ n_x n_y), where M is the trion number. The ratio of nearest-neighbor repulsion to hopping is K/t, so taking the electric-binding limit does not produce a weakly interacting trion gas at finite density. In particular, one-particle dispersion does not by itself establish a relativistic matter vacuum.

Sign proof: choose flavor-major orbital ordering. A trion Fock basis label is the same occupied-site mask for all three flavors. The product of the three elementary CAR signs for a complete trion transfer equals the single-spinless-fermion sign cubed, hence that sign itself. The induced hopping is a fermionic hopping. On the square the explicit exchange path of site masks (0101→0110→1010→1100→0101) has edge signs (+,+,+,-). Product (-1) cannot be removed by a local basis rephasing. This is the exchange-statistics check of the actual moving bound state, not a claim about spin-statistics in a relativistic continuum.

The verifier constructs full Gauss-reduced microscopic CAR Hilbert spaces on rings 4, 5, 6 of dimensions 648, 3000, 10125. It checks all exact second- and third-order Schur coefficients and identifies 1,296/5,400/16,200 negative primitive hopping matrix elements. On L=4, exact dense eigenvalues agree with the two-term effective model to fourth order (maximum error/t⁴ converges toward .445). The all-graph leading coefficient follows from the link-history proof; no full 3D two-trion simulation is claimed.

## 2. The light-line hierarchy fails the common-cone inertial mass test

For the same flavor-independent spatial hopping and gauge operator, the promotion of mode a of energy (-g_a) to its partner of energy (+g_a) intertwines the *entire* charge/spatial sector:

    H_exc,a = H_base + 2g_a I.

This identity is stronger than the previous zero-momentum line test. In every momentum fiber its lowest branch is shifted by the same gap. A Fourier-resolved local promotion acting on a zero-momentum ground state accesses the appropriate output momentum fiber; its energy threshold is

    Ω_a(k) = 2g_a + [E_sp(k)-E_sp(0)].

We also explicitly apply the Fourier-resolved local flavor promotion (in the one-carrier basis this is multiplication by exp(-ik x_a)), and calculate its residue on the corresponding lowest momentum state. The residue remains above .99 in every tested mode. Thus these are genuine momentum-resolved internal lines, rather than merely a threshold in an inaccessible sector. Nevertheless, even the most favorable identification of these thresholds as separate rest masses cannot give a shared massive relativistic dispersion. In lattice units, if (Ω_a(k)^2 = (2g_a)^2+c² |k|²+O(k⁴)), then the quadratic coefficient in (Ω_a(k)) would be (c²/(4g_a)). But all three branches have the same momentum increment, so their curvatures are identical. For distinct positive g_a and a nonzero common c, these requirements contradict. The same obstruction holds for any gauge or spatial corrections that preserve the exact flavor intertwiner.

The verifier explicitly constructs exact translation orbits, diagonalizes each momentum block on L=4,6,8 (the latter 1536 full gauge-reduced states), and independently diagonalizes the three promoted matrices. Maximum residual from the exact offset identity is 3.31e-15. The minimum normalized transition residue is 0.9991997631. At L=8 the apparent speeds squared obtained from the first nonzero momentum are 2.76825e-5, 5.74030e-6 and 5.10701e-8; largest/smallest = 542.05, incompatible with a common cone. At t=.03, K=3 their common kinetic bandwidth is about 7.19424e-5, as expected from hopping 6t³/K². The light lines can exist as real spectral transitions, but they are **internal splittings of one neutral fermionic carrier**, not different elementary relativistic particle masses.

## 3. Charged matter: exact Gauss obstruction and an extreme deconfinement repair

A global one-extra-charge sector on any finite closed graph is empty: summing Gauss gives (Σ_x n_x =0 mod 3). This does not prohibit individual charges in a neutral multiparticle system. Add one supplied unit opposite source at a site s. For a particle at x, at zero magnetic kinetic term the minimum electric energy is exactly (K d(s,x)). An oriented shortest path realizes this. Conversely, the nonzero-flux support must contain a connected path between source and particle; every connected support component has zero total enclosed divergence. Thus any charged particle-source separation costs at least the path length in occupied electric links. This proof is graph-general for Z3 (indeed any finite cyclic group).

For a ring, one can explicitly construct the complete charge/source Gauss sector; exactly three gauge states per particle position. On L=4,6,8,10 all charge/source separation profiles agree exactly with graph distance. We also introduced the gauge-invariant loop operator (B) shifting every electric label by +1 (and its inverse), and a positive magnetic energy (J_m(2I-B-B^dagger)). This is a single magnetic cycle on these rings; on a large ring it is a long, *nonlocal* Wilson operator. For K=0, the uniform-over-the-three-fluxes state at each x lies in the magnetic ground space. Gauge-dressed hopping maps each uniform state onto its neighbor with unit amplitude, giving the exact free nearest-neighbor dispersion (-2t\cos k). This removes string tension in this comparator while retaining exact Gauss and a compensating opposite source. It is not a deconfined isolated charged state on a closed space.

For K>0, the pinned source/charge potential lies between (K d(s,x)-2J_m) and (K d(s,x)+2J_m) after subtracting the reference source-at-particle ground energy: magnetic term is PSD and the electric-optimal basis trial has magnetic expectation 2J_m. On L=10, J_m=1, K=3, the potential at separation 5 is 13.94476 vs bare 15. At K=.1 it is .06343 vs bare .5 for the finite ring. This is an exact finite magnetic-electric comparison, not a volume-uniform three-dimensional confinement theorem.

## 4. Deconfinement changes the occupation architecture

More seriously, the previous distinct-flavor trion relied on the strong electric penalty preventing three independent fermions from occupying their energetically preferred mode on different cells. In the exact K=0 flat trivial-holonomy control the gauge dressing intertwines matter with free hopping, even for many particles. The first unoccupied orbital gap is (g_large - g_mid = 0.3211810070...). For the native FCC degree bound 12 and the previous supplied (t=1/32768), the full width of one orbital band is bounded by (2zt=0.000732421875). Thus every Bloch state of the lowest extra orbital lies below every state of the next. With at least three available cells, three unrestrained extra fermions must all occupy that lowest orbital (at distinct momentum states), not one each of the three light orbitals. This conclusion holds for the same favorable fixed onsite phase even before one allows the phase to reoptimize.

There is a sharp physical distinction between the two limits: strong electric penalty permits an odd, charge-neutral bound object to carry all three native light lines; the most direct deconfinement repair removes the very constraint that selected their occupation. Preserving distinct flavors in the magnetic limit requires additional conserved flavor-sector preparation, representation-specific interaction, or a new microscopic selection rule. It cannot be obtained by calling the three flag lines distinct charged masses. No observed mass value or ratio was used.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python charged_trion.py` (Python 3, NumPy and SciPy). All finite matrices use the actual microscopic hopping signs and electric link updates. JSON records the complete low-band spectra, signs, coefficient checks, and pinned-charge potential samples. The claims above are about the supplied compact Z3 ring and arbitrary-graph low-order history argument, not a completed continuum gauge theory. No physical particle masses or gravity coupling are derived.
