# Multilayer clipping obstruction: an exact rank index and matrix spectral tradeoff

**Intake.** The new parallel Pass 13147 report studies Regge lengths, clocks, sea sign and bound hydrogen, not a full interacting mirror-removal experiment. It preserves the earlier Rocky finite-strength last-minus result, which showed one hidden node at each of seven nonzero Wilson TRIM when the last-minus orbital is strongly frozen. Here we allow **arbitrary clipping depth and arbitrary combinations of plus/minus orbitals** and remove the earlier assumption that only one boundary mode is probed. This addresses the suggestion that spreading the interaction over more layers might cure the one-orbital obstruction.

Established background: Kaplan's construction https://arxiv.org/abs/hep-lat/9206013; Golterman, Jansen, Petcher, Vink https://arxiv.org/abs/hep-lat/9309015; Golterman and Shamir's discussion of constraints on symmetric mass generation https://arxiv.org/abs/2505.20436 and https://arxiv.org/abs/2603.15985. A successful lower-dimensional SMG simulation (not a 3+1-dimensional proof) is Zeng et al. https://arxiv.org/abs/2202.12355. The specific clipping index, exact mask census and matrix inequalities below are project-level results. They are conditional, not a proof against every possible interacting chiral regulator.

## 1. General clipping index

Use the same Wilson slab as the preceding passes, m = -1, p in the three-dimensional Brillouin torus, with chirality blocks H = [[s·sigma,D],[D†,-s·sigma]], D = M I - lower shift, M = sum_j(1-cos p_j), s_j = sin p_j. D acts in the normal layer coordinate and is tensored with the spin identity. Retain arbitrary layer subspaces U_+ and U_- with dimensions a,b, possibly different, and assume both spin components of every retained layer mode are kept. Retain the target plus layer zero. At any time-reversal-invariant momentum (TRIM p_j = 0 or pi), s = 0. For the clipped quadratic operator with D_c = U_+† D U_- and rank r, the numbers of zero **spinor** channels (each contains two spin states) of plus and minus chirality are

    n_+ = a-r, n_- = b-r, n_+(p)-n_-(p) = a-b.

The last expression is independent of momentum. It also applies to smooth momentum-dependent chirality-preserving projections of fixed ranks, although the cone-velocity statement below is restricted to momentum-independent coordinate masks.

Hence retaining precisely the desired plus channel at p=0 (n_+,n_-)=(1,0) implies a-b=1. At **every** other TRIM the difference is still one, so there is at least one zero spinor channel. Conversely, eliminating all high TRIM zeros forces a=b, implying at least one minus zero at p=0 whenever plus layer zero remains. These are exact integer rank statements for any finite depth, regardless of which layers are frozen. This shows that adding arbitrarily many gapped boundary layers cannot solve the single-orbital problem if the resulting large-coupling projection only clips a fixed chirality-preserving orbital subspace. A freeze that removes equal numbers of plus and minus layers is balanced, thus merely moves the mirror to another layer.

For coordinate masks, D_c contains edges of an alternating path plus_0,minus_0,plus_1,minus_1,..., with weight M on plus_i--minus_i and weight -1 on minus_i--plus_(i+1). At M>0 each retained path component has full smaller-side matching rank: its graph has no alternating cycles, hence a matching minor has a unique nonzero determinant monomial. At M=0 one need only count retained -1 edges. The coordinate-masked dispersion near each TRIM is Weyl to linear order (plus s·sigma or minus -s·sigma): M varies only at quadratic order. Thus the target-only mask produces extra *actual* cones, not merely a spectral crossing without a linear dispersion. Extra channels are counted with multiplicity. The signed chirality sum over the eight corners is (a-b) sum_{k=0}^3 binom(3,k)(-1)^k =0 for each independently projected charge, so the clipping mechanism cannot produce a lone chiral charged mode even for the anomaly-free representation as a whole.

## 2. Exact Fibonacci census

With the first two complete layers fixed and w boundary layers independently retained or removed in each chirality, there are 4^w masks. The count admitting exactly one plus zero and no minus zero at p=0 is 2^(w-1) for w>=1: all retained -1 bonds there must have both endpoints present or both absent, except the target plus0 which is necessarily unpaired. The first variable plus must pair the last fixed minus; the last minus must be absent; the w-1 interior -1 pairs can each be chosen freely. Every such mask also has exactly (1,0) at M>0, since adding M edges cannot reduce maximal matching size in the acyclic path. These are precisely eight cones, one per TRIM, in this mask family.

Masks with no nonzero-TRIM zero require all contiguous runs of retained path vertices to be even. With a fixed even prefix, the variable 2w-bit string can therefore be uniquely parsed into zero monomers or adjacent 11 dimers. The recurrence f_n=f_(n-1)+f_(n-2), f_0=f_1=1 gives F_(2w+1) masks. This furnishes an exact, not fitted, Fibonacci/Pascal counting law. At w=8 there are 65,536 masks; 128 preserve only the target at p=0; 1,597 eliminate all high TRIM zeros; **zero** have both properties. Exhaustive depths w=1 through 8 cover 87,380 masks. Independent numerical singular-value rank checks at 0,2,4,6 for 400 seeded masks per depth give 12,800 checks. The executable stores the complete joint counts by chirality at p=0 and nonzero TRIM.

## 3. Matrix Lehmann condition: no product-atom assumption

Fix a TRIM and select m orthonormal zero modes of a clipped free region A. Let d_i† denote their linear creation probes, and b_j† the complementary boundary probes. Restore a quadratic coupling C (columns indexed by d) to the interacting region B. Allow **any** even, charge-preserving many-body Hamiltonian in B, including noncommuting terms overlapping layers. The exact commutator is [H,d_i†] = g_i† = sum_j C_ji b_j†. Interactions confined to B commute with d_i†, so no expansion in interaction strength is involved.

For a many-body ground density, define positive matrix-valued signed Lehmann measures M_d(dω) and M_g(dω) of addition and removal (the latter amplitudes conjugated in matrix form). Ground-state transition differences have real signed ω. The commutator implies, as matrix measures,

    M_g(dω) = ω² M_d(dω), integral M_d = I_m, integral M_g = C†C.

If the full boundary spectral measure along these couplings is hard-gapped by Δ>0 (no mass in (-Δ,Δ)), the exact zero-frequency residue matrix satisfies

    Z_d = I_m - integral_{ω≠0} M_g(dω)/ω²
        >= I_m - C†C/Δ² .

All inequalities are Loewner PSD inequalities. Consequently, for Δ>||C|| the entire m-dimensional set of clipped zeros has nonzero exact residue. More generally the residue has rank at least the number of eigenvalues of C†C strictly below Δ²; a null vector of C gives an exactly conserved charged creation probe with unit zero-pole weight. This applies even when the boundary Hamiltonian has no atomic factorization, with overlapping multilayer terms or arbitrary strong correlations.

A practically more useful soft-gap criterion follows by splitting the tail at any Δ>=η>0:

    M_d(|ω|<η) >= I_m - C†C/Δ² - M_g(|ω|<Δ)/η².

This is not an inference from a vanishing mirror propagator. It explicitly requires the actual signed addition/removal spectral weight of every coupled boundary probe. If the boundary sector has tiny low-frequency spectral weight, the retained region can nevertheless carry almost all normalized low-energy weight. Conversely, a successful gapping construction must supply enough low-energy boundary spectral response to violate this bound at its intended gap scale, or introduce interactions directly involving the d probes so the commutator no longer applies.

## 4. Two-layer non-Gaussian numerical control

The executable independently reconstructs the prior actual ten-mode five-charge sextic atom (charges -9,-5,-1,7,8; sum q=0, sum q³=0, sum q²=220, sum q⁴=13,684). Assign the two components of each flavor to adjacent boundary layers and add the supplied overlapping interlayer density interaction 0.13(n_0 n_3+n_4 n_7). It does not commute with the sextic atom (commutator Frobenius norm 4.53325490128). The combined ten-mode interaction has unique neutral ground -2.74512901121, actual gap 0.84183112124. The gap has rigorous positive lower bound 2sqrt2-2-0.26 by the original exact atom gap and perturbation spectral width; the reported eigenvalues are numerical.

Couple both components of two free -1 probes to the two boundary -1 modes by a nonorthogonal fixed C=[[1,.4],[.25,.8]], so C†C=[[1.0625,.6],[.6,.8]]. Full system has 12 modes/4096 Fock states, each charge/parity block diagonalized by exact CAR matrices and numerical Hermitian eigenvalue routines. All seven finite R values 1,3,10,30,100,300,1000 retain complete positive signed transition measures. Maximum transition-by-transition matrix transfer norm under the actual commutator is 9.99e-12; CAR normalization and the matrix second moment were independently checked. All 21 soft-gap Loewner comparisons pass. At R=10, **every** normalized free-probe combination has at least 0.9977867613 spectral weight within |ω|<0.01. At R=1000 the minimum rises to 0.99999978314; atomic excitation probability is 1.46593e-7. The measured soft-gap theorem bound is 0.99994523576 at η=.01, Δ=336.73244850. The low modes return even when the gapped non-Gaussian interaction spans and overlaps layers. This is a small supplied local spectral comparator, not the full coupled spatial slab or a fixed-coupling chiral phase. Actual finite-R low energies need not be exactly zero. The rigorous hard-gap implication is separate and not assumed for the numerical example.

## 5. Scope and a constructive direction

The obstruction concerns chirality-preserving frozen-subspace projections with only quadratic couplings to the retained modes. It does NOT rule out arbitrary interacting regulators at intermediate strength, interactions that reach the retained modes, projections mixing plus and minus, momentum-dependent rank jumps (which themselves require locality/gap checks), or emergent gauge/topological-order mechanisms. It explains why merely increasing the thickness of a successful atom freeze is insufficient. A productive next target is to build non-Gaussian interactions acting on the relocated kernel as well as the nominal mirror, with mixed layer chiralities, then test whether the target and unwanted sectors' **actual** pole matrices satisfy the required asymmetry while maintaining gauge Ward identities. Another is a gauge-invariant Green-function calculation using both elementary and composite interpolating fields, as emphasized by the recent Golterman-Shamir work. The present result gives a stringent algebraic screening criterion before investing in a full many-body simulation.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. All mask enumerations and numerical assertions executed successfully. No repository CI or physical hardware was tested.
