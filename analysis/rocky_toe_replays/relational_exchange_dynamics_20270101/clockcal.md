# Minimal same-exchange clock, exact Weyl/spin-one dispersion and doubled helicity charge

The previous nullwalk.py established that four forward unit geometric null spokes of a tetrahedron admit an isotropic projected velocity at most 1/3. This module does not change those unit displacements or count more than one shift per update. It derives a shared maximal isotropic speed from a minimal coin-dimension criterion, and constructs an exact spin-one companion whose transverse frequencies equal the spinor frequencies even away from the continuum limit. A coherent Ramsey comparison uses the actual same integer exchange count in both sectors. The result is a free-wave comparator and a relative operational calibration; it is not a proof that the signed K5 metric is already the physical light cone.

## 1. Minimal coin dimension fixes the common speed

Take the four n_i=(±1,±1,±1)/sqrt(3) with positive sign product. Suppose the +1 selected coin sector has projected velocities v J_j, where J_j is either the Pauli triplet (spinor) or the spin-one Hermitian generators (maximal eigenvalue 1 in either case). The first derivative of a local forward-step unitary gives the velocity matrices as sum_i n_i E_i, where the E_i are positive effects with sum_i E_i=I. Tetrahedron first and second moment identities invert these linear equations uniquely:

    E_i(v)=(I+3 v n_i dot J)/4.

Thus |v|<=1/3. This was previously shown for the spinor; the spin-one argument works identically because the eigenvalues of n_i dot J are ±1 (and additionally 0 for spin one). Now consider the physical coin dimension. All ordered nonzero step differences are distinct, so Fourier coefficient comparison in U†U=UU†=I forces the step matrices to have mutually orthogonal input and output supports, as in nullwalk.py. The selected-sector positive effects compress the output support projectors, so their ranks are bounded by the dimensions of those orthogonal supports. The coin dimension must be at least sum_i rank(E_i). For the spinor, every |v|<1/3 requires at least 8 physical modes (four rank-two effects), whereas |v|=1/3 requires just 4. For spin one the corresponding minimum is 12 versus 8. Standard isometric dilation followed by a coin reflection achieves each lower bound. Hence **the minimum possible coin dimensions force maximum common isotropic speed 1/3**, up to orientation. Under the same four directions and one exchange count, this criterion fixes the speed without choosing different time normalizations. The minimal-carrier principle is a proposed selection hypothesis, not derived from the K5 sign-vacuum Hamiltonian.

## 2. Exact spin-one companion from the SAME four shifts and one reflection

At the positive extremum choose the tetrahedral SIC isometry V:C²→C⁴ with V†|i><i|V=E_i(1/3), P=VV†, C2=2P-I. The spinor step is

    U2(k)=D(k) C2, D(k)=diag(exp(-i k dot n_i)).

Let L be the usual fixed embedding of the symmetric triplet into C²⊗C², and sing the antisymmetric singlet. Define V3=(V⊗I)L, s=(V⊗I)sing, C3=2 V3 V3†-I. The spin-one walk is

    U3(k)=(D(k)⊗I) C3
          =(U2(k)⊗I)(I-2 |s><s|).

This is an eight-dimensional coin using the exact same four forward displacements per tick (the auxiliary two-component factor is not separately translated). The only difference is exclusion of a single onsite antisymmetric reference state by reflection. Compression of the first-qubit Pauli directions to the triplet gives J_j=(sigma_j⊗I+I⊗sigma_j)/2 restricted to Sym², exactly the spin-one generators. Thus V3 has the desired rank-two effects at speed 1/3. This is not two independent propagating physical fermions; it is a symmetric spin representation in the coin, with no claim of composite photon statistics. Existing work constructs Maxwell fields from pairs of Weyl quantum cellular automata in a relativistic regime (Bisio, D'Ariano and Perinotti, https://doi.org/10.1016/j.aop.2016.02.009); standard Weyl automata are described in https://doi.org/10.1103/PhysRevA.96.062101. The particular rank-one reflection and exact one-shift spectral correspondence below is the present comparator.

## 3. Exact finite-resolution common spectrum

If U2 x=lambda x and V†x is nonzero, set y=V†x/||V†x||. Then x⊗y is orthogonal to s because the antisymmetric bilinear contraction of V†x with itself vanishes. It follows exactly

    U3 (x⊗y)=lambda (x⊗y).

If V†x=0, either auxiliary vector works. The full characteristic-polynomial identity additionally follows from the low-rank determinant lemma. Write s_i=exp(-i k dot n_i) and

    a=1-(1/2) sum_i s_i/(lambda+s_i),
    b= -(1/2) sum_i s_i n_i/(lambda+s_i).

Then det(lambda I-U2)=prod_i(lambda+s_i)(a²-b dot b). For U3 the rank-two shift supports give prod_i(lambda+s_i)² times det(a I+b dot J)=a(a²-b dot b), with bilinear (not sesquilinear) b dot b for complex b. Let U0=D(k)(2|uniform><uniform|-I) be the four-dimensional scalar tetrahedral walk. Its determinant is prod_i(lambda+s_i) a. Therefore

    chi_3(lambda)=chi_2(lambda) chi_0(lambda)

globally, including apparent poles by polynomial equality. Extra scalar bands are present; we have not derived an exact local Maxwell Gauss constraint eliminating them, or a microscopic mechanism preparing only the physical branch.

The common spinor phase itself has a simple exact closed form. C2 has zero diagonal and all six offdiagonal moduli 1/sqrt(3) by the SIC Gram. det U2=1, tr U2=0, and the trace of U2^-1 is also zero. Thus the characteristic polynomial is

    lambda^4 - (2/3) sum_(j=1..3) cos(2 k_j/sqrt(3)) lambda² + 1.

The six pair phase sums are ±2 k_j/sqrt(3) because the sum of two tetrahedral directions points along a coordinate axis. The eigenvalues are ± exp(±i theta), with low branch satisfying

    sin²(theta) = (1/3) sum_j sin²(k_j/sqrt(3)).

No momentum-dependent common drift subtraction is needed. Near zero theta=|k|/3+O(|k|³). U3 has exactly these same finite-momentum eigenphases; no matter/light rescaling, separate potential, or separate shift clock is used. This exact relation is stronger than matching a continuum slope. It also does not eliminate extra momentum zeros on folded/global reciprocal charts, the pi bands, or chirality doubling. The selected spin-one pair is the proper continuum helicity pair, not a demonstrated interacting Maxwell vacuum.

### A finite-range preserved spectral constraint

The exact polynomial identity also gives a *local* way to exclude the extra scalar spectrum generically. Define Q(k)=chi_2(U3(k)) explicitly from the closed fourth-degree polynomial above. Both U3 and the Laurent-polynomial coefficients of chi_2 have finite spatial range; Q is consequently a finite-range linear constraint. It commutes exactly with U3, so the subspace Q psi=0 is dynamically invariant. At any momentum where chi_2 and chi_0 share no roots, the kernel is precisely the four inherited bands, of which two are near zero. This condition holds generically: choose the four phases as e^(i pi/4) times (1,i,-1,-i), which have product one and are accessible by real k since the n_i span the zero-sum phase hyperplane. Their first, second and third symmetric sums vanish; chi_2=lambda^4+1 and chi_0=lambda^4-1 are disjoint. Analyticity (or the nonzero resultant polynomial) implies that intersections are exceptional. The 100 tested random momenta all give constraint rank four, commuting residual 1.24e-15.

This is an exact local **spectral** constraint on the free wave, not the physical Maxwell charge or a magnetic gauge symmetry. At common roots it accepts extra modes; at k=0 both polynomials have roots ±1 and the entire eight-dimensional spin-one coin is accepted. Near but not at generic low k it rejects the independent scalar branch while keeping the two low helicities and their pi-sector partners. A proof of universal local Gauss dynamics, harmonic-mode treatment and true gauge interactions is still missing. The constraint is nevertheless derived from the shared polynomial rather than imposed by a momentum-dependent projection alone.

## 4. Doubled topological helicity from the exact eigenstate lift

On a small sphere surrounding zero, the low Weyl eigenline x(k) has V†x nonzero, so its projected normalized line y(k) has the same first Chern number. The spin-one lifted line x⊗y has the tensor-product first Chern number, exactly twice the spinor one. Thus we obtain not merely the same dispersion but distinct correct topological helicity charges of magnitude one (spinor) and two (spin-one). This is the standard addition of line-bundle Chern classes applied to the actual exact lift, related to momentum-space photon monopoles (https://arxiv.org/abs/physics/0402110). Direct oriented sphere triangulation at radius .08, 258 vertices and 512 triangles, gives charges -1,+1 and -2,+2 to 2.3e-15. The sign convention is the orientation chosen in the code. This verifies the two selected transverse branches locally, not full real-field constraints or the absence of other bands.

## 5. Operational clock comparison and precise remaining calibration limit

Prepare the equal coherent superposition of the two normalized low eigenvectors at a fixed supplied momentum k. After N actual applications of the one-step shift/reflection law, its return probability is exactly

    P_N=(1+cos(2 N theta(k)))/2.

The spin-one lifted superposition undergoes precisely the same history probability for the same N, at any resolution where both low eigenvectors are defined. This is a phase-sensitive shared clock experiment, not a match through independently fitted time units. The clock requires preparation and phase-sensitive readout, and is periodic/quasiperiodic; it is not an irreversible register of all past N. Its comparison directly realizes a universal relative cone for the two wave sectors under the proposed minimum-dimension principle. However the original geometric null spokes have speed one per tick while the shared long-wave speed is 1/3. Changing clock units rescales both and cannot remove the factor three. Even defining one clock reading per three ticks gives geometric speed three rather than one in the new units. To interpret the low-mode cone as physical Lorentzian geometry one needs an actual metric-flow/renormalization mechanism, or a different exchange budget. The present candidate effective covariant null tensor in these coordinates is proportional to diag(-1,9,9,9), not the original unit null tensor. No absolute dimensionful clock, Newton coupling, Lorentzian signature selection from dynamics, or universal causal front is derived. The microscopic finite-range path front remains the tetrahedral polytope.

## 6. Replay

Run OPENBLAS_NUM_THREADS=1 python clockcal.py. All assertions passed. 100 random momenta: max unitarity residual 1.66e-15, exact lift residual 2.10e-15, characteristic factorization residual 3.59e-14, closed dispersion residual 5.37e-15. 40 directions at four scales: maximum velocity error falls to 4.77e-6 at radius .02. 48 actual repeated-matrix Ramsey comparisons agree to 4.37e-14. Six positivity/rank budgets and 512 oriented triangles verify minimal-dimension and helicity tests. No external fitted physical parameters or target measured masses are used.
