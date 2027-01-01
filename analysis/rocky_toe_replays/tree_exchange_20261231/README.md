# Exchange trees, lapse freedom and the cost of an oriented history

Starting point [8cc6f4381](../exchange_arrow_20261231/README.md). Run `python verify.py` here with NumPy, SymPy and SciPy. [Results](results.json) include numerical controls and failures. This is a conditional continuum construction plus independent tests of the matter and memory mechanisms. No target metric, fitted height arrays, particle mass or angle enters the replay.

## 1. Which quantities can the clock actually vary?

Use the six short exchanges and four long spokes of the pentagram register. Put the four sites at the tetrahedral vectors a_i with entries ±1 of positive product. Write d_e=a_i-a_j. A short step costs six ticks and a long one eight. The spatial cover and the assignments of directions are inherited hypotheses. The following sampler is new to this test.

Give edges positive weights x. In a short slot try three edges. Either draw independently with replacement or draw an unordered distinct triple with product weight. Accept only a spanning tree. On success move along a uniformly chosen one of its edges with either sign equally likely. A rejection consumes the same slot with zero displacement. This treats the three-edge test as part of a slot. A serial implementation must recount the cost.

For T(x) the spanning-tree polynomial and e3 the third elementary symmetric polynomial, the respective acceptance probabilities are

    y0 = 6 T / (sum x)^3                  y1 = T / e3 .

At equal weights these are 4/9 and 4/5. Conditional on success both rules sample exactly the same weighted trees. The conditional edge distribution is q_e = partial_log(x_e) log T / 3. Its differential is the covariance of tree indicators divided by three. At the symmetric point the covariance eigenvalues are 0, 1/4 (three) and 3/8 (two). The null direction only rescales all weights. Thus five shape controls survive.

Mix the two rules with fraction f, so y=(1-f)y0+f y1. Let r be the long fraction, b the signed long-step bias and m=6+2r. Long moves have increments ±(a_i,1) and short moves have zero last component. The centered covariance per work tick in the local rest chart is block diagonal with

    G = [(1-r)y sum q_e d_e d_e^T + r I] / m
    Tclock = r/m [1-b²+36(1-r)b²/m²].

Normalize G by its reference scalar value to define the spatial inverse metric. Set lapse N=sqrt(Tclock_ref/Tclock). At r=1/4, dTclock/dr=24(169-118 b²)/28561, positive even at b=0. Variation of f changes the trace of G independently. Five shape controls, f and r therefore span six metric variables and a lapse at fixed b. This avoids the earlier degeneracy when trying to vary b at zero to impose a constraint. It requires allowing the activity and sampler mix to vary.

Supply three additional chart transport controls via dx -> dx - shift dt. The resulting positive covariance has the normal-direction block Tclock (1,-shift)(1,-shift)^T added to the spatial block G. Its Schur complement recovers G. A separate Lorentzian continuation reverses the normal sign. chart.py checks local rank ten and inverts 48 perturbations. Neither the Lorentzian sign nor spatial gluing follows from positivity. For constant shifts the integer carry test in flow.py realizes cumulative translation within half a lattice unit. Variable shifts still require a smooth transport rule.

## 2. A tree identity for the gravitational kinetic term

Since sum d_e d_e^T=16 I, the normalized inverse metric is A=sum z_e d_e d_e^T in effective linear rates z, combining the actual short traffic and r/16 for each edge, divided by the tick cost and reference spatial scale. These z are distinct from the proposal weights x. Every independent triple of columns has determinant ±16. The four other triples are triangles. Cauchy-Binet gives exactly

    det A = 256 T(z).

At unit weights the affine Hessian of T has spectrum 16, -4 (three), -2 (two). Counting the four stars with a relative weight w compared with the twelve paths gives Hessian responses -w/8 and -1/8 on two traceless perturbations of the same matrix norm. Isotropy forces equal weights within this two-orbit ansatz. This uses the usual matrix-tree identity. The application here is the velocity response of the effective rates.

Let g=A^-1, X=(partial_t - Lie_shift)A/N and K=(partial_t - Lie_shift)g/(2N). Differentiate along the affine line A+sX, rather than taking an acceleration derivative. Then

    -D²T[X,X]/(4 T) = tr(K_mixed²) - tr(K_mixed)² .

This is the ADM velocity form. In particular, the negative direction of this kinetic form comes from counting independent triples. Compare the [previous volume Hessian](../../../papers/life/sections/08zzzg_volume_mass.tex), which worked in the momentum direction. Here no Gaussian comparison map to momentum is needed. Replacing T by F(T) and normalizing by T F' changes the trace coefficient to lambda=1+T F''/F'. Ordinary closure in the class below requires lambda=1 over the chart, leaving only affine F. An entropy log T loses the trace term entirely.

### Two records give both terms of a candidate action

Take independent spatial probes X,Y of covariance A in the rest chart, with their tick normalization included. In this paragraph X is a random vector. Squared oriented volume of three independent probes averages to 6 det A. The following two identities require only second moments:

    E[K(X,Y)^2 - K(X,X) K(Y,Y)] = K_ij K^ij - K²
    E[g(X,Riemann(X,Y)Y)] = scalar curvature R .

The second can be read from oriented parallel transport around an infinitesimal rectangle divided by the squared step size. transport.py transports vectors with a metric-compatible torsion-free connection on a nonconstant conformal metric represented by a spatially varying acceptance fraction. The independent scalar value is -0.7816. Averaged loop measurements at sides .08,.04,.02,.01 give errors .000443,.000110,.0000275,.00000687. Rejection events and long spokes enter these averages.

Choose the sum of these two responses with invariant measure N sqrt(det g), allow a constant term -2 Lambda and vary the independent controls. This yields the ADM action up to normalization and boundary choices. The microscopic experiment supplies observable estimators. Making their sum stationary, choosing the compatible connection and the continuum derivative order, allowing independent variations, and identifying duration with normal evolution are assumptions. Newton's constant, the vacuum term and the causal sign remain inputs.

## 3. Constraint test and propagation

For the two-derivative kinetic family Kij Kij - lambda K², lambda different from 1/3, the momentum coefficient is rho=lambda/(3 lambda-1). With potential -a R in the Hamiltonian, the smeared normal bracket has the spatial-diffeomorphism term a D_grav[v], v=g^-1(N dM-M dN), and an extra trace-gradient term proportional to a(1-2rho). This follows by contracting the antisymmetrized lapse Hessian with pi_ij-rho g_ij pi and integrating by parts. A minimally coupled scalar with speed squared c² contributes c² D_matter[v]. For independent off-shell fields, unit normal conventions and no extra constraints this fixes rho=1/2, a=c²=1. Spatial covariance gives the other two brackets. This is a restricted compatibility argument, consistent with [Hojman, Kuchar and Teitelboim](https://inspirehep.net/literature/113155). It does not rule out theories with extra constraints or altered brackets.

bracket.py computes the Poisson bracket on a non-diagonal three-torus with spatially varying momenta, two lapses and scalar matter. It differentiates the integrated nonlinear curvature numerically along the independent kinetic flows and compares with the Lie derivatives of the metric and scalar. Each results row gives resolution, gravity and matter generators, measured bracket, residual, change at lambda=.5 and change at c²=2.

| grid | spectral residual | nearest neighbor | sixth order |
|---|---:|---:|---:|
| 10³ | 2.5e-9 | .3617 | .04414 |
| 16³ | 1.0e-12 | .1569 | .00319 |
| 22³ | 1.0e-12 | .08565 | .000500 |

At 22³ the spectral bracket is 2.196615596. Changing the kinetic trace coefficient moves it by -.265265 and changing the scalar speed moves it by -1.656883. Finite stencil closure is not exact. Four first-class constraints on six metric pairs in the continuum leave two configuration degrees of freedom. Around flat space with the constant term zero, TT restriction gives (dot h² - |grad h|²)/4 up to normalization and divergences. This is a continuum spin-two sector, not a proof of a finite lattice gauge symmetry.

## 4. The horizon is a test of the shift

The [old fixed-coordinate obstruction](../exchange_arrow_20261231/README.md) assumed zero shift. Use the new chart at its spatially uniform reference rates, unit lapse, flat spatial metric and stationary radial transport v(r). Set the cosmological term to zero. The normal strain has eigenvalues up to overall sign (v',v/r,v/r). Lapse variation after varying the full action gives

    K² - Kij Kij = 2 (r v²)' / r² = 16 pi G rho .

The momentum constraint vanishes for a radial gradient with zero matter momentum. In vacuum the first integral is v=±sqrt(C/r). Positive mass convention gives C=2GM. With radial sources the same equation gives the usual enclosed-mass derivative, subject to the remaining evolution equations. The line element is

    ds² = -dt² + (dr+v dt)² + r² dOmega² .

flow.py constructs the four-dimensional Ricci tensor before substitution. Its angular component is (r v²)' and all components vanish for either vacuum branch at r>0. The angular sectional curvature is C/r³. The metric determinant is -r^4 sin²(theta) even at r=C. Radial null speeds are -v±1. This recovers the known [Painleve-Gullstrand flow](https://arxiv.org/abs/gr-qc/0411060), extending the continuum chart through the horizon. The curvature remains singular at zero. No physical mass, choice of flow sign or dynamical origin of the shift was derived.

## 5. Nucleation without a permanently selected sign

Keep the [earlier first-exit vote](../exchange_arrow_20261231/feedback.py) with threshold n and replace one random memory bit per update. For m bits, j positive, b=2j/m-1, the new bit has mean F(b)=tanh(n sign(b) atanh(c(|b|))) with c the positive order contrast. The majority-to-branch rule is still a postulate. The up and down probabilities are (1-j/m)(1+F)/2 and (j/m)(1-F)/2. This birth-death chain has a symmetric detailed-balance distribution from adjacent probability ratios. Starting exactly balanced, a finite fluctuation can enter either directional basin.

There is a deterministic reversible realization. Cell i has volume pi_i and local unit-square coordinates (u,v). Partition u by outgoing probabilities P_ij. In strip j, expand u to fill the interval and compress v into the reverse strip i of cell j. Detailed balance gives volume preservation and swapping u,v conjugates the map to its inverse. nucleation.py tests inverse trajectories. The construction needs continuous initial information and deliberately embeds the transition probabilities. It is not a finite autonomous hardware implementation. Irreversible erasure of the old bit with the new register and address known loses conditional Shannon information given in nats in the last column. At bath temperature T the ideal reversible erasure work bound under that information model is k_B T times this entropy. The invertible map can retain history instead.

The large-m log stationary weight per bit relative to zero is

    n integral_0^b atanh(c(x)) dx - [(1+b)log(1+b)+(1-b)log(1-b)]/2 .

It follows by taking logs of the exact stationary ratios. A directed local attractor first exists at n about 31.8034, but the outer stationary peak first overtakes the central peak at **37.31749** for this update. This threshold is a numerical large-m result. For n=40 and m=128, the outer basins together have probability .999469. Starting at zero takes about 54126 individual replacements on average to enter either one. From the nearest upper stable count the average return to the inner basin takes about 93.68 million replacements. Each replacement still needs a first-passage decision. The signed stationary mean is zero. Long residence alone is insufficient evidence of irreversible time.

## 6. Higher-order flavor and a clock-resource bound

Use the [previous stabilizer fractions](../exchange_arrow_20261231/species.py). Require k independent emission-and-record coincidences, so advance probability a=(f/9)^k. With forward and backward probabilities t=a(1+b)/2 and u=a(1-b)/2, the two smaller squared profile amplitudes are (t+u²)/(1-tu) and (u+t²)/(1-tu). Recompute the trace-optimized Yukawa heights, order selection and mixing by enumerating profiles. No mass, angle or tunable continuous alignment is read. The charged-lepton pair is tested independently with the same texture, an additional assumption. The singlet has zero advance in this model and there is no absolute mass scale.

| depth | first vote threshold | second/heaviest up | down | charged lepton | max abs J |
|---|---:|---:|---:|---:|---:|
| 1 | 46 | .07205 | .06456 | .02765 | 2.40e-6 |
| 2 | 530 | .00555 | .00465 | .000854 | 5.55e-9 |
| 3 | 8296 | .000425 | .000333 | .0000262 | 2.91e-11 |

These are the lower endpoints across tied candidates for the mass ratios. See results for both endpoints, lightest ratios and representative absolute mixing matrices. The threshold uses the two different right bases, checked for consistency against the winning triples. This common-depth mechanism does not reconstruct the measured hierarchy.

### A bound for every positive integer depth

For profile eigenvalues 1,x,y let V be the unnormalized sum of squared deviations from their mean and Delta the absolute product of pairwise differences. Then Delta/V <= 3 |x-y| / 2 because 3V/2=(1-x)(1-y)+(x-y)². For b>=0, x-y <= sqrt(t)-sqrt(u) by rationalizing the two square roots and using (1-a)/sqrt(1-tu)<=1. In distinct mutually unbiased bases the sign contrast is the product of the two Delta/V ratios divided by sqrt(3). In the same basis the order port is dark. Thus

    c <= (3 sqrt(3)/4) zeta^k (1-sqrt(1-b²)),   zeta²=7/1800.

Here zeta²=(.6/9)(.525/9). For any positive fixed point n=atanh(b)/atanh(c). Put s=atanh b. The minimum of s/(1-sech s) is at the unique positive root of sinh s - tanh(s/2) - s=0 by strict convexity of that last expression for s>0. cost_bound.py brackets it with rational Taylor remainders and uses atanh(c) <= c[1+c²/(3(1-c²))]. With 256 zeta²=224/225 the result is

    n > 2 times 16^k .

Consequently a scheme allocating only one vote of threshold per oriented sequence of k tetrahedral trees would fall short at every depth. The threshold counts signed excess. Distinct trees do not impose any physical upper limit on repeated votes. The near equality between reciprocal attenuation and 16 is not an exact identity.

## 7. Orientation transitions and helicity

Assume the earlier helicity impulse and smooth it into a temporal tanh transition. In units of its width the canonical mode equation becomes

    y'' + [x² + q sech²(t)] y = 0 ,

where x is frequency times width and q changes sign for opposite helicity. This is the solvable [Pöschl-Teller scattering problem](https://arxiv.org/abs/1507.03341). Unit incoming positive frequency gives negative-frequency occupation

    |beta|² = |cos(pi sqrt(1/4+q))|² / sinh²(pi x).

This is the transfer coefficient, not the spatial reflection probability. walls.py integrates from -19 to 19 and checks the Wronskian. At x=2, q=2 one helicity is exactly transparent, its conjugate has occupation .0142073. The amplitude and width are test choices. This is a time-dependent homogeneous transition, not a simulation of a spatial defect with backreaction.

For a complete history reversing time reverses the sign of the orientation derivative. For fixed asymptotic frequency the real symplectic transfer becomes the inverse up to momentum reversal. Its squared Frobenius norm is unchanged, so the opposite-helicity occupation on the reverse history equals the original one. The test uses 80 sequences of kicks and free propagation. Every history has an equally probable reverse in the stationary detailed-balance process of section 5. Therefore its mean helicity excess is zero. Selecting transitions in one direction or imposing a nonequilibrium boundary can evade the cancellation. No net baryon or lepton number has been generated. A properly regulated source and charge evolution would be needed, as in [gravitational leptogenesis research](https://arxiv.org/abs/1604.06520).

## Falsifiable boundaries

The continuous gravitational action, stochastic voter dynamics and helicity probe are conditional extensions. The exchange counts do not yet force the action principle, the spatial transport law, the sign choice, the energy scale or the matter content. The finite-stencil residuals, increasing CP cost and equilibrium cancellation are direct tests any proposed completion must address.
