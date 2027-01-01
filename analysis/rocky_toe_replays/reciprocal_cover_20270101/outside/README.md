# Torsion winding, the two Cayley calibrations, and an exact reciprocal Majorana channel

This independent continuation starts from the *actual eight toroidal Heawood charts* and the two 14-member Steiner quadruple systems (SQS) found in Life 0.202, `vacuum_selection_20270101/history/toroidal_clock_bridge.py`. In that pass the two SQS had the same cubic echo spectrum and same integral index-seven winding charge, and could not be told apart by the supplied scalar clock energy. Here their signed alternating tensors distinguish them, select opposite chiral spinor vacua, and produce an exact interacting two-block tunneling law.

Prior context and literature: the repository has extensive Spin(7), G2, Fano, Majorana, Klein and protected-memory work. In particular `analysis/2026-11-18_Klein_Weil_ADE_and_real_Spin7.md` identifies a real involution and the standard 14-term Cayley calibration in a **different** CY4/PSL(2,11) comparator. Earlier native 8-Majorana contextuality, cubic Fano conference routing (Life 0.200), integral toroidal winding (Life 0.128) and the 0.202 clock/winding bridge are used, not rediscovered. Git grep on master for Cayley form/calibration, Fidkowski–Kitaev, Spin(7)/Majorana and SQS located these and the chiral mirror comparators; it was not an exhaustive historical audit. Standard mathematical antecedents: [Caldero and Germoni, equianharmonic quadrangles](https://math.univ-lyon1.fr/~caldero/caldero-germoni.pdf), [Cayley form and Spin(7) two-form decomposition](https://arxiv.org/abs/hep-th/0010055), [Fidkowski–Kitaev interacting Majorana gap](https://arxiv.org/abs/0904.2197) and [fermionic interacting classification](https://arxiv.org/abs/1008.4138). Neither the standard Cayley form nor an eight-Majorana quartic gapping mechanism is newly discovered. The new result is the literal signed correspondence in the previously independently defined physical chart order, their paired orientation structure and exact matched-channel dynamics.

## 1. Native oriented quartets really are two opposite Cayley forms

Let e_0,...,e_7 be an orthonormal real chart basis (permutation representation, not the complex cubic-phase eigensector). The actual chart masks and finite-field coordinate labels are unchanged from the prior native construction. Recompute all seven six-edge face boundaries for each mask in one common rank-eight integer chord lattice. For all 70 selected sets of four charts, Smith reduction of the sum of their rank-two winding lattices again yields rank-seven saturated (42) or rank-eight index-seven (28).

Let the actual PSL(2,7) chart action transport a chosen wedge e_i∧e_j∧e_k∧e_l and include the permutation sign when reordering. The 42-element orbit has a stabilizer with odd permutation on its fixed quartet, so a nonzero alternating four-form invariant under the action cannot use this orbit. Both 14-element orbits have even stabilizer permutations. Each has unique nonzero signs up to overall normalization, fixed by transporting one coefficient around its orbit. Normalize signs to obtain forms A and B, each with nonzero coefficients ±1 on its 14 quartets. The two signed supports are disjoint and their union is *exactly* the 28 integral index-seven torsion quartets, not a match of counts.

Each support is S(3,4,8), affine planes of its separately determined AG(3,2). The retained chart-to-affine labels are

    A: [0,1,2,4,3,5,7,6]
    B: [0,1,2,4,5,7,6,3].

After these specific relabels, a search over 256 coordinate sign assignments gives 16 transformations to the standard Cayley form in each case. For A one solution is [1,1,1,1,1,1,-1,1]; for B one is [1,1,1,-1,1,-1,1,-1]. Hence both are actual Cayley forms under orthogonal changes of basis. Relative to the common fixed chart orientation, *A=-A and *B=B. (Spin(7) admits embeddings of either chirality in SO(8); the Hodge sign distinguishes them in this common orientation.) The induced maps K on two-forms satisfy K²=2K+3I, trace zero, giving spectrum 3^7,-1^21, independently verified for each.

An exhaustive 40,320 chart-permutation audit gives the stabilizer of each signed form precisely the 168 PSL(2,7) permutations; their unordered pair has exactly 336 symmetries, PGL(2,7). The other 168 permutations reverse chart orientation and interchange A and B. Thus equality of the scalar clock spectrum is not an absence of physical distinguishing tensor data; a directed orientation reference is needed to distinguish them.

## 2. The common G2 and one distinguished Majorana direction

Define n=(1,...,1)/sqrt(8), and R=I-2nn^T=I-J/4. Exact rational coordinate calculations give R^*A=B and i_n B=-i_n A. Writing phi=i_n A and psi=A-n^flat∧phi,

    A = psi+n^flat∧phi,    B = psi-n^flat∧phi.

The common spatial form psi is transverse to n. These are standard two chiral Spin(7) structures associated with the same unit direction and a G2 structure on n^perp, here constructed from the signed native torsion geometry rather than assumed.

Independently form the exact rational Lie stabilizer matrix on 28 generators of so(8). Each 70×28 matrix has rank seven; stacking the pair has rank 14. Thus the Lie stabilizer dimensions are 21,21,14. Each of all 14 exact nullspace generators of the common stabilizer annihilates n. Since each form is a standard Cayley calibration, the connected intersection is the usual G2 stabilizer of n in Spin(7).

We further check the actual octonionic cross-product identity on all 784 quartic polynomial coefficients in the basis e_i−e_7 of n^perp. Define x×y by <x×y,z>=phi(x,y,z). Then

    |x×y|² = |x|² |y|² − <x,y>²,

an exact identity for arbitrary real x,y in n^perp, not a numerical vector sample. The finite information structure therefore supplies an actual octonionic multiplication rule in this real eight-chart comparator. No claim is made that these chart coordinates are ordinary spatial coordinates.

## 3. Distinguish the two winding classes by parity-sensitive spinor interactions

Supply eight Majorana fermions gamma_i, complex 16-dimensional Clifford representation, {gamma_i,gamma_j}=2delta_ij. Define parity P=gamma_0...gamma_7, and signed Hermitian four-body operators

    H_A = sum_{S∈supp A} A_S gamma_S,
    H_B = sum_{S∈supp B} B_S gamma_S,

where gamma_S is in increasing chart order. Every coefficient comes from the signed geometry above; a primitive physical implementation of these quartic interactions is still supplied, not generated by a two-body exchange Hamiltonian.

Exact Gaussian-integer identities:

    Q_A = I-P-H_A,    Q_B = I+P-H_B,
    Q_A² = 16Q_A, Q_B² = 16Q_B, Q_A Q_B=0,
    trQ_A=trQ_B=16,   P Q_A=-Q_A, P Q_B=Q_B.

Thus P_A=Q_A/16 and P_B=Q_B/16 are unique pure chiral spinor ground states of individual Fidkowski–Kitaev-type operators (full 16D spectrum -14 once, 0 eight, +2 seven). Their parity signs are opposite. All Majorana monomial expectation values of degrees one, two and three vanish in both states; at degree four exactly the 28 torsion quartets distinguish them, with expectation -A_S or -B_S respectively. The scalar two-form/clock spectral information alone misses this four-body distinction. These are deliberately non-Gaussian correlated spinors.

Their combined symmetric Hamiltonian has two ground states separated from every other level by exactly sixteen:

    H_A+H_B = 2I−16(P_A+P_B).
    spectrum: −14 (twice), +2 (fourteen).

The uniform Majorana zeta=sum gamma_i/sqrt(8) squares to I, anticommutes with parity, interchanges the individual quartic Hamiltonians, and commutes with their sum on the **entire** 16D space, not just projected low energy. Indeed Majorana conjugation by zeta induces the negative of the directional reflection R; on even quartics the overall sign cancels, so A maps to B. This is a strong zero mode. In the combined ground space the exact projection of each of the eight separate Majoranas is identical:

    P_0 gamma_i P_0 = (1/sqrt(8)) P_0 zeta P_0.

Every direction orthogonal to n projects out. The symmetric sum of both torsion Hamiltonians therefore supports one distinguished gapless fermionic operator despite a finite gap sixteen to the other modes. This is a finite parity doublet, not an arbitrary coherent qubit if fermion parity is superselected.

A tunable asymmetry u H_A+v H_B with u,v>0 has opposite-parity levels -14u and -14v (and respective excited levels 2u,2v). Its exact ground crossing occurs at u=v. The orientation-symmetric gap protects the doublet from orthogonal modes but does not by itself enforce equality of the physical couplings if orientation-reversing symmetry is broken.

## 4. Two-block parity-compatible protection, and its strict boundary

Use two such blocks in total parity +1. Their joint low space is now an ordinary two-dimensional even-parity code spanned by |A,A> and |B,B>, with both A and B denoting the normalized spinors defined above. Let |B>=zeta|A> fix relative phase. The Clifford algebra between blocks includes the usual parity string, gamma_j^R=P^L tensor gamma_j.

Within a block all 64 exact relations P_0 gamma_i gamma_j P_0=delta_ij P_0 hold. Every one-Majorana error in a known flagged block (site not necessarily known) is therefore ideally correctable by Knill–Laflamme in the paired total-parity code: the identity–single-error pairs also project zero because they change total parity. But each of all 64 cross-block bilinear pairs has exact low-space matrix

    P_code i gamma_i^L gamma_j^R P_code = −Y_logical/8

in this phase convention. An unflagged single-Majorana error from either block cannot meet joint Knill–Laflamme, and correlated cross-block errors are dangerous. The same matrix element offers a controlled physical logical channel when intentional rather than erroneous. Unlike a second arbitrary bare spin, the uniform channel emerges from the signed geometry. This is not a circuit-level fault-tolerance threshold.

## 5. Exact interacting matched-channel exchange: not just a low-order calculation

Supply only eight matched inter-block bilinear exchanges with the ordinary CAR signs,

    V = i sum_i gamma_i^L gamma_i^R,   H(t)=H_0+tV,

where H_0 is the sum of the two symmetric quartic block Hamiltonians. Orthogonally decompose the eight directions into n and its seven-dimensional complement. Then V=V0+W, with V0=i zeta_L zeta_R the uniform-mode coupling. V0²=I and [V0,H_0]=[V0,W]=0 exactly on the full 256D space. W is the seven-channel orthogonal remainder, not an omitted interaction.

Write P_c=P_A⊗P_A+P_B⊗P_B. Exact integer matrix calculations after multiplying rational W and V0 by eight prove

    P_c W P_c = 0,
    H_0 P_c = -28 P_c,   H_0 W P_c = 4 W P_c,
    W² P_c = 7 P_c + 6 W V0 P_c.

In particular W P_c excites both blocks, and has squared norm 7. The entire four-dimensional span of P_c and W P_c is invariant at all t. For each V0 eigenvalue e=±1 there is a two-dimensional exact restriction in the basis of the corresponding normalized ground vector and W times that vector divided by sqrt(7):

    H_e(t)= e t I + [[-28, sqrt(7)t], [sqrt(7)t, 4+6e t]].

Its lower eigenvalue is therefore

    E_e(t) = -12 + 4e t - sqrt((16+3e t)^2 + 7t²).

This is a closed-form branch of the full interacting matrix, not a purely formal series. At sufficiently small t it remains the lowest eigenvalue in its fixed total parity and V0 sectors by finite spectral continuity. Direct diagonalization of those full 64-dimensional sectors verifies that for t=.01,.025,.05,.1,.2,.4 these are their lowest energies, with maximum radical residual 1.43e-14. No assertion about all large t or extended many-cell continuum follows.

Expanding at t=0 gives

    E_e(t) = -28 + e t − (7/32)t² + e(21/512)t³ + O(t^4).

The second term shows intentional direct logical exchange; the scalar second-order dressing shows a real virtual energy cost. Crucially the cubic term measures the **octonionic form**. For an orthonormal seven-frame and its projected Clifford triple, <B|gamma_a gamma_b gamma_c|A>=−phi_abc. Distinct commuting bilinear products give

    P_c W³ P_c = 6 sum_{a<b<c} phi_abc² V0 P_c
                = 42 V0 P_c,

using ||phi||²=7, as follows from the calibrated Cayley form. The virtual excitation denominator is (32)², giving 42/1024=21/512, in agreement with the exact invariant block. Thus the first nonlinear logical splitting is governed by the norm of the **same G2 form derived from torsion winding geometry**, even though the basic microscopic inter-block hopping is a sum of ordinary pairwise exchanges.

No claims of physical absolute energy units, autonomous quartic generation, observed particle masses, spatial continuum Lorentz symmetry, topological protection against arbitrary errors, or experimentally established TOE are made. The results identify an exact mechanism whereby chart arithmetic dictates a non-Gaussian spinor vacuum and a finite reciprocal transport law.

## Replay

```sh
OPENBLAS_NUM_THREADS=1 python cayley_winding.py > cayley_winding.json
```

NumPy/SymPy; no nonstandard inputs beyond the explicit frozen native masks and projective labels. All sign, Smith, Lie kernel, Gaussian-integer Clifford and Krylov identities checked exactly; the final spectral comparison uses finite numerical diagonalization.

## 6. Propagation on a general interacting cell network

A stronger statement than the pair's dressed energy branch holds for actual Majorana operators. Place one eight-mode Cayley cell at every vertex u of any supplied finite graph, each with its H_A+H_B. On each oriented edge u<v supply the same matched-channel interaction i t_uv sum_i gamma_(u,i) gamma_(v,i), using the global CAR. With N_u=sum_i gamma_(u,i) and zeta_u=N_u/sqrt(8), the exact Hamiltonian is

    H=H_zero+H_transverse,
    H_zero=i sum_(u<v) t_uv zeta_u zeta_v,
    [H_transverse,zeta_u]=0 for every u.

The latter follows because each cell quartic depends only on transverse modes (A+B=2psi) and every transverse hopping term is even in the orthogonal Majoranas. There is no projection, perturbative approximation or weak coupling in this operator identity. Hence

    d zeta_u/dt = 2 sum_(u<v) t_uv zeta_v − 2 sum_(v<u) t_vu zeta_v.

A separate sparse exact Clifford-algebra verifier checks four actual interacting networks (ring8, all6, cube8, chain11; up to 88 Majoranas), all uniform-channel CAR, and [H_zero,H_transverse]=0, without representing an exponentially large dense matrix. This provides an exact propagating channel through interacting correlated spinor cells. In a supplied 1D uniform oriented chain the signed dispersion is 4t sin k, linear near k=0 but also with a node at pi. It is not a doubler-free relativistic particle in three dimensions. The pair's energy branch of section 5 includes a G2 transverse dressing: in fixed total parity the transverse and uniform parities are correlated. The exact Heisenberg channel does not imply that every many-body parity-constrained excitation energy equals its free operator frequency.

For arbitrary real 8×8 matrix of edge couplings T, the uniform channel is invariant at both endpoints if and only if all row sums and all column sums equal a common scalar (the effective channel coefficient), a weighted balanced-matching criterion. Explicitly L→R derivative into the chart directions is 2T^T n, and R→L derivative is −2T n. Their squared transverse leakage norms are 4||Pr_(n^perp) T^T n||² and 4||Pr_(n^perp) T n||². The verifier checks all 64 supplied matched, balanced and generic integer matrix controls, with exact rational residual norms. This is a constructive protection condition and a quantitative failure criterion for mismatched microscopic transport, rather than assuming the uniform channel survives arbitrary faults.

Finally, on a dimerized open odd chain of 2m+1 cells with alternating couplings 1,3, the exact uniform-channel zero mode has amplitudes 3^(-r) on even cells 2r and zero on odd cells. Its endpoint weight is 1/(sum_(r=0)^m 9^(-r)), approaching 8/9, and opposite-end amplitude relative to the first is 3^(-m). Six chain sizes through 65 cells are verified in exact rationals. This supplies a known dimer localization mechanism *within* a non-Gaussian native spinor network; neither the pattern of inter-cell couplings nor the graph or its dimension is generated autonomously.

Replay: `python majorana_network.py > majorana_network.json`, in the same directory; it imports only the signed forms from the first verifier. All sparse algebra checks and rational transport controls are exact integer/Gaussian-integer arithmetic.
