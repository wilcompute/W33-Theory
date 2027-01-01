# The missing B−L breaking sector, and an exact neutrino deformation leaving all quark light modes zero

This packet cross-checks Passes 13197–13199 context and parallel rational witnesses (commits 0542277f, e35197da, 93021c8f, d8c844ed, 02f92615). It is independent of the parallel theorem for the neutrino-silent texture and their nonzero aligned QQQL detector. It asks whether the no-leftover SU(4) monad actually has a high-scale breaking route, and whether one can move along the Higgs locus to lift neutrinos and light up quarks.

## 1. Exact gauge-root audit

In the standard E8 roots (240 nonzero roots), use first five coordinates for D5 and final three for D3≅A3. This gives the standard Spin(10)×SU(4) decomposition of the adjoint:

    (45,1) + (1,15) + (10,6) + (16,4) + (bar16,bar4).

Write root coordinates doubled to integers z. Choose the usual color A2 simple roots and left A1 root e4−e5. Then the integral charge X=3(B−L)=−(z1+z2+z3), and 12Y=−2(z1+z2+z3)+3(z4+z5). Their SM singlet roots require z1=z2=z3 and z4=z5 and Y=0. Exact enumeration finds twelve neutral D3 roots (plus neutral Cartan directions), four spinor roots with X=+3 and four conjugate spinor roots with X=−3. There is **no SM-singlet elementary E8 adjoint state of X=±6**. In the rank-four no-anti-family branch only one spinor polarity survives H¹. The Higgs doublets are X=0.

Thus a right sneutrino condensate has odd X and breaks the matter parity (−1)^X from the previous gauge-parity construction; a charge-six condensate could leave it intact, but this elementary state is absent. The residual subgroup of a standalone integer-normalized X circle broken by charge-three is Z3 (possible quotient identifications with the color center do not restore matter parity). The usual ±2 B−L Higgs would need additional representations or a nonperturbative composite sector, not a neutral modulus of this adjoint spectrum. The perturbative other E8 adjoint is uncharged under visible B−L.

A cyclic Wilson line on the Z5 quotient necessarily preserves rank, since one compact group element is conjugate into a torus. It cannot lower rank five to rank four while retaining precisely the target Standard Model subgroup. Could the commutant B−L instead acquire a perturbative Green–Schwarz/Stückelberg mass? As a direct audit, compute Tr_adj(T H) and Tr_adj(T H³), where T is X or 12Y and H is arbitrary SU(4) Cartan curvature. All 26 coefficients of the two linear/cubic polynomials vanish exactly by the E8 root sum. This extends to invariant polynomial traces of SU(4) field strength by conjugacy and polarization. The pure SU(4) commutant and flat Wilson line therefore do not supply the standard continuous axionic BF coefficients (model-dependent trace with F, universal trace with F³ or trace times other curvatures). No torsion, singular transition, additional background flux or exotic nonperturbative sector is analyzed. This rules out the ordinary smooth perturbative mass route under the stated bundle/flat-line inputs.

Related primary literature: A Heterotic Standard Model, https://arxiv.org/abs/hep-th/0501070 ; loop-corrected heterotic compactifications with line bundles and axionic couplings, https://arxiv.org/abs/hep-th/0504232 ; original E8 branch standard. This is not a priority claim for the group-theory or Green–Schwarz formulae.

## 2. D-flatness and a geometric rank-change obstruction

For the monad O(-1) → 5O+O(2) → O(3), the dual H¹(V*) is zero: the five constant middle dual sections map isomorphically onto the five linear forms of O(1), and line-bundle intermediate cohomology vanishes on the smooth quintic. H¹(V) supplies the three surviving invariant right-singlet modes, no conjugates. If a charged singlet direction is viewed as turning on a rank-five SU(5) bundle extension, the relevant extension is

    0 → V → E → O → 0,

with Ext¹(O,V)=H¹(V). Its reversed extension would require Ext¹(V,O)=H¹(V*)=0. The first extension can exist holomorphically, but V and O both have degree/slope zero for every Kähler class, since both have c1=0. A nonsplit extension is strictly semistable and cannot be polystable: for a Hermitian Yang–Mills connection the slope-zero subsheaf would be parallel, hence have an orthogonal holomorphic complement, splitting the extension. This is the exact geometric counterpart of all surviving SM-singlet B−L charged moduli having the same charge sign. In the ordinary zero-FI D-flat quotient none can condense nontrivially while preserving SUSY and SM. This does not rule out a discontinuous topology change or genuinely distinct bundle.

In the simplest canonical soft comparator V_s=Σ m_i² |v_i|² + (g²/2)(q Σ|v_i|²)², q same for each surviving singlet, stationary nonzero radial norm is bounded by Σ|v_i|² ≤ max_i(-m_i²)/(g²q²). Thus the vector mass (canonical convention m_V²=2g²q²Σ|v|²) is bounded by twice the most negative soft mass squared. Raising B−L by taking a large sneutrino VEV is not independent of the SUSY scale in this minimal model; extra potential terms/flux/FI could evade the comparator but are not derived.

Original minimal B−L MSSM result: Barger, Fileviez Pérez, Spinner https://doi.org/10.1103/PhysRevLett.102.181802, https://arxiv.org/abs/0812.3661. Its low-scale spontaneous R-parity violation is physically known. The project-specific obstruction is checked against the actual no-leftover geometry, its extension direction and previous parity carrier.

## 3. The full three-family neutrino problem, not a one-family estimate

The earlier Pass13197 script used a one-family mass seesaw. Let D=v_uYν be the complete three-family complex Dirac table. The minimal neutral matrix in the basis (ν_L³,N^c³,λ_BL) is

    M = [[0,D,0],[Dᵀ,0,w],[0,wᵀ,Mλ]].

No direct Majorana terms or other neutralinos are included here. The 6×6 principal Dirac block has Takagi singular values σ1(D),σ2(D),σ3(D), each twice. Singular values of any compression are bounded by the corresponding ordered singular values of the full matrix. Hence the sixth largest physical mass is at least σ_min(D) for **arbitrary complex w and Mλ**. At most ONE mass can be below σ_min(D). If all three singular values have a sizable lower bound, no choice of large B−L scale converts three ordinary Dirac pairs to three light neutrinos. Also det M=−Mλ det(D)^2 independent of w, by the inverse of the Dirac block (its sterile-sterile part vanishes).

For a nonzero VEV, rotate the sterile basis to v/||v|| with two orthogonal companions Q. Write A=Dv/||v|| and B=DQ. Integrating out one heavy sterile/gaugino pair at zero energy gives the 5×5 Schur effective block

    [[Mλ A Aᵀ/|w|², B], [Bᵀ,0]],

in a convention with positive real w. For all y, the norm of B y projected onto the complement of A is min_t ||A t+B y|| ≥ σ_min(D)||y||. After an active unitary congruence selecting this complement, the rank-one Majorana term drops and a 4×4 Dirac compression has all four singular values ≥σ_min(D). This compression proves that even the high-scale effective comparator has at least four too-heavy modes in the full-rank sizable-Yukawa case. The Schur block is a zero-energy effective mass rather than the exact finite-frequency eigenspectrum. The 7×7 result, in contrast, is exact. Full MSSM neutralino mixing, nonperturbative Majorana terms, or radiative masses are not ruled out, and actual normalization of the holomorphic table is unestablished.

There is a second obstruction before electroweak breaking: W⊃H_u(μH_d + (Yν v)_i L_i). The one positive-hypercharge doublet has a supersymmetric bilinear mass sqrt(|μ|²+||Yν v||²), and it pairs with a linear combination of the four negative-hypercharge doublets. A high-scale v with full-rank sizable Yν removes the only up-Higgs doublet instead of preserving the light MSSM spectrum. In particular ||Yν v|| ≥ σ_min(Yν)||v||. A rank-deficient Yν could align v in its kernel, but such a soft-scale VEV still breaks matter parity and does not evade D-flatness. No assertion is made that the actual normalized Yukawa minimum is large; the bound is conditional on it.

singlet.py verifies all root/trace assertions and 800 seven-mode Takagi compression/determinant cases, 640 Schur controls, using actual rational full-rank table from the parallel 93021c8f witness for one test plus complex random controls. The exact raw determinant is −56219863068800/249210580551411. Its singular ratios in the provided polynomial bases are (1,.0679345,.0024023); these are not physical HYM-normalized ratios. Numerical spectral tests pass within roundoff.

## 4. A genuinely traversable Higgs-preserving neutrino deformation, without any charm

Use the aligned characteristic-zero Pass13198 polynomial in parallel 02f92615 proton.json (input snapshot source_aligned.json). The four slice variables a,b,c,d have Z5 weights 1,2,3,4; f_i=ΣA_ij x_j for the first four cubics, A skew, free fifth cubic f0, quintic F. At the rational seed there are precisely two one-dimensional sextic dual functionals λ0 and λ4 and three cubic family representatives for each weight. For the declared aligned Wilson charges, up map=(R3,3×R3,1→R6,4), neutrino=(R3,0×R3,4→R6,4), down=(R3,3×R3,2→R6,0), lepton=(R3,0×R3,0→R6,0).

The base has zero-dimensional affine common ideal, so no projective basepoints in F map on slice. The five cubics are independent and the twenty skew-quadratic Hoppe constraints have full rank. This establishes stability at base by the same exterior-square argument in the parallel exchange_connection_20270101/stability.py: cubic independence kills H0(V), dual constants kill H0(V*), full-rank 20 constraint forces the skew block to zero and the remaining quadratic solution a pure g-wedge. Stability, smoothness and no-triplet channels persist in an open neighborhood. For perturbations, the full quintic is x0^5+F, and the monad's g=(a,b,c,d,x0,−f0), Fmap=(f1,f2,f3,f4,f0,x0) maintains exact composition.

Differentiate the two degree-six relation matrices A_c(t)λ_c(t)=0, fixing one nonzero component of each λ to one. The tangent condition is A δλ+δA λ=0. Use full skew quadrics, free cubic, invariant quintic coefficients. Keeping the two dropped coefficients fixed at zero gives 26 parameters, 26-dimensional map tangent and all neutrino and light-up projected derivatives zero. Allowing both omitted coefficients to vary gives 28 parameters and a 27-dimensional tangent; the neutrino derivative vector space has dimension one, but the up derivative between both light nullspaces is STILL zero in every tangent direction. This is a precise first-order obstruction at the chosen seed, not a theorem for every texture.

A nonzero neutrino tangent actually extends to an exact polynomial path. The changes, with scalar t, are

    ΔA12[d²] = −2t,
    ΔA13[a²] = −3t/2−t²,
    ΔA14[c²] = 4t/3,
    Δf0[a²d] = 5t−t²,
    ΔF[d⁵] = −27t³/4−t⁴/6.

All other coefficients fixed. These were obtained by solving the same linearized constraints at each series order; then the exact polynomial identity A_c(t)λ_c(t)=0 was checked over Q[t], not merely sampled. At t=0 all expected ranks hold; by nonzero minors and persistent nonzero functionals they hold outside a proper closed set (locally for all sufficiently small t). In the fixed free-monomial quotient coordinates the up/down/lepton matrices each retain rank one, and the neutrino matrix is exactly

    [[3 t³/4,−3 t²/4,t²/2],
     [−t³/2,t²/2,−t²/3],
     [3 t²/2,−3t/2,t]].

Indeed rows one and two are t/2 and −t/3 times row three. It has rank one for t ≠ 0; all quark light masses remain zero along this path, and up and down still share their heavy left factor. The neutrino coupling can be arbitrarily small relative to the heavy up in raw polynomial units along this exact smooth-family comparator. Neither t nor the kinetic normalizations are fixed, and no charm mass is obtained. The nonzero tangent is a possible source of a soft holomorphic trilinear via a modulus F-term, but no actual supersymmetry-breaking source or proton-safe potential is derived; the aligned quartic obstruction at the base remains.

This is a sharper distinction between the two prior observations: a neutrino-silent exact point cannot be repaired by generic infinitesimal light-up perturbations even when the two Higgs constraints are enforced, while there is a concrete path in the opposite direction (small nonzero neutrino, no charm). A possible mechanism for simultaneous viable quark and neutrino flavor must alter the multiplication, invoke genuinely independent soft/nonperturbative sectors, or change geometry. A surviving extra singlet of the opposite charge or charge-even B−L-breaking field is not a harmless omitted parameter; it changes the actual spectrum or compactification.

Replay: python singlet.py and python tangent.py, with NumPy and SymPy. Inputs source_*.json contain only the prior public numerical/polynomial witnesses used (provenance recorded); outputs singlet.json and tangent.json. All scripts passed. No push performed; no complete TOE or experimental mass prediction claimed.
