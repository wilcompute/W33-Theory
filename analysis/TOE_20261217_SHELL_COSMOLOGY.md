# A falsifiable cosmology from the grid Hamiltonian, and two limits on selection

17 December 2026. Base 750b028b8. Run the four toe_20261217_ scripts named below with Python, NumPy, SciPy and SymPy from this directory. Each regenerates its matching JSON. The internal quantum problem is exact. The spacetime action, threshold potential and choice of independent Higgs directions are separate hypotheses.

## One Hamiltonian and a local response (shell_chain)

Use B with one row for each triad, the binary support of its odd grid intersections from holocycle, now over the reals. Independently reconstruct adjacency A by evaluating the logical phase polynomial on pairwise XORs. Write J for all ones and L=12I-A. Direct integer comparison gives

    B B^T = 24I - 6A + 12J = 6L - 48I + 12J.

The diagonal is 36 and edge and other off-diagonal overlaps are 6 and 12. With unit hopping the Hermitian off-diagonal block Hamiltonian with blocks B and B^T has 80 dark states and opposite pairs of frequencies sqrt(12) times 1,2,6 with multiplicities 24,15,1. At time pi/(2 sqrt(12)), the triad-to-triad propagator is -P16-P0 for L projectors. Every localized triad retains probability 0.4 in the triad sector and transfers 0.6 into grids. This exact periodic exchange (period 2 pi/sqrt(12)) uses selected equal couplings. It does not establish quantized gravity.

For every localized source use the three shell indicators S. Then LS=SQ with

    Q = [[12,-12,0],[-1,10,-9],[0,-4,4]]
    N = S^T S = diag(1,12,27).

K=NQ is a path Laplacian with weights 12,108. The first diagonal entry of inverse(zN+K) equals (1/z+24/(z+10)+15/(z+16))/40. This preserves the local linear response exactly. It discards nonradial modes and does not implement arbitrary multi-source responses.

## A specific nonlinear extension

Take three Einstein terms M^2 N_i sqrt(-g_i) R_i/2 and couple matter only to the first metric. Add for each directed path edge i to j

    M^2 mu^2 k_ij sqrt(-g_i) e2(I - sqrt(g_i^-1 g_j)),

where e2(X)=((tr X)^2-tr(X^2))/2 and k=(12,108). This uses the [path trigravity framework](https://arxiv.org/abs/1604.04285). The potential and first variation vanish on common Ricci-flat vacuum metrics. The quadratic pair term is M^2 mu^2 k times ((tr Delta h)^2-tr((Delta h)^2))/8 with mostly plus signature. The linear spectrum has 2+5+5 polarizations. Neither uniqueness nor nonlinear equivalence with a 40-metric theory follows. A homogeneous lapse check alone cannot establish general constraint closure or perturbative stability.

On flat FLRW with positive lapses l and scales a, each potential divided by its prefactor becomes

    3 a_i^3 [(l_i-l_j)(1-a_j/a_i) + l_i(1-a_j/a_i)^2].

Choose the dynamical branch with common dot(a_i)/l_i and l0=1. Let r=a1/a0, u=a2/a1, y=3 H0(t)^2/mu^2 for the anchor metric, D=rho/(M^2 mu^2). The three lapse equations reduce exactly to

    1-r = r^3 (1-u) (4/u + 9(2-u))
    y = 12 r^2 (1-u)/u
    D = y + 36 (1-r)(2-r).

For 0<u<1 the first equation has a unique root 0<r<1 increasing with u. Put C=4+18u-9u^2. Then

    y = 12(1-r)/(r C),   D/y = 1 + 3r(2-r) C.

Both y and D decrease with u while D/y increases. Positive dust lapses follow since r and ru grow with expansion. Therefore d log y/d log D >= 1 and for conserved dust q_dec = -1 + (3/2) d log y/d log D >= 1/2. The same lower bound holds for a conserved total source of nonnegative pressure. This branch cannot self-accelerate with such matter. A negative pressure component changes the conclusion.

The effective normalization D/y runs from 40 at low density to 1 at high density. With w=1/r-1, w~13D/480 and 1-u~D/480 at low density. Since r(2-r)=1-(1-r)^2 and C=13-9(1-u)^2,

    D/y = 40 - 6618 (D/480)^2 + O(D^3).

Thus y has no quadratic correction. A microscopic range near laboratory scales would strongly separate mu from today's Hubble rate, putting the present universe deep in the small-y limit.

## A distance test with a global bound (bao_cone)

Data transcribed from [DESI DR2 Table IV](https://arxiv.org/abs/2503.14738), LRG1, LRG2, combined LRG3+ELG1, ELG2, QSO and Lyman alpha. Use rounded anisotropic entries, preserve each within-bin correlation, assume independent Gaussian bins, omit isotropic BGS. Standard photon propagation in the flat anchor metric and a common comoving ruler are assumed. These compressed data can depend on template and reconstruction physics. No raw catalog likelihood or early-time ruler calculation is claimed.

If q_dec >= q throughout, b=(1+z)^(1+q) D_H/r_d is nonincreasing. For each bin the weighted mean of b over the preceding interval lies between its endpoint values, with weight (1+z)^(-1-q). Thus six interval means alternating with six right endpoints form a decreasing nonnegative vector. Its successive drops and last value are nonnegative. D_M/r_d is the cumulative integral and D_H/r_d is the rescaled endpoint. This gives a linear, whitened nonnegative least-squares bound. The JSON includes dual gradients and the code checks complementarity.

For q=1/2 the first eleven drops vanish and the final normalization is 41.37924. This constant-b curve attains the bound in the enlarged class. Every dust solution has chi-square at least 1112.54 (rounded), independent of the interaction scale. Even alone at z=0.934 the linear contrast D_M - 2(1+z)(sqrt(1+z)-1) D_H is 13.34 quoted standard deviations below zero under the compressed Gaussian assumption. This individual diagnostic avoids inter-bin assumptions. For q=0 the relaxed minimum is only 12.19. The exclusion targets the much stronger dust prediction.

With added constant anchor vacuum energy use D=D0[1+f((1+z)^3-1)]. Profile matter fraction f and overall distance scale numerically at fixed D0, comparing 32 and 64 quadrature nodes. At D0=0.01,3,30,300 the respective chi-squares are 10.15,52.11,608.72,10.21. Flat matter plus Lambda gives 10.15 at Omega_m=0.29465. This is a background scan. The ruler, vacuum energy and density scale are free. High-density agreement requires independent gravity and early-universe tests. No new confidence interval is inferred.

## Laboratory discriminator

For the linear unscreened spin-two point potential of spinprobe, strip the Newtonian term and inverse radius. Four equally spaced values at separations n times the step give m_n=32 a^n+20 b^n where a=exp(-step/range) and b=a^(4/sqrt(10)). Then m1 m3-m2^2=640 ab(a-b)^2. A single exponential gives zero. At step equal to the longer range the contrast divided by m2^2 is 1.388 percent. The script reconstructs both weights and the log ratio. [Lee et al.](https://arxiv.org/abs/2002.11761) report a 38.6 micrometer limit for unit strength. Their extended-source torque and nuisance likelihood are needed for a two-range constraint. No torsion fit is claimed.

## Zero-temperature phase stability (cold_branch)

Reuse the [thermal analysis](TOE_20261217_THERMAL_SELECTION.md) magnetic mass blocks, holding all 45 magnitudes fixed. For each squared mass x use f(x)=x^2 log x and the assumed threshold combination

    [f(x)-3f(x+d)+3f(x+2d)-f(x+3d)]/c - f(x+d).

The numerator is the negative integral of 2/(x+s+t+v) over the cube [0,d]^3. This enhances the preference for small masses while the last term competes with it. No microscopic spectrum fixing these signed weights has been derived. On the first standard flat take coordinates (pi-a,pi,pi+a). At d=.005, c=.0001 the stationary point a=1.06177119 has least projected curvature 0.90801, checked against gradient differences. Eleven of 32 sampled choices give positive least curvature. The A2+A1 stratum still includes abelian factors.

Relative to the enhanced origin the energy is -516.64 while a sign competitor gives -1312.15. This is a local phase minimum only. The JSON includes a periodic displacement and four-dimensional trial bubble paths with linear shell of width w times core radius R. In units with potential Lambda^4 times the trace and kinetic term F^2 times the squared phase derivative over two, the action scales as (F/Lambda)^4 (K R^2 + P R^4) for dimensionless R. The width-four path reaches a maximum of 5.0884 times that prefactor. This is a trial path, not a bounce solution or lifetime. The subtraction at the enhanced origin cannot set the absolute cosmological energy.

## Why two flavor matrices cannot identify the cubic (inverse_flag)

Use the canonical symmetric flag tensor of flag_cubic and harmonic_flag with T123=1 and entries T133=d,T223=e,T233=f,T333=g plus permutations. Allow independent complex Higgs vectors including their scales. Start with U=diag(a) and D=conj(V) diag(b) V dagger for positive triples and unitary mixing V. A common unitary congruence preserves relative mixing.

Find v isotropic for both forms by taking (1-s^2,i(1+s^2),2s) divided componentwise by sqrt(a) and solving the second quartic. In its Hermitian complement choose projective w solving

    (w^T U w)(v^T D w) - (w^T D w)(v^T U w)=0.

This is a binary cubic. Normalize and complete the unitary frame. For either transformed matrix A the common e=A22/A12 now exists at regular solutions. Solve the two linear equations

    A33 = d A23 + h A13 + k A12.

Along the affine solution line set f=h+ed, g=k+2fd-ed^2 and recover each Higgs vector by z=A12, y=A13-dz, x=A23-ey-fz. Then T contracted with that vector equals A. The invariant Gamma=g-3df/2+3ed^2/4 becomes k+hd/2+ed^2/4, generically a nonconstant polynomial along the line. Its roots and regular nonroots realize different cubic types with identical masses and mixing. The construction assumes nonvanishing denominators, full row rank and a nonconstant polynomial. It makes no universal assertion about exceptional pairs.

Both types were verified for 100 seeded random pairs and separate illustrative quark-like and lepton-like spectra with nonzero CP invariants. JSON complex entries are [real,imaginary]. Floating-point choices of equally good frames vary across machines. No joint four-sector fit or physical normalization follows. A prediction requires restrictions on the harmonic metric, cup products, Higgs directions and scales. A two-matrix fit alone cannot establish the underlying geometry.
