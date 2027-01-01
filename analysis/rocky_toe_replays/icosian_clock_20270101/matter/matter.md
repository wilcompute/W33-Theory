# Actual finite-height deformation of the chiral SU(3) monad: color–weak splitting, mirror obstruction, and vanishing top

This packet is a direct follow-up of the stable explicit three-term bundle and actual cubic of Life 0.191 (`equal_cost_links_20270101/matter`). It incorporates the latest independent Pass13195 (03ff7d6) rank-five height model and the independent f3a0287 proof that the light weak direction of our original E6 cubic has zero ordinary up coupling. These constructions are different comparators. Pass13195 obtains generic exactly three ordinary families and no triplet with different equivariance data, but has three doublet pairs and only one up coupling, with a supplied zero. This packet asks whether a **finite full-height continuation of our actual rank-three E6 singlet witness**, rather than another specified spurion, removes the obstruction.

## 1. Explicit finite-height continuation

Start from the prior rank-three middle cohomology V of A=O(-1) → B=2O+5O(1) → C=3O(2). On the free Z5 quotient choose old B characters (1,2;0,1,2,3,4), C characters (0,1,2), A=0. Its net index is −3. The corrected mass-split witness uses S=e1 in the neutral H¹(V) basis and N=r4 in charge-4, with both conjugate heights available. The explicit maps in height.py add two O summands of character 0,4 to B. Thus rank becomes five, and the equivariant determinant character is 4 (mod 5); the underlying nonequivariant determinant is trivial. The additional two g entries are z0,z4 and the f columns are the actual cohomological S,N polynomial representatives, respectively.

At height parameter τ multiply the four added entries/columns by τ. The composition changes by τ²(z0 S+z4 N). Correct the old f columns by τ² δf, solving δf g_old=−z0 S−z4 N. Each of the three character cubic target spaces has dimension seven and the exact linear map has rank seven. A rational correction exists for every τ, explicitly fixed by choosing free Gaussian variables zero. The maps in height.json are the τ=1 representative. This is an honest holomorphic deformation of V⊕O_0⊕O_4, with infinitesimal offdiagonal fields corresponding to the given singlet heights, not a modification of the cubic by hand. Its actual F-term composition vanishes polynomially for all τ. General gauge D-flatness, physical Kähler metric, potential and branch selection remain separate.

At τ=1, the five projective-chart Groebner unit-ideal checks modulo 101 for g=0 and all f maximal minors with quintic Q=0 certify local freeness in characteristic zero by proper specialization (all coefficients denominators invertible). The c2 and c3 classes are unchanged, requiring the earlier residual 6H² Bianchi term. The determinant torsion is accounted for by the accompanying Wilson embedding; this packet does not independently derive a ten-dimensional compactification solution.

## 2. Full exterior cohomology

Exterior^k of a monad is computed using the graded antisymmetric power of its three-term complex. The degree p=c−a term is Sym^a A ⊗ wedge^b B ⊗ Sym^c C, a+b+c=k. A and C are odd, hence symmetric. Differential uses left wedge multiplication by g with factor a and contraction with f on B, so d²=0 by fg=0. Reduced monomials satisfy z4^5=−Σ_(i<4) z_i^5. We compute all five characters of q=0 rows for k=1,2, and their duals. The q=3 rows follow from Serre duality since the quintic has no intermediate cohomology of line bundles. The possible d4 for k=2 has zero source or target in every relevant character; thus no uncomputed differential changes H¹,H². All 20 row complexes have matching rank certificates modulo 101 and 103 and all ranks are also explicitly replayed over Q in cert.py.

Both V5 and V5* and wedge²V5 and its dual have H0=0. Since rank5, det trivial on cover, h11=1, these are the Hoppe stability conditions for all wedge powers. Thus the τ=1 bundle is slope stable and admits an HYM connection on the cover; equivariant quotient inherits the result. No explicit Ricci-flat or HYM metric was computed.

Cohomology in ascending Z5 character:
- H¹(V5) = (3,3,3,4,3), H²(V5) = (0,0,0,1,0)
- H¹(V5*) = (0,0,1,0,0)
- H¹(wedge²V5) = (5,3,4,4,4), H²(wedge²V5) = (2,0,1,1,1).

For our original native E8 singlet pair (0,1), Wilson alcove labels (1,0,1,0,0,1), singlet phases 0,1, common gauge roots A2+A1, SU5 ten multiplet phases are Q=2, u=3, e=1 (counts 6,3,1). The central color and weak phases are 1,0. The cohomology assignments follow from the split decomposition wedge²(V⊕L0⊕L4) = V* ⊕ (V⊗L0) ⊕ (V⊗L4) ⊕ L0L4: for the 5bar sector use H¹(wedge²V5) of central phase; conjugate five sector uses H² of same character. For ten, use H¹(V5) of negative weight phase and H¹(V5*) of weight phase for mirrors.

Thus this actual rank-five continuation has three ordinary u,e,d etc families, **no colored twin**, **two weak-doublet pairs**, but retains one Q mirror pair (four Q, one conjugate). The missing conjugate char is structural for these B0 characters: linear g entries span z0,z1,z2,z4 and cannot span z3, giving precisely one possible conjugate class of char−3=2 whenever H¹(V*) from global sections is the only source, as here. The unwanted Q mirror cannot be removed by an f correction alone.

## 3. Actual finite-height up product remains zero

Up Yukawa is the cup product H¹(V5) × H¹(V5)→H²(wedge²V5), paired with its Serre dual. Both H¹ classes come from polynomial C sections. Their product is a Sym²C polynomial in degree two of the exterior complex. It lies in the row-zero filtration, and cannot access extra q=3 H² classes. This distinction is essential because there are two weak five modes cohomologically.

For our explicit τ=1 maps, row-zero H²(wedge²V5) has dimension one, at character zero. Its generator is evaluation of the coefficient y0² z0⁴ at the ambient fixed point e0=[1:0:0:0:0]. This point is outside the quintic, and f(e0) has rank two with cokernel row0. Every relation column has exactly zero corresponding evaluation and the exact relation rank is target dimension minus one (cert.py). This identifies the functional, not merely its dimension.

The only possible nonzero H¹(V5) products into this row-zero target have characters (0,0),(1,4),(2,3). Exact rational reduction gives respective ranks (1,0,0). In particular the physical up coupling uses Q char3 and u char2, and is **identically zero in the actual finite-height τ=1 bundle**. This is beyond the cubic expansion around the rank-three bundle; simply recombining the two specific heights with this exact completion does not produce the missing top. It does not rule out other completions, new modes, nonlinear deformations or nonperturbative couplings. More generally any Wilson line breaking the given SU5 to SU3×SU2 has distinct Q,u phases, so this sole neutral-neutral product cannot give ordinary up mass for those placements on this fixed bundle. The rank-one nonneutral fat-point mechanism in parallel Pass13195 must be distinguished from this reduced fixed-point evaluator.

## 4. Alternative placements and corrections

Enumerated all 432 possible ordered native S,N weight pairs, all true order-dividing-five E6 cocharacters, and retained exactly A2+A1 common roots and distinct singlet phases in 0,1,2 with conjugate modes available. There are 460 ordered placements. From the fixed B0 characters 1,2 plus the two added negative singlet phases, the missing z-coordinate predicts the surviving conjugate ten phase. 348 of the 460 placements avoid using it in the physical ten. However, for the original phase (0,1) and actual full-height cohomology above, of the placements with no Q/u/e mirrors the color/weak phase choices (0,4) and (2,1) give respectively nonzero color mirrors, or no surviving weak pair. Neither solves all constraints. This is an exact census of placements with distinct conjugate phase. Same-phase height directions are not covered.

In `search.py`, 51 f-correction choices in the kernel of composition derivative (fixed added height columns, linear g fixed) do not remove this conflict. `alternative.py` tests 95 explicit compatible height maps (30 phase(0,2),35 phase(1,2),30 phase(0,1)), with coordinate/radical and random vectors and corrections at prime101; 14 different H² exterior² arrays appear. No map in this finite sample simultaneously gives zero color twins, ≥one surviving weak pair, and no ten mirrors using the tested native placements. These are modular screening controls, not an exhaustive algebraic no-go. This motivates using more general equivariance arrays, as the independent Pass13195 does, or an actual rank-changing extension whose higher-order corrections also change linear g support and produce a nonreduced charged determinantal algebra. Neither supplied phase symmetry nor a prescribed spurion is derived from the exchange itself here.

## Replay and bounds

Keep prior exact.json and radical.json (input actual cubic/cohom data) and extra.py (input actual maps). With Python3, SymPy, NumPy:
- python height.py
- python exterior.py
- python cert.py (full exact rational ranks and 10 projective chart certificates)
- python turns.py
- python up.py
- python search.py
- python alternative.py

All above ran successfully, with frozen JSON output. The new map selection, compactification, Wilson turn and two heights remain supplied. This is an exact finite deformation and actual holomorphic cohomological multiplication, not a physical mass scale computation. No normalized top/Yukawa, gravity or complete TOE is claimed. Prior primary polynomial Yukawa method: [Anderson et al., arXiv:0904.2186](https://arxiv.org/abs/0904.2186). Further work on higher-order vanishing: [PhysRevD.110.086007](https://doi.org/10.1103/PhysRevD.110.086007).

For reproducibility, the random correction parameters in alternative.py are now traversed in canonical SymPy sort order; the 95 deterministic controls give 14 distinct H² arrays and still no joint success. This avoids platform-dependent free-symbol set iteration.
