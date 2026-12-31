# Exact witness-loss law for geometry endings, and what a saved record repairs

Parallel Pass13155 (e9f643710) corrects the orbital fall error by projecting idle motions, and directly measures around .08 bits lost per partnership ending in a Gaussian wave model, with long waves retaining ≥99.8% of their witness entropy. Here is an independent analytical model of how such localization dependence can emerge, and an exact capacity obstruction to ending arbitrarily many partnerships while keeping all reference entanglement. We do not claim the actual Pass13155 canonical columns have this passive equal-squeezing form.

## Measurement accounting, independent of Gaussian assumptions

Let R be a witness and W the entire remaining system including an ending mode E. There is no signal to R when a trace-preserving operation on W is performed. Suppose a complete rank-one measurement on E produces a classical outcome Y, with conditional states rho_R^y. The unconditional witness is unchanged: rho_R=sum_y p_y rho_R^y. The averaged drop in witness entropy is exactly the Holevo mutual information

    S(rho_R)-sum_y p_y S(rho_R^y) = I(R:Y).

When the premeasurement state of R/W is pure, each rank-one conditional joint state on R and remaining modes is pure. Thus I(R:Y) is the average entanglement cost of conditioning. This is not necessarily loss of total information in a closed reversible dilation: the classical record retains correlations. It is also not restoration of the original quantum entanglement just by storing a classical outcome. A coherent record includes the measurement environment in a unitary dilation; retaining the ending oscillator by a swap preserves its joint quantum state exactly. The fixed-outcome model is postselected and is not a closed deterministic law without such a mechanism. For a Gaussian rank-one homodyne measurement, conditional covariance is independent of outcome, so the loss for one outcome equals the ensemble witness entropy drop (though first moments change). See the standard Gaussian measurement covariance rule and localizable entanglement of Fiurasek & Mista, https://doi.org/10.1103/PhysRevA.75.060302, and Weedbrook et al., https://arxiv.org/abs/1110.3234.

## Passive Gaussian geometry ending theorem

Take N world modes, k of which form equal two-mode squeezed vacuum pairs (squeezing r) with independent witness modes; the other N-k world modes start vacuum. In units [x,p]=i, put a=cosh(2r), b=sinh(2r). The witness covariance is a I_(2k)/2. Apply any supplied real passive world mixing U in O(N), to both x and p. Let B=U[:,0:k], so B^T B=I. Select d distinct world output indices J to end by homodyne x measurement, and P=B[J,:]. The measured covariance is (I+(a−1)P P^T)/2; the witness-to-measurement cross covariance is [b P^T/2;0]. Schur complementation gives the conditional witness x covariance

    V_x= (a I − b² P^T (I+(a−1)P P^T)^−1 P)/2,

and p covariance V_p=a I/2, with no x-p cross terms.
Let eta_i, i=1,..,k, be the eigenvalues of P^T P, in [0,1]. They are the squared cosines of principal angles between the encoded witness subspace and the ended coordinate subspace (padding with zero eigenvalues as appropriate). The exact symplectic eigenvalues are

    nu_i = (1/2) sqrt[a(a−(a−1)eta_i)/(1+(a−1)eta_i)].

For boson entropy s(nu)=(nu+.5)log2(nu+.5)−(nu−.5)log2(nu−.5), the entire conditional witness entropy loss is

    Delta S= sum_i f_a(eta_i), f_a(eta)=s(a/2)−s(nu(eta)).

For Rényi-2 entropy the corresponding exact loss is one half the sum of
log2[a(1+(a−1)eta)/(a−(a−1)eta)].

No branchwise approximation or large N is required. This isolates the information-relevant geometry (the singular spectrum of deletion overlaps), not just a count of ended edges. For r>0, f_a strictly increases from zero to s(a/2). For a single ending eta=||B[j,:]||², the local leverage score. Uniformly delocalized k-dimensional memories thus lose O(k/N) entropy per local ending. In particular for small eta,

    f_a(eta) = [(a²−1)/4 log2((a+1)/(a−1))] eta + O(eta²).

This gives a quantitative comparator to the parallel long-wave protection. For r=1 and four smooth DCT modes, average loss per single ending decreases from .29037958 at N=32 to .03973323 at N=256; N times the mean tends toward 10.33665429 bits. Four adjacent endings at N=256 cost .25751046 bits, while four spaced endings cost .15831763 bits. The order-independent joint measurement spectrum captures clustering; we do not infer the exact dynamics or move geometry of Life.

## Sharp capacity obstruction and memory repair

The subspaces have dimensions k and d in R^N. Their intersection has dimension at least max(0,k+d−N), giving that many eta_i=1 and complete witness-loss contributions. At most min(k,d) eta_i are nonzero. Therefore for every passive mixing and every chosen deletion set,

    max(0,k+d−N) s(a/2) ≤ Delta S ≤ min(k,d) s(a/2).

Both endpoints are attained by choosing the overlap of coordinate subspaces minimally or maximally. Exact lossless homodyne deletion is possible iff P=0; then at most N−k independent world modes can end without transporting the protected witness information. This is an exact analogue of a capacity threshold, not just a decaying per-event noise estimate. No amount of passive scrambling creates additional empty quantum modes. A coherent storage mode (or a full equivalent quantum encoding) must retain the deleted information if this threshold is exceeded. A classical register alone cannot retain the original entanglement, although I(R:Y) accounts for its classical correlations.

The formula applies jointly to fixed commuting measurements in the chosen passive basis. Repeated re-mixing and active squeezing, non-Gaussian interactions, adaptive event outcomes and the actual native constraint flow require further tests. It does not prove a cosmological entropy law or claim every physical partnership is a Gaussian oscillator.

## Replay
OPENBLAS_NUM_THREADS=1 python ending.py. 144 random covariance/entropy direct comparisons, all analytic formulas verified, plus 480 single-row DCT tests and three sharp endpoint examples. Symplectic eigenvalues and log determinants evaluated in ordinary double precision. The theorem is analytical; JSON contains full finite tests. May be compared with the witness loss benchmark in analysis/toe_pass13155_lost.py.

## A finite-dimensional recovery criterion: when an ending can be truly reversible

For a code isometry V from a logical d-dimensional register into survivor W and ending E, measurement in an orthonormal basis |y> of E gives Kraus operators K_y=(I_W⊗<y|)V. Feed half of a maximally entangled logical-reference state into V. The y-conditioned reference density is (K_y^† K_y)^T/(d p_y); hence zero averaged witness entropy loss iff every nonzero outcome satisfies K_y^†K_y=p_y I. This follows from strict concavity of entropy or from I(R:Y)=0. Polar decomposition then gives K_y=sqrt(p_y)W_y with W_y an isometry. The recorded outcome allows exact recovery of every logical state, not just preservation of one witness number. Without the record, the stronger cross-outcome Knill-Laflamme identities K_y^†K_z=c_yz I are required. Thus zero entropy loss in a conditioned branch is not enough to establish a reversible unrecorded geometry rule.

A minimal example: V|psi>= (|0>_E|psi>_W+|1>_E Z|psi>_W)/sqrt(2). Each measurement result has zero witness entropy loss, and one known bit suffices to undo the operation. Forgetting that bit completely dephases the survivor, whose Bell fidelity is 1/2. Conversely, in an ideal rank-one projective measurement of the logical state itself, I(R:Y)=log2 d and a classical result cannot restore entanglement. This establishes exactly what a quantum record formation/ending mechanism should test: a branch-by-branch isometry with a recoverable frame, and cross-outcome error correction if a frame is not kept. Standard criterion: Knill and Laflamme, https://doi.org/10.1103/PhysRevA.55.900. The simple flagged variant is applied here to partnership-ending operations.
