# The integer-time locality theorem for the operational Dirac clock

## Research lineage and scope

The native one-dimensional Dirac automaton (the existing proper-time comparator in `analysis/rocky_toe_replays/equal_cost_links_20270101/history/history.py`) is

```
U(k) = c exp(-ik Z) - i s X
     = c cos(k) I - i [s X + c sin(k) Z],
c=cos(a), s=sin(a), 0<a<pi/2.
```

One elementary tick is strictly nearest-neighbor. Previous repository work had already established the GNVW obstruction to a single one-way shift, the counterpropagating two-rail circuit, the continuous-static logarithm obstruction at the exact balanced translation endpoint, and a stronger finite-band obstruction for an exact shift eigenvalue (see `analysis/TOE_20261213_WIDE_FOUNDATIONS.md`, `analysis/rocky_toe_replays/full_reciprocal_20270101/history/history.md`, and `analysis/rocky_toe_replays/reciprocal_exchange_20261222/round2/EXTRAS.md`). Those results are not new. This packet asks a different question: does adding a nonzero intrinsic clock mixing make autonomous static evolution truly local? Is locality itself a way of distinguishing integer exchange counts from fractional ticks of the same unitary?

Primary context: [Gross–Nesme–Vogts–Werner, index theory of quantum walks and QCAs](https://arxiv.org/abs/0910.3675); [Zimborás–Farrelly–Farkas–Masanes, Does causal dynamics imply local interactions?](https://quantum-journal.org/papers/q-2022-06-29-748/), which already proves exponentially decaying massive quasi-free QCA generators and algebraic critical ones in general. The new output is the explicit all-branch Fourier certificate, exact speed/locality relation, a parity-sensitive no-fractional-tick theorem for this specific native automaton, its connection to the existing proper-time observable, and a continuum-rescaled Bessel envelope. No claim of literature priority.

## 1. All continuous static logarithms, without assuming a preferred phase branch

Let E(k)=acos(c cos k), so E lies in [a,pi-a]. Define V=s X+c sin k Z and W=V/sin E. Then W²=I and U=e^{-i E W}. The two eigenvalues of U are distinct at every real k.

Any continuous periodic Hermitian H(k) satisfying e^{-iH(k)}=U(k) commutes with U(k), and thus uses its spectral projectors P±=(I±W)/2. Its two energy branches are E+2pi n_+ and -E+2pi n_-, where n_± are constant integers by continuity on the circle. Consequently **all** such logarithms have the form

    H_d(k)=pi(n_+ + n_-) I + (E(k)+pi d) W(k),  d=n_+-n_-∈Z.

This includes every translation-invariant static finite-range or exponentially decaying two-channel generator; it does not assume positivity or a phase convention. The principal branch has both integers zero. A common integer shift does not change any nonlocal coefficient.

The already-derived operational proper-time rate and group velocity are

    D(k)=〈X〉_+=s/sin E,   v(k)=dE/dk=c sin k/sin E,
    D²+v²=1,   max_k |v|=c.

Thus the exact X coefficient of H_d is (E+pi d)D. Our goal is to determine its Fourier coefficients and whether any phase branch can make them terminate.

## 2. Positive integral and exact Fourier coefficients at every lattice distance

Define f(x)=acos(x)/sqrt(1-x²). For -1<x<1,

    f(x)=∫_0^∞ du/(cosh u+x).

For example, substitute y=tanh(u/2); the integral becomes 2∫_0^1 dy/[(1+x)+(1-x)y²], immediately giving f.

For A=cosh u>c, set

    kappa(u)=arcosh(A/c), r(u)=exp(-kappa(u)),
    kappa_0=arcosh(1/c)=asinh(tan a).

The geometric-series identity is

    1/(A+c cos k)
     = [1+2 sum_{n≥1} (-r(u))^n cos(nk)] /sqrt(A²-c²).

The coefficient of exp(ink), n≥0, in f(c cos k) is therefore exactly

    f_n=(-1)^n I_n,
    I_n=∫_0^∞ exp[-n kappa(u)]/sqrt(cosh²u-c²) du >0.

Absolute convergence justifies the exchange: r(u)≤r(0)<1 and the n=0 integral is finite.

Now use E(k+pi)=pi-E(k) and sin E(k+pi)=sin E(k). These imply

    1/sin E(k)=[f(c cos k)+f(-c cos k)]/pi.

For every logarithm the X Fourier coefficient at distance |n| is consequently

    (H_d)^X_n = s [(-1)^n + d(1+(-1)^n)] I_n
              = s (-1)^n [(1+d)+d(-1)^n] I_n.

For odd n the bracket in the first expression is -1, independently of d. For even n it is 1+2d, an odd nonzero integer. In particular,

    |(H_d)^X_n| ≥ s I_n >0  at EVERY integer distance n.

This is stronger than merely proving that the Hamiltonian cannot have finite hopping range: there is no exact phase branch that even removes an individual X-coupling distance. The proper-time operator gives the even part directly,

    D_n=s(1+(-1)^n) f_n/pi,
    (H_d)^X_(2j) = pi(d+1/2) D_(2j).

Thus the same quantity that determines the rate of the operational relativistic clock also constrains the energy-generating spatial interaction tail. This is not a derivation of physical energy from proper time alone, since d is not determined by integer ticks.

## 3. Exact speed/locality tradeoff

The function kappa(u) has its unique nondegenerate minimum at zero, with kappa''(0)=1/s. The denominator at zero is s. Standard endpoint Laplace asymptotics (expand kappa(u)=kappa_0+u²/(2s)+O(u⁴) for fixed a) gives

    s I_n ~ sqrt(pi s/(2n)) exp(-n kappa_0), n→∞.

No branch can decay faster than this; the X component gives the lower bound. Conversely the full principal H has coefficients bounded by a constant times exp(-n kappa_0): the X entries use I_n≤I_0 exp(-n kappa_0), and the Z entries are linear combinations of I_(n−1), I_(n+1) because of the factor sin k. The same exponential upper bound with branch-dependent prefactors holds for every d. Therefore the **exact optimal exponential decay exponent** is kappa_0, and

    v_max=sech(kappa_0),   xi=1/kappa_0,
    xi→∞ as v_max→1,   xi~1/a  as a→0.

This is not merely a topological index: the determinant winding is zero for all a. At a=pi/2 the automaton is exactly onsite, outside the open interval in the theorem. At a=0 the analytic gapped-log construction fails; the known balanced shift obstruction applies.

For a range-R Fourier truncation of the principal H, the exact uniform generator error satisfies

    eps_H ≤ 2 I_0 (1+s) exp[-(R+1) kappa_0]/(1-exp(-kappa_0)).

Here c cosh kappa_0=1 bounds the neighboring Z coefficients; all matrices are Hermitian at real momentum. Duhamel's inequality bounds the one-tick unitary error by the same eps_H. Conversely *any* range-R matrix polynomial approximating *any* H_d uniformly must incur error at least s I_(R+1), since the missing Fourier coefficient of its X part is fixed and no larger than the sup operator error.

A complementary small-angle lower bound applies to the principal (low-energy) branch. If a range-R Hermitian trigonometric polynomial approximates it with sup error eps, its scalar Z part has norm ≤pi+eps. Evaluating the target's Z coefficient at k=pi±a yields opposite values of magnitude arccos(-c²)c/sqrt(1+c²). Bernstein's derivative inequality for trigonometric polynomials forces

    R ≥ [arccos(-c²)c/sqrt(1+c²) - eps] / [a (pi+eps)].

Hence even a fixed nontrivial accuracy for the complete principal energy symbol requires range proportional to 1/a as a→0 (for eps<pi/sqrt(2)). This does not preclude a local low-momentum approximation such as the continuum Dirac Hamiltonian; it constrains faithful all-momentum generators of the exact microscopic tick.

## 4. The new integer/fractional time theorem

For 0<t<1 consider the continuous evolution e^{-itH_d}, removing the common global phase. Its X Pauli component, apart from -i, is

    G_(t,d)(k)=s sin[t(E(k)+pi d)]/sin E(k).

A second positive integral is

    J_(n,t)=∫_0^∞ cosh(tu) exp[-n kappa(u)]/sqrt(cosh²u-c²) du >0.

To prove the formula used here, first substitute y=e^u in the even integral to obtain

    ∫_0^∞ cosh(tu)/(cosh u+x) du
      = ∫_0^∞ y^t/(y²+2xy+1) dy
      = pi sin[t acos(x)] / [sin(pi t) sqrt(1-x²)].

The last equality follows by partial fractions with factors y+exp(±iE), writing y^t/(y+A)=y^(t-1)-A y^(t-1)/(y+A), cancelling the first term, and applying the Euler beta integral (valid for 0<t<1; continuation to Re A>0 then the principal slit domain). It is also independently tested by quadrature.

Combining the two x and -x expressions with sin[t(pi-E)]=sin(pi t) cos(tE)-cos(pi t) sin(tE) then gives the all-branch coefficient

    (G_(t,d))_n
     = s/pi [(-1)^n sin(pi(d+1)t) + sin(pi d t)] J_(n,t).

The even and odd prefactors cannot both vanish; that would require dt and (d+1)t both integers, so t integer. In fact their maximum absolute value is |sin(pi(d+1)t)|+|sin(pi d t)|≥sin(pi t). Hence for any n odd or even, at least one parity has a nonzero coefficient at **every** distance of that parity. For any proposed finite range R, the maximum of the two X coefficients at R+1,R+2 is at least (s/pi) sin(pi t) J_(R+2,t).

The positive integral obeys the same endpoint asymptotic s J_(n,t)~sqrt(pi s/(2n)) exp(-n kappa_0) for fixed t. On the principal branch d=0 every distance is nonzero at any 0<t<1; for a half-tick (t=1/2) every integer branch has this property. Some other noninteger times and branches cancel one parity, never both.

By contrast at integer t, e^{-itH_d}=U^t has exactly bounded propagation range |t| (or no more than |t|, directly from the product of nearest-neighbor ticks). Any noninteger t outside (0,1) may be reduced into it by multiplying by an inverse finite-range integer tick. Thus:

**Strict finite propagation range of this full two-channel unitary occurs precisely at integer times, for every continuous periodic static logarithm.**

This gives a mathematical discriminator of exchange-count chronology in the particular model: if strict locality holds for exact discrete updates, it does not extend to any densely interpolated static Hamiltonian clock. It is not a universal proof that time is fundamentally discrete or has an arrow. It pertains to exact zero amplitudes, not ordinary experimental accuracy or exponentially decaying tails.

### Identical sub-ticks and the price of adding a clock register

There is an additional discrete consequence: **there is no strictly finite-range continuous-periodic two-channel unitary q-th root of U, for any integer q≥2**, even if the proposed root is not assumed to come from a Hamiltonian at all. Indeed V(k)^q=U(k) implies [V,U]=0. The distinct spectral projectors of U fix its eigenspaces. Choosing one of the q possible scalar roots of each eigenvalue continuously fixes an integer modulo q on the entire circle. Thus V=e^{-iH_d/q} for some logarithm above, and the fractional-time theorem contradicts finite range.

There is a sharp caveat about internal memory. Adding a supplied q-state cyclic clock label gives an exact autonomous-in-discrete-time local dilation:

    W = sum_(j=0)^(q-2) I⊗|j+1><j| + U⊗|0><q-1|,
    W^q = U⊗I_q.

This is a strictly local one-tick unitary on 2q channels, and W itself is fixed, with no externally scheduled alternation. Its qth power gives the exact original update and restores the clock label. The intermediate operations rotate the label without moving the original payload except at wraparound. The replay verifies every q=2..9 on a 49-point grid; the algebraic construction works for all q.

Hence the indivisibility claim is specific to the supplied minimal two-channel representation; it is not an absolute minimal time interval. Additional cyclic memory can subdivide a count of local update steps without changing the stroboscopic observable physics. The true microscopic theory would have to select which exchange records count as physical time rather than assume all auxiliary internal state advances are equivalent. This extends the prior two-step internal flag comparator to arbitrary q, while the no-root theorem now gives a reason the Hilbert-space enlargement is necessary within these exact locality assumptions.

## 5. Rest-gap/Compton-scale envelope under physical refinement

There is a further exact asymptotic connection in the usual low-momentum scaling. Give the lattice spacing and elementary tick duration the same small value ell (units of limiting light speed one). Set a=m ell for fixed positive input m, and n ell=r at a fixed nonzero separation r.

In the integral put u=ell y. Pointwise,

    kappa(ell y)/ell → sqrt(m²+y²),
    sqrt(cosh²(ell y)-cos²(m ell))/ell → sqrt(m²+y²).

For small ell the denominator divided by ell is bounded below by sqrt((m/2)²+y²), and kappa(ell y)≥ell y. The extra factor cosh(t ell y) is bounded by exp(t ell y), proving an integrable domination for fixed r and n ell=r. Consequently

    I_n, J_(n,t) → ∫_0^∞ exp[-r sqrt(m²+y²)] /sqrt(m²+y²) dy
                = K_0(mr),

where the last identity substitutes y=m sinh z; K_0 is the modified Bessel function. The static physical X coefficient (dividing the dimensionless H by the tick duration) thus has **principal-branch envelope**

    |H^X_n|/ell → m K_0(mr).

The half-tick coefficient similarly has |G_(1/2,0),n|/ell → m K_0(mr)/pi. At fixed a before refinement the large-distance decay was exp(-n kappa_0); in physical units its length ell/kappa_0→1/m, the Compton scale associated with the supplied rest gap. This is a precise link between the original exchange-clock mass parameter and the nonlocality of its exact continuous interpolation.

Crucial distinction: this tail at d=0 has the staggered UV factor (-1)^n. It is not a claim that physical low-energy Dirac dynamics is intrinsically nonlocal. Smooth low-momentum wave packets do not resolve that staggered zone-edge structure. For other branches the exact coefficient is s I_n[(d+1)(-1)^n+d]. The d=-1 branch moves the entire long-distance X tail from the zone edge to the low-momentum region; d≠0 branches also give a splitting 2|a+pi d|/ell at k=0 rather than the finite low-energy gap 2m. Requiring this particular finite continuum doublet splitting selects d=0; common integer energy shifts still need a vacuum/phase convention. Thus one physically motivated low-energy branch selection is possible, but exact all-momentum finite range and general autonomous energy uniqueness remain false.

The Bessel result is not a derivation of observed particle masses or a claim that the Compton scale is fundamental to all clock mechanisms.

## 6. Replay and verification

Run `python clock_locality.py` with NumPy and SciPy; it writes the JSON beside the script. The replay compares positive integral coefficients against independent FFTs on 65,536 momentum samples per mixing angle, all seven branch differences -3..+3, and four fractional times. It verifies trigonometric Fourier support for integer ticks 1..8, checks the exact velocity/proper-time identity, evaluates rescaled Laplace ratios through distance 2,048, tests operator errors for principal Fourier truncations through range512, checks exact local q-root dilations for q=2..9, and verifies the continuum Bessel envelope in nine independent mass/separation controls. Numeric comparisons are floating point; the all-distance/all-branch theorems are analytic.

## 7. Boundaries and why it matters

- The translation-invariant, two-component, one-particle model and mixing angle are supplied; no interacting 3D matter, QED, gravity or cosmological time arrow is derived.
- The rigorous all-branch statements concern periodic continuous Hermitian logarithms on the stipulated two-channel symbol. Extra degrees of freedom, time-dependent/interacting drives, nontranslation-invariant systems and noncontinuous logs are outside the theorem.
- The unitary has exact microscopic finite-range exchange, a local operational clock observable, and exact integer-time unitarity; these do not entail a strictly local static energy generator. A gauge/gravity energy derivation from exchange counts must confront this distinction rather than identify the principal logarithm with the local exchange rule.
- The striking constructive constraint is that in this model relativistic clock rate, limiting propagation speed, and the spatial range of an exact autonomous interpolation are related quantitatively, not by matching counts. The next challenge is to obtain the same property from a supplied-free exchange architecture, or find a different architecture that avoids the tradeoff without replacing discrete-tick strict causality by approximate locality.
