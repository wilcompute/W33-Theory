# Quantum reciprocal capacity, a uniform Mahler equilibrium limit and a dynamical gravity obstruction

The preceding `tree` packet established that the actual linear exchange-time history integral Z of a weighted graph and its tree polynomial T multiply to a zonotope Mahler volume product; on the tetrahedral graph their product is globally maximized by equal edge weights. Here we ask whether that product can arise from a real quantum state-count or maximum-entropy construction rather than be supplied as a static energy.

## 1. The exact reciprocal of the clock norm is finite flow capacity

For a connected graph write b_e for its reduced incidence column, d=n−1, and

    K=Σ_e [−w_e b_e,w_e b_e],    h_K(q)=Σ_e w_e|b_e·q|.

The cost h_K is exactly the original linear clock-history action; it is the support function of the allowed divergence pattern from edge flows f_e with |f_e|≤w_e. The corresponding reciprocal set K is characterized without introducing a second free weight structure. Reinsert the root charge p0=−Σ_i p_i; then

    p∈K iff |Σ_{i∈S} p_i|≤w(∂S) for every cut S.
    h_{K°}(p)=inf{a≥0:p∈aK}=max_S |Σ_{i∈S}p_i|/w(∂S).

Necessity is edge-flow conservation. Sufficiency also follows directly by ordering any pinned q into positive time gaps: p·q is the sum of cut charges times gaps; the inequalities imply p·q≤h_K(q) for every q, precisely the separating-halfspace criterion for p∈K. No graph-specific numerical fitting is needed.

The exact Fenchel dual of the linear support cost is *hard capacity*, not an independently postulated linear energy:

    h_K^*(p)=sup_q[p·q−h_K(q)] = 0 if p∈K, +∞ otherwise.

More generally, for r,s>1 with 1/r+1/s=1 the conjugate of h_K(q)^r/r is h_{K°}(p)^s/s. This distinguishes two well-defined reciprocal options: hard capacity from the actual linear history action, or a softer supplied convex norm-power pair. Neither implication alone constructs the physical quantum commutator or choice of equilibrium ensemble.

The verifier independently compares the cut formula against a minimum-congestion linear program over six actual edge flow variables for 160 charge configurations and four weight sets (max residual4.45e−16).

## 2. A genuine quantum partition whose classical limit is ZT

Quantize a single reciprocal canonical Q,P pair with [Q_i,P_j]=iℏδ_ij. Implement the exact hard-capacity rule via momentum projection P_K=1_K(P). The proposed Hamiltonian is the compression

    H_K=P_K h_K(Q) P_K on Ran(P_K).

Use the positive quadratic form for the unbounded clock operator. Smooth compact momentum support in the interior of K gives a dense form domain; the confining h_K(Q) bounds position tails and bounded momentum gives uniform translation equicontinuity. Kolmogorov–Riesz then gives compact form embedding and discrete ground/excitation spectrum. This is a supplied quantum realization of the exact Fenchel capacity, not an established native universe update. Its equilibrium state is the Gibbs/maximum-entropy state at fixed expected H_K.

For an eigenbasis ψ_j of this compression, Jensen applied to the ordinary spectral measure of h_K(Q) gives

    Tr_Ran(P_K) exp(−βH_K) ≤ Tr[P_K exp(−βh_K(Q)) P_K]
       = Vol(K)/(2πℏ)^d ∫ exp(−β h_K(q))dq
       = 2^d β^(−d) Z_G(w) T_G(w)/(2πℏ)^d.

The last step uses Vol(K)=2^d T_G and ∫e^(−h_K)=Z_G established previously. Thus the Mahler product is the correct *classical phase-volume factor* in a concrete noncommuting quantum equilibrium, not a separately assigned energy. This is a Berezin/Jensen inequality; the use of coherent states to bound quantum/classical partition functions has established precedent (Lieb 1973, https://doi.org/10.1007/BF01646493). The graph-dependent application here is distinct.

### Uniform lower bound, including arbitrary anisotropic positive weights

The upper bound alone cannot identify a quantum maximum. We give a uniform semiclassical lower bound.

Normalize K by a canonical linear change of Q,P to John's ellipsoid coordinates: B⊂K⊂√d B. This is possible for every centrally symmetric convex body (John 1948); it is a symplectic coordinate rescaling and leaves the quantum spectrum and phase volume invariant. Let 0<δ<1, and use normalized compact momentum window

    φ̂_δ(p) ∝ (1−|p|²/δ²)_+.

Its position moment satisfies E|Q|≤ℏ C_d/δ, by Parseval and Cauchy-Schwarz, where

    C_d²=||∇(1−|p|²)_+||² / ||(1−|p|²)_+||² = d(d+4)/2.

Shift the packet's momentum center to p∈(1−δ)K; its entire momentum support remains in K, since δB⊂δK. Translate the packet's position center arbitrarily to q. Such translated/modulated packets satisfy the usual continuous phase-space frame resolution; restricting the integration to capacity-safe p gives a frame operator ≤P_K. Jensen in each packet and h_K(q+u)≤h_K(q)+√d |u| give

    Tr exp(−βH_K) ≥ (2πℏ)^−d Vol((1−δ)K)
                     ∫ exp[−β h_K(q)−β√d C_d ℏ/δ] dq.

Hence the exact shape-uniform inequality at fixed dimension

    L_d(βℏ) Z_class ≤ Z_quant ≤ Z_class,
    L_d = sup_(0<δ<1) (1−δ)^d exp(−β√d C_d ℏ/δ).

For a=β√d C_d ℏ, the maximizing δ=2a/(a+√(a²+4ad)), from δ²/(1−δ)=a/d. Thus L_d→1 with loss O(√(βℏ)) at fixed d. This applies to *all* positive edge weights, not only a fixed compact interior family; no assumption that the quantum shape dependence is exactly classical at finite ℏ is made.

A simpler soft reciprocal Hamiltonian h_K(Q)+h_{K°}(P) satisfies Golden–Thompson upper factor (2πℏ)^−d ∫e^−βq h_K ∫e^−βp h_K°. The lower bound follows with Gaussian coherent states of position spread σ and momentum spread ℏ/(2σ); optimize σ and use John's L_q L_p≤√d, giving

    exp[−√(2 d^(3/2) βq βp ℏ)] Z_class ≤ Z_quant ≤ Z_class.

The soft classical factor is 2^d d! (βqβp)^−d ZT/(2πℏ)^d. Even differing positive inverse temperatures leave the shape factor unchanged classically. The hard construction is closer to the actual Fenchel dual of the original linear cost.

## 3. New exact all-weight stability theorem and controlled regularity selection

Last pass proved Z_K4 T_K4≤32/3, with equality at equal weights only. For the quantum limit this alone is not enough to rule out a sequence of almost-optimal but extreme weights near the boundary. We strengthen it to the quantitative, all-positive-weight theorem

    Z_K4(w) T_K4(w) ≤ 32/3 − (4/3) [(max_e w_e−min_e w_e)/Σ_e w_e]^2.

Proof: reuse the exact numerator/denominator D,N and tree polynomial T from the earlier global theorem (D product of four singleton and three doubleton cuts; N=DZ; P=32D−3TN). Define S=Σw and R=max w−min w. In each of the 30 S4 representatives of the 720 weight-order chambers substitute w_order=x0,x0+x1,...,x0+...+x5. Now S and R=x1+...+x5 are linear polynomials in nonnegative variables. Exact coefficient-wise arithmetic proves

    P S² − 4 D R² has every coefficient nonnegative.

The standalone verifier constructs both degree-nine polynomials directly as integer convolutions of linear cut factors, checks 58,788 nonzero denominator coefficient ratios and the full difference polynomial. Minimum coefficient ratio across all chambers is exactly4 (some chambers16/3). Divide by 3DS²>0. No minimum positive edge floor is imposed.

Now compare any quantum maximizer (or near-maximizer) to the regular tetra. The regular weight set has Z_quant≥L_d C (32/3), with common scale C=2^d β^−d/(2πℏ)^d. A maximizer at weights w has Z_quant≤C ZT(w). Therefore

    R/S ≤ √[8(1−L_d(βℏ))] = O((βℏ)^(1/4)).

The same argument includes any near-maximizer with an additional quantitative error term. Consequently the normalized six weights approach equality in the semiclassical maximum-entropy optimization, **without excluding near-boundary weights**. This is a rigorous conditional quantum selection route. It is not exact finite-ℏ ground-state regularity or a claim that geometry dynamically thermalizes with the microscopic exchange.

For example at d=3, β=1 and ℏ=10^−5 the uniform hard-capacity bound is L=.97435465, sufficient to certify that the regular tetra quantum partition beats the C4-plane comparator (product10, ratio to regular15/16), irrespective of their quantum corrections. At ℏ=10^−6, L=.99182410 and normalized spread bound .25574824. The bounds are deliberately conservative.

## 4. Finite Fourier reciprocal-clock experiment and its honest negative result

Construct actual pinned coordinates on Z_q³, q odd. The coordinate cost is the native graph sum Q(t)=δq Σ w_e |t_i−t_j|_q using wrapped distance. The reciprocal band consists of real cut-capacity allowed integer charges p in a centered Brillouin box, reconstructed charge neutrality. All selected weights and grid scales keep individual charge capacities strictly inside the momentum box, so every allowed neutral charge has a unique lift; exact rational finite cut tests define the band, without rounding near the boundary. Fourier grid spacings δq=6/q, δp=8/q give effective ℏ=q δq δp/(2π). These are finite torus comparators, not the unbounded continuum operator at the same ℏ.

In momentum basis the Fourier coefficients of the wrapped distance give *only* incidence-direction exchanges. For k=1,...,q−1 the odd-q coefficient is

    c_k= −δq [1−(−1)^k cos(πk/q)]/[2 q sin²(πk/q)] <0.

Thus the hard band compression of the clock cost is a real stoquastic matrix whose offdiagonal transfers are exactly integer multiples of allowed graph incidence directions, with no fitted second hopping amplitudes. This long-range Fourier exchange is not a proven native finite-range time step; band projection also supplies the constraint.

Actual finite matrices for q=9,13,17,21 have 131–2217 selected charge states; ambient full spaces up to9261. Four shape sets (two at q21) and four β values each give 56 thermal configurations. Independently compute finite projection trace upper bound

    Z_quant ≤ |band|/q³ Σ_t exp(−β Q(t)).

Every bound is satisfied strictly. All 24 vertex relabels preserve exact position/capacity geometry (86,160 checks); independently constructing q9 projected matrices by dense Fourier products agrees with sparse Fourier coefficient formula at roundoff.

At β=1.5, the regular and one distorted tetra w=(1.5,1,1,1,1,.5) give:

| q | Quantum regular | Quantum distorted | Capacity band regular / distorted |
|---|---:|---:|---:|
| 9 | .09026774 | .04804778 | 201 / 131 |
| 13 | .22369127 | .32686538 | 459 / 573 |
| 17 | .76930128 | .76557305 | 1289 / 1221 |
| 21 | 1.28375299 | 1.47825448 | 2075 / 2217 |

Thus finite grid quantization can reverse the regularity ordering, partly because the number of lattice points in the allowed capacity fluctuates with shape. Even the continuum phase volume is not an exact finite trace. The finite computational values are not evidence that the original continuum bound fails; the discrete periodic model has finite box and discretization error. The exact semiclassical theorem above, not extrapolation of these few grids, establishes the conditional selection.

The soft finite Weyl model at q7 adds the exact minimum over all neutral integer lifts of the congestion norm. Full 343×343 spectra verify Golden–Thompson at five β values each for three shapes. Its noncommutation correction at high temperature is calculable:

    Tr e^(−βA)e^(−βB)−Tr e^(−β(A+B))
       = β^4 ||[A,B]||_HS²/24 + O(β^5).

This follows by comparing traced fourth-order monomials. For regular weights ||[A,B]||²=104.45904137555 and at β=.005 the observed correction/quartic prediction=.957564 (the O(β) relative change is expected). Distorted shapes yield distinct exact-structure positive commutator norms. All 15 finite tests passed. This explicitly demonstrates why a classical product must not be identified with an exact microscopic quantum partition.

## 5. A direct dynamical gravity no-go: induced passive mass tensor has the wrong signature

Even conditional maximum-entropy shape selection is a static result. Does the same microscopic quantum exchange generate an ADM kinetic term by slowly varying w? For a nondegenerate gapped ground |0(w)> of a passive Hamiltonian H(w), integrate out excited amplitudes to quadratic order in slow velocity. Expansion of the Schrödinger action iℏ⟨ψ|dot ψ⟩−⟨ψ|H|ψ⟩ and stationary elimination of excited amplitudes gives the induced kinetic coefficient

    M_ij=2ℏ² Σ_(n>0) Re[⟨0|∂_iH|n⟩ ⟨n|∂_jH|0⟩]/(E_n−E0)^3.

Every quadratic form is a sum of squared matrix elements with positive denominators: M is positive semidefinite. The Fubini–Study metric similarly uses denominator power2 and is PSD. When H is real and the ground is nondegenerate, one can choose a local real ground, so its Berry curvature vanishes. Nontrivial Berry holonomy under global sign/frame changes is a separate possibility; no local imaginary curvature emerges from this real adiabatic branch. A PSD induced inertia cannot produce an ADM indefinite supermetric without an independent constrained/gravitational signature mechanism.

In finite hard-band chambers (no capacity lattice point crosses a cut boundary), H(w)=Σ w_e H_e is exactly linear. A radial derivative is H itself and has zero offdiagonal ground-to-excitation elements: the entire induced radial mass is zero, whereas ADM requires a nonzero radial direction of opposite signature.

We verify all six ±.001 perturbations stay within the same band at regular q9 and q13, then diagonalize the actual real stoquastic Hamiltonians. Gaps1.33589822 and .98781175, strictly positive Perron ground amplitudes. The induced six-dimensional kinetic spectra are

    q9: (0, .00152085930^3, .00168597682^2)
    q13: (0, .00044848713^3, .00174196454^2).

Radial mass residual≤8.90e−18; Berry curvature zero exactly in the real eigenbasis. These are actual matrix tests, not a sign assignment. They reinforce the previous waiting-time/ADM Hessian discrepancy. The new entropy construction produces a regularity potential under its assumptions, but integrating out passive reciprocal clock matter alone is not a repair of ADM dynamics. The additional constraint/indefinite kinetic structure must emerge at another stage.

## Replay and limitations

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python action.py`

Uses NumPy, SciPy, SymPy. The polynomial stability and cut constraints have exact integer/rational checks; spectra, LP residuals, finite quantum traces and induced inertia are numerical with independent checks. The continuum upper/lower inequalities, conditional quantum shape theorem and PSD inertia obstruction follow analytically. No finite-coupling QED photon, Newton constant, absolute gauge normalization, autonomous thermalization or physical selection of canonical commutators is claimed.
