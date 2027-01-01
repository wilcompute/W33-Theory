# E6 weak exchange normalization, neutral pair channel and six-partner scale

## Scope and prior results

The earlier [neutral route](https://github.com/wilcompute/W33-Theory/commit/fc453cdfad1534bb9f18485ec20644dd1be7390e) showed that a supplied negative commutator-square mixed flavor interaction could select 33 simultaneous broad flavor tuples, whereas geometry-only costs, separate spectra and naive coherent path sums could not. The remaining issue is whether the actual GUT representation and weak interaction produce that sign/operator. We now reconstruct the actual trinification E6 cubic and all its Lie generators, use its charged/neutral weak vertices to analyze a finite exchange comparator, and assess the parallel [Pass13179 two-height six-partner model](https://github.com/wilcompute/W33-Theory/blob/c1abe035259b43c0f5a9c43c1382caf8c8abd77d/analysis/toe_pass13179_neutrino.py). External precedents: [E6Tensors](https://www.sciencedirect.com/science/article/abs/pii/S0010465516302818), [Bando and Kugo](https://arxiv.org/abs/hep-ph/9902204), [minimal SUSY E6 with 351′](https://arxiv.org/abs/1504.00904). The representation arithmetic is exact; the weak exchange and Yukawa textures remain finite modeling choices.

## Actual E6 invariant and normalization

Use the native trinification 27 as three matrices L,B,C along the oriented SU3³ arrows, with cubic J=det L+det B+det C−Tr(LBC) (previous repo chart [2026-11-22](https://github.com/wilcompute/W33-Theory/blob/c1abe035259b43c0f5a9c43c1382caf8c8abd77d/analysis/2026-11-22_TOE_next5_exact_twoD_E6_vacuum_cubic_causal_photonics.md)). The 45 signed monomials generate 270 ordered integer third derivatives d_ijk, in convention J=(1/6)d_ijk x_i x_j x_k. The exact integer contraction is

    sum_jk d_ijk d_ljk = 10 δ_il.

Instead of assuming only the trinification subgroup, reconstruct the **entire complex cubic stabilizer**. Assign integer Cartan weights of the three fundamental–antifundamental arrow blocks. Group the 729 matrix units by their Cartan weight difference. In each of 343 groups, build the exact integer cubic-variation equations by monomial substitution and compute their rational nullspace. Zero-weight block has dimension6; precisely 72 nonzero-weight blocks have a single generator, including 54 roots involving all three SU3 axes. The total stabilizer dimension is **78**. Every root generator has six integer unit entries up to sign, squared Frobenius norm6, and transpose is the negative-root generator up to sign. This normalizes the compact root Hermitian components (E+E†)/2 and (E−E†)/(2i) with index Tr_27(T²)=3, the same normalization as the embedded Gell-Mann generators T^a=λ^a/2. All 24 explicit SU3³ generator cubic-invariance checks vanish. The full weight-difference elimination certifies all infinitesimal cubic symmetries, including mixed roots, not merely the supplied subgroup.

## E6 charged/neutral Yukawa vertices and which interaction mixes them

Use the established [native hypercharge chart](https://github.com/wilcompute/W33-Theory/blob/c1abe035259b43c0f5a9c43c1382caf8c8abd77d/data/toe_20261127_W33_line_completion_trinification.json): row Y_L=(-1,-1,2)/6; column Y_R=(-4,2,2)/6 (L transforms left/right inverse). Let the lepton weak doublet be (L01,L11), charged singlet e^c=L20 and neutral singlet n^c=L22. The neutral Hd=L02 and Hu=L10 Higgs entries have hypercharges -1/2,+1/2; the lepton doublet has -1/2, e^c has +1, n^c has0.

Exact cubic contractions give charged vertex vector (0,-1) and neutral vertex (-1,0) in that lepton doublet. Thus the same normalized E6 determinant tensor has equal-magnitude charged and neutral vertices. Their family tensor and height choices are **not** fixed by the E6 cubic: gauge acts as identity in multiplicity space of independent 27 copies. This also explains why the previous family diagonal coefficient nine is not a consequence of this integer 27 CG normalization alone.

An EM-preserving neutral Higgs background puts the charged and neutral left mass responses on orthogonal weak projectors P_e,P_ν. Consequently (P_e⊗A)(P_ν⊗B)=0 for *any* family spurions A,B. Separately diagonalizing free charged and neutral sectors cannot generate a mixed flavor vacuum energy by their apparent sharing of the E6 determinant. The actual weak raising operator T^+=T1+iT2 restricts to [[0,1],[0,0]] on the doublet and satisfies T^+ P_e T^−=P_ν. A true weak exchange can therefore compare these spurions after physical transport into the same weak component. On distinct actual conjugate family chirps Y(h), the lifted normalized-group commutator is nonzero (unscaled family matrix norm 42.6667 in the chosen supplied nine-to-one family tensor). Its square is the trace difference

    ||[T^+(P_e⊗A)T^−,P_ν⊗B]||²
      =2 Tr(A² B²)−2 Tr(ABAB).

This gives a precise group-normalized route to the *operator algebra* of the previous mixed commutator selector. It does not produce its desired negative energy coefficient. The commutator-square consists of two different fourth-order-in-response traces with opposite signs, whereas the direct weak exchange is a different operation. Pure E6 gauge polynomials, acting identity in family multiplicity, cannot supply the required noncommuting spurions absent Yukawa/height data.

## Leading normalized weak exchange prefers alignment in a finite comparator

Take actual weak raising/lowering blocks between two left-handed family spaces and a finite chiral-block **vectorlike Dirac comparator**, with fixed charged and neutral positive masses a_i,b_j. Its single-particle Hamiltonians each have chiral form [[0,M],[M†,0]], filled negative and empty positive bands. Couple a gapped charged oscillator to the weak left currents, including both charge directions and gauge generator normalized as above. At second order, the oscillator vacuum can reach a fermionic particle-hole excitation with energy cost Ω+a_i+b_j. Each left negative/positive chiral block has probability weight1/2; using the ladder transition coefficient as g (so conventional SU2 vector-boson coupling is g2/sqrt(2)), the exact second-order response is

    E_weak^(2) = -(g²/2) sum_ij |(U_e† U_n)_ij|²/(Ω+a_i+b_j).

The factor1/2 comes from the two charge directions and 1/4 left-band overlap. Direct 12-mode eigenspace calculation agrees with the formula to <1e-12 (unit g example −.804763169764700). This is a finite particle-hole plus gapped oscillator comparison, **not** a full relativistic two-loop vacuum potential or chiral Majorana electroweak calculation.

The attractive weak energy favors sorted flavor alignment: use 1/(Ω+a+b)=∫_0^∞ e^(-Ωt)e^(-at)e^(-bt)dt and rearrangement on doubly stochastic |V|². At each t the maximum pairs ordered a_i,b_i; integral preserves it. For continuous relative unitary control, the extrema are commuting permutation-type mixing (if nondegenerate), not the observed large atmospheric angle. One hundred arbitrary complex unitary test matrices confirm bounds. For the example the aligned energy is −.80767066, opposed −.69900160. That is opposite the desired generic noncommuting selector.

Test actual 17 Wilson routes from the preceding E6 spare nullspace geometry across all three retained quark-compatible candidates and λ=0,1,9 Majorana controls. Relative spectra normalized separately by their largest mass only to avoid unknown scales; the rearrangement sign holds for arbitrary positive spectra. Choose the route by minimum second-order weak energy at fixed Ω=1,16, without angles entering the choice. Subtract row/column-constant part analytically to avoid cancellation, using the exact positive mixed kernel

    1/(Ω+a+b)-1/(Ω+a)-1/(Ω+b)+1/Ω
      = ab(2Ω+a+b)/(Ω(Ω+a)(Ω+b)(Ω+a+b)).

For each Ω, **514,917 identifiable deterministic tables, zero robust or optimistic simultaneous 16-target hits**, including all tied minima. Contrast previous supplied commutator-mediated minimum: 33. Therefore the simplest actual weak generator and positive oscillator exchange do not derive that selector. A parity-odd or order-interference interaction, nontrivial Higgs-dependent mediator, or a genuine higher-order dynamical calculation must be derived separately. This finding falsifies only the specified leading finite response, not full E6 or electroweak dynamics.

## Where the six-partner Majorana mass can actually come from

The two electrically neutral singlets in L occupy the same row: n^c=L21, S=L22 (which one is called n^c depends on the spare-set convention). The determinant only pairs distinct rows/columns, and cyclic trace needs one coordinate from each block, so d(n,n,.)=d(n,S,.)=d(S,S,.)=0 exactly. Thus an exchange through the cubic ̅{27} channel cannot generate their Majorana mass merely by repeated neutral scalar heights.

In Sym² 27 = ̅{27} ⊕ ̅{351′}, the normalized projector onto the cubic ̅{27} component is P27=d^T d/10 on the symmetric tensor-pair space. Exact projector rank27, complementary dimension351. The three symmetric neutral pairs nn,(nS+Sn)/sqrt(2),SS have **zero** projection into cubic27 and lie in the complementary channel. All 72 rooted actions on the three neutral pair vectors (216 exact integer checks) retain zero cubic projection, independently confirming invariant channel membership. A gauge-invariant quartic with conjugate scalar heights may contract these pairs through a 351′ mediator (known precedent in renormalizable E6 models), but its propagator mass and coupling are not fixed by cubic normalization.

A single combined conjugate neutral height v=(h_2,h_1) produces the pair tensor vv^T. For a common full-rank 3×3 family coupling F, the six-singlet Majorana matrix (vv^T)⊗F has rank3, not6. Explicit rank test contrasts two independent height channels, diag(h_2²,h_1²)⊗F of rank6. Thus obtaining the general invertible 6×6 matrix of the parallel Gaussian model requires additional independent species couplings (e.g. two separately coupled height fields or 351′ spurion directions), not simply one common height contraction. This is a precisely normalized representation mechanism/obstruction, not a uniqueness statement about all possible 351′ dynamics.

## Pass13179 scale reconciliation: exact cancellation and supplied dimensional inputs

The parallel six-partner model assumes h_1=1.2e16 GeV, h_2=h_1/16, reduced Planck mass 2.435e18 GeV, high-scale top calibration85 GeV, common Wilson coefficient λ=1 and complex random order-one 6×6 symmetric family/species matrix F. Its frozen **unconditional** median atmospheric splitting is .35226 eV; measured-shape-weighted median .05336 eV with central 90% [.01257,.22421] and effective 142.36 draws. These are distinct results and the conditional median must not be called an unconditional mass prediction. Equal heights give median .000848; ratio1/8 median .06275 but shape-conditioned .01171. Our independent 12,000-draw replay of the actual ansatz reproduces unconditional medians .35375,.06291,.000835 for ratios16,8,1, with direct SVD. Conditioning on the prior measured mixing/gap vector (Gaussian log weights width .4 as supplied) gives ratio16 median .05961 with effective sample only7.79, so conditional quantiles at this smaller size are only a check, not precise estimates.

Exact factorization shows why the absolute-scale issue persists. Let v=(q²,q,1), V=diag(v,v), R=diag(r,r,r,1,1,1) with r=h_1/h_2; G is the random block-diagonal six-Dirac family tensor, Q is the shared light nullspace. The two-height heavy matrix is

    M_R = λ h_1²/M_P * V R^(-1) F R^(-1) V.
    M_D = v_EW Q^T V G^T V.
    M_ν = v_EW² M_P/(λ h_1²) * B F^(-1) B^T,
    B = Q^T V G^T R.

The entire right-hand geometric depth cancels, including the potentially large conditioning of raw matrices; left depth and the height ratio remain in the dimensionless shape. Compare all explicit original scaled-solve matrices against this factorization across all five 12,000-draw batches, max relative residual <5e-14. With identical RNG draw and all other inputs held, halving h_1 multiplies each mass by4 exactly, doubling λ divides every mass by2. This confirms a conditional scale mechanism from the two supplied heights and Planck coefficient; neither absolute h_1 nor λ is fixed by E6 representation, by the exchange clock, or by the previous sterile loop. No absolute neutrino mass is derived without those extra calibrations. The neutral-pair rank condition above is essential before even applying the six-partner inverse.

Replay `python e6mixed.py` (NumPy,SciPy,SymPy); writes e6mixed.json. Full cubic stabilizer/rank arithmetic, finite weak exchange and discrete route scans, right-depth factorization and scale controls verified. No complete E6 Lagrangian, physical loop coefficient, spontaneous CP sign or experimentally precise spectrum is claimed.
