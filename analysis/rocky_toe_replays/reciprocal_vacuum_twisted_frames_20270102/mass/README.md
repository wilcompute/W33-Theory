# Dimer vacuum, exact interacting SUSY cancellation, and the cost of reciprocal dynamics

## Prior work and scope

The [previous dimer packet](https://github.com/wilcompute/W33-Theory/tree/b7ef5465da5f8c3d48f8f9890086021623c9020a/analysis/rocky_toe_replays/reciprocal_dimer_memory_20270102/mass) established cubic vacuum-relative gaps, exact zero-node inertia, matching local lapse response, and topology preservation, but not absolute vacuum-energy cancellation. Repository searches found a particularly relevant earlier proof, [Paired vacuum: supersymmetric parent and a full-frequency gravity obstruction](https://github.com/wilcompute/W33-Theory/blob/8a3aed03264fe11572c7a136d801d111a8b4c381/analysis/rocky_toe_replays/physical_discriminators_20261230/vacuum.md). That proof already constructs the general quadratic supersymmetric oscillator/fermion pairing and establishes nonzero dynamic strain inertia but no static stiffness. We do not claim this general construction is new. Here we connect it to the **actual dimer hierarchy**, extend it to genuine bounded nonlinear interactions with a nonperturbative gap comparison, and quantify two obstructions (soft partner lifting and ordinary reciprocal electric dynamics). The mathematical background is [Witten, Supersymmetry and Morse Theory, JDG 17 (1982) 661–692](https://doi.org/10.4310/jdg/1214437492). Supersymmetry is supplied, neither derived from W33 nor claimed observed.

## 1. Exact absolute background cancellation without changing the dimer gap

For a real symmetric target A of n orbitals take the previous dimer parent

```
H_d(N)=[[0,T,0],[T,0,D],[0,D,B]]
T=t diag(N), D=K diag(N), B_ij=t A_ij (N_i+N_j)/2.
```

Assume positive N and K,t; H_d invertible. For symmetric target with zero diagonal (or trace-zero balanced onsite blocks), Tr H_d=0 at every allowed N. Introduce a physical real canonical oscillator x,p per fermion orbital (not an actual photon identification), let M=diag(N,N,N), W=M^(-1/2) H_d M^(-1/2), and define a scalar superpotential S(x)=x^T W x/2. The local odd charge and Hamiltonian are

```
Q=c† M^(1/2) (p-i ∇S), Q²=0,
Htot=1/2{Q,Q†}
    = 1/2[p^T M p+(∇S)^T M (∇S)]
      + c† M^(1/2) Hess(S) M^(1/2)c
      -1/2 Tr(M Hess(S)).
```

The components of p−i∇S commute because Hess S is symmetric; the formula follows by CAR and CCR. Q changes fermion number by one; Htot preserves it. For this quadratic S, the fermionic parent is exactly H_d with the symmetric-ordering term −Tr H_d/2, which vanishes identically for the stated trace-zero targets. No state-dependent subtraction is used. The bosonic stiffness W M W is a positive local sum of squared linear fields; it extends range by at most a factor two. Under uniform lapse scaling N→aN, W is unchanged and the *entire physical Hamiltonian* scales by a, not just its energy differences.

At fixed N, perform x=M^(1/2)y, p=M^(-1/2)π, followed by a real orthogonal eigenbasis of H_d. There are n_d=3n oscillator frequencies ω_i=|ε_i| with ε_i eigenvalues of H_d. The fermion vacuum fills exactly ε_i<0. Hence E_vac=0 identically on every invertible parameter region, owing to the positive boson zero points canceling the signed fermion contribution. The physical excitations each cost ω_i and occur both as fermion particle/hole and boson quanta. This includes the exact cubic dimer branch f_t(a) from the previous pass. For any local lapse or strain η preserving invertibility, the vacuum expectation of ∂ηHtot vanishes; the bosonic and fermionic excitation derivatives are equal because their excitation branches are the same signed absolute eigenvalue. This is a *physical background-relative source test with the background itself zero*, conditional on the supplied SUSY parent. It is not arbitrary normal ordering of the dimer sea alone.

The 12 random real dimer controls include arbitrary unequal lapse, target sizes 2,4,6,8 and t=.1,.03,.01. We independently evaluate the actual fixed-coordinate covariance derivatives. Write K_b=WMW, P_− the filled projector and |H|=sqrt(H²). The vacuum covariances are

```
X=1/2 M^(1/2)|H|^(-1)M^(1/2),
C=1/2 M^(-1/2)|H|M^(-1/2).
stress_b=1/2 Tr(C dM + X dK_b),
stress_f=Tr(P_- dH)-1/2 Tr(dH).
```

For a positive signed mode u of energy E, the extra covariances are δX=M^(1/2)uu^T M^(1/2)/E and δC=E M^(-1/2)uu^T M^(-1/2). The maximum vacuum stress cancellation residual is 1.38e−13, bosonic vs fermionic excitation stress residual 1.93e−13, and uniform lapse source-sum residual 1.77e−15.

**Cost:** one independent oscillator per *real* fermionic orbital, with unbounded local Hilbert dimension. An exact CCR representation on a finite local Hilbert space is impossible by taking the trace of [x,p]=iI. The present construction does not derive such oscillators from a finite exchange primitive; finite Fock projection is a controlled diagnostic only. Moreover every low fermion excitation has a low bosonic partner. This is not compatible with simply treating all partners as heavy and retaining this exact cancellation.

## 2. Exact zero-mode and complex-target boundaries

A true zero eigenvalue of H_d causes a free bosonic coordinate (and fermion zero mode), so on the line there is no normalizable joint ground state. One can use a finite-volume twist eliminating exact k=0, or add a trace-zero target mass regulator. We test A=diag(μ,−μ), with μ=1,.1,.01,.001 and t=.1; the zero vacuum energy holds for μ>0 while the covariance of the limiting soft oscillator diverges as 1/(2|f_t(μ)|). Thus neither a normalizable massless finite-volume vacuum nor its removal is demonstrated by setting μ=0 in the gapped formula. Compactifying the zero coordinate would change the model. In an unbounded volume the infrared measure and Hilbert representation would need separate analysis.

For Hermitian complex H, the realification

```
R(H)=[[Re H,−Im H],[Im H,Re H]]
```

is real symmetric. Its complexification is unitarily H⊕H*; we verify the direct block isometry and exact duplicate spectra on three random complex controls. The construction then supplies twice as many physical oscillator *and* fermion modes. For a real-space complex hopping graph the partner Bloch block is H(−k)*, so for example its first Chern number in 2D is opposite that of H(k); it cannot be represented as one chiral copy. Higher Chern classes transform according to degree, and we make no no-mirror claim. The previous dimer topology theorem for the original one-body target remains valid, but this extra SUSY completion has additional conjugate degrees of freedom. A general complex one-copy local oscillator pairing is not established.

## 3. Nonlinear interacting extension and exact gap stability

Choose now Sλ(x)=x^T W x/2+λ V(x), with smooth real V bounded together with its first and second derivatives. A sum of functions on individual addresses or bounded local neighborhoods makes the supercharge and Hamiltonian local in the physical graph. For uniform N rescaling, Sλ remains unchanged if V,λ are supplied fixed; therefore Htot still scales exactly. Nonlinear gradient and Hessian terms couple bosonic displacement and fermion density/hopping and cannot be replaced by a prescribed static frequency shift.

The crucial exact statement uses the Witten differential. Set B=e^(λV). Then

```
Qλ = B^(-1) Q0 B,  κ(B)=||B|| ||B^(-1)|| = exp(osc(λV)).
```

This bounded invertible multiplication maps domains and kernels, and intertwines images, so the L² cohomology of Qλ is identical to that of Q0 in every fermion degree. This argument on the noncompact configuration space requires a normalizable gapped quadratic starting point: invertible W. Since ∇Sλ differs from Wx by a bounded term, its positive squared norm grows quadratically at infinity; Hess Sλ is bounded. Thus the deformed Laplacian is confining with compact resolvent and harmonic representatives of the closed-range Hilbert complex. Its zero-energy eigenspace is exactly one-dimensional, in degree equal to the number of negative eigenvalues of H_d. It is an interacting continuation of the filled dimer vacuum, not merely cancellation of free Gaussian energies.

Further, every ordered *positive* excitation eigenvalue in each fermion degree obeys a multiplicative comparison with the quadratic parent. Let Q_i be the differential from degree i to i+1. On its domain modulo the kernel use the singular-value Rayleigh quotient ||Q_i ψ|| / dist(ψ,ker Q_i). B maps the deformed kernel onto the old kernel, and the numerator and quotient norms compare with condition number κ. The minmax singular values therefore obey

```
κ^(-1) σ_j(Q0,i) ≤ σ_j(Qλ,i) ≤ κ σ_j(Q0,i).
```

The positive Laplacian spectrum in degree i is the multiset union of σ_j(Q_i)^2/2 and σ_j(Q_(i−1))^2/2 (coexact and exact components). Sorting preserves the bound; hence

```
exp(−2 osc(λV)) E_j(0) ≤ E_j(λ) ≤ exp(2 osc(λV)) E_j(0)
```

for the ordered positive eigenvalues at fixed degree. This supplies nonperturbative finite-system stability of all cubic gap orders for fixed bounded interactions even as t→0. For local V summed over volume the bound is exponentially volume-dependent, so this does not certify thermodynamic gap stability, dispersion, or the common cone at fixed coupling. The vacuum is still identically zero throughout the gapped parameter regions, now including its nonlinear interactions. Positive excitations are paired by Q+Q† across fermion parity; the exact supersymmetric degeneracy remains a physical cost.

Numerical check: directly project the actual three oscillator / three fermion channel of the dimer (a=1), V=1−cos(x_s), on harmonic eigenfunctions. Pair with the conjugate signed block a=−1 to keep total fermion trace zero; equivalently one can use a real bipartite trace-zero target for the exact theorem. The matrix elements of e^(iαq) are calculated via Laguerre integrals, not exponentiation of truncated quadratures. The expansion of the deformed Hamiltonian at M=I is H0+λ[(Wx)_s sin(x_s)+cos(x_s)(c_s†c_s−1/2)]+λ² sin²(x_s)/2. This is checked in the physical occupation sectors of the block. Finite Ritz cutoffs 5,7,9 give up to 2187 states per sector at λ=.12. At t=.3,.15,.075, the first partner gap divided by the free gap is respectively 1.0224220, 1.0130730 and 1.0068441, well in the exact comparison interval [e^(−.48),e^(.48)]. The vacuum Ritz energy at cutoff 9 is at most 8.51e−11 and the adjacent-sector partner mismatch at most 7.35e−11. The exact zero energy and gap comparison are analytic statements about the full infinite oscillator Hilbert space; the finite numerical truncations do not alone prove them.

## 4. A quantitative obstruction to decoupling the bosonic partners

Keep H_d fixed, add a positive central-coordinate boson stiffness μ_s² N only. This is standard soft mismatch in this model (not a claim of field-theory soft breaking). The exact vacuum remainder in the trace-zero case is

```
E0 = 1/2 sum_i (ω_b,i−|ε_i|).
```

Order both frequency lists increasingly. Since the dynamical matrix H_d² increases by a PSD perturbation, each ω_b,i≥|ε|_(i). Thus the remainder is at least one half the total raised frequencies on *any* chosen subset, and cannot vanish if any partner is lifted. Under uniform N scaling with the indicated μ_s² N stiffness, E0 is also the exact uniform-lapse vacuum response. For two equal target branches A=[[0,1],[1,0]], with t=.02 and μ_s=.08, the fermionic gap is 7.9968e−6, the lightest oscillator frequency .0799839, and the vacuum response .0799772, more than 10,001 times the fermion gap. For t→0 at fixed positive lift, cubic suppression makes the relative mismatch grow as t^−3. This excludes this uncomplicated positive stiffness partner-heaviness repair, not all possible supersymmetry breaking or alternative vacuum mechanisms.

## 5. Dynamic gravitational source remains distinct

Exact zero frozen vacuum energy at every geometric parameter implies zero static strain stiffness (all its parameter derivatives vanish). It cannot by itself furnish a spatial Einstein curvature energy. The earlier paired-parent paper derived a full finite-frequency positive strain kernel and an identically vanishing mixed lapse–strain kernel for its matched model; these are not an ADM constraint. Here uniform strain H→(1+s)H on the actual dimer parent tests the consequence of a cubic low frequency. For a quadratic matched pair and M=I its low-branch contribution is

```
K(iν)=ν²/2 sum_j ω_j/(4ω_j²+ν²),
lim_(ν→0) K(iν)/ν²=sum_j 1/(8ω_j).
```

Indeed each normalized two-boson state has excitation energy 2ω_j and strain vertex magnitude ω_j/sqrt(2), with static contact term removed. For the six light signed modes of the three native target gaps, the inertia diverges as t^−3: at t=.02 it is 4.24175e7, with t³ times inertia 339.33995. But at fixed nonzero ν the same light-branch K(iν) tends to zero as t³ (at ν=.01,t=.02, 3.91818e−6). Finite-time response and the derivative expansion therefore have sharply noncommuting weak-dimer/gap limits. This is an explicit limitation on using an enormous low-frequency positive coefficient as a derived instantaneous gravitational kinetic term. No nonlinear geometry dynamics is supplied.

## 6. Ordinary reciprocal electric coupling breaks the exact cancellation

A further exact obstruction tests whether coupling the now zero-energy matter vacuum to an independently dynamical compact link preserves its cancellation. Consider a single Z3 link configuration basis |l> (l=0,1,2), paired matter Hamiltonian H_l obtained by the hop phase exp(2πil/3), and its unique exact conditional vacuum Ω_l. Use two physical target sites, K=1, target B/t=[[0,phase],[phase*,0]], and the full realification to make the SUSY model local. This has 12 real fermionic modes and 12 oscillator coordinates. Let Δ=min|ε|>0; all link-conditioned spectra coincide by unitary gauge conjugation. Then

```
H_matter= sum_l |l><l|⊗H_l ≥ Δ (I-P),
P=sum_l |l><l|⊗|Ω_l><Ω_l|.
```

The actual positive electric operator on that quantum link is e(I−R), e>0, where R=|+><+|⊗I with |+>=(|0>+|1>+|2>)/sqrt(3). This is the centered qutrit electric energy (zero on the zero-electric eigenstate; cost e on both nonzero electric states). The matter vacua rotate under local gauge transformations; a dressed neutral superposition sum_l |l>Ω_l/sqrt(3) is gauge invariant because the common global rotation preserves the unique ground (the determinant on the occupied realified subspace is +1). Electric energy is a genuinely reciprocal independent link dynamics; no prescribed background phase remains.

If the Ω_l are not all collinear, there is no vector in both zero-energy subspaces. More quantitatively, on P the matrix of PRP is Gram(Ω_l)/3, so set r²=λ_max(Gram)/3<1. The standard two-projection decomposition, or the norm bound ||PR||=r, gives the positive operator inequality

```
H_joint ≥ [Δ+e−sqrt((Δ−e)²+4Δe r²)] I/2.
```

For example, in a two-dimensional principal-angle plane with angle arccos r, the trace of Δ(I−P)+e(I−R) is Δ+e and its determinant is Δe(1−r²); all other planes give no smaller lower root. The bound holds on the whole link/matter Hilbert space, hence also on the chosen physical gauge-invariant sector. Conditional background SUSY cancellation alone is therefore insufficient to yield a zero absolute reciprocal vacuum.

Overlap calculation uses normalized oscillator ground Gaussian with kernel |H_l| and filled Slater subspace V_l. Their overlap is the exact product

```
g_ij=2^(n_d/2) [det(K_i)det(K_j)]^(1/4) / sqrt(det(K_i+K_j))
     * det(V_i^T V_j), K_i=|H_i|.
```

The link gauge transformation rotates real coordinates and occupied fermions. We also obtain two gauge-invariant upper bounds, from the dressed matter-vacuum state (electric cost e[1−sum(g_ij)/9]) and the product zero-electric link with normalized invariant matter superposition sum_l Ω_l. For the latter, transition covariance X_ij=(K_i+K_j)^(-1), momentum covariance K_j X_ij K_i, and fermion transition density V_j(V_i^T V_j)^(-1)V_i^T give explicit Rayleigh matrix elements and normalization. Both upper bounds are variational, not the exact ground eigenvalue.

In 12 actual controls e=.05,.2,1 and t=.2,.1,.05,.02, the Gram is positive non-collinear; at t=.02,e=.2 one finds r²=.49506537, Δ=7.9968e−6, E_joint≥4.03778e−6 (0.504925Δ), and best upper bound .0307581. So even though each fixed-link matter parent has identically zero absolute energy, allowing ordinary electric transitions restores nonzero background energy at least on the cubic particle scale. The true value could be bigger. Exact SUSY would have to include gauge degrees and their own partners in the supercharge, rather than adding an independent electric term afterward. That is a new concrete target, not already solved. No interacting chiral single-copy continuum or cosmological stress result follows.

## Reproduction and limitations

Run, with NumPy/SciPy, e.g.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python susy_dimer.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python nonlinear_susy.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python reciprocal_susy.py
```

The corresponding frozen JSON documents deterministic finite checks. Analytic identities and conditional finite-system comparisons are the primary results. The oscillators, Witten supercharge, matching lapse normalization, dimer graph, and regulator are supplied. There is no derived native finite-cell SUSY, observed supermultiplet spectrum, mirror-free interacting chiral theory, autonomous gravity constraint, or experimental cosmological constant claim.
