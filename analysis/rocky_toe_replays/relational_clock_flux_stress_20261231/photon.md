# Sharp coarse flux has a linearly divergent UV boundary term; smooth translated chain maps give a scale-uniform physical discriminator

This extends the preceding exact Villain integer coarse-fiber transformation to the joint large-block/long-wave limit. It shows why the exact integer sharp chain map, though useful for the theta-fiber RG, cannot by itself serve as a normalized infrared observable. It also constructs an alternative bounded observable whose scaling limit is faithful to whether the original response has an infrared hole.

## Actual compact fixed-beta UV lower bound

Use the previous exact coordinate-floor map A_b from fine to coarse integer plaquette surfaces. Fine coexact covariance K_f(k) is the pure compact Villain twist Hessian, 0<=K_f(k)<=beta P(k) with P the coexact projector. At fixed sufficiently large beta, the earlier conditional open-block theorem proves K_f(k)>=beta c_beta P(k) for lambda(k)>=2, with a strictly positive c_beta independent of global volume (for compatible tiles; the usual coverage factor applies otherwise). Explicitly, choose its certified radius R, kappa_R, A_R and delta_w, and set

    c_beta = kappa_R A_R * 2/(sqrt(2)+sqrt(6 delta_w))².

The exact coarse covariance is sum_alias W(k) K_f(k) W(k)*, where k=(K+2pi l)/b and for orientation I=(a,c) the diagonal sharp map factor in four dimensions is

    W_I(k)=b^-2 exp[i(b-1)(k_a+k_c)] S_b(k_j) S_b(k_l),

with j,l the other two axes and S_b(x)=sum_(r=0..b-1) exp(i r x). Fix a nonzero coarse K having at least one nonzero transverse component K_j. Choose aliases in that direction to put k_j in [pi/2,3pi/2], at least b/4 choices for b>=4, let the other transverse alias be zero (k_l=K_l/b with |K_l|<=pi), and allow both in-plane aliases freely, b² choices. Then:
- lambda(k)>=2 and P_II(k)=lambda_perp/lambda>=2/16=1/8.
- |S_b(k_j)|>=|sin(K_j/2)|, and |S_b(k_l)|>=2b/pi, including the zero limit.
- Thus |W_I|²>=4 sin²(K_j/2)/(pi² b²).

Summing just these positive high-momentum contributions proves the actual **compact** fixed-beta lower bound

    (K_c(K))_II >= beta c_beta b sin²(K_j/2)/(8 pi²).

This grows linearly with b and is produced entirely by short waves. In particular a large sharp coarse covariance does not demonstrate an infrared photon. The previously proven fixed-b, K→0 equivalence to the fine infrared covariance cannot be interchanged with b→infinity at fixed coarse K. The proof needs large enough total fine volume for the prior block coverage; choosing compatible periodic sizes gives the displayed constant.

## Exact Gaussian asymptotic and boundary coefficient

The continuous covariance proxy Sigma=A_b P A_b* can be computed without approximating compact dynamics. Write s_a=4 sin²(k_a/2), and use s_j |S_b(k_j)|²=4 sin²(K_j/2). Then

    Sigma_II(K) = 4/b^4 sum_alias [
        sin²(K_j/2)|S_b(k_l)|² + sin²(K_l/2)|S_b(k_j)|²]/sum_a s_a.

In the first term the unweighted sum over the three axes a,c,j, divided by b³, tends to G3(0)=integral_(3D BZ) dk/(2pi)^3 / [4 sum_i sin²(k_i/2)] as the remaining momentum k_l tends to zero. These inverse-Laplacian Riemann sums are uniformly bounded for fixed nonzero K_j: separate the nearest origin term (O(b²) before normalization) and dyadic shells of displaced integer alias indices, using the quadratic bound on sin for centered angles. The origin singularity is integrable in three dimensions. The normalized weights |S_b(k_l)|²/b² sum to one by discrete Parseval, and concentrate on k_l→0, since the weight at angles bounded from zero is O(b^-2) per alias. Dominated convergence yields the exact leading coefficient, with a term identically zero if the respective K direction is zero:

    Sigma_II(K)/b -> 4 G3(0) [sin²(K_j/2)+sin²(K_l/2)].

The compact upper bound beta Sigma and the actual compact lower above show order-b sharp diagonal response at fixed sufficiently large beta and fixed transverse coarse K, although not with the same coefficient as the continuous Gaussian. Numerically G3(0)=.252731..., calculated as integral_0^infinity ive(0,2t)^3 dt. This is a UV boundary effect of a codimension-two sharp flux probe, not a renormalized coupling.

## UV-clean closure-preserving translated average

Average the b^4 integer chain maps obtained by shifting the fine origin by every delta in {0,...,b-1}^4, holding the coarse index convention fixed. The average remains a linear chain map, but its outputs are rational, not necessarily integer. It is proposed as a physical flux test observable, not an identification of a new bare Villain lattice.

Its multiplier Wbar_I=W_I b^-4 product_a S_b(k_a). Thus

    |Wbar_I|² = b^-12 |S_b(k_a)|² |S_b(k_c)|² |S_b(k_j)|^4 |S_b(k_l)|^4.

Parseval gives sum_alias_1D |S_b|²=b² and, since |S_b|²<=b², sum |S_b|^4<=b^4. Therefore sum_alias |Wbar_I|²<=1. The actual averaged compact covariance is bounded above by beta I **uniformly at every block size**; closure is preserved by linearity. At zero momentum this normalization retains the harmonic identity map.

Moreover for fixed nonzero coarse K and centered alias indices, |S_b(k_i)|²/b² is bounded by C_K/(1+|l_i|)² using |sin(k_i/2)|>=|k_i|/pi for centered |k_i|<=pi, with the removable origin treated directly. The averaged alias weights thus form a uniformly summable dominating product with powers two in-plane and four transverse. For every fixed alias fine k tends to zero as b→infinity. If the actual normalized fine response vanishes in the infrared, dominated convergence proves that this smoothed coarse covariance tends to zero, not a fake finite UV value. Conversely if a uniformly positive fine coexact infrared lower exists, the low alias term alone gives a nonzero scale-limit lower for each coarse coexact polarization at fixed sufficiently small nonzero K: its diagonal filter is invertible and Wbar_low maps the three-dimensional fine coexact space into the three-dimensional coarse coexact space, hence onto it. Its singular values remain positive in the limit. This makes the smoothed observable a faithful conditional discriminator. It does not prove the fine infrared lower and does not give an integer theta-fiber RG law; rather it separates the desired physical test from the UV-contaminated sharp integer variable.

## Numerical checks and primary context

photon.py evaluates the exact Gaussian diagonal alias sum and its smoothed counterpart using separable Laplace quadrature (no four-dimensional large array necessary). It checks against direct sums at b=4,8,16 and scales to b=512. For K=(.31,.57,.43,.71), I=(0,1), sharp Gaussian covariance is 86.504949 at b512 and normalized by b is .168955, approaching the predicted coefficient; smoothed covariance is .534793725 and stays below 1. Applying the previous actual compact lower at beta=8 gives a rigorous divergent lower 1.20026 at b512 (not simulated compact data). The code checks direct-versus-quadrature agreement, asymptotic coefficient approach, and uniform smoothed upper.

Primary RG reference [Bałaban's lattice gauge averaging operations](https://doi.org/10.1007/BF01211042) motivate smoother block variables, while [self-renormalization from linear Wilson-link divergences](https://www.sciencedirect.com/science/article/pii/S0370269321001401) and [Hasenfratz's gauge smearing studies](https://www.sciencedirect.com/science/article/pii/S0010465505004017) illustrate related UV self-energy issues but are not the present integer-flux result. [Garban–Sepulveda](https://arxiv.org/abs/2107.04021) provide actual weak-coupling Villain defect/Wilson loop control. Scoped current repo searches sharp+coarse+flux, smeared+Villain and alias+perimeter returned no matches. The actual fixed-coupling strict infrared lower and real-time pole remain open; this removes a scale-dependent source of false positives and supplies a bounded gauge-compatible probe.
