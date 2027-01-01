# Compact photon: actual 536,557-state certificate, sharp wavelength-scaled spectral concentration, and all-volume nonzero Ward weight

This extends `compactbound.py` (reciprocal_volume_witness_20270101) and `diagonalphoton.py` (dimension_protected_exchange_20270101). Relevant primary literature distinguishes finite link representation from the actual Coulomb phase: [Chandrasekharan & Wiese, Quantum link models](https://doi.org/10.1016/S0550-3213(97)80041-7), [Brower, Chandrasekharan and Wiese, Confinement, chiral symmetry breaking and continuum limits](https://arxiv.org/abs/hep-lat/9809084), [Banerjee et al., Exploring bosonic and fermionic link models on 3+1-dimensional tubes](https://arxiv.org/abs/2201.07171). In particular a tube scaling sequence is not itself the isotropic infrared limit.

## 1. Efficient exact rational posterior susceptibility

Use the native hard-truncated spin-one links with E=-1,0,+1, unit allowed shifts, neutral Gauss constraints and Hamiltonian H=(U/2) sum_l E_l²-(K/2) sum_p(T_p+T_p†). The finite verifier uses M=2H, U=1,K=2, and the previous lowest transverse curl probe F, rounded in a fixed reproducible rational direction. It builds the actual finite open boxes and exact configuration graph (not an approximate tensor-network response). 3×3×2 contains 536557 states, previously ordinary numerical ED only; the 3³ box has 9431988127 states and is NOT enumerated here.

The prior integer positive-proxy tree argument gives the eigenvalue enclosure and vector error. We now replace the slow exact arbitrary-precision **second-order** resolvent residual by an exact **first-order complex resolvent** test. Write A=M-e/d, choose dyadic shift/frequency e/d, n/d (d=2^36), and rational ground-probe vector b=B/s (with B from integer positive state proxy and F). Classical CG supplies z=(A²+ν²)^-1 b as a numerical guess. Round Re[(A+iν)^-1 b]=Az and Im=-νz onto the integer grid y=(r+i t)/Y, Y=2^42. The residual numerators are exactly

    real: s(d M r - e r - n t) - B dY
    imag: s(d M t - e t + n r).

The two sparse matrix-vector products M r and M t use int64 only after exact row-norm/no-overflow checks. Rational Python integer arithmetic forms the sum of squared residuals (no large-integer sparse matvec required). Since the norm of the inverse of any self-adjoint operator plus iν is at most 1/ν, the residual controls the susceptibility error; state error is controlled by the certified previous ground-vector bound, and shift error by the resolvent identity. Every reported interval is outward rounded rationally before conversion to float. The Ward first moment is likewise certified efficiently by using the constant change in the diagonal electric probe per actual plaquette shift and integer dot products.

For 536557 states, the scaled M=2H spectral gap is bounded below by 0.01561835; the normalized ground-vector norm error is at most 1.251e-9. At ν=√2 approximated by the declared dyadic, the true response is bounded by [.191842227261,.191842251706], width 2.445e-8. At twice this ν, the interval is [.143308757183,.143308767968]. These are true finite-system posterior certificates, not merely the numerical direct solve. The tiny intervals may vary under BLAS implementations because the underlying numerical guesses can change.

## 2. Sharp normalized spectral-width and nonzero-band residue theorem

Let dμ(ω) be the positive excitation measure of a centered electric probe and m1=∫ω dμ(ω)>0. Define normalized energy-weighted probability dP=ω dμ/m1. Let κ>0 be the selected rational approximation to the geometrical wave number √λ. Set

    Z=(1+(ω/κ)^2)^-1, x=E_P Z,
    z2=E_P[Z/(1+3Z)].

These are exactly κ²χ(κ)/(2m1) and κ²χ(2κ)/(2m1). The positive Jensen deficit j=x/(1+3x)-z2 obeys the **exact algebraic identity**

    j = 3/(1+3x)^2 E_P[(Z-x)^2/(1+3Z)].

This is just the resolvent difference with its linear part removed, not an approximation. Consequently

    (1+3x)^2 j/3 <= Var_P Z <= 4(1+3x)^2 j/3.

This improves the previous constant-curvature bound substantially in the small-x range. More importantly, for a chosen interval [a,b] containing the exact mean, the weighted square deviation outside the interval obeys

    c = min((x-a)^2/(1+3a),(b-x)^2/(1+3b)).
    P([a,b]) >= 1 - (1+3x)^2 j/(3c).

The proof uses monotonicity away from x of (Z-x)^2/(1+3Z). Replace x and j by rigorously bracketed values using the correct monotone endpoint in each factor. The finite verifier chooses relative bounds a=x_mid/2 and b=3x_mid/2, and guarantees a positive energy-weighted band. In frequency variables, this yields ω/κ∈[√(1/b−1), √(1/a−1)]. If this upper frequency is s_max finite and the weight lower bound is β, then the actual raw observable weight satisfies

    (1/κ)∫_band dμ >= (m1/κ²) β/s_max.

Both β and m1/κ² are evaluated rationally; square-root frequency endpoints and the displayed residue lower bound are rounded outward on a rational grid. This is a certificate of a nonzero **band** residue, not a proof of a delta function. The nonzero Jensen lower bound also rules out *exactly* one excitation energy in every tested finite probe.

**Infrared criterion.** In a true isotropic sequence κ→0, suppose x tends to an interior limit x*∈(0,1), j→0, and m1/κ² tends to a positive a (or stays bounded below for a liminf result). Then Z concentrates in probability at x*, and ω/κ concentrates in the energy-weighted measure at c*=√(1/x*−1). The raw scaled residue in every bounded nonzero-frequency window around c* tends to a/c* if a exists; the liminf is positive under only the lower bound. This follows by integrating 1/(ω/κ) against P on the window, where it is bounded. Possible additional weight at frequencies tending to zero in κ units cannot be ruled out by energy weighting alone. A nonvanishing Jensen deficit precludes this concentration, and x→0 or x→1 would indicate a different frequency scale. This is a rigorous two-frequency necessary and sufficient concentration test for an interior energy-weighted scaled pole, not a demonstration the present spin-one model satisfies it. The four finite boxes have positive band residue and positive width; they are not an isotropic κ→0 sequence.

## 3. Periodic all-volume lower Ward coefficient from actual local exchange

Take an even L≥4 periodic cubic lattice at any fixed U,K>0. The neutral zero-winding sector is invariant under translation, cubic rotations and plaquette shifts; the following bounds hold for its symmetry-averaged exact ground state (or any invariant ground state). Put one independent 3-state plaquette in every disjoint 2×2 tile in xy planes. The tiles use disjoint links; each local state is a superposition of flux-free and ±one oriented loop and is exactly Gauss neutral with no winding. In the local bright sector, the one-plaquette Hamiltonian is

    [[0,−K/√2], [−K/√2, 2U]],

with lower eigenvalue e=U−√(U²+K²/2)<0, and nonnegative ground vector. There are L³/4 disjoint tiles. The expectation of every extra magnetic shift is nonnegative in this product state, and unused electric edges have zero flux. Therefore the full exact ground energy obeys E0 ≤ (L³/4)e. Electric energy is nonnegative, so the common plaquette expectation c=Re〈T_p〉 in a symmetry-invariant ground obeys

    c >= (√(U²+K²/2)−U)/(12K)>0

uniformly in L. This uses a variational energy **only to force a Ward coefficient**, not to estimate spectral fluctuations.

For any real normalized transverse Fourier mode f with ||C f||²=λ, the exact double commutator in H units gives

    m1(E_f) = (K/2)c λ.

Thus m1/λ is rigorously separated from zero at fixed K>0 in all such boxes, including arbitrarily large isotropic volumes. At U=1,K=2, c≥(√3−1)/24=.0305021, m1/λ≥.0305021, and by normalized link shift norm m1/λ≤1. This certifies a nonzero long-wavelength Ward strength (including if Coulomb phase does not exist); it alone does not imply finite gapless residue.

An all-volume upper bound on the third moment follows from a second double commutator. Let X=E_f and Y=i[H,X]=sum_p d_p Y_p, d=Cf, ||Y_p||≤K. Then

    m3(X)=m1(Y)=1/2 <[Y,[H,Y]]>.

Only overlapping supports contribute. Each plaquette q has at most thirteen plaquettes sharing its links (including itself). There are four electric Hamiltonian link terms overlapping q, and if they overlap q then p must overlap q, at most 52 (p,e) choices. There are at most 13 magnetic H terms sharing a link with q; p must overlap the union of q and such a term, at most 338 (p,r) choices. The nonvanishing nesting condition is symmetric under exchanging p,q (the necessary condition that overlap chains connect the three supports and both p,q overlap the union); use 2|d_p d_q| ≤d_p²+d_q² with the same symmetric upper count. More precisely, for a fixed p, terms with r sharing q but not p can still survive if p shares q, so for such q≤13 there are ≤13 r. If r also shares p, choose ≤13 r and ≤13 q; union upper 338. The analogous electrical count is ≤52 in either index. The verifier checks periodic L=4,6,8 support counts. Since ||[A,[B,C]]||≤4||A||||B||||C||,

    m3(X) <= 2K²(52 U/2+338 K) λ = B λ.

Here B is intentionally conservative. Jensen then gives finite nonzero normalized susceptibility for every fixed ν>0:

    χ_H(ν)/λ >= 2 a²/(B+aν²), a=(√(U²+K²/2)−U)/24.
    χ_H(ν)/λ <= K/ν².

The first expression uses m1≥aλ and m3≤Bλ; the factor λ cannot be dropped and therefore does not prove photon softness. This theorem supplies a true volume-uniform nonzero *normalized* response and Ward coefficient independent of the phase. The remaining hard target is an upper spectral spread of order λ in frequency-squared units (e.g. measured j→0 at interior x), not inferred from the local energy bound.

Replay `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python photonlimit.py`. All finite integer posterior and positivity assertions execute on each run. Compare physical estimates, independently revalidate interval containment and positive spectral band/width rather than requiring bit-identical certificate widths. No experimentally verified photon pole, isotropic spectral-limit evaluation, or non-Abelian chiral continuum derived.
