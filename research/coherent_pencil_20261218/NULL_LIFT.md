# An exact radiating wall sector and its limits

20 December 2026. Uses the [matched wall](MATCHED_WALL.md). See also [family flux tests](FAMILY_FLUX_TESTS.md). Run each Python script in this directory, redirecting stdout to the matching JSON. Requires SymPy, SciPy, NumPy and the previous pulse_window.json.

## Backreaction without scalar displacement

Take a minimally coupled Einstein–scalar wall solving its background equations with flat slices. Add a Maxwell term −f(φ)F²/4. In units with gravitational coupling one, set

    ds² = dy² + b(y)² ds₄²,      b=exp(A),     f(φ(y))=b²,
    ds₄² = −2 du dv + dx² + dz² + H du²,
    H = −(E(u)²+D(u)²)(x²+z²)/2,
    F = du ∧ (E(u) dx + D(u) dz).

The four-dimensional ingredient is a standard [Einstein–Maxwell plane wave](https://arxiv.org/abs/gr-qc/0009016). In the warped geometry the tangential Ricci tensor minus its background coefficient times the new metric is the four-dimensional Ricci tensor. The normal Ricci component is unchanged. The Maxwell stress is traceless for this field, with only T_uu=f b⁻²(E²+D²). Thus f=b² is precisely what removes dependence on y in this equation. Both Maxwell invariants on the slice vanish. The extra term in every scalar equation is proportional to f_,i F² and vanishes, and the scalar background volume derivative is unchanged.

[null_lift.py](null_lift.py) computes the full five-dimensional Christoffels and Ricci tensor with arbitrary b,E,D and checks all components and Maxwell divergences symbolically. The statement is local on b>0. Choose E and D as a cosine and sine of the same frequency to carry circular polarization. The same warped substitution works for source-free four-dimensional Einstein–Maxwell solutions with F²=0 because the normal stress and scalar source vanish. General superpositions need not satisfy this restriction.

This is exact classical backreaction within the stated action. The plane wave is transversely infinite, lacks a finite total energy, and supplies no mechanism for generating radiation. In particular F∧F=0 for this example. A generic collision can source the scalar. No quantum stability or regular asymptotic extension follows.

## Boundary sensitivity

[bulk_response.py](bulk_response.py) computes the Euclidean Green function at the center in the linear transverse gauge sector at g=9. For source-free a away from the center,

    (f² a_y)_y = p² f a,    v=−f² a_y/(p²a),    v_y=p²v²/f²−f.

Integrate atan(v) inward from y=L with either zero (Neumann) or π/2 (Dirichlet). The jump across a unit center source gives G=1/(2p²v(0)). Report G divided by the infinite-line zero pole 1/(p²∫f dy). These two finite boundary conditions probe regulator sensitivity. They do not exhaust ultraviolet completions.

| L | p | Neumann | Dirichlet |
|---:|---:|---:|---:|
| 1 | 0.01 | 1.04846 | 0.000836 |
| 3 | 0.01 | 1.000056 | 0.999894 |
| 3 | 0.1 | 1.003334 | 1.003334 |
| 3 | 1 | 1.190456 | 1.190456 |
| 3 | 5 | 3.016005 | 3.016005 |

At L=3 only 1.62×10⁻⁵ of zero-mode norm lies outside the cut, yet proper energy density of the constant-profile wave scales as f b⁻⁴=1/f and is already 27,652 times the central value there in corresponding orthonormal frames. The center response can converge at fixed momentum while the tail becomes strongly coupled in an interacting gauge theory. A finite Dirichlet box loses the exact zero pole as p→0. The limits require care. This calculation does not solve the interacting bulk problem.

## The quaternionic path

Write the S⁷ spinor as (√t q,√(1−t)) with unit quaternion q on spatial S³. The imaginary quaternionic connection is t q⁻¹dq. Its Abelian projected helicity in the earlier convention is t². The non-Abelian Chern–Simons coordinate is 3t²−2t³ with orientation chosen for unit change. The endpoints are gauge equivalent under a large gauge transformation. Their Chern–Simons labels differ by an integer.

[hopf_barrier.py](hopf_barrier.py) uses generators −iσ_a and the unit round S³. With coupling g_YM and sphere radius R the magnetic energy along this path is

    48π² t²(1−t)² / (g_YM² R).

The midpoint costs 3π²/(g_YM² R). In dimensionless Euclidean time τ the path t=(1+tanh τ)/2 solves t′=2t(1−t). Matrix components obey E=−B in the script convention. Direct integration yields 78.9568352087/g_YM² = 8π²/g_YM². This reproduces the familiar [cylinder instanton and sphaleron](https://arxiv.org/abs/hep-th/9504117) on the explicit unwinding path. It provides a finite barrier at fixed radius if a Yang–Mills term is present. It gives no absolute Abelian protection, and the energy scale falls as the radius increases. The Berry connection has not been identified with hypercharge.

## A cost missing from the earlier pulse calculation

For a canonical angular field with kinetic coefficient f_a² and a tanh step of N turns over inverse width m, peak angular speed is πNm, using scale factor one at the peak. If H=m there, kinetic energy alone requires f_a≤√6 M_P/(πN). At m=10⁹ GeV the prior calculation requires N≈2081, giving f_a≤9.12×10¹⁴ GeV. Peak kinetic energy equal to the computed outgoing radiation energy would correspond to f_a≈1.07×10¹⁴ GeV. This second number is an energy comparison only. The initial_kinetic_equivalent_GeV field uses peak speed, not the asymptotic velocity of the step. Neither comparison evolves the rolling field or the plasma. The instanton action cannot simply be counted as 2081 turns of a physical axion.
