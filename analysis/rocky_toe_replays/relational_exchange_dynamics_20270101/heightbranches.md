# Minimal quantum chirp selection and symmetric coherent Majorana tests

## Inputs

Builds on the local balanced-phase parent in [null/cone packet b0990899](https://github.com/wilcompute/W33-Theory/commit/b09908995e5934818e0d6a8a9b386daf82341577), six vacuum height rays of [vacuum_flags](https://github.com/wilcompute/W33-Theory/blob/7903aa760e526c54e04df3e69a58bc9871e24d0f/analysis/rocky_toe_replays/vacuum_flags_20261231/README.md), [Pass13176](https://github.com/wilcompute/W33-Theory/blob/c9762086ca9890527fe101d103cecf913b93fcbe/analysis/toe_pass13176_depth2.py) and [Pass13177](https://github.com/wilcompute/W33-Theory/blob/d9d492e5c0e167fa8c40d0116e0bab841e3c3a7a/analysis/PASS13177_FIVE_PLACES.md). [Pass13178 completed](https://github.com/wilcompute/W33-Theory/blob/f13bab323cb67837d4b35fe52eea438ebd6794a3/analysis/PASS13178_WALK.md) during this pass: it reports an entropy-based family-loss variational selector and equal heights one depth step apart (1/16) giving a plausible probability-cloud flavor fit. These are compatible directions; its order-one coefficients and variational constraints are distinct from our exact three-record Hamiltonian and deterministic Yukawa tests, and the parallel report also leaves the dynamics of its selector open. Qutrit chirp bases are established mutually unbiased bases ([Wootters and Fields](https://doi.org/10.1016/0003-4916(89)90322-9)); the E6 twisting mechanism is established ([Bando and Kugo](https://arxiv.org/abs/hep-ph/9902204)). These calculations are effective finite comparators, not a derivation of SU(3)-gauge vacuum, physical chirality, Yukawa normalization or dimensionful masses.

## Three records are exactly enough — and minimal — to select the six vacuum rays

The prior finite discrete parent on three retained Schmidt components per record has nine balanced Z3² phase branches

    h(a,b)=(1,omega^a,omega^b)/sqrt(3).

The six actual qutrit vacuum chirps h_j=omega^(p j²+k j)/sqrt(3), p=1,2,k=0,1,2 are precisely those with a+b nonzero mod3. The excluded three Fourier branches are the a+b=0 subgroup. We need a positive local interaction whose kernel includes all six chirp tensor powers but not the Fourier branches.

Let `|P>` be the equal sum of the nine distinct basis words made by permuting (0,0,1), (1,1,2), (2,2,0), normalized by 1/3. Let `|Q>` be its reversed cyclic-label counterpart. They are real orthonormal vectors on three records, and

    <P|c^⊗3>= c0² c1 + c1² c2 + c2² c0,
    <Q|c^⊗3>= c0² c2 + c2² c1 + c1² c0.

On h(a,b), the first polynomial is omega^a(1+omega^(a+b)+omega^(2(a+b)))/(3sqrt(3)); the reversed polynomial has analogous factor. Thus the PSD selector H_chirp=|P><P|+|Q><Q| vanishes on all six chirps and has expectation 2/3 on every Fourier branch.

Minimality: linear tests on n-copy balanced product vectors are polynomials in the two relative phases whose Fourier character support is {(i,j):i,j>=0,i+j<=n} modulo3. A nonzero amplitude supported only on the Fourier subgroup a+b=0 must have Fourier coefficients constant along a full diagonal coset of Z3² (the annihilator of a+b=0). At n=1,2 no full such coset lies in the available support, so no such amplitude exists. This means the six chirp tensor powers and all nine balanced tensor powers have exactly the same span up through n=2; a PSD projector annihilating the six must annihilate the three unwanted Fourier states too. Exact character support supplies the proof; floating rank controls n=1,2,3 are respectively (3,3),(6,6),(6,8). Three-record locality is therefore minimal for an exact positive selector within this fixed phase family, not a general assertion about all continuous-vacuum Hamiltonians.

Add H_chirp to each consecutive triple of the earlier PSD swap/ternary-replacement parent. For N>=4 the nine balanced branch powers are linearly independent; projecting one triple with P leaves only the three Fourier coefficients, which must separately vanish because their N-3 remainder powers are orthogonal. The six chirps are the exact global kernel. At N=3 the original 8D balanced span loses the two independent P,Q directions, yielding six as well. Therefore there is no further replica ground state beyond the six-branch span. Full sparse matrices through 6561 states (N=8) give positive gaps .5,.292893,.318424,.293825,.277546,.266491 for N=3..8 respectively and ground-vector residuals below 3e-16. As in the previous discrete parent, standard finite-product parent theorem plus fixed-block comparison ([Nachtergaele](https://arxiv.org/abs/cond-mat/9410110)) yields a nonzero uniform gap abstractly; no numerical uniform lower bound is extracted here. The finite phase frame is still supplied. This selects the correct six rays from nine without quantizing the old nonlinear Hartree score.

## Orientation and coherent sparse defect

Each chirp has the CP-odd two-record order port

    Im(c0*² c1 c2) = ±sqrt(3)/18,

the expectation of the Hermitian imaginary part of |00><12|. It is independent of k, with opposite sign for p=1,2. The selector is real and cyclic-label invariant, so conjugate chirality branches remain degenerate; no net sign is selected by this Hamiltonian. A real, nondegenerate, time-reversal-invariant finite ground state cannot give nonzero expectation of an operator odd under conjugation. Thus a local microscopic orientation witness exists, but it is not a CKM invariant or a choice of cosmological arrow. A boundary/reference orientation could select a branch without being a spontaneous bulk bias.

The earlier overlap model's four approximate quark fits required coordinate rays absent from the six-vacuum set. There is a precise quantum route from the actual chirp ground manifold to those sparse rays: form the equal coherent cat over the three orthogonal k branches at fixed p. Measure N-1 records in the computational basis, with outcomes j_1,...,j_(N-1). The unmeasured record's conditional state is exactly the coordinate ray j=-(sum j_i) mod3. This follows by summing the k character and is independent of p up to common phase. All three coordinate outputs occur with probability 1/3. Verified exhaustively for N=2..6 (363 measurement outcomes). This is a quantum eraser with a supplied operation and classical record, not a claim of vacuum sparsity. A symmetry mixture of the three branches does NOT have this conditional coherence.

Indeed an isolated coordinate ray in an otherwise homogeneous chirp product chain pays a positive interior defect energy 10/9 under the new parent. Pair swaps contribute 2/3, base coherent equal-triple replacement 2/9, and chirp projectors another 2/9; tests N=5..8 confirm 10/9. Thus sparse height excitations are operationally reachable from coherent ground states but are not competing ground branches.

## Symmetric E6 and Majorana tensor correction

The preceding deterministic [overlapflavor](https://github.com/wilcompute/W33-Theory/commit/51ac6563e51332fdc14d33312582cef4386f6d9b) used Y(h) multiplied entrywise by the complex Hermitian ordered overlap A. That is not symmetric in general, even though Y(h) is symmetric. A Majorana mass matrix must be complex symmetric ([review](https://arxiv.org/abs/1307.0988)); the earlier deterministic neutrino calculation should be regarded as a toy nonsymmetric control rather than a physically valid symmetric seesaw. This pass repairs that comparator and also symmetrizes the up-quark tensor to respect the assumed symmetric family cubic. Keep heavy/down spare blocks as before (different representation slots, no enforced transpose across them).

Actual ordered tree record overlaps A,B are recomputed from two edge-weight doubly quenched Slater states. Retain all nine heights (six ground chirps plus three sparse excitations), fixed q=1/16 and height ratio r=1/8, no continuous optimization. For D=diag(q²,q,1), set X=Y(h).*A, W=Y(h).*B, S=(X+X^T)/2. The symmetric up quark matrix is D S D; the shared heavy nullspace comes from [X D, r W D]. Exhaust all 9^5=59,049 discrete quark heights, screening zero or degenerate spectra by explicit relative tolerances. Of 39,366 identifiable cases only **three** achieve all nine within broad factor-three intervals (five mass ratios, three CKM magnitudes, |J|). This is one fewer than the nonsymmetric up control; all three need coordinate ray 2 in the first heavy height and coordinate ray 0 in the down spare coupling. A typical passing row has Vus=.14682, Vcb=.08455, Vub=.00128345, |J|=1.41492e-5. Conditional target comparisons retained from previous high-scale model, not new observations or blind predictions.

For each of those three quark-passing cases, keep the same physical light nullspace and test the charged-lepton/Dirac-neutrino heights as independent pairs over the nine heights. Majorana is now explicitly symmetric:

    M_R = D [ S(h) + lambda C ] D.

Two deterministic coherent channels were tested:
* C=h h^T, lambda in {0,1,9}.
* C=(h h'^T+h' h^T)/sqrt(2), h' any of six actual ground chirps, lambda in {1,9}.

One and nine are the supplied primitive tensor coefficients, not fitted. These are proposed fixed local coherent coupling comparators, not a derivation of their actual coefficients. Algebraic condition number screening and relative singular-gap checks remove nonidentifiable cases. The actual seesaw matrix is formed as M_D M_R^-1 M_D^T and symmetry checked at every table. Left SVD of the symmetric neutrino matrix supplies the Takagi mixing magnitudes (irrelevant individual phase choices do not affect these observables).

**2,566,485 identifiable lepton cases tested; zero simultaneously satisfy all seven lepton magnitude targets within factor three.** Every channel and quark candidate achieves at best six. Among all 521 six-hit cases, 518 fail the atmospheric squared-tangent and only three fail the squared-gap ratio. Even the nearest overall log-space comparison has atmospheric ratio .23597 versus target 1.278. Thus the previous lepton obstruction survives both the physically required Majorana transpose condition and a substantially expanded discrete coherent pairing search. The 16-comparison quark+lepton benchmark is not solved.

Replay `python heightbranches.py` (NumPy,SciPy); writes heightbranches.json. The complete Linux run finished successfully. Exact kernels and minimal locality derive from algebra; sparse spectral and deterministic flavor figures are numerical. No continuous gauge restoration, physical chirality, CP-asymmetry dynamics, experimental fit or absolute mass prediction is established.
