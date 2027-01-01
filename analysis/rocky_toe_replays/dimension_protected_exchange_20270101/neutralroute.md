# Neutral sterile transport: route selection, coherent path sums and a mixed mediator

## Inputs and scope

The preceding [relative family holonomy pass](https://github.com/wilcompute/W33-Theory/commit/ea1d67488cfbb73d647438ab38059d75700957ee) obtained 387 discrete broad 16-of-16 mass/mixing-compatible tuples among 8,753,589 lepton+loop comparisons. It did **not** derive a neutral-specific physical path, nor explain who selects a successful path. Common charged/neutral transport cancels exactly in PMNS. E6 twisting is established ([Bando and Kugo](https://arxiv.org/abs/hep-ph/9902204)); dynamical Yukawa potentials and the special role of right-handed Majorana flavor symmetries have also been investigated by others ([Alonso et al.](https://arxiv.org/abs/1306.5922), [minimum principle](https://arxiv.org/abs/1306.5927)). This pass chooses no continuous coefficient from targets; all masses, angular intervals, and prior quark candidate labels remain the earlier supplied comparators, not a blind experiment or a physical spectrum derivation.

## A neutral-specific ultraviolet Schur complement

An effective relative family rotation cannot simply be applied to the neutral component of an electroweak doublet before symmetry breaking. It can enter through neutral gauge-singlet intermediates coupled by a Higgs-containing Yukawa port, yielding the gauge-invariant Weinberg coefficient ([Weinberg](https://doi.org/10.1103/PhysRevLett.43.1566)). Here is a finite explicit mass-matrix implementation.

For a route through L+1 ordered light subspaces Q_j, introduce triplet pairs of neutral Weyl singlets x_j,y_j. Let the vectorlike Dirac block D0 have on-site mass μI and nearest-forward block -τ U_(j+1,j), where U is the actual polar part of Q_(j+1)†Q_j. In the complex symmetric sterile mass matrix

    M_heavy = [[0,D0],[D0^T,M_end]],

place a symmetric Majorana spurion C on the final y-triplet, with all other M_end blocks zero. An active Higgs-generated mixing mI couples only to the entrance x-triplet. The inverse upper-left block is -D0^(-T) M_end D0^(-1). Triangular inversion gives terminal/start propagator μ^(-1)(τ/μ)^L U_L...U_1. Following the inverse of an offered geometric closed path implements exactly

    M_light = (m/μ)^2 (τ/μ)^(2L) W* C W†,

where W is the original loop holonomy. This is the desired **neutral Majorana congruence**, not a charged-doublet basis rotation. The matching is a zero-external-momentum tree-level Schur complement, not the exact spectrum of the coupled light+heavy system at arbitrary port strength. Each sterile pair can be vectorlike with a Dirac mass; Majorana lepton-number violation is confined to the endpoint. The neutral chain, singlet field content, direction-dependent graph and endpoint spurion are additional hypotheses.

Actual replay uses the prior mixed-square route on (8,0), L=4, 5 sites, 30 sterile Weyl modes, μ=2, τ/μ=1/16, m=.1, and a fixed symmetric test C. Full direct Schur calculation matches relative prediction to 3.03e-16 and preserves the three baseline singular values after dividing by the prefactor 5.8207660913e-13. The full sterile-block Takagi singular spectrum also agrees with the corresponding identity-link chain to 2.22e-15: any unitary links of an isolated open chain can be erased by successive node frame rotations, fixing its endpoint frame. Thus isolated sterile vacuum energy cannot select the route, even before integrating out. Simultaneously scaling heavy masses and the active mixing by c scales effective light mass by c exactly (checked c=.5,2,10). The q-derived attenuation gives a relative suppression but **does not derive the dimensionful neutrino scale**.

More generally, any potential built solely from separate charged-lepton and light neutrino singular spectra is invariant under the relative unitary Majorana congruence, so it cannot choose W. A physical selector must compare the two sectors or include boundary terms/route costs that sense their common frame. This is an exact obstruction to selecting a relative holonomy by merely re-minimizing separate free fermion sea energies.

## Independent path selection and coherent path sum controls

Reconstruct the actual 81 light nullspaces and 17 geometric words of the preceding pass: seven primitive paths, reverses, two fixed compositions, and identity. For each of the three prior quark-compatible cases and 3 fixed Majorana rank-one strengths λ=0,1,9, exhaust the preceding deterministic lepton tables (charged and Dirac heights in the 9×9 category, Majorana height in the nine allowed rays). All nine quark ratios still satisfy their factor-three intervals. 514,917 identifiable lepton tables in total. No path is chosen by comparing to the measured angles.

First consider neutral route geometry alone:
* Minimum summed principal-angle length among nonidentity paths.
* Maximum squared determinant survival of raw overlap transport, again excluding identity.

Both independently choose one of the chirality triangles (near-inverse ties resolved by a numerical ordering), rather than the more expensive mixed or coordinate cycles. In these finite tests, both path orientations fail all-seven lepton compatibility. Geometry cost/survival selectors give zero 16-target hits, like the identity. Merely preferring the least strenuous route is insufficient.

Second, instead of selecting a path, coherently sum *all available primitive routes* (seven forward paths, optionally their inverses) in a sterile directed acyclic graph with common entrance and endpoint and otherwise independent chains. A1=raw overlap Q_j†Q_i or A2=its unitary polar part (ideal protected transport). For per-link hopping ratio η take η=1/16,1/8,1 (fixed primitive/control values), also test direct identity portal on/off. Exact Dirac triangular block inversion gives

    K = 1_direct I + sum_paths η^(length) A_L ... A_1

on the inverse path orientation. The sterile Schur coefficient is K^T C K. For reciprocal path sums (both directions), K is Hermitian to numerical precision because inverse link overlaps are adjoints. Verify every path-sum transfer by actual finite matrix inversion, not by an assumed incoherent expectation. For mass ratio tests only, factor out the largest singular value of K; do not replace K by its polar part (which would discard genuine relative attenuation). This ansatz has 24 prescribed path-sum choices. Across 12,445,245 identifiable table/transfer combinations, **no all-seven lepton hit**. The neutral-sector waveform and path sum can supply rotation, but naive coherent summation does not select the earlier viable non-Abelian route. These are supplied DAG comparators, not an exhaustive no-go theorem for physical graph dynamics or all path phases.

## A mixed gauge-invariant Yukawa spurion selector

There is a distinct possibility when charged and neutral flavor interactions share a record frame. Let A = M_l M_l† / Tr(M_l M_l†), B = M_ν M_ν† / Tr(M_ν M_ν†), evaluated at each relative route. They are dimensionless positive contractions. A family-basis independent mixed spurion potential can distinguish relative W. Test independently:
* Max/min Tr(AB).
* Max/min ||[A,B]||_F².

Separate spectra are fixed. For unrestricted continuous W, maximizing/minimizing Tr(AB) pairs sorted/reversed eigenvalues because |U_l†U_ν|² is doubly stochastic; for nondegenerate spectra the extremes are commuting permutation-type mixing, not physical intermediate angles. The discrete geometric route restriction may permit non-extreme mixing. No sign of an effective trace coefficient is inferred from the target.

For each of the 514,917 lepton height tables, evaluate all 17 route words and choose the extremizing route by the supplied score, never by experimental match. A tolerant tie is accounted conservatively (report both optimistic any-hit and all-maximizer robust count). Results:
- Max trace: **0** simultaneous hits.
- Min trace: **22** robust all-seven lepton hits with quarks preserved.
- Min commutator: **0**.
- Max commutator: **33** robust hits.

The 33 cases do not choose their path using measured angles, but the underlying height categories remain selected from a large fixed finite scan, and the quark candidates were conditional on earlier targets. No fully autonomous matter vacuum has been established. Also the mixed coefficient sign must come from an actual interaction, not be chosen post hoc.

### A concrete gapped order-interference mediator

For Hermitian normalized spurions A,B, the unitary two-ancilla dilations of positive contractions implement filtered products. For example U_A=[[A,sqrt(I-A²)],[sqrt(I-A²),−A]]. Use independent ancillas for A,B, initialize both in 0, coherently control opposite gate orders, and interfere the control arms with a relative minus sign. The accepted block is exactly (AB−BA)/2, verified on actual flavor matrices at residual 6.53e-17. The direction and phase of the reference interference are supplied. This is not a claim of a naturally available deterministic filter or fault-tolerant circuit; it identifies a possible primitive coupling.

Now let a neutral auxiliary triplet couple to another triplet through C=i[A,B], an explicitly Hermitian mixed order-response coupling. The 6-mode one-body Hamiltonian [[0,C],[C†,ΔI]] has occupied lower-three-band vacuum energy

    E_occ = sum_j (Δ - sqrt(Δ²+4 s_j(C)^2))/2
           = -Tr(C†C)/Δ + O(Δ^-3).

Thus the negative commutator-square coefficient arises at second order from an actual supplied gapped mediator, with exact finite-gap energy available. At an actual noncommuting flavor witness C norm=.638423, the filled energies at Δ=1,16 are −.347282,−.0254537; leading perturbative values −.407584,−.0254740. Evaluate the exact spectral energy (not the expansion) on every candidate path and table. Both gaps yield **33 robust full-magnitude hits**. This is a concrete physical comparator in which an interaction-based selector, rather than post-census choice of a favorable loop, selects some successful geometric words. The mixed spurion operators, their dynamical field realization, the sign of the interference port, normalization, and why this mediator's contribution dominates all other energies remain supplied; the vacuum is not derived from the primitive TOE.

Because A,B conjugation changes C to minus its conjugate, this energy is CP even. Conjugate rays/paths produce identical scores and opposite signed J; the mixed mediator cannot pick a universal CP sign. The spurion normalization also explicitly removes absolute mass information. The output records normalized Majorana neutrinoless amplitude, beta mass and mass-sum over the neutrino atmospheric mass gap for illustrative score-selected successful cases, along with signed PMNS J. These are conditional shape observables; multiplying by an externally chosen mass-gap calibration would set values, not demonstrate mass-scale derivation.

Replay `python neutralroute.py` (NumPy,SciPy); writes neutralroute.json. Numerical tables use relative rank and gap screening from the prior physically symmetric Majorana test. All exact-block algebra checks, path sums, and discrete selectors were executed. No gauge symmetry breaking, absolute coupling, path dynamics, physical chirality or full TOE has been derived.
