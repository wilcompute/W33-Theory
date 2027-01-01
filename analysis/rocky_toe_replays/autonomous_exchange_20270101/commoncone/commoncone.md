# Magnetic diffusion, area-order tunnelling and the exchange-time spanning-tree integral

## 1. Exact bridge from quantum magnetic helicity to a positive history process

Use the actual finite periodic compact model from Life 0.176 (spin-1 hard truncated electric links, M=2H=sum E²−KΣ(T_p+T_p†)); keep the component containing the E=0 configuration. Positive hopping K>0 gives a unique strictly positive ground amplitude ψ on that component. Let oriented configuration transitions i→j have magnitude k_ij>0 and phase exp(iφ a_ij), with a_ji=−a_ij. Distinct elementary edges are retained if parallel. The ground-state transform gives the reversible continuous-time *Euclidean* jump process with rates r_ij=k_ij ψ_j/ψ_i, stationary π_i=ψ_i², generator L, and A=−L (unitarily equivalent to M−E0). This is a mathematical positive path representation, NOT real-time irreversible microscopic dynamics.

Let X_t=Σ_{jumps up to t} a_ij, b_i=Σ_j r_ij a_ij, and q=Σ_i π_i Σ_j r_ij a_ij². The tilted-generator similarity gives the exact characteristic function E exp(iφ X_t)=⟨ψ,exp[−t(M(φ)−E0)]ψ⟩ (phase sign immaterial by reversibility). Differentiate twice, using detailed balance and antisymmetry to produce the negative current correlation contribution. Since ⟨b⟩=0, on the mean-zero subspace:

    D = E0''(0) = q − 2⟨b,A^(-1)b⟩π
    Var(X_t) = D t + 2⟨b,A^(-2)(I−exp(−t A))b⟩π.

Equivalently, the second derivative of Var with respect to t is −2⟨b,e^(−tA)b⟩π. Both Var/t and its first derivative decrease from q to D. If the relevant nonzero spectral gap is Δ, the variance-rate error is at most (q−D)/(Δ t); the derivative error at most (q−D)e^(−Δt). D is precisely the magnetic stiffness curvature, not inferred from a current fit. This is a finite reversible Green-Kubo relation with complete spectral control. For uniform sheet phase φ/L² on a periodic cubic L³ model, q≤2K/L. Thus if a uniform relevant-current lower gap Δ_L L≥m>0 is independently proved, L times the finite-time variance-rate error at t=sL is ≤2K/(ms). This is a conditional volume-uniform helicity diagnostic; we do not assume that such a gap is established.

The Euclidean frequency-dependent phase kernel is

    Q(iν) = q − 2⟨b,A(A²+ν²)^(-1)b⟩π.

For an exact phase cochain a_ij=F(j)−F(i), X_t=F(config_t)−F(config_0) is a bounded endpoint record (for finite spin links), b=LF, q=2⟨F,AF⟩π and D=0 EXACTLY. Thus

    Q(iν)=ν² χ_F(iν),   χ_F=2⟨F,A(A²+ν²)^(-1)F⟩π.

In particular F=f·E and a=C f (curl of link test field f). This is stronger than a scalar Ward check: it identifies the complete curl sector of the dynamical phase Hessian with the electric susceptibility and proves why the static limit of this sector is identically zero while the harmonic sector can retain magnetic winding diffusion. General derivatives are not all the same physical observable. The distinction also rules out interpreting local finite-frequency stiffness alone as a proof of global magnetic stiffness.

## 2. Complete all-volume rank of the static twist Hessian

Let N=L³, L≥2; links, plaquettes and cubes have counts 3N, 3N and N. C is the signed plaquette-by-link curl matrix. For any real spatial plaquette phase a, a configuration-space loop accumulates a·s, where the net signed integer surface s satisfies Cᵀs=0. The exact positive ground-state Dirichlet transform of the phase-twisted Hamiltonian says

    D(a)=2 min_θ Σ_edges k_ij ψ_iψ_j (a_ij+θ_j−θ_i)^2.

So D(a)=0 iff every actual configuration-loop period vanishes. All elementary cube boundaries and all wrapping coordinate sheets give actual loops: start at E=0 and apply each signed plaquette once; any partial surface has each link flux 0 or ±1, and the whole surface closes. This works even for the physical distinct positive periodic links at L=2. The cube boundary span has dimension N−1 (dual connected graph incidence), and three wrapping sheets are independent modulo it by their orientation sums. At nonzero Fourier momentum the lattice curl has rank two (the cross-product of the nonzero discrete difference vector); at zero momentum rank zero. Hence the N+2 exhibited loops span ker Cᵀ over R, and

    ker D = im C,  rank D = N+2,  dim ker D = 2N−2.

The rank is exact at every K>0 in the E=0 component, no large-system ED needed. For ν>0 the quadratic kernel is strictly positive in every nonzero direction because the corresponding q>0 (the vacuum has every elementary plaquette transition), and Q(iν)−D is strictly positive unless b=0. Static nonzero response consists of N−1 contractible cube-boundary-sensitive coexact directions and three harmonic ones, whereas pure curl phase directions have exactly zero static energy response. These are spatial 2-form channels; calling the first set physical propagating monopoles would require an additional dynamical argument.

The verifier constructs all N cubes and 3L wrapping planes for every L=2,...,10, checking 27,216 actual bounded-flux prefix exchanges and zero total flux; exact finite-field ranks at prime257 verify C and surface spaces for L=2,...,6. The E=0 component is supplied in the all-volume theorem: proof that this component is the global vacuum at every L and K is not assumed.

## 3. Actual L=2 quantum response: all 24 phase channels

Rebuild the 146,343 zero-winding states, including 16 isolated frozen states, and the 146,327-state principal component. At K=2 the integer positive proxy certifies E0∈[−30.0809250743777,−30.08092507230671], gap≥.00944334675 and vector error≤8.7309e−10 in M units; all isolated energies are higher. Compute each of 24 odd response vectors by independent conjugate-gradient solution to the full sparse A. The numerical 24×24 symmetric static Hessian has fourteen null eigenvalues (largest magnitude 8.72e−13), and ten positive eigenvalues grouped as

    1.5910429964 (3), 1.6105626338 (3), 1.6160307529 (3), 1.6402647832 (1).

Hessian times C residual 4.27e−13; all-link Ward-vector residual 4.43e−14; largest inverse residual 1.95e−11. The topology proof establishes exact rank independently of this numerical diagonalization. Computed matrix eigenvalues are numerical, not strict interval values.

Three different physical probes on the same system:

| Probe | D | q | Var(X_.1)/.1 | Var(X_12)/12 |
|---|---:|---:|---:|---:|
| xy global harmonic φ/L² | .7955214982 | .8237684377 | .8103408264 | .7956851457 |
| one cube boundary phase | 9.7243333841 | 9.8852212523 | 9.8062858317 | 9.7252220091 |
| exact curl transverse f | 0 | 6.5901475015 | 4.7921645315 | .0831603511 |

The global D agrees with Life 0.176's independently certified interval. The exact-curl phase accumulates only an endpoint difference; its finite-time variance saturates instead of diffusing indefinitely. At ν=.5,1,2,4 the independent electric susceptibility gives χ_F=.1525543645,.1498708981,.1400234115,.1109220889; the dynamic phase kernel is ν² times these values to <1e−7. Direct complex tilted semigroup at t=.2, ε=.002 gives variance .160943560534 versus .160943578483 from the independent Poisson inverse and semigroup identity. No physical stochastic dissipation inferred.

For a Gaussian comparator with supplied U=2,K=3, the scaled exact-curl response at ν=r κ, κ=2sin(π/L), is Q/κ²=K r²/(UK+r²); electric susceptibility is K/(UK+r²). Both transverse poles have speed √6 and residue/κ=√6/4. Global harmonic curvature K/L and electric winding energy U/(2L) reproduce the same speed. The verifier evaluates 10 growing cubes through L128. This Gaussian check illustrates the target scaling but is not an interacting compact-L128 proof.

## 4. Magnetic stiffness appears first at AREA order in the actual compact Hamiltonian

At finite L, K=0 has unique zero-flux ground in this component. An nth-order ground-energy virtual history is a closed sequence of signed plaquette updates; its net 2-chain s lies in ker Cᵀ with integral surface periods. For global xy twist φ/L² the phase is exp(iφ Σ_{xy}s_p/L²). Every elementary net period in xy is a whole L×L sheet and therefore Σ_{xy}s_p is an integer multiple of L² (pair with dual cocycle or cut). Any phase-dependent history has **at least L² steps**. At n=L² exactly, every update has the same xy sign, no other orientation and no backtracking; Cᵀs=0 forces s constant on each xy plane, and exactly one full plane is used. There are L planes, both signs, and (L²)! orderings per plane. All proper subsets of a plane give strictly positive electric energy equal to the number of boundary links. Folded perturbative terms have no phase dependence below order L², so cannot alter this first coefficient.

For G the periodic square graph on plaquettes of one plane (including parallel edges at L=2), n=L² and S_r the first r transformed plaquettes in an order π, define

    Z_G = Σ_(π∈S_n) ∏_(r=1,..,n−1) 1/|∂S_r|.

Then for fixed L

    E0(K,φ)−E0(K,0) = 2L Z_G K^(L²) (1−cos φ) + O(K^(L²+1)),
    D_xy(K) = 2L Z_G K^(L²) + O(K^(L²+1)).

The area-order obstruction is exact, not a continuum conjecture. Exact subset DP using DP(∅)=1, DP(S)=Σ_(i∈S) DP(S\i)/|∂S| for proper nonempty S and no denominator on the final step gives:

| L | virtual order | Z_G | leading helicity coefficient 2L Z_G |
|---|---:|---:|---:|
| 2 | 4 | 5/16 | 5/4 |
| 3 | 9 | 15507/204800 | 46521/102400 |
| 4 | 16 | 5634403158554699/485432135516160000 | 5634403158554699/60679016939520000 |

The L4 recurrence sums all 20,922,789,888,000 shortest histories via 65,536 subsets. For a conservative isolated-eigen analytic disk in complex K, |K|<1/(24e N) also controls complex phase |Im φ|≤1 by ||perturbation||≤1/4 against the bare gap≥1. Cauchy gives a fixed-L analytic remainder bound but not fixed-coupling uniform radius. The strong-coupling result alone cannot prove confinement or Coulomb failure at a nonzero K as L→∞.

## 5. New exchange-time/tree determinant bridge

The same virtual-history coefficient on ANY connected graph G is exactly a pinned continuous exchange-time partition integral:

    Z_G = ∫_(t_root=0) exp[−Σ_(ij edges) |t_i−t_j|] ∏_(i≠root) dt_i.

Proof: partition pinned times into the n! strict order chambers; successive time differences δ_r≥0 have unit Jacobian. In a chamber Σ_edges |t_i−t_j|=Σ_r |∂S_r|δ_r. Integrating each δ gives precisely the perturbative denominator. This is a concrete connection between the topology of magnetic winding and the ordering/duration of virtual exchange records. It does not depend on an externally chosen tree.

A second exact representation exposes the weighted tree polynomial already studied in the gravity work. Use the normal scale-mixture identity

    exp(−|x|) = (2π)^(-1/2) ∫_0^∞ s^(-1/2) exp(−s/2−x²/(2s)) ds.

All integrands are nonnegative; integrate the pinned Gaussian heights first. The resulting determinant is the reduced weighted graph Laplacian with conductance 1/s_e. By the matrix-tree theorem its determinant is Σ_T∏_(e∈T)s_e^(-1). Multiplying by ∏s_e cancels all tree-edge factors and exposes the **complement-tree polynomial**. With m edges, g=m−n+1 and independent unit exponential variables u_e, substitution s_e=2u_e yields

    Z_G = 2^(n−1) π^(−g/2) E[(Σ_(spanning trees T) ∏_(e∉T) u_e)^(-1/2)].

Thus a single exact quantity is both a compact gauge virtual winding amplitude AND a negative half-moment of the tree determinant. On a tree graph Z_G=2^(n−1) exactly. Jensen, E[∏u_e]=1, gives the bound 2^(n−1)/(π^(g/2)√τ(G))≤Z_G; restricting to one complement monomial gives the upper bound 2^(n−1). A direct alternative lower bound from maximum degree d is (2/d)^(n−1) because Σ_edges|t_i−t_j|≤dΣ_i|t_i|. For our plane d=4, so the leading helicity coefficients have elementary exponential bounds in area rather than factorial bounds. This is a genuinely exact graph/exchange connection; it is not yet a derivation of the ADM action, physical clock normalization, or Newton's constant.

The verifier independently tests both continuous representations by four scrambled Sobol QMC runs each for L2 and L3. Exact square-torus tree counts 32 and 11,664; exact Z values .3125 and .0757177734375. Direct height integral relative errors +2.8144e−6 and −.0119881; independent random-conductance determinant integral relative errors +.00195296 and +.00334863. These are numeric cross-checks, not rigorous error estimates; exact coefficient and identities follow algebraically. The normal-scale-mixture identity is classical (Andrews & Mallows, 1974, https://doi.org/10.1111/j.2517-6161.1974.tb00989.x). Magnetic helcity in compact U(1) has precedent in Vettorazzo & de Forcrand, https://arxiv.org/abs/hep-lat/0311007, in Euclidean statistical ensembles. Here the application is directly to the finite native Hamiltonian through its ground-state transform. The tree determinant connection is project-specific.

## Replay and scope

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python commoncone.py

Standalone code uses NumPy, SciPy and SymPy. It performs exact primal/dual cycles and finite-field ranks, integer positive proxy ground certification, 24 full sparse phase inverses, 15 finite-time semigroup evaluations, 12 frequency responses, independent tilted semigroup and all-mode Ward checks, area DP and two QMC comparators, and Gaussian cubes through L128. Numeric solvers may change sub-roundoff details; compare reported residual scales and observables, not exact decimal bit patterns. The all-L statements are finite-component mathematical theorems, not a proof of a nonzero fixed-K compact continuum pole. The leading magnetic tunneling amplitude is not a particle mass. No independent physical scales or gravitational coupling are claimed.
