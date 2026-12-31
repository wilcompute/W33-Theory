# Actual 20-mode Wilson normal-cell charge crossings and the strong-corner effective theory

Prior research established a genuine interacting volume-uniform pressure bound for the local sextic five-charge mirror wall. In the controlled g→∞/low-T joint limit its conserved-charge response tends to eight Weyl cones. This pass resolves a complementary microscopic phenomenon with the actual CAR many-body Hamiltonian, rather than a supplied atomic Dyson self-energy: opening a local mirror gap can generate a chemical-potential shift of the corner modes, and charge-sector crossings can occur even at finite g. We retain explicit limits: this is a one-tangential-twist, L=1 normal-cell model, not the full momentum-mixing local 3D interacting surface.

## 1. Exact finite Hamiltonian and charge sectors

Use the five-charge multiplet q=(-9,-5,-1,7,8), with prior gauge-neutral, spin-singlet, parity-even sextic atom H_A of gap d_A>1010/1081 on B chirality. For L=1 and tangential path k=(k,0,0), put M=1−cos k and s=sin k, and define

 H(g,k)=g H_A(B)+ M Σ_{f,σ}(A_fσ† B_fσ + B_fσ† A_fσ)
        + s Σ_f(A_f↑†A_f↑−A_f↓†A_f↓−B_f↑†B_f↑+B_f↓†B_f↓).

A,B each have ten complex modes, so the exact Fock dimension is 2^20=1,048,576. The fermionic signs in hopping are computed on the full occupation labels. Total U(1) charge and total S_z are conserved. At k=0, A is exactly decoupled; at k=π the free M=2 model has a complete set of paired normal dimers and no zero. Our intermediate-coupling sector computations track the lowest neutral S_z=0 state and charge −1 states S_z=±1/2 on this path. These are genuine many-body eigenstate controls and addition residues, but selected-sector numerical results alone do not prove an absolute ground charge or a global many-body gap for intermediate g.

## 2. Strong-corner effective Hamiltonian about the actual atom

Let E0 be the atom ground, P project to its unique state on B (tensored with arbitrary A Fock), Q̃=I−P. The atom ground annihilated by its spin operator implies P D_B Q̃=0. Parity gives P H_hop P=0. Hence the first-order projected Hamiltonian is just s D_A (in dimensionless notation the spin coefficient D_A=Σ_f(A↑†A↑−A↓†A↓)). At second order in 1/g, because the atom has no anomalous Green function and flavor charges are all distinct, the effective operator is diagonal in flavor and spin:

 −(M²/g) Σ_{f,σ} [r_f^+ n_(A,fσ)+r_f^−(1−n_(A,fσ))],

where r^+ and r^− are exact prior atom charge-resolved Lehmann inverse moments. The coefficient of occupation is M² G_f(0)/g with G_f(0)=r_f^−−r_f^+. This follows from the operator Schur complement using the full interacting resolvent (two hopping operators), not assuming an atomic self-energy for the wall at arbitrary g. The present script independently recomputes the moments from the exact 1024-state atom.

Take the **corner scaling k=π−p/g** for bounded positive p. Then M→2 and g s→p. After subtracting atom energy and an occupancy-independent second-order shift, the low A band multiplied by g converges to an independent fermionic Hamiltonian with levels

 ε_(f,±)(p)=4G_f(0)±p.

All four analytically substantial G_f values are negative; the exceptional +7 value is tiny and also negative in the numerical atom. The largest magnitude is q=−1, G≈−.01156883348. Let p*=4|G_{−1}|≈.0462753, and p_next=4 max_{f≠−1}|G_f|≈.0012972. For p_-=(p*+p_next)/2, the q=−1 flavor has both spin levels occupied, others have exactly one, so the ground charge of this finite A band is exactly −1. At p_+=1.5p*, all have exactly one negative level, giving total charge zero. Both are unique Fock ground states with nonzero level gaps at these endpoints.

### Finite-g error bound and genuine crossing

The low 1024-dimensional A band of the actual H is separated from the bath by min-max when g d_A>20(M+|s|). Indeed ||H−gH_A||≤10(M+|s|) by the norm of ten unit hopping channels and the two independent spin fields, and low eigenvalues lie within this distance of gE0. The Schur complement is well defined; replacing its Q̃ resolvent by [g(H_A−E0)]^−1 costs, after multiplying by g, at most

 R(g,k) = (10M)^2·20(M+|s|)/[d_A (g d_A−20(M+|s|))].

This follows by resolvent identity: the perturbation Q̃(H−gH_A)Q̃−(E−gE0) has norm ≤20(M+|s|); the inverse norms are at most (g d_A)^−1 and (g d_A−20(M+|s|))^−1. Replacing M² by four and g s by p adds at most 100|M²−4|/d_A+10|g sin(p/g)−p| in scaled operator norm. These bounds are uniform over the finite low band and each charge sector. At the explicitly certified value g=10^9 both endpoints have error below half their positive leading Fock gap, so the unique actual many-body ground has conserved total charge −1 at k=π−p_-/g and charge zero at k=π−p_+/g. The coefficient intervals of the atom response here use numerical Lehmann moment values checked to ample margin, not rational exact arithmetic; the analytic statement is conditional on their displayed strict inequalities (replay verifies them). The conservative g certificate is huge; it is not a claim about physically optimal coupling.

As momentum is varied continuously between these endpoints, levels in distinct exact charge sectors cannot anticross. Thus the finite one-twist normal cell necessarily has a genuine global ground charge-sector degeneracy somewhere in between. This is an actual interacting analogue of a Fermi pocket in the one-momentum comparator, not just a static topological Hamiltonian root. No complete interacting 3D Fermi surface or fixed-volume continuum phase follows; interactions would mix momenta on a real larger surface.

## 3. Intermediate controls and limitations

The executable reconstructs the prior atom, builds the full 20-mode CAR Hamiltonian in exact (Q,S_z) blocks, computes sector-lowest eigenvalues and physical A versus mirror B addition residues for the q=−1 channel. It reports sector gaps and brackets of any sign changes. Selected neutral-to-charged sector crossings and suppressed B residues do not suffice to infer actual global ground or prove no other sectors participate; the analytic strong-corner proof above supplies a separate global result in its conservative regime. The prior volume-uniform pressure theorem applies to the full real-space wall in a different joint limit; the present twist comparator does not replace it.

Literature context: https://arxiv.org/abs/0706.1043 and https://arxiv.org/abs/0901.3402 on mirror decoupling/anomaly constraints; strong coupling domain-wall limitations https://arxiv.org/abs/hep-lat/9912019; https://arxiv.org/abs/2505.20436 and https://arxiv.org/abs/2603.15985 on interacting doubling constraints. The new charge-crossing mechanism is an explicit property of this supplied sextic atom and Wilson normal-cell model, not a general theorem that anomaly-free chiral gapping is impossible at intermediate coupling or a TOE.

### Actual intermediate-coupling numerical result

For the selected Q=0,S_z=0 and Q=−1,S_z=±1/2 blocks (sizes 5026 and 4478,4478), block preconditioned LOBPCG gives sign-changing differences at g=1 and g=10. These particular spin sectors are **not** the expected strong-corner physical ground: the limiting Q=0 ground has five spin-down A occupations (2S_z=−5), while Q=−1 ground additionally fills one spin-up (2S_z=−4). Therefore we independently computed those physically aligned sectors, of sizes 456 and 1072, using full product-state blocks at g=1,10. The difference E_(−1,−4)−E_(0,−5) at p_-,p_+ is:

| g | difference at p_- | difference at p_+ |
|---:|---:|---:|
|1| −.0231085620 | +.0224921745 |
|10| −.00224956581 | +.00231307845 |

Maximum Ritz residual in these aligned controls is 1.97e−7. These reproduce the predicted crossing orientation already at substantial intermediate g, on the natural scaled momentum interval. They are numerical selected-sector minima, not an all-sector rigorous gap certification. The analytic conservative g=10^9 certificate is much stronger in scope (global ground-sector crossing), but weaker as an intermediate-coupling estimate. The complete numerical packet stores 12 original diagnostic controls and 4 aligned spin-sector controls, with atom-ground product blocks included at g≥.5 to avoid a single-state warm-start bias. Max original residual 8.69e−6. The near-corner exact atom Lehmann values are [−5.87823e−5,−3.24302e−4,−.0115688335,−4.02768e−11,−2.03115e−4]. The scaled global Schur error bound at g=10^9 is 1.833e−5, versus endpoint Fock gaps .0224891 and .0231377.
