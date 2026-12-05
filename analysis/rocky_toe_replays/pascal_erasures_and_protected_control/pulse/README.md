# Finite-pulse logical phase on the eight-block Pascal control

This is a time-dependent test of the **supplied** eight-site flips in
[pinned eight-block replay](https://github.com/wilcompute/W33-Theory/blob/32be738cb19209b051b0f80f57d3240a268c17b7/analysis/rocky_toe_replays/pascal_port_scaling_and_control/finite/eight_blocks.py).
No dynamical derivation of the block drives, environment, fault tolerance or infinite-size limit is assumed.

Replay with `OPENBLAS_NUM_THREADS=2 python replay.py PATH`, where PATH contains
the `orbit_activation.py` and `min_weights.txt` from
`analysis/rocky_toe_replays/two_port_pascal_interface`. Optional `spec` after PATH runs the square-control table alone. Uses NumPy and SciPy. Times are in $1/\Delta$, amplitudes in $\Delta$.

The interaction phase tested is the relative return phase of charge 1
to charge 0, targeting `-2*pi/3`. Charge 2 has the same amplitude as
charge 1 by simultaneous inversion of all ternary coordinates. The
initial inputs for each charge are the zero-syndrome basis states,
so peak leakage is worst-case across all logical superpositions,
and the returned logical map is diagonal in charge. Its amplitudes
need not have exactly unit modulus.

For up/down ramps we use $3s^2-2s^3$ with equal lengths $R$, and
solve for a nonnegative plateau duration at each trial. In the quotient
with 2187 states per charge, let $J$ implement coordinate inversion.
$H(t)^T=J H(t)J$; reversing the ramp changes the product order and
therefore $U_\mathrm{down}=J U_\mathrm{up}^T J$. The return amplitude
is a bilinear form in the up-ramped state, with the constant hold
computed from the full eigendecomposition. Independently integrating
the ramp down checks the resulting complex amplitude. The search is a
finite grid over ramp lengths and heights, not a global optimal-control
claim.

At height 1.425 and ramp 6, total time is 44.8197297, peak leakage
is below 0.35 with the numerical interpolation margin, and terminal
leakage is 0.00177647. At height 1.4 and ramp 6, total time is
52.8135073 and terminal leakage is 0.000120085. At the same height and ramp 4, total time is 49.4382539
and terminal leakage is 0.00481554. At height 1.4 a square pulse
violates a 35% transient budget within time 0.55 (sampled leakage
0.641425). One slower square-control benchmark at height 0.8 has
all-time leakage at most $4l(1-l)\approx0.299245$, where $l$ is
the larger eigenvector leakage of the two charges, by spectral
decomposition of the return amplitude. Its ground-energy phase time
is 12959.6553; this is not an exact square-pulse gate given the
oscillating excited components. For a phase reached by this square
control, the correction to the ground-energy phase is at most
$2\arcsin(l/(1-l))$ before taking the phase modulo $2\pi$.
This comparison does not exclude better square controls at other heights.

For pulse peak sampling, each piece uses spacing at most $1/128$.
The analytic interpolation margin is $M/(8\cdot128^2)$, where
$M=32h^2+12h/R+2(48h+\sqrt{720}h^2)$.
Indeed $H_0|0\rangle=0$ and the norms of $V|0\rangle$,
$H_0V|0\rangle$, and $V^2|0\rangle$ in both sectors are 4, 48,
and $\sqrt{720}$. Apply the second derivative estimate to
the survival probability, with $\max|h'|=1.5h/R$.
The margin accounts for between-sample behavior, not floating-point
ODE/eigensolver errors; the results are not interval-certified.

## A nonadiabatic lower bound for any real pulse

Re-expand the model on the unfurled eight-clock $3^8$ basis. The
three Fourier return amplitudes $A_k$ are character sums of the three
amplitudes from $0^8$ to $s^8$, $s=0,1,2$. Those for $s=1,2$
are equal by inversion. Thus $|A_1-A_0|=3|\langle 1^8|U|0^8\rangle|$.
In the interaction-picture Dyson series the diagonal penalties give
phases of modulus one. Discard them and bound term by term by the
walk with nonnegative weights on the product of eight triangles.
The integrated drive $a=\int |h(t)|dt$ then gives

$$
 |A_1-A_0|\le3[(e^{2a}-e^{-a})/3]^8.
$$

The estimate allows drive sign changes and does not assume adiabaticity
or small instantaneous $h$. If the return phase separation is
$2\pi/3$ with final leakage at most $l$ in both charges, then
$|A_1-A_0|\ge\sqrt{3(1-l)}$. In particular $a\ge0.6038619472$
for $l\le0.01$. This is an area lower bound, not tight for
the optimized waveform or a bound specific to ramps. The order-eight
small-area onset follows from needing to reach the all-shifted register.
