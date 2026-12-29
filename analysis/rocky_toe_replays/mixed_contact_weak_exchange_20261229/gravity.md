# Weak exact constraint evolution: classification, local circuit and positive physical spectral branch

Baseline 613b375220c1640db52a2aa78c8407ec9de63900 (Life v0.13) and Pass13124 reservation. Prior dec29e ruled out linear positive Gaussian dispersion for unrestricted positive strong gauge invariance. Prior signed-source work supplied the Pauli–Fierz action. This pass derives relative coefficients within a declared small ansatz, gives a new weak-invariant source walk with no source-subtracted kinetic update, and obtains a genuinely local Gaussian Floquet update with positive physical poles. It does not derive a microscopic graviton vacuum for fixed qutrits or nonlinear Einstein gravity.

## 1. Relative coefficients from weak closure with conserved test sources

Use real spatial central differences D_i and six symmetric canonical h,p coordinates with Frobenius pairing. R(h)=D^T hD−D² trh, L=pD. For a continuum-like real symbol k (D=i k), R=k² tr h−k^T h k. Assume rotationally isotropic parity-even quadratic principal symbol, no h-p mixed term, derivative-free kinetic and second-derivative potential; this is a restricted leading-order ansatz, not a microscopic uniqueness premise. Let
    A p=a p+b I trp
    K h=c k²h+d[k⊗(hk)+(hk)⊗k]+e[kk^T trh+I k^T h k]+f k² I trh.
Both self-adjoint. H=(p:Ap+h:Kh)/2. Under kinetic evolution Rdot=(a+2b)k² trp−a k^Tpk. On L=0 it vanishes for every p iff b=−a/2. For potential evolution
    (Kh)k=(c+d)k² hk + k[(d+e) k^Thk+(e+f)k² trh].
On R=0 this vanishes for all h iff d=−c,f=c−2e, leaving one potential ambiguity. For e=c one obtains exact transverse potential K=cK_FP. Relative to e=c the Hamiltonian change is exactly −(e−c)R(h) trh, a constraint multiple, removable by lapse redefinition on the neutral sector. It is not a new observable TT coupling. This derives the relative coefficients rather than fitting all the static source channels individually; it assumes a small symmetry/derivative ansatz.

Now supply independent conserved test labels dotρ=−D·j, dot j=−S D, and stress coupling −g h:S. Requiring Ldot=g S D for general charged R without a separate density-current correction fixes the bare representation e=c. Choosing L=−g j then R=a gρ follows from continuity, without independent scalar normalization. A different representation can add source-dependent lapse/contact compensators; no uniqueness claim outside this ansatz. TT dynamics gives speed sqrt(ac), positivity a,c>0. In units ac=1, with static h_T=Q+(a gρ/(2k²))I₂ and p_T=P traceless, p_zx,zy=g j_x,y/k, pzz=0, the gauge-reduced ground-energy shift is
    ΔE=−a g²/(2k²)[ρ²/2+ρ s−2j²+||S_TT||²].
Here s=tr transverse stress, TT potential completed square. Kinetic p cross components generate the positive current term; transverse trace gives negative density term; the direct stress coupling provides mixed density/pressure and TT response. This reproduces earlier signed Pauli–Fierz relative coefficients from weak closure plus continuity rather than assuming independently normalized contacts. It still selects neither g nor the presence of these stress couplings in microscopic matter, nor the derivative ansatz itself.

The unrestricted real Hamiltonian is indefinite even for a,c>0. Adding any bounded finite-range positive penalty of the form M_R R² and quadratic forms in L cannot make it positive off-shell near k=0: on h_T=tI₂,p=0, h_zj=0, its negative trace potential is −c k²t², whereas R² penalty is O(k⁴)t²; on p=λI,p trace kinetic is −3aλ²/4 versus penalties vanishing with k. Thus physical positivity cannot be replaced by finite constant penalties with unrestricted positivity and strong exact invariance. Finite qudit spectrum boundedness does not imply positivity of a weak-field unrestricted quadratic expansion.

## 2. Exact source coin and full weak update over any odd prime

Use B=−K at e=c in D notation, A=a(p−I trp/2). For tick duration ε:
    p′=p+ε B h+ε g S_n
    h′=h+ε A p′,
    j′=j−ε S_n D,
    ρ′=ρ−ε D·j′.
Then L′=−g j′ and R′=a gρ′ exactly at tick boundaries, using BD=0 and R(Ap)=a D^T pD. At nonzero ε the stagger is essential. This is an exact finite-time symplectic map for fixed source transitions, and compatible affine map between charged stabilizer sectors over Fp (ε and coefficients regarded there as field elements). The continuum-time first-class calculation alone would not prove this finite-step property.

For the old signed moving quadrupole with p_s,xx=δs, ρ=D_x²s and j=−D_xδs, choose modular units ε=g=1,a=2. Let the source coin/stream update U change source label s→t, with S=p_s(t)−p_s(s). Implement the following **actual reversible local circuit** on source+field: bare curvature Clifford kick; momentum-only dressed walker U′=Z^{p_s} U Z^{−p_s} (Z exponent is the previous canonical off-diagonal weighted momentum, controlled by local source occupancy); bare kinetic Clifford drift. The transition's momentum displacement equals S; the new scalar label is not enforced until drift completes. Every transition from the physical sector lands in the updated physical sector, so coherence across all allowed coin/stream paths is preserved. No source-subtracted kinetic correction needed; this is weak invariance of a complete tick, not invariance at intermediate clock substeps. The first update commutes all charged Gauss on its own, the source dressing and kinetic substeps need not. Locality of coin/stream and finite-support dressing as in dec29c. The reverse full tick is inverse gate order. This is an exact finite-p circuit for the existing commuting signed occupancy/current labels, not for arbitrary noncommuting stress operators or positive-energy particle mass. External stress transitions elsewhere can obey the same identity, but do not automatically define a coherent local source unitary unless their controlled transitions factor reversibly as here.

Replay uses 7³ periodic integer arrays, six forward signed source moves with changed directions, both exact Gauss identities at each tick; applying the inverse six steps recovers initial h,p exactly. Integers imply all odd-prime reductions, no covert approximate gauge check. The classification replay enumerates 625 small real integer potential coefficient tuples, with exact axial constrained and unconstrained tests: 13 weakly invariant, 5 strongly transverse. Rotational form extends this analytic axial result to any k. This is not a classification of all lattice Hamiltonians.

## 3. A local weak Gaussian Floquet dynamics with positive two-pole spectrum

On real TT pairs Q,P, a,c>0, let d=2 sqrt(sum sin² k_i). Each neutral or fixed-current-free update:
    P′=P−ε c d² Q,
    Q′=Q+ε a P′.
It preserves the shadow energy E_s=(a P²+c d² Q²−ε a c d² QP)/2 exactly. This is positive iff ε²ac d²<4; choose ε=1/4,ac=1 on the entire central-difference real Brillouin zone (d²≤12). M=cosθ I+ε J G_s, θ=2 asin(ε sqrt(ac)d/2), where G_s is the Hessian of E_s. The neutral physical map is exactly the one-tick Hamiltonian evolution of H_F=(θ/sinθ)E_s. Quantize the real oscillator by the local quadratic kicks (metaplectic maps). Their two-polarization stationary Gaussian covariance Wightman residue is
    <Q²>= a/[2 sqrt(ac)d sqrt(1−ε²ac d²/4)],
    <Q(n)Q(0)>=<Q²> exp(−inθ).
It is strictly positive and has linear acoustic frequency θ/ε at low k (central difference slope 2, spatial units conventional). Unlike prior finite mode spin assignment, the *real continuous-variable elementary update* is spatially local and has the explicit positive physical Gaussian Floquet vacuum; the exact logarithmic Hamiltonian itself is generally nonlocal. Zero derivative modes omitted as before. Source stress TT kicks yield exact retarded finite-difference denominator ac d²−4 sin²(Ω/2)/ε², numerator a g in displacement response. This is only the TT retarded response; the complete finite-step covariant contact kernel and its causality away from continuum remain unproved. For a=2,c=.5,ε=.25, replay checks conserved E_s over 200 steps (worst drift 3.1e−16), and acoustic θ/(εk) from 1.95018 at k=.4 to 1.99922 at .05. Derivative doublers persist.

This supplies a local physical positive spectral bridge at the canonical Gaussian level, not a proof that the finite qutrit Clifford vacuum acquires this quantum Wightman spectrum. Taking a compact finite-p phase lift of fractional real coefficients, and controlling the spectral continuum limit, is not automatic. The real TT amplitude and actual finite-p source circuit must ultimately be reconciled in one local interacting model. No complete HKT hypersurface algebra, nonlinear closure, Einstein derivation or numerical G claimed. Primary lattice constraint context https://arxiv.org/abs/0912.1817; Gu–Wen cubic/linear distinction https://arxiv.org/abs/0907.1203. Replay standalone Node.

