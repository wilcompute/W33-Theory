# Conserved clock activity mediates energy-energy attraction
## From the full quantum exchange Hilbert space, not a stipulated Gaussian gravitational potential

The question this pass attacks is whether the same information exchange that creates a mass gap can make that energy gravitate. Previous passages of Life contain separately supplied scalar Laplacian/clock-gradient energy, ADM constraints and static susceptibility tests. In particular compare sections 08u_pascal_exchange, 08zzzz_zf_torus_code_and_local_clocks, and 08zzzz_zzzz_causal_holonomy. Here the inverse Laplacian is obtained as the resolvent of an actual local two-clock SWAP Hamiltonian, with all many-clock amplitudes retained. We also prove why that field is NOT on its own a relativistic graviton.

## 1. Exact finite clock state and response

Let G be any connected finite weighted undirected graph, with n vertices and positive weights w_xy. A clock has an active bit n_x. Exchange does not create/destroy active bits, so the integer budget Q=sum_x n_x is conserved. In the sector with k active bits take

    H_c = J sum_{xy} w_xy (I - SWAP_xy).

There is no external pinning field; each term is positive. The sector ground is the unique uniform Dicke state |D_k> because all k-subsets are connected by graph transpositions. Write p=k/n and L for the graph Laplacian (edge energy w_xy). For a real mean-zero vector a define

    T a = sum_x a_x (n_x - p)|D_k>.

Since SWAP_xy|D>=|D>, one obtains the exact intertwining H_c T=J T L. Furthermore

    T†T = c P_0,    c=k(n-k)/[n(n-1)],    P_0=I-J_n/n.

This follows directly from E[n_x]=p, E[n_x n_y]=k(k-1)/[n(n-1)] for x≠y. The entire one-density response lives in a copy of the ordinary graph Laplacian even though the clock Hilbert space is binomial-size. The spectral gap in nontrivial occupation sectors equals J λ_1(L) by the Aldous spectral gap theorem: Caputo, Liggett and Richthammer, https://arxiv.org/abs/0906.1238.

## 2. Mass gravitates in the conditional active-clock model

Use the exact same eligibility rule for every excitation: an internal matter Hamiltonian h_x acts only if its local clock is active. No separate mass-specific charge is assigned:

    H = H_c ⊗ I + ε sum_x n_x ⊗ h_x.

For static energy eigenstates h_x|ψ>=m_x|ψ>, each m_x is the dimensionless excitation energy from the underlying exchange, not a separately fitted coupling. Restricting to that block gives the exact reciprocal quantum clock Hamiltonian H_c+ε sum m_x n_x. The first and leading second order energy terms are

    E(ε) = ε p sum m_x - ε² (c/J) mᵀ L^+ m + O(ε³).

Proof: the centered perturbation sends |D> to T m; the reduced inverse maps it to (1/J) T L^+m. Inserting the exact Dicke covariance yields the second coefficient. Uniform sources shift E exactly by ε k m, independent of position. On a large periodic three-dimensional cubic host, L^+ tends locally to the lattice Coulomb Green function with asymptotic 1/(4πr); the finite torus removes the zero mode. Thus the pair cross-term is

    V_ab = -2 ε² c m_a m_b G(x_a,x_b)/J.

In terms of first-order physical g_a=ε p m_a, the coefficient is -2c/(J p²) g_a g_b. All static masses use the SAME charge-to-energy conversion; no species-specific adjustment. Units, clock coupling J, conserved count and graph supplied; no numerical Newton constant claimed. The sign at finite box distances is not universally negative because the periodic Green function has zero mean. This is a conditional long-distance scalar attraction, not GR.

At half activity c approaches 1/4, so a finite universal strength remains in the thermodynamic coefficient. For fixed k while n grows, c→0. This distinguishes a finite clock density from a vanishing-density token.

The third coefficient is exact as well. With m0=m-mean(m), a=L^+m, the centered third moment of the uniform k-subset is

    E[(m0·n)(a·n)^2] = d sum_x m0_x a_x²,
    d=k(n-k)(n-2k)/[n(n-1)(n-2)].

Indeed the exactly-equal index contribution is p1 Σ m0 a²; exactly two equal indices contribute -3p2 Σ; all distinct contribute 2p3 Σ; p_j=(k)_j/(n)_j. Rayleigh-Schrödinger gives E3=(d/J²)Σ m0 a². At k=n/2, complement n_x↦1−n_x is a symmetry of H_c and reverses the centered source, so the centered energy is even in ε to all orders in its analytic regime. This is not pairwise Newtonian beyond leading order.

clockforce.py verifies all intertwining, covariance, second and third coefficients, direct finite differences, and dynamic modes on 13 actual sectors including the cube, weighted cyclic graphs, multiple occupancies. It uses the previous ternary Gaussian-Pascal excitation energies directly as source eigenvalues in nine pair controls, not a mass fit. Periodic cubic Green/force computed through side128 (2,097,152 vertices) by exact discrete Fourier symbol; the finite-box correction is visible in long separation shells. The underlying perturbation is only finite-volume analytic; no fixed nonzero coupling thermodynamic expansion is claimed.

## 3. Fourth-order response without exponential memory

For k≥2 define T2 b on k-subsets by summing b_ij over all unordered occupied pairs. This intertwines exchange with the two-label exclusion Laplacian L2, independent of k. In J=1 units the centered operator V_c times w=T a, a=L^+m, is T2 b with

    b_ij = m0_i a_j + m0_j a_i + (m0_i a_i + m0_j a_j)/(k-1).

The linear terms use n_i=sum_{j≠i}n_i n_j/(k-1). Subtract the mean of b to remove the uniform state. Its pair Gram has entries p2,p3,p4 according as two pair labels have union size2,3,4. Hence G2 y can be applied using total and marginal sums, no dense pair Gram matrix:

    (G2 y)_ij=(p2−2p3+p4)y_ij+(p3−p4)(s_i+s_j)+p4 S.

The exact fourth coefficient is

    E4 = − bᵀ G2 L2^+ b + c²(m0ᵀL^+m0)(aᵀa),

with factor J^{-3} restored. This follows from standard Rayleigh–Schrödinger E4 with V centered; the first term is the connected resolvent contribution, second removes the disconnected normalization. fourth.py compares to full many-clock resolvents on 11 finite sectors and computes half-filled torus coefficients through 512 clocks (pair Hilbert dim130816, versus binomial many-clock state). Example side8 neighboring unit sources: second pair term -0.02918925 and fourth term +0.00168906 in J=1 units. This is a real breakdown of purely pairwise static response, and a scalable way to study it. No uniform all-order bound inferred.

## 4. Moving matter, not just prescribed static masses

Let the h_x be arbitrary Hermitian local matter energy operators, including split bonds and CAR hopping; they need not commute. Full zero-clock-energy subspace is |D>⊗H_matter. Its first two Hermitian degenerate perturbation terms are

    H_eff = ε p H_m − (ε² c/J) sum_xy (L^+)xy h_x h_y + O(ε³).

This is an energy-energy interaction directly from the same swap and activity conditioning, not a separately stipulated pair mass potential. Symmetric Green kernel makes the ordered sum self-adjoint; cross order is the anticommutator. Proof uses P V Q H_c^{-1} Q V P and the same one-density intertwining; no classical clock replacement. energy_exchange.py independently computes the full tensor-product Schur term with actual one- and two-fermion CAR signs, noncommuting h_x and finite hopping. It compares the effective low band to full ED at successively halved couplings (up to 300 states), with third-order energy error and exact projected operator agreement.

There is a serious ambiguity: changing h_x by a local lattice divergence preserves Σ h_x but changes the finite-scale quadratic induced kernel. We test this with an explicit neighboring operator shift. Thus a microscopic local energy localization law remains necessary. The long-wave monopole is still the total energy, but finite gradients and stresses need not be universal. Do not identify an operator energy-energy kernel with full covariant stress-energy.

## 5. The dynamic no-go: why a conserved clock density isn't a graviton

All one-density oscillator weight in the unperturbed fixed-k state has energy ω=Jλ_L(k). For normalized nonconstant eigenfunction f,

    <D|n_f† n_f|D>=c,
    m1=<D|n_f† H_c n_f|D>=c J λ,
    χ_static=2c/(J λ).

For a finite-range bounded, number-conserving local Hamiltonian more generally, density n_k=N^{-1/2}Σ_x exp(ikx)n_x has double-commutator f-sum O(k²). Proof: every term supported on X commutes with Σ_{x∈X} n_x; in each commutator replace n_k on X by differences from any one site in X, each O(|k|)/sqrt(N). Sum the operator norm bounds over O(N) local terms. Under reflection/inversion one can use the usual half double commutator; without it sum the ±k response. If all positive spectral weight coupled to density has ω≥v|k|, then

    χ_static=2Σ |M|²/ω ≤ 2 m1/(v² |k|²)=O(1).

Thus a susceptibility χ ∼ 1/k² cannot coexist with only a nonzero-velocity linear cone in the SAME conserved local density channel. For the exact swap density this is saturated in the sense that its pole is quadratic, not linear. dynamic.py verifies both the direct quantum spectral response and double commutator on five sectors and the infrared contrast through L512. This need not obstruct GR: a Newtonian constrained scalar is not the propagating spin-two field. The construction needs a distinct constraint and transverse excitations, as well as causal reciprocity; it cannot claim gravitational radiation.

## 6. Can the clock budget itself become selected?

If each static source is positive and the budget is allowed to vary, the fully inactive product has H_c=V=0 and all terms are positive. A free clock vacuum switches off and does not gravitate. If total source is zero but not all individual sources vanish, first-order energy is zero for all k and the exact second coefficient maximizes c at half occupancy. This gives an autonomous *energy preference* for k=n/2 at sufficiently weak nonzero coupling (even n). Uniform zero mean subtraction is a supplied neutral source/chemical condition; a conserved quantity still cannot dynamically change sectors in an isolated system.

For a finite connected graph, gap δ=Jλ_1(L), M=||m||_1, B=mᵀ L^+m>0. Provided |ε|M≤δ/4, the Schur residual after the second coefficient is bounded by 4 |ε|³ M³/δ²: use ||E||≤|ε|M and ||(QH_cQ+ε QVQ−E)^{-1}−(QH_cQ)^{-1}||≤4|ε|M/δ². For J=1, adjacent k coefficient difference at half is B/[n(n−1)], so choosing ε≤Bδ²/(32 M³ n(n−1)) gives a strict half preference over every other k. budget.py tests fully variable budgets for four even graph sizes and unequal counts of positive/negative source sites. At strong field the half sector loses to the number of negative sites, as expected. This selection is conditional, not the derivation of a neutralizing cosmological component.

## 7. Exact unfitted mass-ratio falsifier for all q-Pascal ladders

The previous positive Gaussian-Pascal comparator had a promising cross-ratio, but can ANY common rate ratio and ANY finite field explain both charged-lepton ratios? Set h=1, let y be squared middle-chain hopping, g its least singular value. The characteristic polynomial of the middle (length3) Gram matrix is

    x³−(3+2y)x²+(3+2y+y²)x−1.

Solving at x=g² gives exactly y=(1−g)^2(1+g)/g. Leading principal minors verify that this is the LEAST singular value, not another root. Fixing the measured middle/large ratio now determines y algebraically, even allowing the common rate to vary. The length-five chain has squared weights

    y(q+q^{-1}), y(q+1+q^{-1}), y(q+1+q^{-1}), y(q+q^{-1}).

The least gap decreases strictly with every positive directed hopping: conjugate signs of the exact inverse by a diagonal alternating sign matrix to make the inverse nonnegative, and apply monotonicity of its operator norm (strict here by positivity of its Gram). Thus at fixed middle gap it decreases with q≥1. In the generous intervals (ten times PDG summary uncertainties; electron bound deliberately widened), q=2 smallest possible predicted light ratio is above the largest measured light ratio; q=3 largest possible ratio is below even the smallest measured. Exact rational Sylvester leading-minor signs certify both. There is NO prime-power q (or ordinary Boolean q=1) that hits both measured ratios even after allowing the common rate. q=3 at measured middle predicts 0.0002733886 vs actual 0.0002875740 (~4.93% low). This is model falsification, not a fit or an identification of running Yukawa masses. Source PDG 2026: https://pdg.lbl.gov/2026/download/db2024.pdf and https://pdg.lbl.gov/encoder_listings/lxxx005-sumtab.pdf . ratio_no_go.py verifies exact rational test and no fitting of species separately.

## Replay
Run each Python script in this directory; needs NumPy and SciPy. The main replay wrapper verifies exact counts and coefficients, with numerical comparisons for eigensolver and conjugate-gradient diagnostics. The central result is a conditional many-clock quantum derivation of universal static energy attraction, paired with precise obstructions to a purely scalar-relativistic density model, a freely extinguishable positive clock, and the tempting direct Gaussian-Pascal mass match. No full TOE or measured Newton coupling is claimed.

## 8. Native FCC coefficient, not just a cubic comparator
Use the twelve signed tetrahedral displacements from the preceding occupation-controlled collision. For the six undirected generators d_e, the primitive basis given by the three differences from one tetra vertex has determinant magnitude 16, while sum_e d_e d_e^T=16 I. Physical momentum Fourier measure obtains the covolume 16, and the graph Laplacian's physical small-k symbol has coefficient 16. The two factors cancel, giving the leading infinite-volume Green coefficient 1/(4πr) in the supplied integer displacement units, without a fitted spatial normalization. fcc_green.py verifies the exact basis and graph Green identity on periodic primitive tori through 128³ sites. Along one native edge direction at primitive separation eight, the normalized finite-difference force is 0.999056 at side128. Still conditional on native host, weak static sources, and matching matter and clock lattice units.

## 9. Autonomous phase selection is not yet the light matter vacuum
The equal-strength combined count/spin band selects 6+2 particles at total eight, but the physical fixed-number Fermi excitation crosses from occupied spinorial edge level −2√2 to the lowest empty count level −0.40520232. The gap is 2.42322480, not the three small Dirac singular values. Weyl's eigenvalue perturbation bound keeps it above 2 for every fixed-field weak bridge of norm ≤0.015. Conversely, at the common zero chemical potential all nine count negative levels fill and the flat count flux wins again irrespective of the selected edge phase. fermi_gate.py directly reuses the signed count matrix and spinorial adjacency, tests all sixteen sign choices, and illustrates the important distinction between selecting the background flux and quantizing light particle/hole excitations about that SAME occupied vacuum. It does not refute a different probe matter sector, self-consistent chemical-potential constraints or new coupled interacting phases; those would require an actual energy and charge argument. No existing light gaps should be called actual many-body excitation masses of the eight-fermion vacuum.
