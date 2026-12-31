# Microscopic tetrahedral orientation: real virtual exchange produces biquadratic flavor and signed volume

In parallel commit eabe97f (Life v0.124, section exchange selection, L1564), the tetrahedral spin-one singlet furnished comparison matrices D,B with a signed volume i[D,B]. The supplied comparison H=B+aB²+b i[D,B] has the cubic mixing invariant Im(H01 H12 H20)=5ab(a-1)/3. This pass derives the biquadratic and volume coefficients from a **single real microscopic selector-exchange model** with two virtual channels and ternary orientation memory. A strict variational theorem determines energetic selection of oriented sectors at finite coupling, but not the absolute sign of orientation. The parameters and spin assignment remain supplied.

## 1. Actual four-spin tensor space

Construct four spin-one sites, physical spin Hilbert dimension 3^4=81. The total spin singlet has dimension three by direct total-spin-Casimir projection. On that space define D=S1·S2 and B=S2·S3. In the D-ordered intermediate spin basis the physical eigenvalues are (-2,-1,1). An orthogonal choice of signs in the real singlet eigenbasis agrees with the 6j recoupling in the parallel report:

 D=diag(-2,-1,1),
 B=[[0,2sqrt(3)/3,0],[2sqrt(3)/3,-1/2,sqrt(15)/6],[0,sqrt(15)/6,-3/2]].

Direct multiplication of the full 81-dimensional spin matrices confirms

 i[D,B] = sum_(a,b,c) epsilon_abc S1a S2b S3c

on the singlet (indeed the spin commutation identity holds on the full space). Its eigenvalues are 0,+/-sqrt(3). Thus the volume operator is an actual scalar spin chirality, not merely a numerical imaginary matrix added to generate CP-odd mixing.

Introduce a three-state selector with ground |0> and two excited channels |1>,|2> of energy Delta>1, and a ternary orientation clock with real cyclic shift X. Supply real couplings from selector ground to the two excited states,

 M1=g B + h X D,   M2=g B - h X† D,

with the Hermitian conjugate return amplitudes. The direct ground-selector spin operator is B; excited selectors have Delta I. These are actual spin-exchange and selector-transition operators (tensor products), gauge-neutral and spin-rotation invariant. All full spin matrices entering the dot products are real in the chosen representation. The full 81×3×3=729 physical matrix is therefore real symmetric; no explicitly complex coupling was supplied. The verifier constructs that full matrix at a control setting and tests invariance of the 27-dimensional singlet/selector/clock subspace. This is an engineered controlled exchange with two interference paths; no claim that the elementary W33 dynamics uniquely generates it.

## 2. Virtual return derives a constrained family of flavor comparison operators

X commutes with the parent, so in its Fourier eigenstate with eigenvalue w=exp(2pi i k/3), k=0,1,2, the two channel matrices are gB+h wD and gB-h w*D. Summing their squared matrix elements gives

 C_k=M1†M1+M2†M2
    =2g² B²+2h² D²-2gh Im(w) i[D,B].

The real anticommutator contribution cancels exactly between the channels. The signed one adds. At leading virtual order the low-selector operator is B-C_k/Delta,

 H_eff=B+aB²+zD²+b i[D,B],
 a=-2g²/Delta, z=-2h²/Delta, b=2gh Im(w)/Delta.

The extra D² is a real diagonal term in the reference D basis and therefore does not change the triangle's imaginary product. It does change mixing angles and energy eigenvalues and must not be discarded. In the oriented k=±1 sectors b²=(3/4) a z, and a,z<0; k=0 has b=0. Thus the original supplied parameters are narrowed by a microscopic interference relation, not all freely chosen. Neither their common scale nor g/h is fixed here.

The original invariant holds exactly symbolically even with zD² present:

 Im(H01 H12 H20)=5ab(a-1)/3.

Since a<0 and b nonzero, the original cancellation at a=1 cannot occur in this construction. The genuine oriented mixing invariant is nonzero whenever the three energy eigenvalues are nondegenerate. In fact a nonzero triangle invariant itself excludes a degeneracy (a Hermitian 3x3 matrix with an eigenvalue of multiplicity two is scalar plus a rank-one projector, whose triangle product is real). We normalize by the product of ordered eigenvalue differences to obtain a convention-fixed Jarlskog-type mixing invariant J. This is a comparison of eigenbases, not an assignment of quark mass matrices. Primary context: Jarlskog's original invariant https://doi.org/10.1103/PhysRevLett.55.1039.

## 3. A strict finite-coupling theorem selecting the magnitude of orientation

The finite 9×9 conditional singlet/selector Hamiltonian is

 [ B    M† ]
 [ M  Delta I6 ],

with M=(M1;M2). Principal submatrix interlacing and the variational principle put the three lowest eigenvalues at <=1, and the fourth at >=Delta. Thus the lowest three selector-dressed modes are separated from the other six for every Delta>1, independently of g,h. For any E<Delta, eliminating the excited selector yields the exact energy-dependent equation

 [B-C_k/(Delta-E)] v = E v.

The leading virtual operator above is the E/Delta small correction limit. Let E0 be the lowest exact eigenenergy in k=0 and let v0 be its real effective selector-ground eigenvector (which exists because E0<Delta). At this energy the conditional k=± operator differs from the real k=0 effective matrix by a nonzero real coefficient times A=i[D,B] whenever gh!=0. Since v0 is real, <v0|A|v0>=0. Its expectation in the oriented matrix is therefore still E0, so the minimum cannot increase. Strict decrease holds if A v0!=0, because otherwise equality in the variational minimum would require v0 to be an eigenvector of the oriented matrix and hence A v0=0.

This remaining condition can be decided exactly. The volume kernel is span{v=(sqrt(5)/2,0,1)}. For H_real=B+aB²+zD², direct symbolic multiplication gives

 (H_real v) cross v =
 [sqrt(15)(1-a)/2, 3sqrt(5)(a-2z-1)/4, 5sqrt(3)(a-1)/4]^T.

It vanishes only if a=1,z=0. But in the exact Schur complement at E0, a=-2g²/(Delta-E0)<0. Thus **no** real ground eigenvector can lie in the volume kernel for g,h nonzero. The oriented effective matrix has strictly lower minimum at E0. Lifting that trial vector into selector space with excited amplitude -(Delta-E0)^-1 M v gives a strictly negative expectation of H_parent-E0, by the Schur complement identity. Consequently the exact oriented ground energy is strictly less than E0 at any Delta>1,g h nonzero. This is not merely second-order perturbation or a numerical parameter scan.

The physical parent is real; complex conjugation exchanges the k=1 and k=2 Fourier sectors. Hence these two lower-energy orientations are exactly degenerate, with opposite signed mixing. This is energetic selection of the **magnitude** of orientation while preserving exact sign ambiguity. In an unbiased equilibrium state or equal mixture the signed invariant cancels. There is no derivation of cosmological CP sign or spontaneous symmetry breaking on a finite clock. A real perturbation mixing the sectors can also modify their degeneracy. The supplied conserved clock and two-path coupling are essential assumptions.

## 4. Finite selector calculations and a separate CP hierarchy

Diagonalize all three conditional 9x9 matrices for 20 sets of (Delta,g,h), with Delta=10,30,100,1000 and five g0,h0 pairs defined by g=g0 sqrt(Delta/2), h=h0 sqrt(Delta/2). The exact low-selector Hamiltonian is formed by polar orthonormalization of the three projected low-energy eigenvectors (direct rotation), and its mixing invariant compared with the leading virtual matrix. At Delta=1000,g0=h0=1:

 orientation energy gain E0-E_+=.20513002;
 exact J_+=.042243985; leading J_+=.042288780;
 selector-ground probability=.99410047;
 exact low energies=(-7.78770,-4.81063,-1.33202).

The opposite sector has the exact conjugate spectrum and opposite J. At Delta=10 with the same g0,h0, the gain is .1001295, exact J .0386466 and selector-ground probability .80515, so the finite selector dressing is nontrivial. The exact spin-selector-clock real singlet matrix has the combined spectra of its Fourier blocks, independently checked for all 20 settings.

The leading family offers a controlled hierarchy test rather than a fit: set h0=1 and decrease g0. Then a=-g0²,z=-1,b=(sqrt3/2)g0. The triangle numerator scales as g0³(1+g0²). The nondegenerate ordered spectral gaps at g0=0 are finite, yielding J=O(g0³), while ordinary nondegenerate perturbation of the ground by the imaginary chirality term gives an orientation energy gain O(g0²) (first order zero for the real eigenvector). Seven values from g0=1 through .001 give at the smallest value

 J/g0³=.11864465,
 orientation gain/g0²=.39465280,
 ratio of adjacent spectral gaps=.96413078.

Thus very small signed mixing can coexist with a parametrically larger orientation-selection energy scale without introducing a small signed orientation phase independently. The small control ratio itself is supplied and its physical value is not derived. The spectrum is not a mass hierarchy prediction; the arbitrary common energy zero makes interpreting these negative eigenvalues as physical masses particularly unjustified. The limiting adjacent-gap ratio is near unity, not an observed fermion mass hierarchy.

## 5. Replay and relation to parallel work

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python flavor.py. Actual 81-spin tensor construction, 729-dimensional real parent singlet invariance control, exact 6j gauge matching, exact scalar chirality and triangle identity, exact kernel condition, 60 conditional sector diagonalizations, 20 complete 27-dimensional real-parent spectral comparisons, seven small-g0 hierarchy controls. All assertions pass. Prior repository source: eabe97f, Life v0.124, section 08zzzz_zb_exchange_selection.tex (L1564); previous orientable ternary clock and spin-one tetrahedral comparator retained. External primary reference for the mixing invariant: https://doi.org/10.1103/PhysRevLett.55.1039. The microscopic source of the two selector channels, feedback selecting absolute orientation, observed Yukawa masses, dynamical chirality and gauge-compatible particle interpretation remain unresolved.
