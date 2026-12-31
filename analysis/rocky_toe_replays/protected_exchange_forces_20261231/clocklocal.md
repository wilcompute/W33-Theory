# Finite-resource clock: general-flow and spatial-locality tests

This extends the preceding `causal_exchange_and_quantum_records_20261231/clock.py` and Life's causal exchange section. Repository search of prior Life sections for counterflow/two-stream finds the restriction to comoving backgrounds, not this independent test. The two-stream mechanism is established in Samuelsson et al., [Relativistic two-stream instability](https://arxiv.org/abs/0906.4002); the contribution here is applying the exact principal equations to our supplied finite-lock equation of state, proving the instability algebraically, and identifying a separate spatial locality obstruction to its microscopic locking mechanism.

## 1. Covariant longitudinal counterflow

Use signature (-,+,+,+), frozen clock momentum P, the scalar rest norm T=sqrt(-dphi.dphi), and conserved proper particle density n. Our previous action L=T^4/4-U(T,n), with the same parameters and finite-lock lower eigenvalue, was healthy about comoving backgrounds. Work in the longitudinal irrotational subsector of barotropic conserved-current dynamics, which alone suffices to disprove stability for arbitrary flows. Eliminate n by the Legendre transform in its strictly convex direction, mu=U_n, yielding pressure W(T,mu)=T^4/4+n mu-U(T,n), where the second velocity potential has gradient norm mu>0.

The first derivatives W_T=T^3-U_T, W_mu=n, and second derivatives are

    A=W_TT=K+U_nT^2/U_nn, G=W_T/T,
    D=W_mumu=1/U_nn, E=W_mu/mu=n/mu,
    C=W_Tmu=-U_nT/U_nn,

where K=3T^2-U_TT. The diagonal principal tensors follow from second differentiation of W with respect to each gradient, while the mixed tensor is C times the symmetric contraction along the two background four-velocities. Take the first component at rest and the second flowing in x at velocity v. For the plane wave exp(i(kx-omega t)), with w=omega/k, the determinant is exactly

    F(w) = (A w^2-G)[E(w^2-1)+(D-E) gamma^2(w-v)^2]
           - C^2 w^2 gamma^2(w-v)^2.

No additional entrainment operator was inserted. At v=0 this reduces (after multiplying by U_nn) to the previous comoving expression. In particular the positive global cone margin from the prior packet implies (A-G)(D-E)>C^2: its equivalent expression is (K-G)(mu-n U_nn)>n U_nT^2. Both diagonal speeds a=sqrt(G/A), b=sqrt(E/D) are in (0,1).

## 2. Exact counterflow instability theorem

Choose v=(a+b)/(1+ab), so the backwards-moving fluid sound characteristic has laboratory velocity a. The two fluid diagonal roots are a and h=(v+b)/(1+vb)>a, while the scalar diagonal roots are -a and a. Their product is therefore a positive multiple of (w+a)(w-a)^2(w-h). For C nonzero the determinant is strictly negative throughout [-a,h]: the diagonal product is negative at interior points except w=a, and the mixed term is strictly negative at the three exceptional roots (0<a<v<h). At w=±1 it is positive by the light-cone condition.

There is exactly one real root in each exterior interval (-1,-a) and (h,1). Divide the determinant by w^2 gamma^2(w-v)^2, positive in these exterior intervals. Its two factors before subtracting C^2 are

    A-G/w^2,
    D-E+E(w^2-1)/(gamma^2(w-v)^2).

Both are positive and strictly increasing on (h,1), strictly decreasing on (-1,-a), since the derivative of (w^2-1)/(w-v)^2 is 2(1-vw)/(w-v)^3. For |w|>=1 the product is at least (A-G)(D-E)>C^2, so no other real roots exist. Thus the real quartic has precisely two real roots and one nonreal conjugate pair. It is a dynamical two-stream instability, with exponential growth proportional to |k| in the assumed nondispersive principal system. This applies to any nonzero cross derivative and healthy subluminal diagonal characteristics of this non-entrained two-potential model, not just the sampled numerical data.

For the finite exact eigenenergy and chosen positive T,n,P the cross derivative really is nonzero: U_nT=E_a,delta a'(n) delta_T >0. The theorem therefore directly rules out extension of the preceding comoving guarantee to all relative flows. At T=n=1,P=.15, finite lock Lambda=100, the two rest sound speeds are approximately 0.576104 and 0.236455; v=0.71476159 produces roots -0.57604468, 0.81384163, and 0.57570266 ± 0.00615587 i. A sampled contiguous instability interval is [0.70602939,0.72392760] (grid resolution about 1e-4). Across 150 cases combining both projected and exact finite-lock energies, every crossing yielded two real roots and two nonreal roots; the maximum normalized polynomial residual was below 9e-16. The nonreal roots are numerical demonstrations of the preceding exact theorem, not the source of its validity.

This does not rule out nonlinear entrainment, derivative corrections, flow-locking interactions, or a phase whose allowed states forbid relative velocities above the critical range. In particular, neither homogeneous DEC nor covariant Hamiltonian bracket closure alone implies nonlinear stability.

## 3. A separate obstruction to local shared-resource locking

The earlier microscopic lock Lambda(I-|u><u|) had a uniform finite gap on a single shared cell with all-to-all couplings. Replacing it by a local hopping lock on a growing geometry changes the conclusion. Let a Hermitian finite-range connected Hamiltonian H have normalized uniform ground |u>, energy shifted to zero, and row-sum zero. For periodic hypercubic side L, plane wave f_x=exp(2 pi i x_1/L)/sqrt(N) is orthogonal to u. Its excitation Rayleigh quotient is

    <f|H|f> = -sum_{xy} Re(H_xy) [1-cos(2 pi (x_1-y_1)/L)] / N

if H is real symmetric. For bounded geometric range R and bounded row absolute sum J0, this is at most 2 pi^2 J0 R^2/L^2. Thus even without translation invariance or a sign restriction on real hopping, the uniform single-excitation lock cannot have volume-independent positive spectral gap under fixed geometric-locality bounds. This statement concerns uniform-vector one-particle locks, not arbitrary many-body gapped media or expanders.

A nearest-neighbor cubic single-resource lock with hopping scale J=1 has exact gap 4 sin²(pi/L). Compare two 50%-occupied configurations, with the same negative onsite shift delta for occupied cells: alternating layers or a connected slab of L/2 layers. Both potentials depend only on x, so transverse momentum zero minimizes the product-lattice spectrum, giving an exact one-dimensional reduction. For each fixed finite L the perturbative ground energy is delta/2-delta² S+O(delta³), with S=<u|Q Pi H^+ Pi Q|u>=sum_{k≠0}|occupation_hat(k)|²/[4 sin²(pi k/L)]. Alternating occupancy has S=1/16. The slab has exactly S=(L²+8)/192: solve the discrete Poisson equation by cumulative sums of occupation−1/2, producing a triangular current rising in half-steps through L/2 entries and falling through L/2 entries; subtract its mean, and sum the squared centered current using the elementary first and second integer moments. Their responses have radically different large-volume scaling.

At fixed nonzero negative delta, the exact alternating energy remains 2+delta/2−sqrt(4+(delta/2)²), whereas the slab satisfies

    delta <= E_slab <= delta+4 sin²(pi/[2(L/2+1)]).

The upper bound is the Rayleigh energy of the Dirichlet sine ground state supported entirely on the occupied slab; the lower bound follows H>=0. The two arrangements therefore approach different total energies despite identical filling and identical hopping scale. Uniform coarse-grained density alone is insufficient to reproduce the finite all-to-all lock law for arbitrary spatial arrangements. The limit of large L at fixed delta is not the perturbative delta→0 limit.

The verifier computes exact plane-wave response formulas and numerical spectra for L=8,16,32,64,128,256, equivalent to x-dependent configurations of 3D cubic systems up to 256³ vertices by separability. This is not a full many-body density-interaction simulation. It rules out a simple one-particle nearest-neighbor uniform resource replacement, not all local realizations of local constitutive cells.

## Reproduce

Run `OPENBLAS_NUM_THREADS=1 python clocklocal.py` and compare the JSON against `clocklocal.json`. Requires NumPy. The input couplings remain supplied; there is no derivation of observed gravity, absolute time units, or a full nonlinear TOE. These two independent obstructions motivate genuinely local finite-density resources and reciprocal entrainment (rather than simply increasing the lock gap or reusing a global coherent register).
