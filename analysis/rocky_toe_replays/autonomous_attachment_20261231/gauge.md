# Quantum screening on a dynamical color–weak–Abelian group rotor

The earlier exact static endpoint-cloud comparator becomes a coherent Hamiltonian without inventing individual fusion-edge amplitudes. A real gauge transformation is still not an error, and a source-flux representation is not a logical error syndrome. This is a local one-bond group-rotor model, not a full 3+1 gauge theory.

## Local gauge construction

Let G=SU(3) x SU(2) x U(1), link U and endpoint matter rotors g_l,g_r, all in G. Local transformations h_l,h_r act by U -> h_l U h_r^-1, g_l -> h_l g_l, g_r -> h_r g_r. Then B=g_l^-1 U g_r is invariant. Class functions of B comprise a closed sector of the gauge-invariant Hilbert space, with orthonormal characters chi_S(B) by Haar orthogonality. This follows also directly from gauge fixing g_l=g_r=I. The two endpoint rotor labels and link label coincide in character spin networks (expand the trace of the product of three representation matrices). Multiplication by chi_s(B) preserves this sector, is a local gauge-invariant coupling of these three rotor variables, and has matrix elements N_{sR}^S, the actual tensor-product multiplicities, not arbitrary edge amplitudes. The link electric term C(S) is a sum of the three group Casimirs with supplied weights.

Let R0 be the prepared flux and use the exact prior shortest fusion distance d(R0,S) in the relevant combined center sector. Give each endpoint rotor spectral energy d(R0,S), a supplied (non-Casimir) spectral function of its irrep. This is local to an endpoint rotor in the one-bond architecture; it need not be a local differential operator on G, and it is not a derivation of physical cloud mass from matter dynamics. Equivalent mathematical description: class-function group rotor with an irrep-dependent pinning cost. It tests coherent quantum transitions of the prior static energy comparator, not a claim of a literal external source plus many-particle matter cloud.

Define W(B)=sum_s [chi_s(B)+chi_s*(B)] for Q,u^c,d^c,L,e^c,H. W is real, with norm at most 2 sum dim(s)=34. Hamiltonian:
 H(L)=2 d(R0,S)+L C(S)-g W.
Each W summand is a genuine gauge-invariant one-bond character interaction. All species are Z6 neutral, so the center charge z=2(p-q)+3j+y mod6 is preserved exactly. Character multiplication edges verified numerically at 120 torus points by independent Weyl-determinant evaluation; the exact identity follows from tensor products. All matrix entries are exact integer multiplicities before applying g, including overlapping species contributions.

## Exact force and curvature

At g=0 ground energy is the previous piecewise-linear static envelope. For L>=0 the unbounded diagonal 2d has finite sublevel sets and W is bounded; hence compact resolvent. For g>0, connected nonpositive off-diagonal graph implies strictly positive unique ground eigenvector (positivity-improving semigroup on each connected sector). Connected sectors were proved in the previous pass. With no level crossing at finite L, ground force magnitude is
 f(L)=E0'(L)=<C>.
At L>0, analytic perturbation of the isolated eigenvalue gives
 E0''(L)=-2 sum_{n>0}|<n|C|0>|^2/(E_n-E0).
Thus the force decreases strictly if C is not constant on the reachable sector, and the curvature is bounded in magnitude by 2 Var(C)/gap. The actual restoring force on the mechanical bond is -f. This is negative differential stiffness of the quantum sector, not a claim that an untrapped equilibrium is stable. A supplied positive mechanical stiffness can compete with it. Strict positivity means f>C_min for every finite L at g>0. Since a minimal-flux label is reachable at finite distance d_min,
 L C_min-34g <= E0(L) <= L C_min+2d_min,
 0 < f(L)-C_min <= (2d_min+34g)/L
by concavity and E0(0)>=-34g. Thus the exact global ground-state asymptotic force is the same sector minimum as in the classical comparator; coherence rounds every step but cannot defeat a conserved center charge. This is a rigorous theorem of the supplied infinite rotor, not dependent on the numerical finite cutoffs.

The usual two-level avoided-crossing control is H=diag(Ea,Eb)-g n_ab sigma_x. At uncoupled intersection L*, gap 2g|n_ab|, f(L*)=(Ca+Cb)/2, E0''(L*)=-(Ca-Cb)^2/(4g|n_ab|). Additional channels can shift and reshape these values; solved full truncated matrices rather than assumed two-level behavior.

## Numerical controls

Using a=b=1,c=1/24, four source labels, six separations and three g (.01,.05,.15), solve 72 sparse eigensystems to depth5 and replicate energies to depth6. Curvature independently evaluated by projected resolvent and force finite difference. Example g=.05, quark-like R0=(1,0,1,1), near prior intersection L=16/17: gap .145206, force 1.169881 versus classical 17/8 or 0, curvature -14.94867. For R0=(3,0,2,0) first intersection L=16/31: gap .16356, force 5.695071, curvature -42.95367. For color-only source R0=(1,0,0,0), nonzero center sector2; near L=12/7 force .749616 and gap .127101, at L=8 force .167276 approaching rigorous asymptotic 1/6. Pure y=1 source retains irreducible force 1/24 (at 8 finite force .042010), not a complete correction. Quark-like force at L=8 is .000466. Depth5-to6 energy max difference 2.978e-8, finite difference curvature max scaled discrepancy .000154. Boundary residuals recorded; convergence controls not a rigorous full numerical spectral enclosures. The analytic asymptotic and monotonicity hold on the untruncated model.

## Actual reciprocal work

Let L,P be canonical bond coordinate/momentum, mass M>0. Joint semiclassical equations Ldot=P/M, Pdot=-<C>, i psidot=H(L)psi. Exactly d/dt(P²/(2M)+<H>)=P/M*(-<C>)+Ldot<C>=0, norm conserved. In 257-dimensional depth3 quark-like model M=2,g=.08, Lstart1.25,Pstart-.3, initially quantum ground, time .7, actual L ends1.126488 and P-.406188; force .150736 ->.154574. Energy drift 7.08e-10, norm error3.68e-10. The example has a supplied moving separation and no adiabatic reset; energy exchange is reversible, not gradient descent or active error erasure. A fully quantum kinetic L coordinate may be introduced as -d_L²/(2M) but not simulated here.

## Scope and references

Single-bond geometry with endpoint rotors, supplied spectral pinning/matter cost and supplied positive electric coefficients. No Standard Model chiral fermionic dynamics, realistic Higgs vacuum, actual color confinement, or physical coupling derived. The interaction respects gauge symmetry; the gauge fix alone has no energy. This extends previous exact charge connectivity and static screening, distinct from the repo's E8 two-plaquette Casimir enclosure and Dec11 modular strip. Searches for Casimir/character multiplication and prior screening showed relevant background but not a duplicate SM center-resolved dynamical force theorem. Established group-character lattice Hamiltonian basis and electric term: https://doi.org/10.1103/k8f6-yft8; review of gauge links and Wilson magnetic term: https://doi.org/10.1140/epjc/s10052-024-13037-5. Reproduce using NumPy/SciPy: OPENBLAS_NUM_THREADS=1 python gauge.py > gauge.json.
