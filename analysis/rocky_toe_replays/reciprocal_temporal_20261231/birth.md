# Gapless three-dimensional quiet birth: volume-uniform polynomial patch theorem

Baseline 00f0ee0 (Life v0.85 local quiet-birth transport), with parallel Pass13156 reserved in fe1b69f (message-retaining endings and smooth-wave-deaf births). Previous work proved an exponential finite-patch preparation certificate when the oscillator stiffness has a uniform positive gap, but left the massless case open. Here the *same* local canonical operation admits a uniform algebraic preparation/energy bound in a three-dimensional massless cubic harmonic comparison model, without a positive spectral-gap assumption in the thermodynamic limit. This is a conditional harmonic theorem, not nonlinear gravity.

## Setup and statement

Take any increasing finite Dirichlet box Lambda in Z^3 containing the origin. The old stiffness is the principal matrix of the lattice Laplacian L=6I-adjacency: missing neighbors are held at zero (diagonal stays six). The smallest eigenvalue tends to zero as the boxes grow. Append an independent oscillator of frequency omega>0 and let K0=diag(L_Lambda,omega^2). The local new spring of strength kappa>0 makes K1=K0+kappa uu^T, u=e_0-e_new. Let K_i,R be the principal matrices on the old sites inside the Manhattan ball of radius R about 0 plus the new oscillator. We allow the ball to be intersected with Lambda; it remains a local Dirichlet subproblem. Put alpha=1/4. The exact globally quiet canonical matrix is A=K1^(-alpha)K0^alpha. Apply instead the finite-patch map A_R=K1,R^(-alpha)K0,R^alpha, embedded with identity outside the patch. Transform momenta by A_R^(-T). This is an exactly invertible symplectic map using only local stiffness entries. The inverse is obtained by exchanging K0 and K1.

**Theorem.** For each 0<gamma<1/4 there is a finite constant C_gamma, depending on gamma,kappa,omega but not R or Lambda, such that for all R>=1,

||C_R-I||_1 <= C_gamma R^(-2 gamma),   C_R=K1^alpha A_R K0^(-alpha),

where ||.||_1 is the nuclear matrix norm. Consequently the squared overlap F of the output with the exact full new vacuum and its excitation energy obey

-ln F=O(R^(-4 gamma)),   E_ex=O(R^(-4 gamma))

uniformly in the total size of the world. Equivalently any exponent strictly below one is proved for the squared-fidelity and excess-energy decay. Constants are existence bounds, not optimized numerical certificates. This allows arbitrarily accurate quiet birth at finite patch radius for any box size, even while its smallest mode frequency tends to zero. It is not a uniform result about periodic boxes with an exact zero mode or interacting massless gauge/gravity sectors.

## Proof

All constants below are independent of Lambda,R, and t,s>0; they may depend on fixed parameters and exponents. Write J_R for zero extension of vectors in the patch. Define lower-dimensional block operators K0,R likewise; old components have killed walk semigroups while the new component is identical in the two matrices. The two endpoint matrices all have a common finite upper spectral bound b=max(12,omega^2)+2kappa.

### 1. Anchored heat-kernel and exit estimates

The full continuous-time lattice heat kernel p_s(x) is the law of independent rate-one jumps in the positive/negative coordinate directions. Its Fourier integral with symbol lambda(k)=2 sum_j(1-cos k_j) gives sup_x p_s(x)<=C (1+s)^(-3/2), by lambda(k)>=c |k|^2 on [-pi,pi]^3. Positivity and mass one give ||p_s||_r<= C (1+s)^(-3(1-1/r)/2) for every r>=1. Killed kernels in Lambda and the patch are dominated by p_s. Their difference from the same start 0 is nonnegative and has total mass at most the probability of exiting the radius-R ball by s, which is bounded by C min(1,s/R^2). This follows from the L2 martingale maximal inequality (each coordinate of the walk has variance 2s); exit implies one coordinate reaches R/3. Existing killing at the outer boundary can only reduce the difference. Interpolating the mass difference and the pointwise heat bound, for r>=1,

||e^(-s L_Lambda)e_0-J_R e^(-s L_R)e_0||_r
 <= C (1+s)^(-3(1-1/r)/2) min(1,s/R^2)^(1/r).

In particular for gamma<=1/r this is at most C R^(-2 gamma) s^gamma (1+s)^(-3(1-1/r)/2). A stronger diagonal estimate follows by symmetry and the semigroup law: the return kernel at time s is the squared l2 norm of the time-s/2 anchored kernel. The diagonal difference of the two return kernels is bounded by twice the sup bound times their l1 difference at time s/2. Thus it is <=C (1+s)^(-3/2) min(1,s/R^2). These arguments use only elementary lattice heat and martingale estimates, not assuming a gap.

### 2. Resolvent estimates, including after the spring insertion

Let R_i(t)=(K_i+tI)^(-1) and R_i,R(t) its patch analogue. Choose p in (4/3,3/2), sufficiently close to 3/2 that beta=3(1-1/p)/2>gamma+1/4 (possible for all gamma<1/4). For t<=1 the heat estimates and Laplace integral for the resolvent give

||R0(t)u||_2, ||J_R R0,R(t)u||_2 <= C t^(-1/4),
||R0(t)u-J_R R0,R(t)u||_2 <= C R^(-2 gamma) t^(-1/4-gamma).

The identical newborn component cancels. The diagonal estimate integrated in s gives |u^T R0(t)u-u^T R0,R(t)u|<= C R^(-2 gamma) uniformly in t, since gamma<1/2 and integral s^gamma(1+s)^(-3/2) is finite. For t>=1 the resolvent norms are <=C/t, their difference <=C R^(-2 gamma)/t. Exact rank-one inversion gives v=R1(t)u=R0(t)u/(1+kappa u^TR0(t)u), and identically v_R=J_R R1,R(t)u. Denominators are at least one, so all these l2 bounds hold for v,v_R as well. In particular ||v-v_R||_2<= C R^(-2 gamma)t^(-1/4-gamma) at low t.

### 3. Fractional resolvents without a spectral gap

Let w=K0^alpha R0(t)u and w_R=J_R K0,R^alpha R0,R(t)u. Use the signed Laplace representation, valid for x>0,

x^alpha/(x+t)=integral_0^infty h_t(s) exp(-s x) ds,
h_t(s)=[s^(-alpha)-t integral_0^s (s-z)^(-alpha) exp(-tz) dz]/Gamma(1-alpha).

It follows from x^(alpha-1)(1-t/(x+t)). Its absolute kernel satisfies |h_t(s)|<=C s^(-alpha) min(1,1/(ts)). To verify this, set y=ts and express the bracket after factoring out s^(-alpha) as 1-integral_0^y (1-z/y)^(-alpha)exp(-z) dz. For y<=1 the integral is bounded by 1/(1-alpha). For y>=1 split at y/2: on z<=y/2 the excess over one is <=C z/y; the remaining integral is <=C y exp(-y/2), hence O(1/y). The exponential tail exp(-y) obeys the same bound.

Apply the heat estimates of step 1 inside this signed integral. For t<=1, splitting the s integral at 1 and 1/t gives ||w||_p,||w_R||_p<=C t^(alpha+beta-1), and

||w-w_R||_p <= C R^(-2 gamma) t^(alpha+beta-1-gamma).

Here alpha+beta<1 and gamma<alpha+beta ensure both tails are integrable. At t>=1 the corresponding bounds are C t^(alpha-1) and C R^(-2 gamma)t^(alpha-1) (the slightly stronger difference t^(alpha-1-gamma) follows by splitting at 1/t, using gamma<alpha). The new component is harmless, frequency omega fixed, and cancels in the difference.

The inverse quarter power K0^(-alpha) maps l^p to l^2 with norm independent of the box. Indeed take r with 1/r=3/2-1/p. Because p<3/2, 3(1-1/r)/2>alpha. The infinite-lattice convolution kernel for L^(-alpha) has finite l^r norm, bounded by

1/Gamma(alpha) integral_0^infty s^(alpha-1) ||p_s||_r ds < infinity.

It dominates the finite Dirichlet kernel entrywise, and ordinary Young convolution inequality yields the asserted l^p-to-l^2 bound. The detached oscillator adds just omega^(-2alpha). This is the key replacement for the previous diverging inverse-gap operator bound.

### 4. Normalized rank-one comparison and convergence

Use the prior exact identity

A-I= -kappa (sin(pi alpha)/pi) integral_0^infty t^(-alpha) v(t)w(t)^T dt

and the identical patch identity. In finite boxes all inverses exist. Normalize by K1^alpha on the left and K0^(-alpha) on the right; the exact global product K1^alpha A K0^(-alpha)=I. The nuclear norm of the normalized integrand difference is bounded by b^alpha times a uniform l^p-to-l^2 constant times
||v-v_R||_2 ||w||_p+||v_R||_2 ||w-w_R||_p.
This follows from the rank-one nuclear norm formula, with no volume factor.

At low t the integrand including t^(-alpha) is <= C R^(-2 gamma) t^(beta-5/4-gamma), integrable by beta>gamma+1/4. At high t it is <= C R^(-2 gamma)t^(-2), also integrable. This proves ||C_R-I||_1<=C_gamma R^(-2 gamma). For all boxes this controls the same *global* state comparison, not merely correlations in a bounded subsystem. No unbounded inverse on an infinite-volume Hilbert space is inserted: the estimates hold first on finite Dirichlet boxes and then uniformly as the boxes grow.

### 5. Whole-world fidelity and energy

The previous oscillator identities apply exactly in each finite box. If sigma_j are the singular values of C_R, then -ln F=sum ln cosh(ln sigma_j). If eps=||C_R-I||_1<1, perturbing singular values gives -ln F<=eps^2/[2(1-eps)^2]. For X=C_R C_R^T, the exact excitation energy is (1/4) Tr[K1^(1/2)(X+X^(-1)-2I)] <= sqrt(b)/4 [(2-eps)/(1-eps)]^2 eps^2. Both are O(R^(-4 gamma)) uniformly for sufficiently large R. In particular the dimension-three massless harmonic comparator evades a naive divergent inverse-gap estimate. The proof does not establish impossibility in d=2; its integrability estimates simply cease to suffice there.

## Numerical checks and causal interpretation

birth.py tests eighteen patches in massless 3D Dirichlet cubes of side 5,7,9, with 126,344,730 total modes. Lowest stiffness eigenvalues .80385,.45672,.29366 decrease with size; the extra oscillator has omega=1.1 and spring kappa=.8. On the side-9 cube, the 130-mode radius-4 patch achieves -ln F=1.75443e-5 and E_ex=3.88428e-5; the radius-5 patch (226 modes) achieves -ln F=7.43070e-6, E_ex=1.66694e-5. All 18 cases satisfy the normalized-error fidelity/energy inequalities using their *measured* eps. A 2D side-17 numerical comparison gives seven cases but is not covered by the analytic theorem. Another 30 killed-resolvent checks on a side-11 cube verify pointwise domination. None of these small sizes certify the asymptotic exponent; the analytic argument establishes the uniform rate with unspecified constants.

A possible causal protocol is to mark the newborn spring endpoints, send local requests over the next R layers, and assemble only the principal patch stiffness; no global floor, spectral-gap value, or long-wave oracle is required. The exact local Gaussian transformation can be decomposed by real singular value decomposition into passive two-mode rotations and one-mode squeezes, with path swaps inside the patch. Reversing this finite sequence ends the partnership coherently and preserves an arbitrary detached record. O(N_R^2(R+1)) gates suffice by simple routing, with N_R=O(R^3), although this is not an optimized depth. A patch preparation does not alter any outside site marginal instantaneously; a finite preparation error is inevitable and there is no faster-than-local propagation. The birth scheduling, energy source for control pulses, record housing and exact local gravitational Hamiltonian are not derived. The constructive certificate is that there exists a finite-depth controlled operation for any accuracy independent of total volume, even at zero asymptotic mass gap.

Prior sources: Cramer and Eisert, harmonic-system gap/correlation methods (https://arxiv.org/abs/quant-ph/0509167); Hastings and Wen, gapped quasiadiabatic continuation (https://arxiv.org/abs/cond-mat/0503554); Benzi and Razouk, decay bounds for sparse matrix functions (https://etna.ricam.oeaw.ac.at/volumes/2001-2010/vol28/abstract.php?pages=16-39). Here the specific new comparison is the anchored rank-one fractional resolvent proof of a volume-uniform normalized nuclear error for the physical finite-patch canonical map in a gapless acoustic lattice. No claim of a native quantum metric, observed gravitational coupling, or completed TOE is made.
