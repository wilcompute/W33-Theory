# Four-component photon-chord approximants, plus a charge-weighted RG obstruction

This continues the preceding six-generator nearest-neighbor square-root obstruction. It takes two independent routes around it, rather than reinstating the eight-component doubled matter. Repo search for "Anber Donoghue velocity" located analysis/toe_20261211_velocity_rg_and_collision.py, analysis/TOE_20261211_PHASE_LIFT_STAGGERED_GRAVITY_TWISTED_CONDENSATION_INDEX_RG.md (running Yukawa) and analysis/2026-11-27_spectral_compactification_exceptional_magic_spin2.md (identical unit-charge QED flavors, common velocity). The latter already derives the common-mode (N+2)/N exponent. New work below treats arbitrary unequal charge perturbations, including flavor differences, and gives a constructive finite-range arbitrary-accuracy four-component alternative to exact matched scalar square root. Literature: doubler-free improved actions https://arxiv.org/abs/hep-lat/9611010 ; continuum velocity attraction https://arxiv.org/abs/1102.0789 Eq.33; further quantum criticality https://arxiv.org/abs/1510.07650. No priority or exhaustive history claim.

## 1. Arbitrarily accurate matched free dispersion, no extra species and explicit finite support

Take c=1, cubic lattice spacing 1, x_i=sin²(k_i/2). The photon has Ω²=4Σx_i. Choose the degree-M truncated binomial polynomial T_M(x)=Σ_{j=0}^M binom(2j,j)x^j/4^j, for (1−x)^(-1/2). Define f_i=sin(k_i)T_M(x_i), R=Ω²−Σf_i². Because T_M≤(1−x)^(-1/2) on [0,1), R≥0 and R≤12. Each directional residual is strictly positive for x>0, including x=1, so R=0 iff k=0 mod 2π. Rather than adding independent Wilson matrices per direction (which doubles species), approximate the single nonanalytic radial residual square root with the Bernstein polynomial
B_n(y)=Σ_{j=0}^n √(j/n) binom(n,j)y^j(1−y)^{n−j}.
Then use the four-component Hamiltonian
H_{M,n}(k)=Σ α_i f_i(k)+β √12 B_n(R/12).
All four matrices anticommute. H is exactly Hermitian and finite-range, its support in Manhattan lattice distance ≤2(M+1)n (n≥1). Its energy square is exactly E²=Ω²−R+12 B_n(R/12)^2. Since B_n(y)>0 whenever y>0 and B_n(0)=0, the only zero in the Brillouin zone is k=0: one vectorlike Dirac species, no extra corner species or higher-form registers. Its infrared speed equals photon speed by normalization. This is an engineered comparator, not a selected velocity.

### Uniform all-zone bound, proof without numerical optimization

For Y=Binomial(n,y)/n, B_n(y)=E√Y. Jensen implies B_n²≤y; moreover
y−B_n² = Var(√Y) ≤ E(√Y−√y)^2 ≤ E(Y−y)^2/y = (1−y)/n
for y>0, and y=0 trivial. Therefore
0≤Ω²−E²≤min(R,(12−R)/n)≤12/n
on the entire Brillouin torus. In particular every unwanted corner has E²≥4−12/n, so n>3 certifies a nonvanishing corner gap. A family of finite-support single-species models can approximate exact scalar photon dispersion uniformly closely; range grows with accuracy, so this does not contradict the strict nearest-neighbor proof or prove exact matching by any finite-range member.

### Arbitrarily high-order infrared equality

Since binomial coefficients ≤1, the tail bound T∞−T_M≤x^{M+1}/(1−x) gives
R_i=4x_i[1−(1−x_i)T_M²]≤8 x_i^{M+2}/√(1−x_i).
Hence Ω²−E²=O(|k|^{2M+4}), and the relative squared mismatch is O(|k|^{2M+2}). The two parameters independently control infrared order and uniform band agreement. At k=(.1,.1,.1) and n=16, squared mismatches for M=0,1,2,3 are 7.48676e−5,1.40391e−7,2.92268e−10,6.38836e−13. This is a constructive escape from the nearest-neighbor UV obstruction without another species. It does not establish a physical universal c by itself.

### Gauge-dressed extension with reciprocal rotor dynamics

Let X_i=(2I−S_i−S_i†)/4 and D_i=(S_i−S_i†)/(2i) using covariant compact-rotor shifts. For each i, X_i,D_i commute and obey D_i²=4X_i(I−X_i); 0≤X_i≤I. Thus R̂=Σ[4X_i−D_i²T_M(X_i)²] remains positive bounded above by 12I even when different directions do not commute. The Wilson term √12 B_n(R̂/12) is a Hermitian polynomial in a gauge-covariant operator, expanded into finitely many Wilson paths of the same range bound. Every CAR hopping path transfers electric field along the path, conserving Gauss at endpoints and interior. The compact rotor electric energy does not commute with these paths (reciprocity), and the plaquette energy is gauge invariant. Noncommuting directional operators still generate spin-flux commutators upon squaring, so the uniform free dispersion estimate is not an interacting spectral estimate. Finite range increases with target precision; if locality means *fixed* microscopic support independent of demanded UV precision, this family is no solution.

## 2. One-loop unequal-charge common infrared cone: proven basin structure and slow direction

Use Anber–Donoghue Eq.33 near equal speed c=1. Write δ_i=c_i−c_g for massless vectorlike unit-spinor flavors, charge q_i e, S=Σ d_i and d_i=q_i². Their linearized one-loop QED equations in ln μ are
dδ_i/dln μ = (e²/6π²)(2d_i δ_i+Σ_j d_j δ_j),
d(e²)/dln μ = S e^4/(6π²).
The flavor sums follow additivity of one-loop photon polarization and q_i² dependence of fermion self-energy. Higher loops, thresholds, confinement, exceptional lattice matching are not included. Define ℓ=ln(UV/IR) and A=1+S e0²ℓ/(6π²). Then the exact solution of the linearized one-loop truncation is δ(ℓ)=A^{-K}δ(0), K=(2 diag(d)+1 d^T)/S. For all charges nonzero, diagonal similarity by diag(q_i) converts K to the real symmetric positive matrix (2 diag(d)+qq^T)/S. Thus every anisotropy eigenmode converges to a shared speed in the formal infrared (one Dirac flavor exponent 3). A neutral species is not locked by this gauge interaction. For N equal charges the flavor-average exponent is 1+2/N, agreeing with Nov27 mode, but N−1 flavor-relative modes have exponent 2/N. This is the new mode that becomes arbitrarily slow when flavors are added.

Rayleigh quotient bounds:
2 d_min/S ≤ λ_min ≤3 d_min/S.
The upper bound follows from a unit vector along the weakest charged flavor, lower from positivity of qq^T. Adding huge charges cannot accelerate arbitrary species mismatches: it increases S and can make the slow gauge-locking exponent smaller. For the five magnitudes 9,5,1,7,8 (used here as *vectorlike Dirac* controls, not a proof of the repository's chiral five-Weyl target), S=220, measured exponents .01057969687,.25696724963,.48859882230,.65314978580,1.59070444540. The bound on the slow value is [.0090909,.0136364]. Reducing a generic slow-mode amplitude by 10^6 formally requires log10 A≈567, even though the common speed is an IR attractor. This is a statement about the running factor A, not direct log energy or physical viable scales. Under the one-loop model the required log(UV/IR) is proportional to A−1. Equal charges N=5 instead give slow exponent .4 and common exponent 1.4; unit single flavor 3. Thus merely increasing charged degrees of freedom or invoking symmetry of equal cone is not a credible derivation of realistic finite-scale universality. A stronger interacting fixed point, a microscopic speed symmetry, or fewer independent relative directions is needed. This analysis cannot be applied unchanged to chiral anomalies, massive charges decoupling, non-Abelian confinement, or gravitational speeds.

## Replay

dec22aa_prop.js is standalone Node script run in V8. 6655 momentum samples with M=1 and n=4,8,16,32,64: all satisfy uniform exact bound. Maximum sampled squared discrepancy 1.04228,.563762,.294611,.150845,.075818 respectively, min corner energies 1.74910,1.90840,1.96478,1.98362,1.99201. Exact theorem controls unsampled momenta. The script also checks Rayleigh bounds and returns Jacobi eigenvalues for charge matrix. No repo push by worker, no direct coupled many-body or nonperturbative RG simulation. The common continuum cone exists in the supplied model, but neither microscopic exchange scale nor emergent coupling has been derived from the exceptional information system.