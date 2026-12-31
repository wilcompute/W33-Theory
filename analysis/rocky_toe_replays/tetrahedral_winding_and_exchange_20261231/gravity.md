# Nonlinear gravity: pairwise link-current repair fails at tertiary order

The previous Life v0.127 packet (2affee80) established a nonlinear reciprocal scalar/metric counterexample to pointwise momentum closure. The parallel 4eb485a9 reserves Pass13163 on emergent link eligibility and gravity. Here we test the strongest immediate fixed-H repair: impose **every actual normal-normal Poisson bracket** as an additional constraint, rather than prescribing a guessed link momentum. It fails even at a fixture where the original and all the new constraints vanish exactly.

## Exact nonlinear comparator

Match the previous plane-symmetric diagonal 3+1 ADM discretization. Each periodic site has canonical metric (a,b,c)>0, momenta p, scalar φ, momentum π. Define A=√a,B=√b,C=√c,v=ABC. With centered D and nearest-neighbor second difference L,
R=-2[(LB)/(A²B)-(DA)(DB)/(A³B)+(LC)/(A²C)-(DA)(DC)/(A³C)+(DB)(DC)/(A²BC)],
H_i=(Σ(q_k p_k)²-(Σq_k p_k)²/2)/v-vR+π²/(2v)+v(Dφ)²/(2a).
The alternate positive edge-shared gradient replaces (Dφ)² by ((φ_{i+1}-φ_i)²+(φ_i-φ_{i-1})²)/2. At flat metric the momentum is M_i=-2(Dp_a)_i+π_i(Dφ)_i. The transverse momentum constraints are zero by plane symmetry. Matter energy depends on metric and sources the metric momentum; the Hamiltonian also depends on matter canonical variables. This is a reciprocal coupled theory comparator, not externally injected stress.

Set n=7, h=1, q=1, φ=0 everywhere, π=(1,0,1,0,0,0,0), p_a=1 and p_b=p_c=(π²+1)/4. Then all H_i=M_i=0 exactly, because the gravitational kinetic density is 1/2−2p_b. Every pairwise bracket J_ij={H_i,H_j} also vanishes: matter gradients vanish, local mixed terms cancel, and gravitational curvature-kinetic terms involve constant transverse velocities -1 and symmetric L.

The code constructs the complete symbolic first derivatives and Hessians of each nonlinear local constraint for the bracket at the fixture. With canonical Poisson matrix Ω, gradient of J_01 is B_0 Ω g_1−B_1 Ω g_0 (g_i=∇H_i,B_i=∇²H_i). For centered gradients we find
{{H0,H1},H_k} = (3/2,-3/2,1/2,0,0,0,-1/2).
For edge-shared positive energy,
{{H0,H1},H_k} = (5/4,-3/2,1/4,0,0,0,-1/2).
All 49 pairwise brackets are identically zero at the fixture in both cases. Thus lapse δ2 carries the fully pair-constrained surface out of J_01=0. Centered scalar gives 1/4 from geometric canonical directions +1/4 from scalar directions. Edge-shared scalar gives 1/4 geometric +0 scalar; changing the matter discretization alone does not eliminate the obstruction. Even these exact pairwise brackets cannot be made first class by choosing structure functions on the H=M=J=0 surface, because the tertiary bracket is nonzero there.

This is a stronger obstruction than previous weak nonclosure and does not rely on a particular guessed link-current formula. It does not rule out a modified Hamiltonian, different momentum constraint surface, dynamic lattice embeddings, alternative discrete geometry or additional secondary/tertiary constraints.

## Why simply adding further fixed-grid currents is risky: quadratic scalar sector theorem

Freeze the metric at flat values and write f=Dφ, x±=π±f, so {x+_i,x+_j}=2D_ij, {x-_i,x-_j}=-2D_ij and mixed brackets vanish. The site Hamiltonians are [(x+_i)²+(x-_i)²]/4. Let D be a centered nearest-neighbor derivative on an odd n-cycle, n≥5. Along every shortest path i=i0,i1,...,id=j, every strict internal step commutes with the distant endpoint, and d≤(n−1)/2. Repeated brackets with each next site-square generate, up to nonzero factors, x+_i x+_j + (−1)^d x-_i x-_j. Therefore **at least n(n+1)/2 linearly independent quadratic functions** appear in the generated constant-coefficient Lie algebra (all unordered sites, including the original diagonals) and the support radius reaches (n−1)/2.

Independence: at f=0, all even-distance functions reduce to distinct π_i π_j and all odd-distance functions vanish. The remaining odd-distance combinations are πᵀBf for B symmetric with zero diagonal. On odd cycles f spans the entire zero-sum subspace, so identity for every π and f implies B proportional to all-ones matrix, hence B=0 because its diagonal is zero. Tests generated the paired chiral polynomial matrices exactly over integers: n=5,7,9,17,27 gave 15,28,45,153,378 distinct independent lower-bound generators, distance 2,3,4,8,13. This is a lower bound on the frozen-sector constant-coefficient closure, not a claim that full coupled gravity has this many independent first-class constraints. Structure-function closure or redesigned geometry may avoid this quadratic growth. It does demonstrate that a fixed finite-range scalar energy algebra is structurally not the desired local deformation algebra.

## Scope and sources

[Lang and Schander, Quantum Geometrodynamics Revived I](https://arxiv.org/abs/2305.10097) derive lattice corrections to classical geometrodynamics brackets. [Bonzom and Dittrich, Dirac's discrete hypersurface deformation algebras](https://arxiv.org/abs/1304.5983) give symmetry-preserving discrete geometric constructions in special curvature sectors. This packet supplies a concrete on-shell tertiary obstruction in a reciprocal scalar comparator; neither cited result implies the specific fixture or its proof.

Run OPENBLAS_NUM_THREADS=1 python gravity.py. Python SymPy exact rational Hessian/Poisson computations; NumPy integer path certificate. No native diamond closure, quantum anomaly cancellation or general nonlinear two-polarization theorem is claimed.
