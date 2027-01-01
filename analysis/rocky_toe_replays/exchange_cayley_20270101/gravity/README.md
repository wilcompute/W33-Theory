# Causal probe compression, intrinsic gravitational dressing, and nonlinear record rank

This packet extends Life v0.204 `reciprocal_cover_20270101/gravity`. Four independent replay entrypoints (`peierls.py`, `relational.py`, `capacity.py`, `nonlinear_rank.py`) use NumPy and SciPy, with exact integer arithmetic for the latter two algebraic certificates. Each writes a frozen JSON; all four pass. Run each with `OPENBLAS_NUM_THREADS=1 python <name>.py`. The corpus is the two-Killing Gowdy T³ vacuum family and its exact unpolarized target dual; it does not derive full four-dimensional gravity or a microscopic gravitational action. A finite number of continuously valued canonical records is distinguished from a finite-dimensional Hilbert space.

## Repository and literature reconciliation

The earlier Life 0.202 work derived finite Fourier–Bessel polarized metrics, exact nonlinear unpolarized Gowdy-to-Ernst reconstruction, and the finite-band refoliation barrier. Life 0.204 repaired finite embedding-coordinate brackets and proved a general finite smooth point-readout microcausality obstruction. The older PASS5396–5401 apartment tight-frame theorem, and its Life 0.204 magnetic propagation application, are used below as independent pre-existing mathematical input. Searches for "Peierls bracket", "causal propagator", "symplectic compression", and "Riemann function" on the latest observed master ef16ca81f locate older conceptual causal-propagator criteria (not this explicit finite probe Gram construction). Parallel Pass13201 results concern charm/neutrino ranks, V_tb obstruction, and recurrence; Pass13202 had been reserved at commencement. These do not imply gravity closure.

Established comparators: [Torre, Quantum Dynamics of the Polarized Gowdy Model](https://arxiv.org/abs/gr-qc/0206083), [Torre, Observables for the polarized Gowdy model](https://arxiv.org/abs/gr-qc/0508008), [Euler–Poisson–Darboux Fourier fundamental solutions](https://doi.org/10.1007/s40574-018-0185-x), [Fewster and Verch, Quantum fields and local measurements](https://arxiv.org/abs/1810.06512), [Donnelly and Giddings, gravitational dressing](https://arxiv.org/abs/1607.01025), and [Benedetto–Fickus frame-potential theorem](https://doi.org/10.1023/A:1021323312367). The special-function, canonical, and frame inequalities are not claimed as novel across mathematics. Project-specific advances are their explicit operator and state-space application to the native geometry and the exact nonlinear relational obstruction.

## 1. Exact causal kernel without Fourier truncation

Use the true polarized Gowdy equation and convention

    P_tt + P_t/t - P_xx = 0,       pi = t P_t,
    {P(t,x), pi(t,y)} = periodic_delta(x-y).

Put xi=sqrt(t) P; then xi_tt-xi_xx+xi/(4t²)=0. For t>s and real separation r=x-y, define

    z=(t²+s²-r²)/(2ts).
    t²(z_t²-z_r²)=z²-1,
    t²(z_tt-z_rr)=2z.

The Legendre equation for degree -1/2 has the potential term +1/4. The retarded Riemann function on |r|<t-s is

    R(t,s,r)=P_{-1/2}(z)/(2 sqrt(ts))
            = K((1-z)/2)/(pi sqrt(ts)),

where K is the complete elliptic integral in parameter convention. Extend by zero outside the forward cone. On its null boundary P_{-1/2}(1)=1, so the rescaled xi Riemann function has exactly the standard 1/2 jump. It solves the equation distributionally with equal-time derivative of its spatial Fourier transform 1/s for the original P; this fixes normalization. The Poisson kernel for P is sign(s-t) R inside the two-sided cone. Periodicize by summing all r+2pi n images satisfying |r+2pi n|<|t-s|. No cutoff is introduced into this definition. Circle wrapping is retained. Zero mode is log(t/s), and for k>0 the positive retarded Fourier transform (integral, not divided by 2pi) is

    g_k(t,s) = pi/2 [J0(ks) Y0(kt) - Y0(ks) J0(kt)].

The identity follows from the Wronskian and the unique mode initial data g(s,s)=0, g_t(s,s)=1/s. The independent integral check covers 405 Fourier moments, five time pairs including multiple spatial wraps, residual <=6.15e-14.

For a probe event (t,x,w), use a compact, L²-normalized real polynomial bump f on [x-w,x+w] (smooth enough for all smeared brackets). Probe pair Q=∫f P, B=∫f pi. Their same-event bracket is one. For distinct probes whose entire supports are strictly spacelike, **all four brackets vanish exactly**, by the kernel support; for strict timelike support, integrate R and its derivatives. The independently evaluated derivative formulas in the code are analytic hypergeometric derivatives, rather than a numerical time finite difference. Also use odd bumps with identically zero mean; these readouts do not contain the homogeneous canonical pair at all and so their symplectic brackets survive fixing that pair, as the periodic Ernst zero-mode condition requires.

### Finite causal readout algebra exactly realized

For any finite selected list of independent linear probe observables L_i, its bracket matrix G is a fixed real skew form. If G is nondegenerate, its rank 2m equals the minimal number m of continuous canonical pairs. Skew pivot elimination factors G=B J_m B^T; O=B w for canonical w gives the exact same Poisson and Weyl algebra. With a continuum readout matrix R, G=R J R^T, a symplectic section into the original solution space is explicitly

    L=J R^T G^{-1} B,    R L=B.

This expression uses the actual Hamiltonian vectors of the selected smooth probes in the continuum, with their infinite modal output coefficients determined by finitely many w. The full continuum spectrum is used in the mathematical definition, not independently stored. If the probe span has rank r but dimension m0>r, its radical must pair with additional directions: a symplectic realization preserving arbitrary independent values needs at least 2m0-r phase dimensions (unless central values are fixed). This follows by extending a Darboux basis for the nondegenerate part and supplying a conjugate for each radical direction.

Append new probes to an existing invertible G. The enlarged bracket has blocks [G,F;-F^T,C]. Subtraction of its old projection in probe coordinates gives the new residual

    A=C+F^T G^{-1} F.

The rank of the enlarged bracket is rank(G)+rank(A), by exact block congruence. Thus the new nondegenerate canonical-pair budget is precisely rank(A)/2; independent central directions would require further conjugates. This is a finite, append-only bracket construction, not a source of new quantum records or a copying algorithm.

Four actual Gowdy detector sets (9,9,6,9 probe pairs; last with odd zero-mean profiles) contain both timelike and spacelike support relations. The exact causal matrix is computed from the support kernel, then compared with 2048 Fourier–Bessel modes on either side independently. The lifted solution coefficients and compressed bracket algebra give:

* direct kernel/Bessel agreement <=1.34e-13;
* exact finite algebra numerical residual <=2.23e-16;
* full solution section residual <=1.35e-13; symplectic <=1.34e-13;
* all compressed spacelike blocks <=1.35e-20 (zeros by derivation);
* all Schur extension congruences <=3e-16;
* nonlinear FUNCTIONS OF THE CHOSEN PROBE VALUES preserve spacelike commutation by the chain rule; sample residual <=1.2e-19;
* Weyl product cocycle associativity <=2.14e-15, from W(a)W(b)=exp(-i a^T G b/2)W(a+b).

At similar pair budgets a fixed Fourier projection can violate spacelike commutation by .05–.14 and misrepresent normalized local response by order one. This is not a theorem that the compressed system provides causal brackets at arbitrary extra spacetime points: its full reconstructed smooth field still has the previous finite-smooth locality obstruction. Nor is it equality of continuum correlation functions in an arbitrary state. It is exact algebra on a finite chosen operational list, with the continuum solution family and probe-selection rule supplied. A generic continuous Weyl phase also cannot be represented by finite-dimensional unitaries: UV=exp(i theta)VU implies exp(i D theta)=1 in dimension D by determinants.

## 2. Actual relational gauge dressing contributes a distinct nonlocality

Even infinite seed storage does not imply exact physical gauge-invariant locality. On the periodic Gowdy phase space the remaining spatial constraint is

    G=∫ pi P_x dx.

With orthonormal first harmonic q_c,q_s (coefficients of cos(x)/sqrt(pi), sin(x)/sqrt(pi)), on q_c>0 choose theta=arg(q_c+i q_s). Since G translates P(x) to P(x+epsilon), {theta,G}=-1. The same record supplies the spatial origin. Define gauge invariant readout of any scalar field at the intrinsic origin,

    F_rel(t,x)=F(t,x+theta).

At theta=0, dF_rel=dF+F_x dtheta. Write alpha_F={theta,F}; then

    {F_rel,K_rel}={F,K} + F_x alpha_K - K_x alpha_F.

The correction is an antisymmetric outer-product difference of rank <=2 on any finite list. It is exactly the Dirac bracket for (G,theta) at the gauge slice, as checked independently, not an artifact of frequency truncation. It applies also to smeared observations with spatial derivative of the translated profile as F_x.

For pure standing initial data P=A cos(x)/sqrt(pi), pi=B cos(x)/sqrt(pi), A>0 and G=0, the equal-t=1 mixed bracket is

    {P_rel(1,x),pi_rel(1,y)}
        = periodic_delta(x-y) - sin(x) sin(y)/pi.

Indeed alpha_pi=sin(y)/(sqrt(pi) A), P_x=-A sin(x)/sqrt(pi). The subtraction of an entire sine canonical direction is **independent of the anchor amplitude A**. Making the same field a larger reference does not cure the physical gauge-induced mixed bracket leakage. Distinct smeared supports have a nonzero mixed bracket -u_i u_j, u_i=∫f_i sin(x)/sqrt(pi). If the zero pair is also fixed, the additional subtraction of 1/(2pi) must be included. This is a separate global constraint effect, not the phase correction.

Test the actual nonlinear local reconstructed Ernst quantities

    Ptilde=-P-log(c²+exp(-2P))-log(t),
    Pi_Ptilde=-f'(P) pi - 1,
    f(P)=P+log(c²+exp(-2P)).

On the open seed phase space before global/zero-mode reduction their spacelike brackets vanish by their local functional dependence on P,pi and the exact seed causal support. (For the periodic Ernst model fix zero-mode pair separately; the direct open-sector causal result must not be claimed as its physical Dirac bracket.) Integrating the actual nonlinear field over a probe, not merely applying a nonlinear function to its average, confirms the intrinsic correction and then confirms the further rank-two zero-mode subtraction algebraically. Sixteen configurations (four amplitudes, with/without other standing cosine modes, polarized/Ernst readout) give open raw spacelike leakage <=1.13e-14, intrinsic dressed .0011076–.566521, gauge invariance <=1.67e-16, Dirac identity <=1e-15. The pure linear mixed example is -0.0170755346 at all four amplitudes A=.05,.2,1,5. The nonlinear correction is state dependent, not asserted independent of amplitude.

For comparison, supplying a distinct neutral canonical reference (Theta,PTheta) with constraint G_total=G_A-PTheta gives invariant A probes relative to Theta. Their bracket remains the unanchored A bracket because the reference commutes with every matter probe and the observables do not contain PTheta. This preserves the causal algebra of that sector only; the reference sector still participates in the gauge constraint. It changes the physical constraint system and is not a stress-coupled Einstein solution. The exact comparison isolates the resource supplied by a separate reference. It does not imply that intrinsic gravitational dressings transmit superluminal signals or that a separate physical clock has already been derived.

## 3. Sharp quantitative locality-capacity theorem and the native tight-frame bridge

Let M proposed distinct spacelike local canonical probe pairs be read out of a phase space with N continuous canonical pairs. No smoothness in spacetime is required here. At any given phase-space point assume the diagonal blocks of the 2M-dimensional observable bracket matrix B equal J_1. Rank B <=2N because B=R J_N R^T for the differential R. Let J_*=diag(J_1,...,J_1); its spectral norm is one and Frobenius inner product with B is 2M. Therefore

    2M = <J_*,B> <= ||B||_* <= sqrt(2N)||B||_F.

Subtract the M self-block squared norms (2M). Then the **total squared offsite Poisson entries** has exact lower bound

    sum_{i != j} ||B_ij||_F² >= 2M(M/N - 1).

Use max(0,right side) if M<N. This holds even if Q-Q and P-P offsite brackets also occur, hence extends the usual frame-potential comparison to arbitrary local phase-space embeddings. Exact spacelike locality with M independent canonical probe pairs requires N>=M. The equality construction is any real unit-norm tight frame u_i in R^N, with Q_i=u_i·q and P_i=u_i·p; now cross mixed Gram entries saturate the bound and QQ/PP vanish. The average ordered offsite mixed squared leakage is (M-N)/[N(M-1)]. It cannot in general also saturate optimal worst-case overlap.

Our previous exact shortest-apartment cycle frame sum C^T C=k P_cyc (k=number of edges) supplies the equality witness without arbitrary coefficients. Independently reconstruct the Fano incidence and W33 symplectic generalized quadrangle, enumerate their shortest oriented apartments, and certify the complete integer projector and Gram identities. Results:

| graph | N cycle pairs | M apartment pairs | total squared offsite lower bound attained | mean offsite mixed squared | max absolute mixed |
| Heawood |8|28|140|5/54|1/2|
| W33 |81|1620|61560|19/1619|1/2|

All exact pair overlap multiplicities are frozen. The average leakage improves in the larger frame; maximum overlap remains half rather than vanishing. This is a physically interpretable optimal mean-square overpacking of canonical records if one tries to identify every apartment with a spacelike detector. It does not map apartments to physical positions or derive a gravitational correlation amplitude.

The prime-field counterpart follows directly. Over a prime p not dividing the cycle norm l or frame constant k, F=C^T C is invertible on its rank-N image (its integer characteristic polynomial has nonzero root k of multiplicity N). The reduced image has a nondegenerate bilinear form and same apartment self-pairing l. The two Pauli polarizations normalized by l^{-1} have full symplectic rank 2N, with p^N irreducible dimension at a fixed nontrivial central character (ordinary finite Heisenberg representation). Direct modular row reduction checks the dimensions. Heawood uses p=5 (l=6, k=21), W33 uses p=3 (l=8, k=160); W33's 1620 pairs span rank162 with minimum irreducible dimension 3^81. The 1,311,390 unordered W33 apartment pair relations split 324,000 noncommuting and 987,390 commuting modulo 3. For p=3 the Heawood self-pairing l=6 vanishes, so that same-normalized two-polarization construction is not available; this is not a general obstruction to another ternary encoding. The finite-Pauli and continuous-Poisson statements are separate, not a limit identification.

## 4. Stronger obstruction: two actual nonlinear metric readouts generate unlimited record rank

The finite selected probe compression in section 1 preserves all functions of a chosen finite linear list. It does NOT in general preserve all Lie words of a nonlinear continuum observable algebra. A concrete exact obstruction uses the actual earlier periodic unpolarized Ernst solution family, with no new gravitational model.

At t=1 use the normalized seed P (pi=P_t), c>0 and

    Ptilde=F(P)=-log(2c cosh(P+log c)),
    Qtilde_x=-2c pi.

The zero homogeneous seed momentum is required for periodic Qtilde, and we retain fixed homogeneous coordinate as in the previous canonical check. Choose smooth even f,g supported near an interval about x=0. Set f=1 and g=x² on a smaller interior interval, and adjust g by a smooth even annulus bump so ∫g=0. Choose smooth even initial P=P0=-log c on the support of f; add positive even paired bumps away from that interval to make the first cosine harmonic nonzero. Set pi=0. These are valid periodic Gowdy data: G=0 and integrated pi=0; the away-from-plateau profile also generates genuine nontrivial unpolarized metric readouts. Fix theta=arg(q_c+i q_s)=0 as above, and use the actual relational polarization probes:

    A=∫ f(x) Ptilde(1,x+theta) dx,
    B=-(1/(2c)) ∫ g(x) Qtilde_x(1,x+theta) dx
     =∫ g(x) pi(1,x+theta) dx.

Both commute with G, and are defined on the fixed homogeneous-pair slice; B has zero mean and preserves that slice, while A is restricted to it. In particular B is not an externally introduced conjugate momentum readout; it is a derivative of the other Ernst metric field. On the even pi=0 gauge slice the B flow is exactly P->P+tau g, pi->0. The origin remains theta=0 as the sine harmonic stays zero and cosine harmonic stays positive locally, and q0 is unchanged. The B flow preserves the constraint surface.

Define A_n=ad_B^n(A) with ad_B(A)={A,B}. On this physical slice

    A_n=∫ f g^n F^(n)(P) dx.

Moreover the A_n depend only on q (B is linear in pi with q-dependent coefficient), so all A_n mutually Poisson commute, including in the physical translation quotient. Vary even P in the interior, fixing its homogeneous mode. At P0 their differentials are

    dA_n[delta P]=F^(n+1)(P0) ∫ f g^n delta P dx.

For n odd, F^(n+1)(P0) is every even derivative of -log cosh at zero. They are all nonzero: tan has strictly positive odd Taylor coefficients, from tan'=1+tan², and tanh follows by imaginary argument rotation. Explicit integer derivative polynomials satisfy p_1(x)=-x, p_{k+1}=(1-x²)p'_k with x=tanh(P+log c). The first even derivatives are -1,2,-16,272,-7936,353792,-22368256.

On the inner interval f=1,g=x², the sequence n=1,3,5,... has gradients proportional to the distinct even powers x²,x⁶,x¹⁰,... . They are linearly independent even modulo constants, which is exactly what is needed for zero-mean even variations supported there. These variations are legitimate tangent variations of the physical constraint surface: pi=0 eliminates the G response to q, the even gauge condition is preserved, and the spatial translation direction q_x is odd. Consequently the A_n are independent commuting differentials on the physical chart.

**Any smooth finite-dimensional symplectic factorization of the actual Poisson word algebra preserving arbitrary nearby physical initial-data variations needs at least M canonical pairs for words through depth 2M-1.** Independent commuting differentials have an isotropic span of M independent Hamiltonian vectors, and isotropic dimension in a symplectic 2N-dimensional space is at most N. Since M is arbitrary, no fixed finite number can exactly factor this entire nonlinear observable algebra. This is stronger than the finite-smooth spacelike argument and works with only two supplied nonlinear metric polarization probes; it is not an assertion about approximating finitely many words or emulating the history of one prescribed initial state.

The exact replay constructs the derivative polynomials through order128, and verifies a nonzero Vandermonde gradient determinant at M=1,2,4,8,16,32,64. After multiplying rows by positive common denominators and sampling rational x_i=i/[4(M+1)], matrix entries are F^(2j+2)(P0) i^(4j+2), with determinant

    product_j F^(2j+2)(P0) * product_i i² * product_{i<j}(j⁴-i⁴).

Independent modular determinant elimination agrees in every case (prime 2^127-1), including M=64 and word depth127; the exact determinant has 59,968 bits. The all-depth conclusion is from the analytic product, not extrapolation. A separate smooth even constrained trajectory confirms first-mode phase drift <=1.7e-15, exact zero homogeneous displacement in the discretized quadrature, and Taylor vs direct nonlinear A response to <=1.12e-16.

## 5. Meaning for the TOE

There are three genuinely distinct obstacles: finite detector capacity, nonlocality of an intrinsic gauge dressing, and unlimited nonlinear Lie-word rank. The causal-kernel construction supplies a useful exact *finite operational* escape without pretending that finite records implement all continuum fields. The native apartment frames give an optimal average capacity-violation comparator rather than an excuse for locality leakage. The exact nonlinear two-probe obstruction explains why merely adding a clever infinite-harmonic readout of finitely many records is not sufficient for all physical continuum operations: either the observable/process family must be restricted, effective locality is approximate/relational, or the dynamically accessible record algebra must grow.

No arbitrary off-shell ADM closure, physical stress-coupled clock pair, microscopic exchange law, derived G, complete TOE, or physical superluminal signaling is claimed.
