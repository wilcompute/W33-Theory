# Parity, mass and two intersecting defects

## A closed update and its scope

Use the previous [four-channel operator](../clock_alternatives_20270101/README.md). The sign vectors X are (+++),(+--),(-+-),(--+). Let D_i be diagonal with column i of X. Write C(v)=sum v_i E_i with E_i=∂C/∂v_i the Hermitian quaternion matrices of gap.py. Real unit v gives a hollow unitary. A transition retains one sign, with matching probabilities v_i². The shift S has Fourier symbol diag exp(−i Xk).

Store the permutation of the blank and four tiles. At each tick mix the outgoing tile label using C(b) on even permutations and C(a) on odd ones. Swap the blank with the selected tile, preserving the outgoing label, and translate the additive contrast counters by its X row. This is a single time-independent unitary. Each swap flips permutation parity. Uniform coherent states on the two parity classes form an invariant record sector. Starting in its even half, the exact two-step walk there is

    W = S C(a) S C(b).

Equivalently use just the parity quotient of the register from the outset. A localized permutation is not a uniform parity state. Its squared overlap with the uniform state on the same parity is 1/60. Results for this sector do not automatically describe arbitrary records. The dependence on parity, choice of the two coins, and any spatial profile are hypotheses. A scalar phase multiplying one entire coin merely shifts a quasiphase. A change of its matching amplitudes does more.

## Exact mass shell

gap.py checks all nine bilinear basis coefficients as Laurent identities. For unit a,b,

    (W+W†)/2 = [sum_i a_i b_i cos(2k_i)] I.
    sin² ω = ||a−b||²/4 + sum_i a_i b_i sin² k_i.

Here the eigenvalues are exp(±2iω), each twice away from coincidence by the real trace. For positive a,b the rest half-gap per exchange is m=arccos(a·b)/2. For p_i=a_i², q_i=b_i² this gives an operational information identity

    2 sin² m = 1 − sum_i sqrt(p_i q_i).

The right side is squared Hellinger distance under the convention H²=||sqrt(p)−sqrt(q)||²/2. For nearby interior probabilities q=p+dp the leading m² is sum_i dp_i²/p_i divided by 16. Opposite signs or arbitrary link phases would invalidate the probability-only formula. Isotropy at nonzero m requires equal products a_i b_i. For example (1,2,4) and (4,2,1), each divided by sqrt(21), give sin² m=3/14 and spatial weights 4/21. These are example inputs. No particle masses or preferred exchange asymmetry have been predicted. Compare [split-step walks](https://arxiv.org/abs/1509.08851).

## Two mass directions and a unit charge

Let n=(1,1,1)/sqrt(3), u perpendicular to n, a=(n−u)/sqrt(1+u²), b=(n+u)/sqrt(1+u²). At the origin of (k,u) examine H=i(W−W†)/4. Its linearization is

    H = sum_i (k_i/sqrt(3)) G_i C(n) + i C(n) C(u) + O(radius²),
    G_i = D_i E_i.

In the ordered tangent frame in yang.py, the five Hermitian coefficients in the rescaled coordinates anticommute, square to one and multiply to +I. H² is scalar by the exact shell. On a sufficiently small surrounding four-sphere, scaling toward zero therefore deforms the positive projector continuously to P=(I+unit(z)·Γ)/2. With orientation and charge convention integral tr[P(dP)^4]/(8π²), the Clifford trace gives 3 times the unit sphere volume form and charge +1. The complementary projector has charge −1. This is the local Yang monopole mechanism. See [Sugawa et al.](https://arxiv.org/abs/1610.06228).

yang.py differentiates the finite-step projector on tangent frames, not the linear approximation. On each of three spheres, two scrambled 4096-point estimates are within 0.0002 of unity. The larger spheres can be shrunk without crossing another singularity because all coin components stay positive and |k_i|<π/2 there. Shifting all three momenta by π/2 multiplies S by i and W by −1. H flips sign, and the opposite charge occurs at the other quasiphase. A local charge alone does not imply a globally unpaired chiral particle. The two extra coordinates are parameters, not extra spatial dimensions.

## An exact bound state with arbitrary profile

Write B=(E_y+E_z)/sqrt(2), T=(E_y−E_z)/sqrt(2) and

    C(t) = [2t E_x + (1−t²) B]/(1+t²).

Here t is a positive coin parameter. On one x parity sublattice let the first coin be C(r_j) at x=2j and the second C(t) at odd sites. Set transverse momentum to zero. Choose E_x eigenvectors e_σ in the X_x=+1 sector, σ=±1. Put f_σ=B e_σ in the negative sector. Then

    u_(j+1) = (r_j/t) u_j,
    ψ_(2j) = u_j e_σ − σ t u_(j+1) f_σ

solves Wψ=ψ exactly. The first coin outputs σ t u_(j+1)e_σ + u_j f_σ. After the shift both components at 2j+1 share u_(j+1). The second coin maps them back to the required translated amplitudes. Normalization requires sum |u_j|² finite, for example ratios bounded above one on the left and below one on the right. The asymptotic amplitude decay length in single-site units is 2/|log(r/t)| for a constant tail. This derives the depth from a chosen profile without a mass fit. It does not select that profile.

wall.py uses t=1/3, ratios 9/4 and 3/7. At N=60 the residual is below 1e−14 in the full four-port shift. proof.py performs the symbolic calculation for arbitrary t and normalizable profiles. It projects the two transverse momentum derivatives and the infinitesimal first-coin rotation C(r) cos δ + T sin δ. In half-phase units their two-state matrices are traceless and have trace Gram matrix

    diag(s²/2,s²/2,1/4),    s=(1−t²)/(1+t²).

All profile dependence cancels because the sums of |u_j|² and |u_(j+1)|² agree. The oriented triple product is −s²/4. These are projected responses. Interpreting them as isolated dispersing bands requires spectral isolation. At the equal-weight second coin, s²=2/3, so both tangential speeds are exactly 1/sqrt(3).

## Crossed walls and an independent current bound

line.py switches δ from −0.24 to +0.24 across y and uses the equal-weight second coin. A periodic L by L array of even-even starting sites has four intersections. We diagonalize 2I−W−W† at k_z=0 and localize the four lowest states with projected cosines of position. Reported singular values are distances to +1, not their squares. From L=16 to 48 the fourth falls from about 0.00796 to 0.0000333 while the fifth stays above 0.24. At L=48 the projected local currents are approximately (−,+,+,−) times 0.577350269. Reversing δ reverses them all. The total is zero. These are local currents in a nearly degenerate subspace, not a proof of exact zero modes or global spectral flow. Compare [Teo and Kane on defects](https://arxiv.org/abs/1006.0690).

A useful control emerged from this simulation. In the intermediate state just before the constant coin, the mean displacement per tick over a pair of steps is the expectation of

    V_i = (D_i + C(a) D_i C(a))/2 = a_i G_i C(a).

The first shift commutes with D_i. The second contributes the conjugated term. Thus for any state, (sum q_i V_i)²=(sum a_i² q_i²) I. This is an exact two-tick current bound even with an arbitrary first coin. It concerns the additive tile contrasts and expected velocity, not the extreme support of an amplitude. The intersection modes approach the bound from below. speed.py verifies the polynomial identity. In the complete register version the second swap controlled by tile leaves each D_i unchanged as well.
