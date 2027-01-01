# A localized blank, an odd-power hierarchy and a charge-five crossing

Follow-up to [moving_blank](../moving_blank_20270101/README.md), after checking master through 0245cfbc0 (Life 0.208). [geometry.md](geometry.md) independently addresses the finite-rate quantum cover problem left open by the parallel assembly calculation. Run python -B verify.py in this directory with NumPy, SciPy and SymPy. The scripts run in a temporary copy. Stored results are checked against new computations.

## What preparation actually selects

The previous gap and wall results used a state coherent over all even permutations of four tiles and a blank. Here start in a single known permutation. Restricting to two ticks returns to the same parity, giving 60 registers times 4 outgoing labels. The step on registers is left multiplication by t_j t_i, where t_i swaps the blank and tile i. It respects the regular A5 decomposition, also for position-dependent coins independent of the remaining record within each parity.

With S=diag(exp(−i Xk)), X the four sign triples, the Fourier block is

    Wρ = S Aρ(a) S Bρ(b),
    Aρ(a)_ji = C(a)_ji ρ(t_j t_i),   Bρ(b) = C(b) tensor I.

Here C is the earlier hollow Hermitian quaternion reflection, linear in its real argument. The dimensions are 1,3,3,4,5 and the multiplicities are those same dimensions. sectors.py constructs the triplets using the two signed clock spaces and the quintet by removing the constant vector from the six-clock permutation action. localized.py verifies the multiplication table and character orthogonality, then compares all singular values of W−I and the full four-port return matrices after 1,2,3,5,9 pairs of ticks against explicit 240-dimensional evolution. For identity register to identity, the exact return matrix is sum dρ Tr_record(Wρ^r)/60 by regular Fourier inversion. The initial norm in each isotypic sector is dρ²/60. It is not the weight of a single low-energy band.

A second construction is directly measurable in the model. Sum the translations by all 20 three-cycles. Twelve need two distinct blank swaps, eight need four. This central operator commutes with the two-tick evolution. filter.py computes its rational spectral projectors on the 60 records.

| Sector | Eigenvalue | Local preparation probability |
|---|---:|---:|
| Original uniform sector | 20 | 1/60 |
| Both triplets | 0 | 3/10 |
| Four | 5 | 4/15 |
| Five | −4 | 5/12 |

A measurement of this extra operator can isolate the old sector probabilistically. The closed walk conserves these weights and cannot purify the localized state into it. This also identifies a failure of the common-speed interpretation: in the full localized model different sectors propagate differently.

## One perturbation, several parametrically different gaps

Put n=(1,1,1)/sqrt(3), u perpendicular to n, ε=|u|, a=(n−u)/sqrt(1+ε²), b=(n+u)/sqrt(1+ε²). At k=0 let σ denote a small singular value of W−I. For an eigenvalue exp(−2iω) this is 2|sin ω|. These are distances at the center of the band, not a claim of a global gap for every k.

| Irrep dimension | Leading σ | Multiplicity within one copy |
|---|---:|---:|
| 1 | 2ε | 4 |
| 4 | 4ε/3 | 4 |
| 4 | ε³ | 4 |
| 5 | ε⁵/16 | 4 |

The triplets remain separated from +1 at the expansion point. At ε=.1 the four distances in table order are .199007, .132610, .000982735 and .000000614203. No mass data entered. There is no assignment to actual particles, no selected value of ε and no physical mass scale. The opposite deviations and the symmetric center matter.

### Why the lower powers vanish

Use raw vectors v=(1,1,1) and w=x(1,−1,0)+y(1,1,−2), with u=w/sqrt(3). Remove i from A and B, calling the resulting real skew matrices A0,B0 at v. Write M=A0−B0 and L=−A_real(w)−B_real(w). Exactly at k=0,

    W−I = −(M+L) B_real(v+w)/(3+|w|²).

The last matrix divided by sqrt(3+|w|²) is orthogonal. Thus it suffices to analyze the real skew pencil M+L and divide singular values by sqrt(3+|w|²). Matrices use the permutation models of sizes 5 and 6. Project out the trivial summand. Let P project to the remaining zero space of M and G be its inverse on the image, zero on the kernel. The zero-energy Schur terms of degree j are

    S_j = P L (−G L)^(j−1) P.

The off-diagonal eliminating factors tend to identity. Consequently they change each leading singular value only by a relative o(1), including on branches with different orders.

For dimension four, P has rank eight. In cubic.py, q=x²+3y². S1 has four singular values sqrt(32q/9) and four zeros, S2 vanishes. Let a0=32q/9 and Z=a0 P+S1². Then Z/a0 projects to the remaining kernel. The identity Z S3 Z S3 Z=−(8q³/9)a0² Z gives the cubic coefficient there. Coupling back through the linear block first affects order five. These are homogeneous matrix polynomials of degree at most ten after clearing factors, verified at eleven distinct slopes over the rationals. Substituting ε²=2q/3 gives the stated results.

For dimension five, P has rank four. charge.py checks every coefficient of S1 through S4 is zero, and resolves S5 into two matrices proportional to the real and imaginary parts of (x+i sqrt(3)y)^5. This is a harmonic quintic, not merely a radial fifth power.

### Topological charge and physical velocity

Use the Hermitian branch H=i(W−W†)/4 near +1, with the spectral cluster selected near +1 before flattening, since other phases may map to zero. Kinetic matrices K_i are the projected derivatives −P {D_i,A0} B0 P /6. The leading mass operator is −i S5 B0/6. To see the factor, lift a kernel vector through the Schur graph so the complementary residual of M+L vanishes. Map the input back by the inverse of B_real(v+w)/sqrt(3+|w|²). This graph reduces to the kernel up to a constant orthogonal basis change, giving the stated leading W−I on the original kernel. Equivalently the low input is chosen so B_real(v+w) times it is the Schur lift of B0 times the original kernel vector. Orthogonal projection back changes the residual by higher order. Since W is normal and the other phases are separated, the true low spectral projection differs on this graph by O(ε⁵) when k=O(ε⁵); projecting the residual does not alter its leading kernel part.

In oriented orthonormal tangent coordinates u=ε(cos θ e1 + sin θ e2), e1=(1,−1,0)/sqrt(2), e2=(1,1,−2)/sqrt(6), this gives

    H_low = sum_i k_i Γ_i / sqrt(27)
            + ε⁵ [cos(5θ) Γ4 + sin(5θ) Γ5]/32
            + O(ε⁶+ε|k|+|k|²).

All five normalized matrices satisfy the Clifford identities and their ordered product has trace +4 on the kernel. This fixes the sign convention of [the unit-charge computation](../moving_blank_20270101/matter.md). Momentum and the two control coordinates form five parameters. The velocity is one third of the uniform sector's value. On a small surrounding surface scaled as (k,u)=(r⁵ k0,r u0) with |k0|²+|u0|²=1, the leading term is uniformly invertible and the error is o(r⁵). Homotopy to the leading symbol is therefore allowed. The normalized coefficient map wraps the last two directions five times with positive orientation. The positive rank-two branch has local second Chern number +5 per irrep copy, using integral tr[P(dP)^4]/(8π²). This is an invariant of the symmetry-resolved block. It is neither a count of observed families nor an isolated charge of the full 240-state spectrum. Compare [the Yang monopole experiment](https://arxiv.org/abs/1610.06228).

## Break the symmetry and count the crossings

Tilt the raw center to v=(1,1,h). Use w=(x+h y,−x+h y,−2y) so v·w=0. Write d=h²−1. On each coordinate axis the Pfaffian of the 24 by 24 skew pencil (including the constant clock line) equals 16 |w|⁴ f² where

    f_x = x⁴−6d x²−3d(h²+3)
    f_y = (h²−4)² y⁴−6d(h²+4)y²−3d(h²+3).

Each identity has degree at most twelve separately in h and the axis variable. split.py certifies the full polynomial on a 13 by 13 integer grid by fraction-free elimination. Away from the origin the extra trivial sector is invertible. Close to h=1 on the positive side these two quartics each yield two real nonzero roots, with distance proportional to d^(1/4). The center itself remains a crossing (the trivial Pfaffian contributes only a factor proportional to |w|², leaving a zero). For h=1.001 the five centers on the tested axes are (0,0), (±.401393,0), (0,±.234838). Each has four low states in the 20-dimensional quintet block. The whitened derivative tests give positive orientation at all five. These derivative checks are numerical. No exclusion of additional off-axis pairs is claimed. A generic tilt changes the leading gap at the center, demonstrating the need to protect the original symmetry.
