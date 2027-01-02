# Curved joint gauge supercharge: exact zero vacuum, reciprocal excitation transport, and its unavoidable costs

## 1. What is new here

The previous packet `reciprocal_vacuum_twisted_frames_20270102/mass` established the physical dimer hierarchy, a conditional interacting supersymmetric cancellation, and a rigorous failure of simply adding ordinary electric shifts when the conditional vacua do not coincide. Its `VACUUM_HOLONOMY.md` showed that a positive covariant kinetic term can have a zero-energy ground section only if the vacuum line is transported and its holonomy is trivial. Here the **same joint nilpotent supercharge** generates the electric configuration motion, local paired excitation and a curvature correction. The vacuum line is flat while excitation channels carry noncommuting holonomy. These are finite-dimensional, completely specified comparator models; the matter doublet/cochain ancillas and transport matrices are supplied, not a derivation of the observed Standard Model, 3D photon or gravitational action.

The mathematical mechanism is related to flat superconnections/representations up to homotopy, where a connection on an underlying acyclic complex can have nonzero ordinary curvature compensated by a chain homotopy. See [Arias Abad and Crainic, Representations up to homotopy of Lie algebroids](https://arxiv.org/abs/0901.0319) and [Representations up to homotopy and Bott's spectral sequence](https://doi.org/10.1016/j.aim.2012.12.022). The contribution here is the explicit positive finite Hamiltonian, its compact Gauss quotient and the soft/stiff dimer scaling obstruction, not the general invention of superconnections.

## 2. Exact all-degree curvature repair

At every finite gauge-configuration cell use the matter fiber consisting of one neutral even vacuum and an even/odd excitation pair (each pair member has c internal colors). The vertical matter differential q maps the even member to the odd with amplitude r>0 and kills the other states. Let h map the odd member back with amplitude 1/r; h annihilates the vacuum. Then q²=h²=0 and {q,h}=I-P, where P is the vacuum projection. Matter parity Γ anticommutes with q,h.

Let d be a degree-raising covariant finite configuration-cochain operator with transport matrices preserving this decomposition, commuting with q,h,Γ, and acting as the ordinary flat cochain coboundary on the vacuum. It may have genuine nonzero curvature F=d² on the excitation pair. Define the joint differential

    D = q + d Γ - d² h.

It has total odd degree +1: the last term increases cochain degree by two and lowers vertical matter degree by one. Direct expansion gives D²=0. The q,dΓ anticommutator vanishes; {q,-d²h}=-d²(I-P) cancels (dΓ)²=d². The mixed d³ terms cancel because Γh=-hΓ, and h²=0 kills the last square. No truncation at degree two is required. Thus H={D,D†}/2 is positive with exactly nilpotent joint supersymmetry even though d itself has nontrivial curvature. It is a supplied new parent, not the earlier sum of two separately positive independent matter/electric terms, so it does not contradict the projection obstruction there.

On the paired sector order all even matter states then all odd matter states. For uniform r the exact matrix is

    D = [[d, -d²/r],
         [r I, -d]].

It factors as [[d],[rI]] [I,-d/r], with reverse product zero; it is similar (nonunitarily) to q via S=[[I,d/r],[0,I]]. Hence its cohomology vanishes exactly for any d. This proves strict positivity of H on the excitation sector, without assuming curvature small. On the vacuum sector D=d ordinary coboundary and H the cochain Laplacian. Thus the full zero-mode count is exactly the gauge-configuration complex's Betti number sum. On a contractible complex with finite positive parameters the zero energy is identically zero throughout all admissible smooth variations of the microscopic coefficients retained within this construction; its derivative vanishes as well. No physical metric/lapse dynamics is thereby established. An ordinary periodic square complex for two compact flux angles gives (1,2,1), not a unique vacuum. This extra gauge-form degeneracy is real in this supplied model; simply discarding form degrees would not preserve the full supercharge.

Curvature must act trivially on vertical cohomology: {q,d²h}=d²(I-P) cannot cancel d²P. More generally a curvature canceled by any anticommutator with q acts as zero on q-cohomology, because for q-closed x it is q-exact. The curvature correction is intrinsically costly for soft excitations: this minimal pair requires amplitude exactly ||F||/r. In terms of paired excitation gap ε=r²/2 and ordinary gauge amplitude g with d∝√(2g), this scales like g/√ε at fixed nonzero holonomy. In any degree-two correction K satisfying {q,K}=-F one has ||K||≥||F||/(2||q||), even if the particular inverse-r construction is not used. Thus the supplied repair cannot keep fixed curvature and uniformly bounded correction strengths in the ε→0 limit.

## 3. Explicit curved square complexes and gauge covariance

`curved_supercharge.py` uses a two-color excitation pair and two independent supplied unitary transports exp(iθσx), exp(iθσz). On oriented grid edges, d0 has forward transport difference; d1 is the oriented covariant square curl. The square curvature is Ux Uy−Uy Ux (times the scale 2g, and in the Fourier representation the corresponding phase). The vacuum sees identity matrices. There are open and periodic controls of sides 2 and 3. The total-degree paired complex has middle maps

    A = [r I; d0],
    B = [[-d0, r I],[-d1 d0/r, d1]],
    C = [-d1, r I],

and BA=CB=0 exactly. Local gauges G_v acting on excitation color at the anchor vertex of each cell transform d0,d1 and F by their corresponding left/right cell intertwiners and leave the H spectrum invariant. This is tested on 18 full controls. In the curved periodic 3×3 sample (θ=1.15,g=.08,r=.12), nilpotence residual 2.50e−16; gauge covariance spectral residual 4.00e−15; curvature norm .266604, correction norm 2.22170; matter parity commutator norm 2.360075 and nonzero finite-time transfer probability .0067957 at τ=.07. In the flat controls the H matter-parity commutator vanishes. This identifies actual coupling between gauge form motion and paired matter, not a diagonal conditional phase or factorized flat dressed model.

## 4. Soft and stiff scales in the presence of nonflat curvature

For any Fourier block with c excitation colors, A and C are endpoint maps; B is the middle differential. It factors

    B = [I; d1/r] [-d0, r I].

Its rank is 2c. The product of its nonzero squared singular values is exactly

    det(r²I+d0†d0) det(r²I+d1 d1†).

To see this, the factors have full inner rank; take det of their two Gram matrices and apply Sylvester's determinant identity. In the limit r→0 with square curvature F=d1d0 invertible (hence d0 injective, d1 surjective), the product tends to a strictly positive finite limit. The c largest squared singular values have r² times their values converging to the c eigenvalues of F†F, since rB tends to a single block −F. All 2c nonzero squared singular values are at least r²: the smallest singular value of the first injective factor is at least one and that of the second surjective factor at least r. The determinant product then forces the other c squared singular values to be O(r²), each individually bounded below by r². This is a two-sided asymptotic scaling proof, not a numerical extrapolation.

Thus fixed nonzero curvature simultaneously generates stiff H levels ∼g²/ε **and retains soft levels ∼ε** in paired matter; lifting the correction does not remove the low partners. Twelve exact Fourier block controls use two holonomy angles, two gauge strengths, three pairs of momenta. At r=.003 in the last case the two small squared singular values/r² are 6.55615 and the two largest times r² are .320990, reproducing F singular squares; product ratio equals one to 6e−14. Physical energy is one-half squared singular value. This result is conditional on uniform pair amplitude and invertible F in the tested Fourier block, not a uniform upper bound for arbitrary curved spatial models.

## 5. A compact physical Gauss quotient and unique zero vacuum

To avoid the periodic complex's four vacuum harmonic forms while retaining its exact cyclic electric graph, `filled_flux_complex.py` supplies a filled triangular 2-cell along each three-vertex compact-angle cycle, then uses the product of the two filled triangles. There are 9 vertices, 18 edges, 15 two-cells, 6 three-cells and 1 four-cell (49 total). The cochain complex is contractible. On the first factor with ordered edges i→i+1 mod3, use d0 f_i=U f_(i+1)-f_i, and d1 e=Σ U^i e_i. Its curvature is (U³−I)f_0. On the product, d=d_x(U)+(-1)^p d_y(V), where p is the first-factor cochain degree. Cross curvature records the noncommuting matrices. The vacuum uses U=V=1 and is a unique exact zero mode. The vacuum's degree-zero kinetic spectrum is exactly [0,3g (fourfold),6g (fourfold)]; the extra faces do not change the electric cyclic graph in degree zero. They do supply real additional gauge-form ancilla degrees. This is a choice of a contractible filled configuration complex, not a claim that microscopic dynamics selected these cells.

The compact coordinates can be identified exactly with an actual pure Z3 link Gauss quotient. Take two oriented triangular loops joined at a root. There are six link angle coordinates and five vertices; root-fixed local gauge group size 3⁴. The 729 link configurations reduce exactly to 9 gauge-invariant orbit states, indexed by the two Wilson flux sums mod3. Every orbit has 81 configurations. The explicit normalized orbit basis has coefficients 1/9. Four independent vertex Gauss shifts and two chosen electric cyclic link shifts satisfy the exact orbit embedding/intertwining identities (729 checks each). All other link shifts in a loop induce the corresponding flux shift, as verified on all 4,374 link transitions in the first script. The excitation color matrices are neutral under these Z3 site gauge transformations, so extending the orbit embedding by identity on color/form ancillas gives a physical gauge-invariant D and H. This is a two-cycle **configuration** complex, not a 3D spatial Yang-Mills lattice. The SU2 connection lives over the physical flux configuration labels, not over an independent derived physical weak-isospin field.

Twelve full 245-dimensional controls verify unique vacuum, actual cyclic electric spectrum, exact similarity, nilpotence, H parity pairing. At θ=1.2,g=.17,r=.3, square cross-holonomy distance from identity 1.73739, curvature norm 1.31587, matter-parity commutator norm 4.81402, maximum parity-sector transfer probability .0051944 over τ=.03. The excitation gap .096608 and upper level 11.3134 retain exact even/odd pairing. This is a nonflat interacting joint supercharge with a zero eigenvalue, but it requires extra cochains, supplied transports, and paired excitation degrees.

## 6. Actual flux-dependent dimer gap and reciprocal energy change

For nonuniform positive diagonal R on the finite cochain-cell fiber, define

    q = [[0,0],[R,0]],
    S = [[I,d R^(-1)],[0,I]],
    D = S q S^(-1)
      = [[d,-d² R^(-1)],[R,-R d R^(-1)]].

This proves nilpotence and acyclicity even when R and d do not commute. The degree-one differential on the odd partner is now R d R^(-1), not a plain equal-unitary transport. The generated H={D,D†}/2 is still Hermitian positive, and the physical vacuum sector can independently be the flat filled-cochain complex with unique zero mode. Unlike uniform r, the bare conditional matter operator H_m=diag(R²/2,R²/2) need not commute with H. We test actual reciprocal matter energy exchange.

`variable_flux_dimer.py` builds a supplied 3×3 physical hopping torus with fluxes (2πa/3,2πb/3) in its two cycles. The target 5I plus nearest-neighbor adjacency is positive; a trace-zero mirror −A may be retained in the earlier dimer comparator. Pick its smallest target eigenvalue and take the actual previous 3-state dimer's central positive root f_t(a) with strong bond 1; do not fit a new gap. Conditional amplitudes R=√(2 f_t(a)) depend on the two gauge flux labels. Cochains use the corresponding anchor site's gap. At t=.015, the conditional gaps range from 4.188207e−6 to 1.012272e−5. The curved control (g=.002,θ=.8) yields nilpotence error 1.18e−16, [H,H_m] norm 2.91377e−5. By using the normalized spectral projector onto the maximum eigenvalue of i[H,H_m] (a coherent current control), over τ=.03 the conditional matter energy changes by approximately 8.57e−7 from initial 7.1553e−6, while exact total energy is conserved (numerical error <1e−14). This measures real reciprocal change of a flux-dependent dimer excitation energy, not just a matter-label phase. The entire H has exact positive parity pairing and unique zero on the independent neutral vacuum section. Twelve controls from three t, two g and flat/nonflat angles.

The cost is illuminating: in this sample the stiffest H eigenvalue is 11.5239 despite microscopic gauge g=.002 and conditional gap ~1e−5. The inverse soft-scale curvature correction is not a perturbatively small ordinary electric operator. Moreover requiring unitary transports on both matter degrees while satisfying the exact gauge-degree-one intertwining condition q_b U_+=U_- q_a automatically forces the singular spectra of q_a,q_b to agree; genuine variation of conditional paired gaps cannot obey that simplest requirement. Our nonunitary differential transport evades it, with ordinary unitary time evolution generated by H. This supplies a structured new candidate, not a derivation from the single native exchange rule.

## 7. Exact obstruction to eliminating soft partners by a Gauss constraint

For any finite nilpotent parity-odd D and H={D,D†}/2, on every E>0 eigenspace the operator (D+D†)/√(2E) is a unitary involution and anticommutes with total parity. Thus even and odd multiplicities coincide exactly at each positive energy, not only asymptotically. Any physical Gauss projection reducing D,D† and parity retains this pairing. A projection that discards just one partner cannot be such a physical supersymmetry-preserving sector. This proves an exact no-go for lifting/removing the soft parity partner in this whole algebraic class while maintaining the stated exact supersymmetry, including the nonflat repair. Whether total parity is physical Bose/Fermi statistics needs a separate relativistic construction; nothing here assigns the extra cochain parity to observed particles. Supersymmetry breaking, additional physical constraints not preserving D, or a different vacuum mechanism remains necessary to avoid the full mathematical pairing.

## Replay

Run `python curved_supercharge.py`, `python filled_flux_complex.py`, `python variable_flux_dimer.py` with NumPy and SciPy, preferably OPENBLAS_NUM_THREADS=1. The JSON files are frozen adjacent. Algebraic nilpotence, cohomology, spectral scaling and pairing proofs are exact; eigenvalues, unitaries and currents are checked numerically. The compact 729→9 orbit checks and cyclic shift labels are exact finite arithmetic. No physical hardware, full continuum gauge theory, observed vacuum cancellation or nonlinear gravitational action is claimed.
