# Exact separation, bound entanglement and two-step temporal collapse of the Wigner-pair map

Read [13f6960ad magic-pair theorem](https://github.com/wilcompute/W33-Theory/blob/13f6960ad3c35eef1cc6adaabaa3c7920adf269b/analysis/rocky_toe_replays/odd_group_magic_bound_resources_20261229/magic_pair.md). It proves partial-transpose spectrum of R12(rho) equals logical Wigner distribution and exhibits a PPT entangled pair detected by realignment. We now give two counterpoints and an exact causal composition law, independently of that numerical search.

Set G=F3, U|a,j>=|a+j,a−j>, and R(rho)=U(I/3⊗rho)U† as in the protected pair map.

## Exactly separable Wigner-positive logical nonstabilizer

Let D(u⊗v)=Tr_a[U†|u,v><u,v|U]. Then

    R(D(u⊗v)) = average of U(W_a⊗I)U† (|u,v><u,v|) adjoint,

over the nine Weyls W_a on the a-register. Every conjugated W_a is a local product Weyl: a displacement raises both share positions, and a phase on a=(x+y)/2 factors into half-phases on the two share positions. Hence this is a local-unitary mixture of product states, always separable. Conversely, if R(rho) is separable decompose it into pure products, apply D and use D(R(rho))=rho; it follows the exact separable-input region is the convex hull of these product convolutions. This characterization is constructive, not necessarily a finite polytope facet list.

For u=(0,1,−2)/√5 and v=(0,1,1)/√2, exact rho=D(u⊗v) is

    (1/10) [[5,0,0],[0,1,−2],[0,−2,4]].

Its discrete Wigner distribution in momentum rows, position columns, scaled by 30 is [[1,1,4],[7,1,4],[7,1,4]], all positive. Yet it is outside the stabilizer polytope. For a normalized qutrit Wigner array w, each of four line directions d has three line marginals m_(d,l). Convex mixture of the 12 stabilizer line-uniform states with weights p_(d,l) gives m_(d,l)=p_(d,l)+(1−P_d)/3, P_d=Σ_l p_(d,l). Nonnegative weights exist exactly iff Σ_d min_l m_(d,l)≥1: choose P_d≥1−3 min_l m_(d,l), ΣP_d=1, then recover p. These line marginals determine w uniquely (sum the four through a point to get 1+3w), so this condition is sufficient as well. In this example the minima scaled by 30 are 3,6,6,6, totaling 21<30. Thus a Wigner-positive nonstabilizer logical state can produce a **separable** pair; the prior bound-entangled example is not representative of every zero-mana nonstabilizer.

## Exact rank-two separability and PPT thresholds

Take rho(r)=r|0><0|+(1−r)|psi><psi|, psi=alpha|1>+beta|2>, normalized, alpha beta nonzero and lambda=beta/alpha with lambda³≠1. The exact separability boundary for R is

    r ≥ 2(1−r)|alpha beta|.

Proof of necessity uses the product-convolution characterization. In any convex product decomposition of rho, every positive component is supported in span{0,psi}. A decoded pure product has partial-a vectors (u_a v_a, u_(a+1)v_(a−1), u_(a−1)v_(a+1)) for all a. Each must obey u_(a−1)v_(a+1)=lambda u_(a+1)v_(a−1). If it has a nonzero psi component, both u,v are nonzero on a shared pair of basis labels. If all three entries of each were nonzero, multiplying the three equations gives lambda³=1, excluded. If either misses the third label, those same equations force the other to miss it too. Thus both are supported on that pair. The population in |0> is sum of the squared diagonal products and is at least twice their geometric mean, equal to twice absolute offdiagonal rho12. Products with no psi component contribute only |0>. Because all psi components have the same ray, the inequality survives mixtures. Sufficiency: choose the two shared labels as 1,2 and ratios |u2/u1|=√|lambda|, |v2/v1|=1/√|lambda| and relative phases giving u2 v1/(u1 v2)=lambda. Then the two diagonal |0> contributions are equal and saturate the inequality; the j=1,2 output is exactly the psi ray. Mix the |0> product convolution to increase r arbitrarily. The excluded lambda³=1 cases can have additional full-support products; no threshold claim for them.

The PPT boundary follows directly from Wigner positivity:

    r ≥ -2(1−r) min_(p=0,1,2) Re[omega^p alpha beta*].

On the two nonzero-position centers all Wigner entries are populations/3; only the center at 0 sees the offdiagonal coherence. The PPT/SEP thresholds therefore differ generically. For psi=(|1>+2|2>)/√5, PPT needs r≥2/7 while SEP needs r≥4/9. At r=3/8 the state has diag (3,1,4)/8 and offdiag 1/4 between 1,2; it is strictly PPT but entangled by the exact support threshold. Negative real relative phase instead makes the two thresholds coincide. The argument is specialized to this rank-two support slice; it is not a general solution of mixed PPT separability.

A sharper exact witness **invisible to realignment** takes psi=(|1>+i|2>)/√2, r=12/25. Logical rho has diag (24,13,13)/50 and offdiag −13i/50. Its Wigner minimum is (24−13√3)/150>0; SEP requires r≥1/2, violated. In the prior realignment formula, diagonal Z coefficient magnitude is 11/50, all six off-diagonal Weyl coefficient magnitudes are 13/50. Thus norm=(1+2·11/50+6·13/50)/3=1 exactly. This pair is strictly PPT but entangled even though both mana and negativity vanish and CCNR only reaches the separability bound. No activation or distillability claim beyond PPT bound entanglement.

## Temporal causal channel family: single-step resources vanish after two steps

Both marginals of R(rho) are I/3, so it is valid normalized Choi of a unital trace-preserving CP channel Phi_rho from a single qutrit input time to output time. This is not simultaneous physical self-entanglement: a direct Choi experiment requires a reference, or repeated process tomography. SEP corresponds exactly to entanglement-breaking (see [Horodecki, Shor, Ruskai](https://arxiv.org/abs/quant-ph/0302031)); the prior pair examples give PPT but non-EB channels, the new separable example gives Wigner-positive nonstabilizer yet EB channel.

Surprisingly, **every ordinary two-step composition Phi_(rho1) Phi_(rho2) in this qutrit family is entanglement-breaking**, even if both individual channels have NPT Choi. Proof by linearity on the 81 matrix-unit choices rho1=E_(u1,v1), rho2=E_(u2,v2). The Choi formula gives

    Phi_(E_uv)(E_xy) = E_(x−2u,x−u−v) if y−x=v−u, else zero.

Composition vanishes if v1−u1≠u2−v2. Let P|x>=|−x> and B be Bell dephasing via local Weyl twirl D_w*⊗D_w. Then exact normalized composite Choi is

    J(Phi_(rho1) Phi_(rho2)) = B((P rho2 P)^T ⊗ rho1^T).

Indeed on basis units the twirl discards iff v1−u1≠u2−v2; otherwise its 3 simultaneous-shift entries are E_(−v2+k,−u2+k)⊗E_(v1+k,u1+k) scaled 1/3, identical to composition formula since −2=1 mod3 and v1+v2=u1+u2. For physical rho1, rho2 the twirled input is a product density, so output separable. Thus no serial activation of quantum transmission through two members of this family with no intervening side memory or other operations. This does not forbid coherent order control, intermediate side information, general PPT activation or other channel classes. The identity also extends componentwise to elementary exponent-3 group alphabets; not asserted for arbitrary odd cyclic groups where −2≠1. No literature priority or universal PPT-squared claim.

Run node dec29n_temporal.mjs. Exact integer product decode, line minima, positivity/saturation rational checks, and 81 independent basis-pair composition checks all pass. Current master comparison against 13f6960ad read; primary EB characterization consulted.

