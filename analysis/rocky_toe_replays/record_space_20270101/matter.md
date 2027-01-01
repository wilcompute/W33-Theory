# Three-term metrics, family transfer and the charged vacuum test

These experiments concern the rank-three SU(3) bundle defined by the [Life 0.191 maps](../equal_cost_links_20270101/matter/matter.md) and its [charged radical criterion](../exchange_mediators_20270101/README.md). They do not describe the different rank-five holomorphic continuation in [Life 0.193](../icosian_clock_20270101/matter/matter.md), which retains a vanishing up product. Pass 13196 uses still different data and reports one Higgs pair and rank-one up coupling with an extra up pair, plus a separate hidden bundle matching six units of second Chern class. Its zero down channel is not repaired here. The Pass 13197 reservation includes the missing case definition. No physical mass fit or fully stabilized vacuum is claimed.

## A quotient metric on the actual five character sectors

metric3.py reads the maps g,F and all 18 polynomial representatives used in the rational tensor. In B=2O+5O(1), choose induced Hermitian metric diag(s^(-d_j)), with s=||z||^2. Set r=diag(s^(d_j/2)), a=F r, R=(a a*)^−1 and b=r^−1 g normalized. On whitened B the rank-three projector is P=I−a* R a−b b*. The minimal lift of a C-valued holomorphic section u is r^2 F* R u. Its projected antiholomorphic derivative in whitened units is

    P [r dbar(F*) + diag(d_j dbar log s) a*] R u.

Terms with dbar R vanish under P. Three independent coordinate derivative checks against the unprojected lift followed by projection had relative residual below 3.4e−11. Trial corrections project a degree d_j+1 monomial times a conjugate coordinate divided by s to ker F, then to the quotient. The derivative contribution along g is killed because g is holomorphic. The 85 trial sections per character have numerical rank 84 after quotient and dependencies. We minimize the training norm by Schur complement and evaluate the same coefficients on an independent quadrature. Both the Fubini-Study and holomorphic measures use the induced tangent norm. The underlying sampler comes from [the preceding two-term controls](../full_reciprocal_20270101/matter/metric.py).

There are 30 sets of train, held and raw Gram matrices at 128, 512 and 2048 Sobol points per chart before acceptance. These are finite variational calculations. Neither the HYM nor the Ricci-flat equation has been solved. The small-sample estimates vary materially. Rectangular central Yukawa singular values precede elimination of vectorlike states.

## Can the family transfer arise from a propagator?

Let h0 be the isolated idempotent, ell its dual coordinate and G the neutral Hermitian metric. A neutral source coupled to ell with inverse propagator G has normalized static response y=G^−1 ell* / (ell G^−1 ell*). Removing the isolated component gives d=y−h0 in the regular space. This is also the response minimizing y* G y subject to ell(y)=1, followed by removal of h0. The trial operator adds ell(v) times Y(d) in the charged-pair channel. vacuum.py checks this factorization for complex sources. The source and removal rule are assumptions. Dependence on G is nonholomorphic, so this is an effective mediator diagnostic, not a perturbative derivation of the holomorphic superpotential. Field normalization alone cannot raise rank.

Fine held-out up-sector singular values divided by the largest for this transfer:

|charge|measure|middle|smallest|
|---|---|---:|---:|
|1|holomorphic|.21844|.02463|
|2|holomorphic|.18883|.07609|
|1|FS|.28123|.03657|
|2|FS|.26866|.09435|

The one-idempotent destination gives rank one, while the regular unit and this response both give rank three in these controls. A structural cross-check is that the same paired tensor determining normalized up ratios for one charge is the weak-lifting gate for the other, up to transposition. Since n=−x and the up pair has charges ±2x mod five, the two tests switch roles. The gate has the required radical kernel. None of the results determines the measured hierarchy or physical mixing angles.

## Does a loop select the radical?

Hold the neutral singlet on the second polynomial direction and vary the charged height on its unit kinetic sphere. Evaluate the colour and weak mass blocks with their respective metrics. Use the same fixed reference scale (larger block operator norm at the unperturbed radical) for both. For squared singular values w, test the dimensionless threshold sum with multiplicities three and two,

    f(w+.1) − f(w),    f(w)=w^2(log w−3/2).

This models a positive universal soft mass shift, with common prefactors suppressed. Exact supersymmetric pairing would cancel. No conjugate, gauge, moduli or counterterm potential is included. Two finite-difference scales check the complex tangent gradient after normalizing each displaced vector. Both before and after transfer, both charges, both measures, three resolutions and two sample splits give 48 downhill checks. In all 48 the trial value decreases for a step against the gradient. The fine held-out gradient norms are .46 to 1.09 in these units. The transfer contribution to the isolated weak mass is quadratic near its zero and cannot by itself cancel a nonzero first derivative. A positive squared-leakage penalty alone has the radical as its unique projective zero, but adding a finite such penalty does not make that point stationary under the tested loop potential. Extra dynamics or a symmetry constraint would be required.
