# Five shears and nine cone parameters from four labels

The parallel Life 0.193 [Clifford comparison](../icosian_clock_20270101/bridge/bridge.md) rules out an SO(3)-equivariant linear identification of three velocities plus two spin scalars with a spin-two quintet. Consider a different object. A triple of traceless two-by-two Hermitian velocity operators gives a symmetric trace pairing. Its traceless symmetric part transforms as a spin-two field under rotations of the spatial indices. The input has more structure than a single velocity vector. A fixed set of four labels has only a finite permutation symmetry.

## Forward map and exact shape inverse

Let s_i be the balanced partition rows from the [count construction](README.md). Start with any isometry V from two complex amplitudes into four. The effects E_i are outer products of its rows. Define H_j=sum_i s_ij E_i and write H_j=b_j I + A_ja sigma_a. The squared cone form is

    (omega − b.k)^2 = k^T G k,     G=A A^T.

Positive rank-one E_i imply

    4 E_i = (1+s_i.b) I + (s_i A).sigma,
    tr G = 1 + |b|^2,        G_yz=b_x+b_y b_z (cyclically).

The second line follows by equating determinants to zero and resolving functions on four labels in the constant and balanced basis. A single reflection therefore locks off-diagonal shear to drift. Imposing zero drift prematurely removes those shear components.

The converse is constructive. For any positive definite B take L L^T=B. Put r_i=|s_i L| and c=4/sum r_i. Set A=c L and b=sum_i c r_i s_i/4. Then 1+s_i.b=c r_i. Each effect is positive rank one and they sum to I, so its nonzero eigenpair furnishes a row of V. Consequently G=c^2 B. The forward map requires no target geometry. The inverse demonstrates capacity to encode a geometry if supplied.

From the reflection C=2VV*−I recover t_i=(1+C_ii)/2 and the entrywise squared moduli of P=(I+C)/2. Then b=s^T t/2 and G=(s^T |P|^2 s−2 b b^T)/2. Outside the zero-diagonal model this decoder needs diagonal reflection signs as well as transition intensities. It cannot infer arbitrary phases.

## Two primitive ticks remove drift

Use the spin-reversed frame W=conjugate(V) i sigma_y. Its effects have the same scalar and opposite Pauli parts. Extend the isometry from V to W to a unitary R on four amplitudes. Shift according to the four contrasts in the first tick and their negatives in the second. In Fourier variables one period is

    R* D(k)* R D(k) C,      D_ii=exp(−i s_i.k).

At k=0 the positive band is V. Its generator per primitive tick is half the difference of the compressed velocities. The drift cancels and A survives. This circuit uses an alternating orientation schedule and a signed contrast register. Total update count always advances. It is an extension of the original forward walk. The endpoint is no longer determined just by the four unsigned counts. The code checks 96 anisotropic targets against finite eigenphases. Around isotropy the normalized shape derivative maps each traceless perturbation to itself divided by three. All 511 nonzero staggered momenta on the parallel eight-cubed grid admit two independent TT projections of these perturbations. These are available perturbations, without a demonstrated autonomous spin-two equation.

## Eight ticks give a locally complete map of cones

The balanced pair fixes the overall speed as a function of shape. To relax this use two independent shape matrices B_plus=I+H+K, B_minus=I+H−K. H is traceless symmetric (five parameters) and K is symmetric with zero diagonal (three). Use the positive frame of the first and spin-reversed frame of the second. Repeat this pair four times with the internal spin rotated through angle theta about each of the four normalized contrast rows. A sitewise unitary frame change precedes and follows each shift. One reflection at period entry distinguishes the two low modes. This is a finite local circuit with a supplied eight-phase controller.

Averaging the four spin rotations yields f I with f=(1+2 cos theta)/3 by the first two tetrahedral moments. At the origin and theta=pi/3, G=4I/27. To first order:

* Drift is (K_yz,K_zx,K_xy)/3 by the determinant constraints.
* The traceless metric variation is (4/27) H because the common Cholesky perturbation survives and the difference cancels.
* The remaining variation is (2 f f'/3) I times the angle perturbation. The derivative is nonzero.

These three independent blocks prove local rank nine by the inverse function theorem. This counts the entries of a Lorentzian inverse metric up to a common conformal factor on the timelike-count chart. It does not assert global coverage or determine the conformal factor. The numerical Jacobian has smallest singular value .148148. Forty finite-wave checks had maximum speed error below 1e-6. This is a kinematic encoding. The original ternary reflection selects only the symmetric point. No microscopic potential for these additional controls or nonlinear field equations has been inferred.
