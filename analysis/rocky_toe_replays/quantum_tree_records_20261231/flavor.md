# Tree-record attenuation and the missing CP phase

Inputs: [Pass13176 depth](https://github.com/wilcompute/W33-Theory/blob/c9762086ca9890527fe101d103cecf913b93fcbe/analysis/PASS13176_DEPTH.md), its actual `toe_pass13176_depth.py` and `toe_pass13176_depth2.py`, and [tree record collision](https://github.com/wilcompute/W33-Theory/commit/a8bc8fffcf7810edd41452023e6820c1284777d6). External context: Bando and Kugo's established E6 twisting mechanism ([hep-ph/9902204](https://arxiv.org/abs/hep-ph/9902204)); Jarlskog's basis-invariant CP test ([Phys. Rev. Lett. 55, 1039](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.55.1039)). This is a test of the specific modeling assumptions and fixed comparison values already in the repo, not new experimental input or a first-principles E6 flavor computation.

## Fixed attenuation, no fit search

The symmetric 16-tree distribution gives collision probability 1/16. Two independent collisions have probability 1/256. The previous reset/square-root clock maps that to relative amplitude q=1/16 and three depths (2,1,0). We copied the actual Pass13176 depth2 sampling procedure (same order-one complex Gaussian table, high-scale target vector, complete QR of the 6x3 heavy matrix, symmetric up and Majorana matrices, same log-space covariance metric), then fixed q and tried explicitly declared hypotheses rather than fitting. 21 clouds times 30,000 draws = 630,000 trials. Results are in flavor.json, including all marginal percentile intervals, outside labels and CP magnitudes. A Mahalanobis distance to a sampled broad cloud is not a statistical likelihood ratio or independently calibrated goodness-of-fit p-value.

For n=(2,1,0), twisted light space, complex coefficients, independent quark and lepton heavy matrices:

| q | second/first height r | distance squared | targets inside central 90% |
|---|---:|---:|---:|
|1/16|1|19.6077|13/15|
|1/16|1/4|15.4001|14/15|
|1/16|1/8|14.2102|14/15|
|1/16|1/16|15.2302|14/15|
|1/16|1/256|40.3821|9/15|
|1/16|1/65536|72.1873|7/15|
|.061 (prior fitted control)|.061^.75|14.0856|14/15|

The previously fitted exponent .75 applied to q=1/16 gives r=1/8. More importantly one further copy of the same amplitude attenuation gives r=q=1/16 with comparably good sizes. This is an explicit discrete hypothesis, but selecting it dynamically remains open. The only outside target for those two hypotheses is bottom/top. Equal height model is poorer but not catastrophically so. No twist at equal heights and q=1/16 gives squared distance 70.9055, 7/15. Alternative fixed depth lists are included, and q=1/3,1/9,1/27 controls at equal height yield 6,10,9 in-range targets respectively. The very low-height mechanism needed by the prior gauge-coupling unification attempt still fails. No prediction of measured dimensionful masses or of a specific O(1) coefficient table is made.

## Sharing a physical light subspace

The preceding script draws independent light nullspaces for down quarks and leptons. A simple SU(5)-inspired repair instead keeps one shared 3D nullspace across these sectors, still permitting independent coefficient tables. Actual replay with the same RNG consumption (unused second draw remains a control): r=1/8 distance 14.5464, r=1/16 distance 14.8042, 14/15 in both cases. Sharing the subspace does not fix the coefficient matrices or derive full SU(5) mass relations. It does remove an unnecessary independent family selector without spoiling the approximate results.

## The CP gap

At q=1/16, r=1/8, the complex cloud gives median |J|=1.54327e-5; central 90% interval [6.92307e-7,1.83420e-4], covering an indicative measured magnitude ~3e-5. But complex Gaussian coefficients are supplied. Conjugating every random matrix simultaneously gives exactly the same log observables and opposite J (4096 paired trials, residuals zero on this host), so the signed ensemble average must vanish. Real Gaussian coefficients produce **15/15 in-range magnitude observables, distance 5.9932**, yet J=0 exactly. Magnitudes alone therefore do not select the needed CP phase. The real-control Gaussian normalization differs from the complex control only in the usual N(0,1) real versus unit mean-squared magnitude complex distributions.

For a comparison of two coherent records, the diagonal projector onto equal tree labels commutes with complex conjugation. Arbitrary independent label phases change neither the collision probability nor the square-root attenuation (100 phase configurations, max residual 1.39e-17). Conjugate partners remain. Thus equality statistics and the depth clock by themselves cannot derive oriented CP.

## An outside-box time-ordered quantum observable

There is nonetheless an exact coherent route to an orientation-sensitive invariant from real tree dynamics, without arbitrarily placing complex numbers into a coefficient table. Let D be the 3x6 oriented tetrahedron edge matrix and U an orthonormal basis for its row space, interpreted as the initial filled Slater state. Quench edge 0's weight from one to two while keeping the remaining five fixed. The one-body Hamiltonian h=-sqrt(Z)D^T D sqrt(Z) remains real and couples only incident edges. Denote the 3-fermion return amplitude by A(t)=det(U^T exp(-i h t) U). The Bargmann product of the three successive ground-prepared/evolved records at times 0,t,2t is

    B(t) = A(t)^2 A(-2t).

This cyclic overlap is invariant under independent phase gauge choices for each record. Writing the logarithm of A near zero as its energy cumulant series, log A(t) = -i mean(E)t - variance(E)t²/2 + i kappa3(E)t³/6 + ..., yields

    arg B(t) = -kappa3(E) t³ + O(t⁵).

The actual many-body energy skewness is 362.0386719675 in the chosen units (two nonzero energy probabilities); at t=.001 the measured coefficient is -362.0039150804. Fourteen time scales independently agree between compressed determinant and the full 20-state three-fermion energy sum (all assertions <1e-13); the reversed history conjugates B. At t=.0885167 the phase is -0.0775322 rad. This shows real, local Hamiltonians can generate complex *history* invariants without inserting complex couplings. But the quench and preparation are supplied, this is not a CKM invariant, the time order reverses the sign, and the equilibrium ensemble is still symmetric. A genuine microscopic coupling from this history phase to flavor matrices and an autonomous arrow-selection mechanism remain required.

Replay `python flavor.py` under NumPy; writes flavor.json beside script. Single-host verification.

Cross-platform numerical correction: direct SVD of the mass matrices replaces diagonalizing their squared Gram matrices, avoiding loss of relative precision in very light masses of deep controls. The same declared ensembles and physical classifications are retained. No fit or threshold was altered.
The deliberately deep (3,1,0) control changes misfit 131.66 to 140.81 and (3,2,0) changes 76.00 to 75.79, illustrating why direct SVD matters. Both retain only 5/15 targets. The principal equal-height, 1/8, 1/16 and real-coefficient results are unchanged at the reported precision.
