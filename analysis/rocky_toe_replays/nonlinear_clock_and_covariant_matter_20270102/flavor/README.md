# Independent flavor continuation: the genuine quartic moduli and the hidden ruler

Base: parallel **d1bf5de44635acd5c3f22b6f41169f6fdb94990f**, Pass13204, report `analysis/PASS13204_ONEKNOB.md`, manuscript `papers/life/sections/08zzzz_zzz_zzzzz_ztknob.tex`; read the 17 analysis programs and frozen fit/slow/price/neutrino/closure/limit inputs. Reservation d128f73 adds no substantive calculation. Previous local structural findings (geometric R has order dividing 9, quartic obstruction, higher-Picard charge patterns) are not removed by this pass.

## 1. Exact two-invariant quotient and a coordinate-ruler artifact

Order the seven quartic coefficients c1..c7 as in the parallel scan: z2 z4^3, z2^2 z5^2, z1 z3 z5^2, z5^4, z4^3 z5, z3 z4 z5^2, z2 z5^3. The 7-by-5 exponent matrix M has rank 5. Its integer character kernel is saturated, with basis

`r1=(-1,0,0,-1,1,0,1), r2=(0,-1,0,-1,0,0,2).`

Saturation follows because the gcd of the 2x2 minors is one; the two vectors kill M. Consequently the dense complex coefficient torus modulo independent diagonal coordinate scalings is precisely a two-dimensional torus, with invariants

`I1=c5*c7/(c1*c4), I2=c7^2/(c2*c4).`

The slice has five homogeneous coordinates; allowing all five rescalings includes a common polynomial scaling. This is a diagonal equivalence of the quartic/catalecticant data, not a proof that all complete bundle-family samples are isomorphic (their other data can change). In particular:

- A scales both invariants by k.
- B scales z3 by k, hence leaves both invariant.
- C scales z1 and z4 by k^(1/3), z3 by k^(-1/3), hence leaves both invariant.
- The A motion is also equivalent under this torus to reducing c1 and c2 by k, with c3..c7 fixed.
- The five rows for c3..c7 have nonzero determinant 12. Over C one can set these five coefficients to 1, leaving c1=1/I1,c2=1/I2. Real I1,I2 therefore admit a real representative of the quartic. The complex model can have two phases here, but the parallel real samples cannot generate a CP-odd Jarlskog invariant.

The two purported partner-safe B/C directions do not vary the diagonal-equivalence class of F. Redrawing the bundle and fixing the ambient ruler may still vary physical input; a new invariant is needed to characterize that. Six of the 14 price scan directions lie purely in the coordinate orbit. The entire price scan has I2 weight zero, so the second actual modulus **was not tested in that scan**.

**Covariant numerical test:** use frozen relation matrices of eight actual parallel-size seeds, and transform the SAME monad ten-sector relation matrices under B/C rather than redraw them. Let D=diag(a^m) in degree two. If F transforms by a^m in degree four, its bilinear pairing changes as Y'=D_L Y D_R, whereas polynomial section coefficients and all relation rows transform by D^-1. The cohomological polynomial norm must transform w'=wD. Therefore on orthonormal quotient representatives all singular-value ratios agree. We checked 64 cases (two modes, four k, eight seeds). Max charm/top residual = 3.33e-16 with transported norm; keeping the old FS monomial ruler instead changed the ratio by factors between 0.0010000109 and 2.83253286. This explicitly generates a spurious ~1000-fold hierarchy for a coordinate-transformed object. It does not compute the true Ricci-flat/Hermitian Yang-Mills kinetic metric, nor disprove a genuine A deformation.

## 2. Unfitted same-member audit

Audit all 331 frozen rows of Pass13204 (all unique after grouping by knob/ruler/k/seed). The seven advertised comparison quantities must be evaluated on a **single** model rather than seven separate medians. Use worst multiplicative factor from the supplied targets, no fitted parameters. No row meets all seven within factor 3; one meets factor 5, 12 meet factor 10. Best row is flat ruler A=20, seed 2401, worst factor 4.15280954. Its unfitted b/tau=.121824, Vtb=.999757, Vud=.991607. The offdiagonal correlations of log residuals reach .820122; in the best group the independent Mahalanobis statistic is 6.054 while the full-covariance value is 13.416. These are descriptive sample statistics, not a likelihood significance test, and do not prove an excluded region between samples. All coefficients in the supplied real sampling are real, giving J_CP=0, and up/down ranks are structurally two in the advertised family; normalization alone does not lift those zeros.

## 3. Proton operator tensor, not simply its rank

For each of the four frozen slow-channel tensor tables, evaluate exact modular antisymmetry and flatten the uude tensor as E* ⊗ (Λ²U*) ⊗ D*. Its multilinear ranks are (1,1,1), so the tensor is decomposable. In the two 16960 seeds and 16967, it annihilates the light right-down null direction but acts on the light right-up null. The remaining 53570 control has rank-three up and nonzero QQQL. The vanishing d-null contraction is a basis-independent result for the massless texture, not a protection theorem for a future mass-lift mechanism.

The rank-four subbundle S argument applies to cubic wedge products (if the cohomological classes lift to S). A dimension-five operator computed by integrating out heavy states is a Massey/homotopy product; simply knowing Λ⁵S=0 does not force that higher product to vanish unless the heavy contracting homotopy also preserves S. The simultaneous nonzero uude is exactly why no generic all-order protection follows. The independent prior 763-support scan excluded jointly vanishing uude and the relevant down rank; the parallel discovery does not evade it.

## 4. The neutrino map survives gauge quotient, but 33 is not a moduli count

In the monad O(-1) → O^6⊕O(1) → O(2), with the six g_i=z_i fixed, residual equivariant frame variations are the twelve λ_i linear shears and two independent scales:
δf_i=-λ_i f6, δg6=Σ λ_i z_i; plus δf_i=f_i,δg6=g6 and δf6=f6,δg6=-g6. The 2-dimensional linear polynomial space for each λ_i is forced by deck charge. A common frame scale acts trivially. More systematically, B-frame infinitesimal generator has block form ((aI,0),(λ,b)); A and C scales a,c, so δf_i=(c-a)f_i−f6 λ_i, δf6=(c-b)f6, δg6=Σλ_i z_i+(b-a)g6.

For six support/seed combinations (including full 16999), at p=32003, these 14 independent frame tangents lie inside the parallel 33 changes and are annihilated exactly by the four-doublet coupling. Thus the supplied polynomial deformation slice has at most 19 classes after frame quotient; at most 18 with the Higgs light. The four-doublet coupling has rank 4 and the projected three-lepton map still has rank 3 with the Higgs light for all six cases. This is a genuine gauge-quotient consistency check, but no full H¹End(V) spectral sequence, true kinetic metric, Majorana mass, stabilization or low-energy neutrino hierarchy has been supplied.

## 5. Higher Picard escape, bounded asymmetric control

Extend the previous equal-Kähler-ray tetraquadric screen to arbitrary asymmetric positive slopes, with each line bundle component in [-B,B]. The exact index constraints and Bianchi residual c2_i<=24 are imposed before a necessary Koszul line-bundle cohomology upper bound for Hu,Hd. Two charge classes from the prior safe d4/d5 screen are tested. For B=3,4,5,6, the pattern with tens indices (-8,-4,0,0,0) has 32,36,40,44 index-valid assignments after sorting its first vector; 24 anomaly-passing assignments at each B; none has both Higgs cohomology upper bounds positive. The other pattern (-4,-4,-4,0,0) had no index-valid assignments. Thus letting the Kähler ray vary cannot rescue these two patterns within the component box, even before enforcing the nonlinear slope conditions. Not a global tetraquadric or higher-Picard no-go outside that box.

Established alternatives exist and deserve a much stricter comparison: Buchbinder, Constantin, Lukas [A Heterotic Standard Model with B-L Symmetry and a Stable Proton](https://arxiv.org/abs/1404.2767), and [The Moduli Space of Heterotic Line Bundle Models: a Case Study for the Tetra-Quadric](https://arxiv.org/abs/1311.1941). Anderson et al. [Heterotic Line Bundle Standard Models](https://arxiv.org/abs/1202.1757) already demonstrate many realistic charge/spectrum models and forbidden d4/d5 sectors. The project-specific novelty is the exact quotient and native charge/coupling falsifiers, not the existence of a stable-proton heterotic construction. Repo search had prior tetraquadric searches and 1311.1941, but no hits for 1404.2767.

## Replay

From the packet folder:
- `python knob_audit.py`
- `python covariant_transport.py`
- `python proton_and_price.py`
- `python asymmetric_tetra.py 6` (B=3,4,5 also replayed)
- `python neutrino_gauge.py --upstream /path/to/W33-Theory/analysis` (existing verified upstream Pass13203 modules; use actual repository analysis path).

NumPy, SymPy; SciPy only if a lower-rank slope candidate reaches the necessary slope screen (none in these runs). Frozen results in matching JSON. Optional input regeneration: `python generate_covariant_input.py --upstream /path/to/W33-Theory/analysis`. Input files are exact extracted/copy-selected inputs from d1bf5de frozen data and eight generated size-seed ten-sector relation tables. No new code in this packet is published separately from the parent integration.
