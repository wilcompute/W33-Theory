# Native 5×5 torus winding crossover

Model: active two-slot controlled transposition exchange +gV, normalized Casimir C2/3, one selected spectator line at each site and physical Gauss Gv=+1. The same statements hold inside the all-good block of a selector; wrong-block exclusion for the engineered selector was previously proved. Take g→0+, J=(5/64)g⁴ and h=c g^(1/5) J with c≥0 fixed. Native, full-matter finite-volume spectrum has four lowest eigenvalues, after a common scalar, given by g⁵·{−2r,0,0,+2r}+O_c(g^(26/5)), where r=hypot(175/1024,(875/8192)c⁵). Hence width coefficient at c=1 is 0.8061263174364773; two mechanisms match at c=(8/5)^(1/5)=1.0985605433. The gap above the band is 4J+o(J). This is not uniform in L or a finite-g global stability theorem.

1. For each link Z configuration z, the frozen matter Hamiltonian has unique analytic normalized ground |u_z(g)> with vacuum overlap chosen positive. Because the matter vacuum is even under the swaps, this phase choice is exactly equivariant under z→gauge*z. Each fiber has gap 1+O_5(g), and the combined ground-matter band stays separated from all excited matter eigenvalues by 1+O_5(g), since the whole torus is fixed. Frozen compression is exact. Its compressed link flip has matrix element <u_{z^e}|u_z>=1+O_5(g²), since normalization and the phase convention kill the first derivative. Eliminate high matter under the h term by a finite-dimensional spectral direct rotation, contributing O_5(h²) to the band Hamiltonian in addition to O_5(g²|h|) in the direct compression. All constructions commute with Gv; links in the matter-ground band satisfy ordinary toric stars. See Bravyi–DiVincenzo–Loss for direct rotation, https://arxiv.org/abs/1105.0675.

2. The frozen diagonal expansion through degree 5, dropping a scalar, is −J ΣBp + g⁵[p ΣBp + b Σ C_x + b Σ C_y] + O_5(g⁶). Here C are the ten straight winding Wilson cycles (five each axis), b=35/1024, p is an unspecified fifth-order plaquette coefficient. Gauge invariance confines a Fourier monomial to an even edge subset, and the order bounds its support by 5 edges. The only nonempty possibilities on 5×5 are a single plaquette or a straight shortest winding; uniform lattice translations and axis swap impose the common coefficients. For a shortest winding, each edge must be used exactly once, each site is hit twice, and projection to the color singlet forces two incident generator indices equal. Each active-slot antisymmetric eigenvalue in the two-generator singlet correlation is 1/8, with eight possible color indices and factor 2 per raw exchange. Every proper prefix has matter cost 2 times the run count. Folded terms cannot contribute to this support because every proper subset is a forest. The coefficient per winding is (+) 2⁵·8·(1/8)^5 ·70/2⁴=35/1024. All parallel windings agree on the flux-free toric code space, yielding coefficient 175/1024 per logical Z. The term p ΣBp is scalar there.

3. The reduced toric Hamiltonian with perturbation −hΣX has a four-state isolated band at ρ=h/J→0, with first logical electric term −J×5 C(8,4)ρ⁵/4⁴ times (X1+X2), where labels pair intersecting primal and dual loops. This follows by the same run enumeration: each proper prefix has energy 4J times the run count and no smaller support can distinguish twists. J=(5/64)g⁴ gives coefficient −(875/8192)c⁵g⁵. Corrections are O(Jρ⁶). The perturbed band rotates from the toric code projector by O(ρ), so the magnetic fifth-order compression changes by O(g⁵ρ). Eliminating its off-band matrix elements costs O(g¹⁰/J). Combine these with microscopic remainder O(g⁶+g²|h|+h²). At the chosen joint scaling, the largest remainder is O_c(g^5.2). Since the two pairs of logical X/Z are Pauli operators, the 4×4 logical matrix is the sum of one identical single-qubit matrix per topological qubit, yielding the claimed eigenvalues.

4. Fixed-ρ refinement: define J_eff=J−p g⁵ and tune h=ρJ_eff. For fixed sufficiently small nonzero ρ, the fifth-order winding gives no first-order shift of the four reduced energies, even in the degenerate mixed-twist pair on the square torus. It flips exactly one electric twist, while the mixed pair differ in both. Adjacent-twist gaps are nonzero at fixed small ρ by their order-ρ⁵ leading coefficients. Thus the four native energy differences agree with the reduced-model differences using J_eff up to O_{5,ρ}(g⁶). It is not valid to take this error uniformly as ρ→0; the explicit crossover is the replacement. The next order at fixed ρ mixes winding with other true sixth-order corrections and is not isolated here.

Exact tiny arithmetic replay, Node or V8:
```js
let runWeightSum=0; const L=5, full=(1<<L)-1;
function rec(p=0,d=1){if(p===full){runWeightSum+=1/d;return;}
for(let j=0;j<L;j++)if(!(p>>j&1)){let q=p|1<<j,r=0;
for(let k=0;k<L;k++)r+=((q>>k&1)&&!(q>>((k+L-1)%L)&1))?1:0;
rec(q,d*(r||1));}}
rec(); if(runWeightSum!==70)throw Error("run sum");
let Z=5*2**5*8*runWeightSum/(8**5*2**4);
let X=5*runWeightSum*(5/64)/4**4;
if(Z!==175/1024||X!==875/8192)throw Error("coefficient");
console.log({Z,X,widthAtC1:4*Math.hypot(Z,X),crossover:(Z/X)**.2});
```
This is a structural analytic finite-volume result for width five, not full-matrix ED and not a uniform width-extrapolation.

