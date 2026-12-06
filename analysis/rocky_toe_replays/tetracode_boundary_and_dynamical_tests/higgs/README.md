# Microscopic exceptional condensation and torus string-tension census

This is a supplied nearest-neighbor lattice Hamiltonian, not a derivation of its couplings, a value of the thermodynamic critical ratio, or a claim that exceptional matter selects it. Let G=(F2^4/<1111>)⋊S4 and K the chosen complement; the replay uses the standard coordinate complement, so the actual nontrivial embedding should be checked separately. The endpoint and fixed-coset tension proofs work for any subgroup, with counts depending on its action.

On each oriented bond u←v let the link register be |g_uv>∈C[G], and at each vertex use |x_u>, x_u∈G/K. Gauge moves k_u act as x_u→k_u x_u and g_uv→k_u g_uv k_v^−1. Use the gauge projector A_u=(1/|G|)Σ_{k∈G} U_u(k), flat plaquette projector B_p=1[ordered holonomy=e], bond alignment Q_uv=1[x_u=g_uv x_v], and P_u=|+><+| with |+>=|G/K|^−1/2 Σ_x|x>. The Hamiltonian is

    H = Λ Σ_u (1−A_u) + Δ Σ_p (1−B_p)
        + J Σ_uv (1−Q_uv) + h Σ_u(1−P_u).

All terms commute with gauge moves and with magnetic flatness; local P does not commute with Q. Thus varying J/h is a genuine local competition with dynamical matter, not a prescription to discard sectors. One can impose exact A=1. Flatness remains exactly conserved. This is the finite-group version of lattice [gauge-Higgs matter](https://doi.org/10.1103/PhysRevD.19.3682); the topological endpoints use the [untwisted quantum double](https://arxiv.org/abs/quant-ph/9707021).

At J=0,h>0, the matter registers have a unique uniform product ground state and the links realize D(G). At h=0,J>0, restrict to Q=1. Gauge-fix all matter to x=K; the surviving links lie in K and the surviving gauge transformations are K at every site. Conversely any K-link state satisfying K Gauss law uniquely extends by averaging over the G gauge orbit of x=K. Under the normalized extension, plaquette operators restrict to the K operators. Hence the exactly aligned Hamiltonian block is precisely D(K). On a torus these endpoints have 146 and 21 ground states. The full endpoint Hamiltonians are commuting projectors with gaps at least min(Λ,Δ,h) and min(Λ,Δ,J) respectively (or omit Λ on the exact physical subspace). Distinct topological order precludes a uniformly gapped path with stable ground-state band through these endpoints; this does not establish the number, type, or location of transitions.

## Fixed-sector confinement energy exactly

Fix a flat torus holonomy pair (g_x,g_y) modulo simultaneous conjugacy on an L×L cellulation, and set h=0 and J>0. Let Fix(g) be its fixed cosets in G/K. The minimum number of misaligned links, and hence minimum physical energy divided by J, is

    0   if Fix(g_x) ∩ Fix(g_y) ≠ ∅;
    L   if the intersection is empty but Fix(g_x) ∪ Fix(g_y) ≠ ∅;
    2L  if both fixed sets are empty.

Proof. If fewer than L bonds are misaligned, at least one full horizontal and one full vertical loop have no misaligned link. They intersect on a vertex whose matter coset is stabilized by both holonomies based there. Flatness makes that pair conjugate to the original pair. If neither holonomy has any fixed coset, every horizontal row and every vertical column must contain its own misaligned link, giving 2L. In a flat gauge with seams carrying the two commuting holonomies, a constant coset fixed by both yields zero; a coset fixed by exactly one costs L, and any constant coset when neither fixes costs 2L. Gauge projection does not change energies because the violation count is gauge invariant and finite orbits admit normalized symmetric states. This gives exact linear confinement of the excluded flat twists at the Higgs endpoint. For standard K the replay gives 21, 55, and 70 classes in the three bins. For any complement K, zero-cost parent classes are in bijection with K commuting classes: surjectivity onto the zero-cost set follows by conjugating a common fixed coset to K, while injectivity follows by projecting a G conjugator to S4 and lifting via K.

For nonzero h, after gauge-fixing flat links to a tree and seams, the matter degrees of freedom become a transverse eight-state Potts system with link permutations on the seams and a residual simultaneous centralizer projection. The h term competes with the wall energy; a finite-size min–max bound alone gives relative twist energy ≥ JL−hL² or ≥2JL−hL² against the trivial sector (operator bound 0≤hΣ(1−P)≤hL²). This does NOT establish fixed-h confinement. As a minimal dynamical check, on the one-vertex torus with two flat loop registers, the fixed-holonomy matter Hamiltonian is diagonal h+Jk minus the rank-one uniform projector hP; k=0,1,2 is the number of violated loop alignments. For h>0 the lowest eigenvalue solves 1=(h/8)Σ_k n_k/(h+Jk−E), with n_k the counts of cosets giving k. Its Perron vector is uniquely positive, hence invariant under the residual centralizer, so the calculation uses the physical spectrum in the sector. It is a finite crossover example, not a large-lattice critical test.

Run `python3 replay.py` (standard library only). It independently counts conjugacy representatives, checks exact confinement bins, and evaluates the one-vertex secular root by bisection.

## Optional magnetic-defect motion

The baseline plaquette holonomies are conserved, so it does not model real-time motion of magnetic defects. A local extension is −εΣ_e T_e with T_e=|+_G><+_G| on the link, invariant under independent left and right multiplication and thus gauge invariant. It changes plaquette holonomies; its matrix elements are nonzero between link configurations differing by any group multiplication. At the unaligned end with matter fixed uniform it is the ordinary G electric field. Deep in the aligned block with matter fixed by unitary gauge, projection of one such term to the permitted K-link states is exactly T_e→(|K|/|G|)|+_K><+_K|=(1/8)|+_K><+_K|. Thus the same microscopic perturbation supplies flux motion in both descriptions but with distinct strength. This is an exact projected statement; only finite-volume degenerate perturbation theory is invoked, not stability at arbitrary ε or a measured condensation rate.

