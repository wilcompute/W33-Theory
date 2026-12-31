# Winding-cell propagation, geometric gauge links, and an exact local gate obstruction

Baseline 49bbb38 (Life v0.88, causal memory, quiet heirs and chiral cell). The preceding mass packet derived the exact n chiral zero modes of an internal two-dimensional polynomial-mass Dirac operator, with n=3 a gapped qutrit comparator. Here the two variables of that operator are internal configuration coordinates. We add a separate physical spatial propagation direction, derive a factorized spectrum, examine ordinary lattice doubling and anomaly cancellation, and distinguish exact geometric rotations from arbitrary local multiplication controls. No physical spacetime or gauge dynamics is derived from the record law.

## 1. Exact propagation of chiral qutrits and massive internal towers

Let Q be the internal self-adjoint supercharge for W=g(x+i y)^n and C the grading, so {Q,C}=0, the internal Hamiltonian Q²/2 is confining, ker Q is n-dimensional and has C=-1. Its first nonzero Q magnitude μ is sqrt(2 times the first distinct eigenvalue of Q²/2). Introduce a separate physical two-component Weyl operator D=Σ_i σ_i p_i (or σ·Lk with L^T L=G positive). Define
    H_phys=D ⊗ C + I ⊗ Q .
Then H_phys²=D²⊗I+I⊗Q² exactly. Every internal zero mode propagates as -D, giving n identical-handed Weyl components with omega²=k^T G k. Each nonzero ±m internal pair forms a four-component massive Dirac dispersion E²=k^T G k+m², with C acting as the chirality exchange on Q eigenvectors. The zero-mode sector is invariant under H_phys without adiabatic approximation. If G is supplied as the prior Hodge-Maxwell inverse metric, the continuum quadratic cone is shared, for both the massless flavor multiplet and massive towers. This equality is conditional on that choice of physical spatial operator, not a derivation of it.

The verifier uses the exact finite algebra of three negative-chirality zeros and two massive pairs, retaining first mass μ≈1.61536074 based on the previous n=3 Galerkin value; it is not a claim to exact numerical continuum eigenvalues. On 48 momenta with a supplied anisotropic SPD G, maximum dispersion residual 5.78e−15. The general spectral factorization follows from anticommutation and applies to the full unbounded internal operator as well.

No chiral-odd deformation of the isolated internal Fredholm operator can generate masses for all its index-protected zero modes while preserving the index. A Dirac mass requires partners, e.g. the opposite winding. The excited dimensionful physical mass also retains the prior cutoff/scale problem: if internal length is refined with unit gap unchanged, its mass grows inversely with that length; the massless triplet can survive this decoupling but no finite observed hierarchy follows.

## 2. Exact static gauge propagation and what it supplies

On a finite physical spatial lattice take oriented link unitaries acting on the internal space, commuting with C and Q. For static links, the Hermitian nearest-neighbor Weyl operator is D_A=Σ_j σ_j (T_j−T_j†)/(2i) in lattice units, where T_j is covariant translation. Then H_A=D_A C+Q obeys H_A²=D_A²+Q², since D_A commutes with both C,Q. The zero-mode invariant subspace carries -D_A. All other internal sectors satisfy |E|>=μ, independently of the choice of links. Sitewise changes of internal frame that commute with C,Q conjugate the link operators and Hamiltonian exactly.

One can realize arbitrary logical U(n) links by choosing U_l=(I-P0)+P0 V_l P0 for any V_l∈U(n), P0 projector onto the analytic zero modes. These are unitary commuting links; however P0 is an internal integral operator, a supplied nonlocal control. Physical hopping is nearest-neighbor, not necessarily local in internal coordinates. Random SU(3) static links on a 3³ physical torus (378-dimensional finite internal comparator) give exact-square residual 4.44e−16, all massive levels above μ, squared-spectrum residual 7.11e−14, local gauge covariance residual 1.24e−16. This does not establish an interacting quantum compact gauge vacuum. If link dynamics is later included in a separate Hamiltonian H_g, the block decomposition can remain exact, but the above squared-energy identity does not apply to H_A+H_g because H_g generally does not commute with D_A.

## 3. Exact geometric U(1) transport without a spectral projector

There is an intrinsic alternative for the isotropic winding cell. With gamma matrices as in the prior report, Σ3=I⊗σ3 and angular momentum L_z=−i∂θ, the differential rotation generator
    J=L_z+(1+n C)Σ3/2
commutes with Q and C. Indeed on positive and negative chiral components respectively J_+=L_z+(n+1)σ3/2 and J_-=L_z+(1−n)σ3/2. The matrix of D_int within Q has entries W,p_-,p_+,-W*, shifting angular momentum by +n,-1,+1,-n. Each entry intertwines J_+ with J_- exactly. Thus e^{iθJ} is a simultaneous rotation of internal coordinates and spin phases, preserving every internal spectral level without P0. Link this generator to physical neighbor translations and the exact static H_A spectrum proof applies.

On the analytic zero modes, with angular labels l=0,...,n−1, the eigenvalues are
    j_l=l−(n−1)/2.
For n=3 the logical qutrit charges are exactly −1,0,+1, as for the spin-1 J_z recovered from compressed coordinates. This is an exact geometric subgroup, not a native derivation of electromagnetic charge. It evades the internal multiplication obstruction below because it acts by coordinate pullback, generated by a local differential operator. For even n one may use the doubled generator for integer charges (or its spin double cover). For all n the charge sums Σj_l=Σj_l³=0, so an isolated same-handed continuum multiplet under this geometric U(1) passes the perturbative mixed gravitational and cubic Abelian anomaly tests. For n=3 the two opposite-charge fields form a vectorlike charge pair and the remaining field is neutral, not a realistic genuinely chiral Abelian spectrum.

The verifier checks 672 exact integer angular intertwining identities for n=1,...,8 and l=-10,...,10, all charge anomalies. An eight-site physical ring with random geometric U(1) links and a finite internal tower-pair comparator gives square residual 1.78e−15 and massive gap at least μ. Massive pairs are assigned identical J within each pair, as follows from [J,Q]=0; the sampled numerical tower charge choices are illustrative, not the true full excited eigenstate charges.

## 4. Why a chiral-odd Wilson term cannot remove the unwanted corners

On a cubic spatial lattice replace k_i by sin k_i. There are 8 zeros at k_i in {0,π}; each realizes n identical Weyl components with alternating handedness sign −(-1)^(number of π coordinates), giving vanishing net chirality. The Nielsen-Ninomiya theorem is established for local lattice fermions (https://doi.org/10.1016/0550-3213(81)90361-8). Our model has an especially direct internal-index obstruction to the obvious repair.

Add any bounded, Hermitian chiral-odd Wilson term B(k) to Q, preserving {Q+B(k),C}=0. The unbounded internal chiral block is Fredholm by confinement and its off-diagonal index is stable under bounded perturbations relatively compact in the graph norm (compact resolvent makes B(Q+i)^−1 compact). The index n therefore forces at least n kernel vectors at *every* momentum where the physical derivative vanishes. In particular all eight corners remain. In a finite internal surrogate with n more negative than positive chiral dimensions this is simply rank-nullity for the off-diagonal block. The numerical test uses an arbitrary random chiral-odd matrix multiplied by Σ_j(1−cos k_j); all eight corners retain exactly three internal zero modes and six physical spinor zero coordinates, all with negative internal chirality. Thus preserving the internal index has not solved spatial doubling. Changing the operator class (e.g. boundary anomaly inflow, nonlocal overlap operator, interacting mirror sector) would require separate proof.

One other attempted shortcut fails: a scalar energy shift m(k)I with m(0)=0, m(k_corner)>0 moves the unwanted corner energy away from zero but creates a zero crossing on the descending Weyl branch. For the usual continuous Wilson scalar shift of order k² near the origin, E_-(k)=m(k)−|sin k| is negative sufficiently close to origin and positive at the lifted corner; it must cross zero along a connecting path. A generic such crossing becomes a Fermi surface, not a removal of unwanted zero quasienergy.

Gauge anomalies further constrain interpretations. If the three modes form a single Weyl fundamental of logical SU3, the cubic invariant is nonzero: Tr(T8³)=−1/(4sqrt(3)) for T8=diag(1,1,-2)/(2sqrt(3)); the physical chirality contributes an overall sign. A single such continuum multiplet is anomalous as a dynamical SU3 gauge theory. Massive pairs are vectorlike and cannot cancel it. The exact finite-lattice covariant links are consistent with the cancelling extra spatial nodes; removing them without anomaly cancellation/inflow is not justified. The anomaly-free geometric U(1) subgroup above avoids this particular issue but not the spatial doubling obstruction. Opposite internal winding can cancel the continuum SU3 anomaly by supplying an opposite-handed fundamental, giving a vectorlike pair.

## 5. Strong internal locality obstruction and exact operational fidelity formula

Could the local internal coordinates implement full SU(n) transport exactly without P0? For any r>0 let E(r,θ) be the 2 x n evaluation matrix whose columns are the normalized negative-chirality zero-mode wavefunctions. Its columns have angular components (f_l e^{ilθ},i h_l e^{i(l−n+1)θ}), with f_l,h_l>0 for positive r from the exact Bessel formula. Thus G=E†E has entries
    G_lm(r,θ)=g_lm(r) e^{i(m−l)θ}, g_lm(r)>0.
If a pointwise unitary multiplication U(r,θ) exactly preserves the zero-mode subspace and induces logical V, then U E=E V, implying V†G V=G at every point (also if U acts on full four internal components using the embedded E).

The highest positive angular Fourier offset of G is a nonzero multiple of E_(0,n−1). Its adjoint isolates the conjugate matrix unit. Thus any matrix commuting with every G commutes with these units and with E_00. For each lower offset l>0, multiplying its coefficient on the left by E_00 yields a nonzero multiple of E_(0,l). Their adjoints and products generate the full matrix algebra. Consequently the common commutant is only scalars, for every n>=2. No nontrivial logical unitary can be implemented exactly by an internal pointwise multiplication, even if that multiplier is unrestricted and depends on both coordinates. In particular exact SU3 control needs derivatives/coordinate transformations (such as J), nonlocal P0, or dynamics outside the protected zero subspace. This does not prohibit adiabatic shape holonomy.

There is a sharper operational version. For target logical V, choose any pointwise unitary U and test with an ideal maximally entangled state of logical zero modes and an external reference. The desired target fidelity is
    F_ent = |∫ Tr(V† E† U E)|²/n² .
The exact maximization over unrestricted measurable pointwise U uses the polar decomposition at each coordinate:
    F_ent,max = [ ∫ ||E V† E†||_* /n ]² .
Here || ||_* is the trace norm; the optimum can align phases independently at each point and a measurable polar completion exists. This is not a mere lower bound on an implementation, but a sharp upper bound within multiplication controls. The integral uses the normalized analytic zero modes. For a nonscalar V the exact commutant argument guarantees strict inequality below one: pointwise HS error is nonnegative, and equality in the normalized overlap would require U E=E V almost everywhere. Since G is analytic for r>0, equality almost everywhere would force the same common commutant. This bound is not meant for multi-step unitary processes interspersed with Q evolution or for differential control pulses.

Numerical quadrature of the exact trace-norm formula for n=3 gives:
    target                 optimal overlap     optimal entanglement fidelity
    cyclic shift X         0.7535433085        0.5678275178
    clock Z                0.3122622794        0.0975077312
    Fourier F              0.5586130543        0.3120485444
    diag(1,i,-i)           0.4376558161        0.1915426133
    identity               0.99999999999988   0.99999999999976
Grid refinement 1024x128 to 2048x256 changes the overlaps by less than 1e−7; total mode normalization agrees with 3 to 3.6e−13. These are ordinary numerical quadratures of an exact expression, not interval-enclosed numerical maxima. A separate commutant rank test at one positive radius across 2n−1 angular samples yields rank n²−1 for n=2..6, consistent with the exact proof.

The gap-preserving U(1) rotation J supplies a useful constructive contrast: its exponential is not pointwise multiplication and can implement the diagonal clock on the qutrit exactly using a coordinate pullback. The projected SU3 controls from the prior packet (x,y,r²) require weak perturbative projection and do not contradict the strict pointwise exact gate bound.

## 6. Discrete ticks and mass refinement scope

This Hamiltonian gives continuous-time self-adjoint local *physical spatial* dynamics, not a strictly finite-range one-tick update. Exponentiating it can introduce tails. A unitary tick U=exp(−i Δt H) also aliases energies modulo 2π/Δt; even a positive internal gap does not imply a quasiphase gap (e.g. Δt=2π/μ aliases the first massive rest level exactly). A uniform sharp Floquet pole needs an independent finite-frequency/branch argument; the model does not provide it. No physical mass or charge normalization, anomaly-free full Standard Model, autonomous geometry law or continuum TOE has been derived.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python mass.py. Exact algebra proved separately; numerical test uses a finite internal comparator and analytic zero-mode quadrature. All assertions passed.
