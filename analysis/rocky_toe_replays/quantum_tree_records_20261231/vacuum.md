# Antisymmetric record comparisons select a rank-one / rank-two bifundamental vacuum

Parallel Pass 13176 (c9762086c) finds that its supplied gauge/matter zero-point sea never chooses the Standard Model in 42 unrestricted minimizations. The earlier vacuum_flags module found six qutrit rays h_j = omega^(p j² + k j)/sqrt(3), p=1,2, k=0,1,2; two independent height vectors in a common row preserve twelve trinification generators including color. Here is a different constructive potential, with an exact GLOBAL product-state variational certificate, not a fit.

## Local permutation comparisons

Let H be a unit vector in C³_F tensor C³_L tensor conjugate C³_R, corresponding to three 3-by-3 family height matrices. Its one-register marginals are rho_F,L,R (positive trace one). Define e2(rho) = (1-Tr rho²)/2, e3(rho)=det rho, and f=e2-3e3. These are the probabilities that respectively two or three independent copies pass the antisymmetry projection (the three-copy projector is rank one on three qutrits). The local coefficients 3 and 5 below are deliberately small integers chosen above rigorous thresholds, not derived constants.

Maximize the score

    S=f(rho_L)+f(rho_R)-5 e2(rho_L)e2(rho_R)
        - sum_j (rho_F[j,j]-1/3)^2 - |Tr(X rho_F)|²,

where X is the cyclic shift. The corresponding energy is -g S with g>0. Every term is a gauge-invariant comparison expectation on at most four independent replicas, up to constant and normalization shifts. E.g. e2(L)e2(R) is a product of two pair projectors on four independently prepared records; diagonal-balance terms are collision penalties in the computational family basis; |Tr(X rho_F)|² is a phase-sensitive two-copy expectation. Direct swap-moment measurement is established, e.g. [Ekert et al.](https://arxiv.org/abs/quant-ph/0203016). X and the computational family basis are supplied, as in the previous clock module.

## Global certificate

Schur's inequality for nonnegative spectrum a,b,c summing to one states 1+9abc>=4(ab+bc+ca). In particular e2-3e3<=1/4-(3/4)e3<=1/4, equality only at permutations (1/2,1/2,0). Also f>=0 (e2 >= 3e3). Writing u=f(L),v=f(R), S<=u+v-5uv with 0<=u,v<=1/4. This bilinear expression attains its maximum at corners; its values are 0,1/4,1/4,3/16. The maximum occurs only at (1/4,0) or (0,1/4), since every other point is a convex bilinear interpolation. Since f=0 only on pure spectra, the exact optimum requires one marginal pure and the other rank two with balanced eigenvalues. Purity factorizes H, so the family register has the same nonzero spectrum as the rank-two register, hence rho_F=(I-|h><h|)/2.

Vanishing diagonal penalty imposes |h_j|²=1/3. The cyclic penalty imposes <h|X|h>=0. The three consecutive phase differences are unit phases summing to zero and multiplying to one. Three unit vectors summing to zero form a rotated equilateral triple; their product restricts the common rotation to a cube root of unity. Thus the phase differences must be a permutation of 1,omega,omega², giving exactly the six projective rays of vacuum_flags. The score reaches exactly 1/4, as witnessed by a maximally entangled state of the rank-two F and R (or L) spaces, tensored with a pure L (or R). All maxima are of this form. The conjugate left-right branch is equally favored; a chiral selector is still needed.

For the L-pure branch, gauge invariance of H requires the three left generators orthogonal to the common occupied left line to form SU(2)_L; a common scalar phase on the occupied left line and the right plane, constrained by tracelessness, gives the surviving U(1). Color is untouched. This is exactly SU(3)_C x SU(2)_L x U(1) at Lie algebra level. Swapping L,R preserves SU(2)_R instead. The usual trinification need for two independent scalar directions is known, e.g. https://arxiv.org/abs/1206.4233 . Not a proof of full E6 dynamics or chirality.

## Sea comparison and boundaries

The replay checks Schur's bound at 5151 integer simplex points, 2000 generic complex unit vectors, all six rays in both branches, and the actual infinitesimal stabilizer by SVD. The representative common diagonal SU(3) vacuum in F=0 has 16 unbroken generators including color and score -7/9; the twelve selected branch/ray representatives have 12 unbroken and score +1/4. Two phase controls (missing computational or Fourier ray) have the same stabilizer as the selected branch but smaller scores 1/12 and 0.

Using Pass13176's locked matter tensor and same cutoff-one spectral integral for the gauge/matter sea, the selected representatives require g greater than 0.0298102, 0.0522698, 0.349478, 2.30735 at Yukawa y=0,.3,.7,1.5 to beat the displayed diagonal representative for V_sea-gS. This is a pairwise energy comparison, not a global minimum assertion once the sea is added: arbitrary shifted stationary points and opposite orientations need analysis. For -gS alone the product-state global result is exact, and it requires neither a supplied SM stabilizer projector nor a list of six target rays in the energy. It does supply the antisymmetry comparison interactions, family basis and phase, normalization, and independent-copy restriction. The effective nonlinear energy is an expectation on identical product records only; entangled replicas may minimize a corresponding linear Hamiltonian differently, and no autonomous exact finite quantum vacuum or E6-compatible UV potential has yet been derived. The absolute coefficients, and Lorentzian, chiral, gravitational couplings are not established. Reproducible: python vacuum.py (NumPy/SciPy).
