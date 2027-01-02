# Supplement: sharp finite-range projected lapse defect

This quantifies the main gravity packet's exact finite-support positive-lapse obstruction. The native optical-free body lapse, after projecting onto l=x₂−x₃, is the kernel b=(-1/2,5/2,-1/2); axial positivity forces the normalized projected common smearing W to be nonnegative. Any Hessian-null finite gauge correction telescopes out of these projections. Let W be supported on [-R,R], nonnegative and sum one. Define M_-=sum_l max(0,−(b*W)_l), the total negative body-lapse weight.

Let θ=arcosh(5/2). The strictly positive harmonic function u_l=cosh(l θ) satisfies b*u=0. Thus

    0 = Σ_l u_l (b*W)_l,
    Σ_l (b*W)_l = 3/2.

Since the convolved support is [-R−1,R+1], u_min=1 and u_max=cosh((R+1)θ), whence

    0 ≥ (3/2 + M_-) − cosh((R+1)θ) M_-,

giving the exact lower bound

    M_- ≥ (3/2)/(cosh((R+1)θ)−1).

The positivity violation therefore decreases exponentially in projected range, but cannot vanish at any finite range. This bound is SHARP for the projected 1D problem: take the Dirichlet Green function of the tridiagonal screened operator with diagonal 5 and off-diagonals −1, source at zero and exterior zeros at ±(R+1), and normalize its sum. Its convolved b*W is positive only at zero and negative only at the two outer endpoints, attaining the harmonic-weight inequality. This is an exact integer/rational statement; the first five minima are 1, 1/7, 1/36, 1/175, 1/841. The denominator recurrence is d_(n+2)=5d_(n+1)−d_n+2; the decay exponent is log[(5+sqrt(21))/2]. This comes from the signed native projected kernel, not an identification with an observed fundamental constant or the 21-edge toroidal geometry.

The sharpness applies to this projected problem, not simultaneous positivity of every original 3D edge weight. A genuine finite 3D smoothing must at least pay this projected defect.

A complementary approximate construction truncates the main packet's positive smooth kernel w(x)=q^{|x|_1} to the cube [-R,R]^3. Let the omitted normalized weight be τ=1−(1−2q^(R+1)/(1+q))³. Since the untruncated body convolution is strictly positive, clipping the negative body coefficients of the truncated convolution and renormalizing alters that single edge row by L1 norm exactly 2 M_- ≤9τ. The Fourier error is bounded by that L1 norm. Clipping modifies the original scalar row: no exact finite-range positive lapse repair is being asserted. The proof gives a controllable exponential approximation and a sharp projected lower bound rather than a free local replacement.

Replay lapse_defect.py, checking 17 exact rational optima, eight independently solved linear programs, and 12 finite cube truncations. See the main gravity README for the strict no-go and nonlinear Regge stationarity. All computations concern the supplied optical-free scalar row and edge quadrature, not complete Einstein dynamics.
