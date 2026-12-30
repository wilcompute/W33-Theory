# Outside-box: entropy is not yet a primordial-spectrum law; finite-birth vacuum ambiguity

## Context
Read Pass13153_DANCE, Pass13154_LETGO and the complete Pass13154 density integrator, plus Pass13154 spiral implementation. The density integrator supplies a canonical scalar quadratic action and initializes the curvature variable in its instantaneous vacuum at a fixed physical length. It finds the leading scalar amplitude 2/(dS/dN), tensor amplitude 16/S. These are useful conditional slow-roll comparators, not yet predictions from record growth. Searches for "k-inflation" and "quiet" + "Hankel" returned zero and two ledger matches respectively; this packet targets the hidden assumptions directly.

## Exact covariant background degeneracy
Use Einstein gravity with reduced Planck mass M and a scalar with X=-(partial phi)^2/2. Let epsilon=-d ln H/dN>0 and phi'=sqrt(2 epsilon) M (N=ln a). Reconstruct X0(phi)=epsilon M^2 H^2, V(phi)=(3-epsilon) M^2 H^2. Along the background, the canonical P=X-V has rho=3M^2 H^2, rho+p=2 epsilon M^2 H^2. Now define
    P(X,phi)=X-V(phi)+A(phi)(X-X0(phi))^2+B(phi)(X-X0(phi))^3,
    A=(c_s^{-2}-1)/(4 X0).
These extra terms and their first derivatives vanish on X=X0. The total derivative of P_X also agrees along the trajectory (the partial derivative of P_X with respect to phi cancels P_XX times X0'). The complete same background solves the same scalar equation and Einstein equations. At the background, P_X=1, P_XX=2A, P_XXX=6B. Thus c_s^2=P_X/(P_X+2X0 P_XX) is arbitrary in (0,1], with positive kinetic and gradient coefficients. Tensor perturbations are unchanged. The cubic scalar interaction remains freely variable even after the scalar two-point function is fixed: the standard lambda=X^2 P_XX+(2/3)X^3 P_XXX equals 2A X0^2+4B X0^3. This is a covariant local counterexample, not merely changing the perturbation equation. Scope: linear stability on the trajectory, not global stability or UV completion for arbitrary B.

## Exact power-law comparator
For constant 0<epsilon<1 and constant c_s, let nu=(3-epsilon)/(2(1-epsilon)), C(epsilon)=[2^(nu-3/2) Gamma(nu)/Gamma(3/2)]^2 (1-epsilon)^(2nu-1). The Bunch-Davies scalar mode is v=sqrt(-pi eta)/2 H_nu^(1)(-c_s k eta), z=a sqrt(2epsilon) M/c_s, R=v/z. The exact late-time spectra are
    P_R = C H_s^2/(8 pi^2 M^2 epsilon c_s) = 2 C/(c_s S'_s),
    P_T = 2 C H_t^2/(pi^2 M^2) = 16 C/S_t,
where S=8 pi^2 M^2/H^2 and s,t mark sound and tensor crossings c_s k=a_s H_s, k=a_t H_t. Hence S'=2epsilon S and
    r = 16epsilon c_s^((1+epsilon)/(1-epsilon)),
    n_s-1=n_t=-2epsilon/(1-epsilon).
For identical S(N), both scalar amplitude and ratio can differ. With tilt .965 and illustrative r<.036 (same inputs as Pass13154), constant epsilon=.017199 yields canonical r=.275184; a constant c_s<=.140136 is necessary to reach the supplied limit. This example is not an observational fit or claim about current constraints. Arbitrary evolving S can instead have varying epsilon; constant epsilon was chosen for analytic control. The finite-time Hankel evaluation in 16 cases agrees with the asymptote to relative 9.95e-11 at x=1e-5.

## A second independent ambiguity: what does a quiet birth mean?
For the same background and sound speed, put x=-c_s k eta, b=1/(1-epsilon), rescale canonical mode to dimensionless h=sqrt(pi x)/2 H_nu^(1)(x) (Wronskian -i against its conjugate). At a finite x_0>sqrt(nu^2-1/4), the original curvature action has instantaneous ground data
    v0=1/sqrt(2), v_x=(i-b/x0)v0 .
The equivalent Mukhanov-Sasaki action after time-dependent rescaling and integration by parts instead has instantaneous ground
    v0=1/sqrt(2 omega), v_x=i omega v0, omega=sqrt(1-(nu^2-1/4)/x0^2).
These are two *distinct physical states*, not the same state merely expressed in two coordinates. Both evolve under identical second-order equation. Expanding v=alpha h+beta h* gives late power ratio |alpha-beta|^2 and |alpha|^2-|beta|^2=1. From the large-x Hankel expansion,
    |beta_curvature|=b/(2x0)+O(x0^-2),
    |beta_MS|=(nu^2-1/4)/(4x0^3)+O(x0^-4).
For epsilon=.017199, at x0=100: beta=0.0050875067 versus 5.1326337e-7; power ratios 1.00917265 versus .99999908. At x0=1000: beta=.0005087500 versus 5.1320200e-10. The latter is a million-fold smaller. Wronskian residual <1e-15 across all 72 prescribed finite-birth states. This reproduces the standard distinction between first-order and third-order cutoff oscillations in a concrete Life comparator. The apparent precision of a fixed physical grain does not remove this ambiguity.

A time-dependent total derivative d(f(eta)v^2/2)/deta in the canonical action leaves the mode equation unchanged. Its Hamiltonian is [ (p-fv)^2+(omega_phys^2-f')v^2 ]/2. At the birth slice choose f=0 and f' to make the instantaneous frequency any positive value. The instantaneous-energy minimization then creates a different squeezed state even though the full field dynamics is unchanged. E.g. dimensionless frequency .8 yields |beta|~.111803 at x0=1000, not suppressed by x0. This is deliberately a different canonically defined ground-state rule; no claim of a physically acceptable UV state with nondecaying beta. In a genuine native model the physical Hamiltonian, stress response, or covariant state-selection rule must be specified, not minimized in an arbitrary time-dependent canonical frame.

## Relevance and next experiment
The Law must independently derive the scalar kinetic susceptibility (equivalently c_s), the state selector, and cubic interaction, not just entropy growth and a tensor wave speed. Candidate records/quiet-birth rules can now be tested against three independent diagnostics: sound propagation, finite-birth covariance (the same selected state must survive canonical frame changes), and cubic response. Distinguishing these is a more demanding and more predictive route than fitting the growth of S to scalar amplitudes. The cosmological divergence is a direct counterpart of the same-update energy ambiguity found in earlier Life work.

Primary references: Garriga & Mukhanov, Perturbations in k-inflation, Phys Lett B 458 (1999), https://arxiv.org/abs/hep-th/9904176 ; Niemeyer, Parentani & Campo, Minimal modifications of the primordial power spectrum from an adiabatic short distance cutoff, Phys Rev D 66 (2002), https://arxiv.org/abs/hep-th/0206149 . The underlying cosmological formulae are established; the exact test and reconstruction are project-specific controls on the Life hypothesis.

Replay: python extra.py. Uses NumPy, SciPy and SymPy, emits complete JSON certificate to stdout. No physical TOE or inflation model is derived.
