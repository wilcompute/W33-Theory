# Actual characteristic-zero Pass13196 matter, all-order neutral-moduli mirror obstruction, and hidden-sector correction

This packet independently studies the newest parallel best-case rank-five geometric compactification, Pass13196 5c2c6fd. It is not the earlier rank-three E6 model or our rank-five continuation. Pass13196 has three ordinary families, one extra u-type mirror pair, one weak doublet pair, no colored twin, a rank-one up coupling, zero down/tau cubics and zero tested heavy-triplet quartics. The question is how much of that survives characteristic zero, which missing couplings are recoverable by actual bundle moduli, and whether the supplied hidden bundle can repair the scale.

## 1. Lift the actual parallel model to characteristic zero

The rank-five bundle is middle cohomology of
```
O(-1) → 5 O(1) + 4 O → 3 O(2).
```
Use exactly parallel Pass13196 S equivariance: be=(0,0,0,1,3), trivial summand charges (4,3,2,1), ga=(0,2,4), with their convention w(mon)+shift. Our exterior program negates all characters, giving BC−w(mon). In either convention the determinant has nonzero torsion character, compensated by the Wilson embedding. On the cover det is trivial, c2=4H², c3=−6H³ and index−15. The hidden residual is 6H².

`lift.py` runs the actual parallel generator (seed4, p=101, source files retained), takes the integer linear f columns and solves its quadratic composition constraints over Q. The composition system has rank21, 30 free variables. Reduction of the rational kernel gives the entire modular kernel. We solve for coefficients whose reduction gives the actual generated parallel map, so **every entry of f,g reproduces that specific finite-field certificate**. The resulting rational maps in lift.json compose to zero identically, not just modulo a prime. All ten projective-chart Groebner tests on the quintic modulo101 are unit ideals, thereby verifying local freeness over characteristic zero.

The exterior complex of the three-term monad has term Sym^a(A)⊗wedge^b(B)⊗Sym^c(C), a+b+c=k, degree c−a. Differential inserts g and contracts f. Its q=0 rows and their duals give q=3 rows by Serre duality. For k≤2 the only possible cross-row differential d4 has zero source or target. Both primes 101/103 and full rational replay for all 20 complexes give, in our sign convention:
- H¹(V)=(4,3,3,3,3); H¹(V*)=(1,0,0,0,0)
- H¹(wedge²V)=(6,3,4,4,4); H²(wedge²V)=(3,0,1,1,1).
- H0(V), H0(V*), H0(wedge²V), H0(wedge²V*) all vanish. Hoppe stability applies on h11=1 cover, hence an HYM connection exists and descends equivariantly. No physical metric was found here.

Wilson phase bookkeeping of Pass13196 gives Q=char3, u=0, e=1, d=1 (5bar), L/Hd=3 (5bar), Higgs partner Hu dual to H²(wedge²V) char3; this reproduces 3 Q,4 u,3 e,1 ubar,3 d,4 L/Hd,1 Hu, zero triplet partner. The actual Q×u polynomial cup into degree-two exterior complex gives the rank-one matrix with sole (0,0) entry (up.json, arbitrary common scale), no physical normalization. All 45 tested ten×fivebar pair products (9 Qd,12 eL,12 ud,12 QL) are closed and exact over Q in the degree-two wedge³ global complex. Thus all the corresponding down, tau and dangerous renormalizable proton couplings vanish at this actual rational model, not merely by modular cancellation. This is independently certified rather than repeated from the parallel output.

## 2. Strong structural obstruction to lifting the unwanted up mirror

The missing linear coordinate z0 in the four O-summand entries of g is forced by equivariance. The dual cohomology H¹(V*) is exactly the cokernel H0(4O)→H0(O1), with the four basis maps z1,z2,z3,z4. Higher intermediate line cohomology vanishes. Hence H¹(V*)_0 contains z0 for every such equivariant monad; nonzero four entries give exactly one. This cannot be fixed by varying f. We also ask whether changing the complex or leaving the monadic moduli chart offers an ordinary neutral singlet mass mechanism.

At the actual rational lift, the endomorphism deformation map
```
Hom(A,B) + Hom(B,C) → Hom(A,C),   (δg,δf) ↦ f δg + δf g
```
has rank 21 in **each of five characters**. Even the δf-only map is full rank; since the ideal of g contains z1…z4 and a nonzero z0² quadratic, degree-three compositions cover every cubic. The rank was directly certified over two primes with rational lift, giving rank105 over Q. In the endomorphism hypercohomology all line bundle terms have no q=1,2, and q=0 H² vanishes by this surjectivity. Serre duality kills the q=3 H^(-2) contribution to Ext¹. The tangent dimensions by character are (11,22,20,20,22), total95 and quotient11. The monad map incidence variety is smooth at this point; after stable equivalences its dimension equals the full deformation tangent space, so every local bundle modulus is monadic. This is an actual local moduli chart, not a restriction to selected polynomial coefficients.

Therefore the offending vectorlike u pair is massless along the entire local stable bundle moduli chart. Any holomorphic mass matrix generated by perturbative neutral bundle-modulus variations has an identically persistent null pair; at the origin the effective superpotential cannot have a term that lifts it by a finite power of those moduli. Smooth equivariant polynomial quintic deformations also keep the same linear cokernel and index. This extends a cubic rank-zero statement to geometric neutral-modulus deformations, including nonlinear finite deformations in the chart.

The visible E8 branch under SU5 structure group has charged 10 and five matter, with no additional ordinary Standard-Model-singlet charged matter at full height. Neutral bundle, complex structure and Kähler moduli do not provide an identified classical mass mechanism for this pair. Visible/hidden HCS sectors are separate at tree level. Nonperturbative worldsheet effects, flux-induced couplings, additional fields, transition to a different equivariance/topology and SUSY-breaking effects are not excluded. A successful route should not assume a new singlet spurion without showing the new mode.

## 3. Hidden sector made exactly integral and invariant

Parallel Pass13196 proposes the rank-four symplectic instanton-type monad O(-1)^6→O^16→O(1)^6, c2=6H². We obtain the exact canonical real integer solution rather than a modular random form. Let x=(z0,z1,z2), y=(z3,z4,7 z0), f=[X,Y], where each of the two k×(k+2) blocks is a degree-two band convolution. Pair x-column j with y-column n−1−j, n=k+2=8, via a constant skew J with signs +/−. Then fJfᵀ=0 because X J0 Yᵀ equals its transpose (the coefficient depends only on i+j). J determinant1. The clock pairing charge is k+4=10≡0, hence the form is untwisted invariant on the quotient. This is an explicit exact symplectic bundle, not a characteristic-p-only witness.

At every projective point at least one of x,y is nonzero; that band's rows are independent by polynomial convolution. Thus f is surjective everywhere, and g=Jfᵀ injective everywhere. Both the ambient and quintic complex are locally free. H0(U)=0 and H0(wedge²U)=1, the unique global section being nondecomposable symplectic form. Together with self-duality and h11=1, this establishes stability: a destabilizing rank-two determinant would supply a decomposable wedge² section, and ranks1/3 contradict H0(U)=0. Its Chern class exactly fills the visible residual, without deriving either bundle dynamically.

Exact rational row-zero cohomology reproduces parallel H¹(U)=(2,3,3,3,3). For wedge² U the row-zero H¹ array is (3,3,2,2,3), H²=(1,1,0,0,1), with one invariant H0. Because k≥2, a q3 row may supply additional H¹ wedge² modes; the reported three invariant vector modes are a **lower bound**, not an exhaustive cohomology conclusion without the cross-row differential. The two invariant spinors are exact and structural: every stable hidden monad of this same type has h1(U)=30−16=14 on cover and two in invariant char, independent of its continuous map parameters. Thus neutral hidden moduli do not gap these two modes.

The Spin(5)×Spin(11) branching of E8 is (10,1)+(1,55)+(5,11)+(4,32), so Spin(11), not merely SO(11), is required to accommodate spinor matter. With long-root normalization T(vector)=1, T(spinor)=4, N=1 one-loop b0≤3×9−2×4−3=16 until those modes are lifted. Pure-gaugino b0=27 is not justified without a genuine mechanism to gap the matter; massless charged matter may change the entire nonperturbative vacuum, not just a numerical exponent. This is a structural limit to using a pure-condensate partner scale as an explanation for the visible extra u pair. No actual nonperturbative hidden vacuum or gravitational coupling is claimed.

## Replay

Python 3, NumPy, SymPy. The two `toe_pass13194_four.py` and `toe_pass13195_five.py` are the parallel source dependencies at 5c2c6fd, included unchanged for self-contained comparison. Run lift.py, exterior.py, cert.py, moduli.py, up.py, down.py, vanishing.py, hidden.py. All new scripts ran and outputs frozen; these are proof/finite exact computations, not HYM numerical metrics or physical particle masses.

Primary method references: [Anderson et al. polynomial Yukawas](https://arxiv.org/abs/0904.2186), [higher-order heterotic vanishing conditions](https://doi.org/10.1103/PhysRevD.110.086007). Parallel instanton work references [1912.07222](https://arxiv.org/abs/1912.07222). The key new directions are either find a geometric construction with different equivariance and full cohomological mass matrix, or compute a genuine nonperturbative mass on the actual mirror mode; it cannot be fixed by neutral deformations of this best-case monad.

## 4. Actual higher couplings: all first neutral-modulus jets of down and proton channels vanish

We did not stop at the cubic table. The 49-dimensional composition-zero tangent kernel in invariant character zero contains a 38-dimensional infinitesimal map-equivalence space. Exact elimination gives a complement of eleven basis vectors, representing **all** quotient bundle moduli. For each one, differentiate the actual exterior differentials with respect to its δg, δf. For a degree-one fivebar representative b with d b=0, solve
```
d δb=−δd b.
```
Each ordinary ten representative t is a polynomial C section and stays fixed locally. At the base point t b=d β is exact, so the derivative of the paired class is represented by
```
t δb − δd β.
```
This is the derivative in cohomology, not merely the derivative of a raw coefficient sampled with a fixed invalid representative. Reduction modulo the actual wedge³ differential for every independent pair gives zero. The 45 Qd/eL/ud/QL pair products for each of 11 directions give **495 exact rational jet checks**, all zero. Two independent modular computations at primes101 and103 repeat all 495 checks each. This establishes the absence of quartic couplings with one classical neutral bundle modulus for those down/tau and proton-facing channels in this model. It is a stronger obstruction to the missing bottom and tau than the parallel cubic alone; it is not an all-order vanishing theorem for trilinear Yukawas under arbitrary finite deformations. The vectorlike u-pair persistence in Section 2 is all-order within the local geometric monadic family and distinct from this first-derivative result. Higher jets, instantons, new fields and compactification transitions remain open.

Additional replay: `python jets.py 101`, `python jets.py 103`, `python jets_exact.py`. No additional dependency beyond the exact lift and exterior/moduli scripts. These compute jets_101.json, jets_103.json, jets_exact.json, respectively. The original parallel data JSON files are not used by any script and need not be copied.
