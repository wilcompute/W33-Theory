# Flat microscopic junction circuit and exact fusion-channel readout

Follow-up to the [categorical tetracode junction](https://github.com/wilcompute/W33-Theory/blob/0720af4a465386da37975130c6d85c2af31b6f74/analysis/rocky_toe_replays/infrared_weyl_and_curved_closure/defects/README.md). Use the untwisted group register model for (G=A\rtimes S_4), (A=\mathbf F_2^4/\langle1111\rangle), and the standard and actual tetracode subgroups (H_0,H_c). This is an explicit **flat, open patch with supplied subgroup boundary conditions and probe charges**; it does not prove a deconfined junction for the partial Higgs algebras or a dynamical macroscopic gap.

## Microscopic edge and gluing registers

Let (X=G/H_0), (Y=G/H_c), acting on two eight-value registers. For a group register |g⟩, compute both endpoint labels (g\cdot 0_X,g\cdot 0_Y); these controls are just reversible permutation arithmetic. The pair map is onto (X\times Y) because the crossed translation (c:S_4\to A) is onto. Its fibers are the right-multiplication orbits gC of (C=H_0\cap H_c=C_3). On the group register project to the character of right multiplication by a chosen generator (r\in C):
```
    B_j = (1/3) Σ_s ζ^(-js) R_(r^s),   ζ³=1,
```
where (R_h|g⟩=|gh^{-1}⟩). These Hermitian projectors have rank 64, commute with left gauge action and every diagonal endpoint-label projector, and can be measured using a trit Fourier transform and controlled right translations. The phase state (\sum_s\zeta^{js}|g r^s⟩/\sqrt3) lies in (B_j), and left transport within a base-pair stabilizer acts by ζ to exponent (-j) on this convention. Thus the associated bundle fiber is the character (χ_j(r)=ζ^{-j}). Equivalently one can relabel probes (j\mapsto-j) so the gauge action has exponent (+j) as in the replay; either convention gives the same tested channel ranks.

Join a second register with (X,Y) roles reversed, project it to the conjugate character, and project the two middle endpoint values to equality. The latter is a diagonal, two-register comparator, commuting with both character projectors. Fix outer endpoints (0_X,a_X), without discarding gauge actions preserving those endpoints. The surviving microscopic fiber is the eight-dimensional middle register on (y\in Y), each (y) supplied by exactly one one-dimensional probe-conditioned direction of the two group registers. Taking the orbit of (0,a) instead restores full (G) equivariance; different orbit sizes are 1,3,4. This computation neither assumes the junction fusion coefficients nor projects away nonvacuum final charges. In a closed physical gauge model a measured nontrivial charge would need a conjugate reference outside the patch.

All four conditions are commuting projectors: the two probe tags, the middle comparator, and the joint outer-endpoint pin. Their open-patch Hamiltonian is Δ times the sum of their complementary projectors. The zero-energy space is exactly the eight-state fusion fiber and every other state costs at least Δ. Pinning just the outer orbit rather than its representative restores full G equivariance at the price of the evident orbit multiplicity. This gap estimate is for the deliberately engineered finite patch, not for an extended wall.

## Measurable fusion-channel projectors

The residual endpoint stabilizer (K_a\subset S_4) acts on the eight middle states (y\to h_p(y)=py+c(p)). Choose (t_z\in S_4) satisfying (c(t_z)=z). After fixing the convention with gauge character ζ^j, the monomial action is
```
  U_p|y⟩ = ζ^[j e(p,y)−k e(p,y+a)] |h_p(y)⟩,
  e(p,z) = exponent of t_(h_p(z))⁻¹ p t_z in C.
```
This follows by lifting each pair to a chosen representative and tracking the right (C) translations on the two group registers. For each ordinary irrep λ of (K_a), define the actual isotypic readout
```
    P_(a,λ) = (dim λ/|K_a|) Σ_(p∈K_a) χ_λ(p⁻¹) U_p.
```
Standard finite-group Fourier measurement of the residual gauge action realizes these projectors; alternatively Σ_λ ε_λ (P_{a,λ}) is a commuting channel-resolution Hamiltonian with the channel energies supplied as controls. The spectrum multiplicities are not chosen by those energies. The standard-library replay reconstructs the tetracode section from its nine words, independently tests the full monomial representation law, and tests Hermiticity, completeness and mutual projector products by exact arithmetic in ℚ(ζ). All 117 isotypic projector matrices including zero outcomes are checked; matrix rank divided by λ's dimension gives the fusion multiplicity. For (a=0) the normalized uniform fiber annihilates all non-vacuum outcomes when the incoming probes match, and is rejected by the vacuum projector with probability one when they differ. This is a vacuum-return discriminator rather than just a character count.

The observed ranks in order (trivial, sign, 2, 3, 3′) are (1,1,0,3,3) for matching probes and (0,0,2,3,3) otherwise in the zero relative grade. In the size-three orbit they are (1,1,1,1,4) for all pairs; in the size-four orbit they are (2,2,4) if j+k=0 and (1,1,6) otherwise. These are the local flat-patch measurement outcomes for subgroup boundaries to vacuum. They are not evidence that all 80 ordinary partial-condensate bimodules are physical low-energy junction modes or that a long-distance junction realizes this entire Hamiltonian without engineering.
