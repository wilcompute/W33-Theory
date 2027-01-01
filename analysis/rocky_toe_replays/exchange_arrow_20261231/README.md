# From exchange order to a signed flavor observable and a test of the metric

Run `python verify.py` here with NumPy, SciPy and SymPy. [Numerical replay](results.json). The starting points are the [six-ray vacuum](../vacuum_flags_20261231/README.md), the [excursion clock](../entropy_constraint_20261231/clock.py), and [the phase projection](../phase_dynamics_20261231/README.md). No fitted mass or angle is read. The extra operations below are hypotheses. In particular, a finite driven record model is different from deriving fundamental time irreversibility.

## 1. What actually fixes the sign?

A reset to h occurs with probability 8/9. Otherwise shift by Z or its inverse with conditional probabilities (1±b)/2. In the ordered basis h,Zh,Z²h the stationary populations are

    (323+b², 19+16b+b², 19-16b+b²)/(361+3b²).

Use D with eigenvalues y_i=sqrt(p_i/p_0). Each field can use either clock labeling and any of the six rays. Score the 12³ profile triples as follows.

1. Pick a pair uniformly. A coherent difference of the two filter orders has Kraus operator [A,B]/2. With maximally mixed input the success probability is ||[A,B]||²_F/12. This is the odd port of an order comparison.
2. On a fresh system choose either Yukawa sector equally. Maximize ||Q^T Y(h) R||²_F over unit h via the largest eigenvalue of a 3 by 3 Gram matrix. Divide by 83, the unfiltered squared norm, for a bounded transmission probability.
3. Favor configurations maximizing joint success. Repeated independent successes on static configurations weight them by powers of this product. This assumes heralding and slow profile evolution. There is no free relative commutator coefficient in this criterion. At the tested nonzero biases its winners agree with the previous strong-competition branch. This does not derive an equilibrium coupling from a closed Hamiltonian.

The 72 winners have equal numbers of positive and negative quark J at a given bias magnitude. Distinguish the physically labeled right sectors U and D, and form H=i[U,D]. On an odd-port success the normalized state is H²/tr H². Measure the two effects (I±H)/2, valid for these positive contractions. The signed mean is

    c = tr(H³)/tr(H²) = 3 Im det[U,D] / ||[U,D]||²_F.

At the tested ordered fixed points and control biases the sign of c agrees with that of the Jarlskog invariant calculated independently by singular vector overlaps. Sector exchange flips both signs. The sign relation is a numerical result for the selected matrices, not an identity for arbitrary Yukawas. Compare [Jarlskog's mass commutator](https://doi.org/10.1103/PhysRevLett.55.1039). H here uses filters before the mass matrices.

For the two different qutrit bases each off-diagonal entry of one filter in the other basis has squared modulus V/6, where V=sum (y_i-mean y)². Thus the commutator norm squared is V². The relative complex Hadamard basis has |J|=1/(6 sqrt(3)). Expanding the commutator determinant with Delta=product over i<j of (y_i-y_j) gives

    |c| = (Delta/V)² / sqrt(3).

This is even in b and quadratic near zero. A direction preference alone cannot select the CP sign. The extra signed readout and a rule coupling the output back to clock orientation are necessary here. Swapping electronic labels on the two outcomes reverses the proposed sign convention.

## 2. A clock that can sustain a direction

Count signed outcomes until the running sum hits +n or -n. Use the exit sign for the next shift. The two-boundary random walk gives

    F_n = tanh(n atanh(c)),   mean accepted votes = n F_n/c.

At zero bias the mean is n². passage.py solves the absorbing linear system independently. This produces the odds of n unanimous votes without discarding every split batch. At the n=32 upper fixed point it needs about 707 accepted votes versus 38.38 billion in the batch construction. Only 1.414 percent of raw pair attempts reach that port, so it still takes about 50,003 comparisons on average with a large variance. This is an operation count, not measured wall-clock speed.

For a domain that keeps the sign consistent with its old records, solve b=F_n(b) for positive b and include the conjugate negative solution. The required n is atanh(b)/atanh(|c(b)|). Its numerical minimum is 31.80343 near b=.79977. A grid checks for additional minima. At n=32 the b=.75802 root is unstable and b=.837953 is stable (slope .8770). Its |J| is 6.790e-6. Zero also remains locally stable because c starts quadratically. The nonzero state requires nucleation or preparation.

The coarse three-state transition matrix T acts on columns. With flux f_ij=T_ij p_j the path reversal divergence per step is sum f_ij log(f_ij/f_ji), about .04537 nats at that fixed point. It vanishes at zero. This is an observable path asymmetry, not a heat measurement. T with -b is generally different from the stationary reversed kernel. Resets, ancillas, measurement and information storage require a physical implementation. See [Seifert on stochastic thermodynamics](https://theory.tifr.res.in/~tridib/ReferenceMaterial/b5_seifert_web.pdf).

**Finite-memory check.** Take m independent exits, retain only their mean signed excess, and choose the CP-conjugate branch favoring the previous majority. This last selection rule is imposed. The resulting binomial kernel is positive and reflection symmetric. Its unique stationary distribution has zero signed mean. At m=32 the stationary probability above the unstable magnitude is .0490 for n=32 and .9999986 for n=48. The latter mean time from the upper state to the inner basin is about 12.3 million batches. This is long memory with eventual reversal. The largest reported lifetimes at m=64 are numerically ill-conditioned estimates.

## 3. Species and charge

Use the [full two-height stabilizer](../../toe_pass13175_stabil.py) in SU(3)^3. Project the infinitesimal gauge action on each normalized bifundamental component onto the twelve unbroken generators. Dividing its squared norm by the full 8/3 gives the unbroken emission fraction. This is basis invariant with a common generator metric and assumes equal initial generator weights.

| State | Fraction |
|---|---:|
| Q | 63/80 |
| u conjugate | 3/5 |
| d conjugate | 21/40 |
| L | 27/80 |
| e conjugate | 9/40 |
| neutral singlet | 0 |

Require both a nine-state coincidence and unbroken emission to advance, replacing 1/9 by fraction/9. Recompute all profile triples and the signed feedback. The numerical threshold shifts to 45.3459. At n=46 the stable solution has b=.885559, |J|=2.4024e-6 and 36 winning assignments. Ratios in heavy-first order are (1,.07205,.00822) and (1,.06456,.00777). These remain inconsistent with the [previous quark benchmarks](../phase_dynamics_20261231/README.md). The stabilizer supplies species dependence but does not solve the physical hierarchy. The neutral singlet cannot propagate by this gate alone.

## 4. Turn the same signed odds into a spatial walk

Read the six short (six-tick) edges and four long (eight-tick) spokes from the repository clock. Supply a translation-invariant cover with four tetrahedral vectors a_i=(±1,±1,±1) of positive component product. A short edge translates by ±(a_i-a_j,0), a spoke by ±(a_i,1). Displacement in the last coordinate measures signed progress, while total ticks count exchange work. This cover is an added geometric assumption. The six differences generate a three-dimensional lattice with no hub. In primitive coordinates the spring Laplacian has eigenvalues sum over i<j of 2-2cos(k_i-k_j) with k_4=0. Only the origin vanishes. The first positive values for sides 6,12,24,48 are 3,.80385,.20445,.05133. These are genuine three-dimensional acoustic modes for the supplied spring equation.

Let h=atanh(b) be the signed exit log-odds divided by two. Exponentially tilt the earlier history measure by h times signed progress. A step of length l and increment x has probability

    (1/2) 2^(-l/2) exp(h x_time - l Lambda),
    (3/4) exp(-6 Lambda) + (1/4) cosh(h) exp(-8 Lambda) = 1.

The second equation fixes pressure per tick. This is an ensemble assumption beyond choosing a conditional sign. Let r be the resulting long fraction, m=6+2r, v=rb/m. The reversal divergence per tick is 2hv for this homogeneous biased walk. The centered covariance per tick is E[(x-v l e_time)(x-v l e_time)^T]/m. Subtracting mean displacement per excursion instead would give the wrong answer at fixed work.

    S = (8-5r)/(3m)       in each spatial direction
    T = r[1-b²+36(1-r)b²/m²]/m = Lambda''(h).

geometry.py checks both derivatives of the pressure. Reversal flips v and leaves S,T unchanged. Thus conjugate matter domains can have the same effective metric. Positive covariance alone is Euclidean. To test a gravitational interpretation supply the continuation ds²=-(T0/T)dt²+(S0/S)dx², with S0=9/26,T0=1/26. No causal signature follows from that convention.

### Obstruction for one field

As |h| rises, r increases from 1/4 to 1. S strictly decreases. So does T. Put x=1-b²=(4(1-r)/3)^(8/3)/(16 r²). The numerator of dT/dr on denominator 6(r-1)(r+3)^4 is

    P=(2r²+24r+486)r² x + 27(r-1)(r²-8r+3).

Since x >= 4(1-r)^3/(27r²), P/(1-r) >= (8r^4+80r³+1031r²+2040r-243)/27 > 0 throughout the domain. Both lapse and spatial scale therefore change in the same direction. An isotropic Schwarzschild exterior has opposite changes. This obstruction holds even if the bias is prescribed as a free radial function. A uniform branch by itself has constant coefficients and zero curvature.

### What an independent activity can buy

Allow r and b to vary independently. The moment map is invertible up to sign:

    r=(8-18S)/(5+6S)
    b²=(1-m T/r)/(1-36(1-r)/m²).

For the standard isotropic Schwarzschild metric set u=M/(2 radius), S=S0/(1+u)^4 and T=T0(1+u)^2/(1-u)^2. curvature.py checks all independent vacuum Ricci components symbolically. The outer connected admissible interval ends when b² reaches zero again, at u=.2850151127 or areal radius 2.8968005 M. In fact r-m T has the sign of

    u (81u^5+70u^4-449u³-876u²-530u+232).

The quintic decreases on [0,.29]. Over this range r increases from 1/4 and is below one up to the cut. The minimum T at fixed r, 36r(1-r)/m³, never exceeds the decreasing one-field T(r) above, so b²<=1. The inverse solution goes through the photon sphere and fails before the horizon. This is a representation of an input metric, not a prediction of the rates. It has b=0 at infinity and does not follow the fixed-n ordered branch. A source equation and stable coupling of two activities are missing.

### Counting the work of making signs

The pressure model regards the sign controller as a prepared external state. cost.py tests the alternative of serial production. Keep the original spoke probability 1/4 and charge one additional tick for every raw U,D order comparison on a spoke. Sign-conditioned hitting times have equal laws by reflection of the first-passage paths. The mean and variance of the random duration follow from the absorbing matrix and independent geometric waiting times for successful comparisons. At n=32 the mean work is 12507.27 ticks per excursion and signed drift falls to 1.675e-5 per tick. This control is illustrative. Actual logic, resets and measurement work are unspecified. The pressure-model geometry cannot simply be reused when the controller is serialized.

## 5. Orientation and gravity beyond a scalar

The six outer products of the short directions span symmetric rank-two tensors in three dimensions (six independent entries). For propagation along z, tensor.py constructs both transverse traceless deformations with zero total weight change. This is kinematic availability. The one-field tilt keeps all six weights equal. It cannot excite these polarizations on its own.

If a signed record contributes a phase s times the increment dS of a boundary functional, its averaged amplitude is cos(dS)+i b sin(dS). The log begins i b dS - (1-b²)dS²/2. Choosing the [previously tested gravitational Chern-Simons functional](../vacuum_flags_20261231/README.md) gives the same orientation sign as the clock, conditional on this coupling. For constant b the linear term telescopes and produces no bulk force. A changing b gives a term -S db by summation by parts. In a helicity normalization S=±k³ q²/2 a sharp jump gives the symplectic shear p -> p ∓ k³ Delta b q. Opposite jumps cancel when adjacent. The noise term need not telescope. This is a conditional linear test with supplied tensor dynamics. It neither selects gravitational Chern-Simons uniquely nor establishes a covariant nonlinear completion.

## Bottom line

An order-sensitive filter can pass a signed CP signal back to a long-lived stochastic clock. The direction remains paired and the whole finite ensemble is symmetric. The induced walk has three spatial directions and a calculable even geometric response. The simplest shared bias fails a necessary vacuum test. Neither an absolute arrow from a reversible closed system nor the Einstein equations have been obtained.
