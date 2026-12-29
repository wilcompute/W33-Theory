# Five-charge anomaly-free mirror atomic cell: exact quartic obstruction, sextic gap and suppressed transmission

Baseline master 330ad929 (latest isolated two-node finite-angle Weyl walk, magnetic-flux spectral flow and dynamical gauge links). Previous repo work on Spin(10) symmetric onsite ground state and Weyl mirror relocation supplies the problem, not a proof that the mirror wall can be gapped. Here independently use the minimal five-charge anomaly-free Abelian chiral target
    q=(-9,-5,-1,7,8)
(sum and sum of cubes zero, no opposite pairs and no neutral charge), with two physical spin components per flavor. Established context: anomaly equations and chiral sets [general solution PRL 123.151601](https://doi.org/10.1103/PhysRevLett.123.151601), interacting mirror gapping [Wen 16 chiral fermions](https://arxiv.org/abs/1402.4151), [Giedt/Poppitz mirror decoupling and anomaly](https://arxiv.org/abs/0706.1043), [domain-wall SMG numerical study in 2D](https://arxiv.org/abs/2608.29963), and the caution about [propagator zeros and gauge theory](https://doi.org/10.1103/PhysRevLett.132.081903). The present construction uses onsite exact SU(2) spin, U(1) gauge, fermion parity and an additional supplied particle-hole (PH) symmetry, not microscopic Lorentz invariance. The no-go and escape pertain specifically to this PH-symmetric five-flavor cell, not a universal obstruction to SMG using quadratics or quartics without PH.

## 1. All five low-order charge-preserving flavor transitions, and the accidental Kramers obstruction

Let c_iα be ten canonical fermion annihilators. Define n_i∈{0,1,2}, Q=sum_i q_i n_i. For a local parity-even neutral monomial of degree at most four in creation/annihilation operators, the occupancy change δ has |δ_i|≤2, ||δ||_1 even, q·δ=0. There is no nonzero degree-two occupancy change. Exhaustive enumeration over {-2,-1,0,1,2}^5 gives exactly five nonzero directions up to sign of degree four:
    (-1,-1,0,-2,0)
    (-1,0,0,1,-2)
    (-1,0,2,-1,0)
    (-1,2,-1,0,0)
    (0,-1,-2,-1,0).
Their 5x5 integer row matrix has Smith normal form diag(1,1,1,2,0). Hence the generated lattice is precisely ker(q: Z5→Z) intersect even total occupancy change: the charge and fermion parity are the only flavor-number constraints. Indeed primitive q means saturation index from Smith form is 2, parity is independent on ker(q) (all-one vector has odd parity and zero q), so the two index-2 lattices coincide. This is a positive result: no accidental continuous flavor charge obstructs low-order interactions. It is an integer resonance statement, not full operator controllability.

For explicit operators use P_i=c_i↓ c_i↑, SU2 singlet S_ij=c_i↑ c_j↓−c_i↓ c_j↑, and spin scalar T_ij=sumα c_iα† c_jα. Corresponding monomials:
    O1=S_01 P_3
    O2=T_30 P_4
    O3=P_2† S_03
    O4=P_1† S_02
    O5=P_2 S_13.
All have exact Q-commutation, spin covariance, even parity. Pauli statistics imposed through complete ten-mode CAR matrices, not distinguishable qubits.

For particle-hole symmetry define U_PH as real Bogoliubov rotation exp[(π/2) Σ(P_i†−P_i)]. For each flavor in ordered pair basis |0>, |↑>, |↓>, |↑↓>, it sends |0>→|↑↓>, |↑↓>→−|0>, and leaves singles unchanged. Consequently n_i→2−n_i, Q→−Q (sum q=0), spin rotation unchanged, U_PH real, and U_PH²=−(−1)^F because there are five flavors. This symmetry is a way of fixing half filling without explicit asymmetric chemical potentials. It is not required by anomaly cancellation itself.

An unexpected **quartic obstruction**: every O_j transforms under U_PH precisely as O_j† with + sign. This follows by using CAR and the spin exchange in the Bogoliubov transformation; explicitly verified for all five 1024-dimensional sparse matrices. Each listed transition has one doubled flavor, leaving a unique singlet contraction of the remaining two spin indices (when one is a creator, spin scalar). Therefore any PH-invariant Hermitian coefficient for a nonzero quartic occupancy transition must be real in this convention. Diagonal-occupancy terms of order at most four have support on at most two flavors; SU2 invariants are real Hermitian densities or exchange singlet/triplet projectors. Thus every Hermitian PH-, gauge- and SU2-invariant onsite interaction of degree <=4 in fermion operators is real in the occupation basis. This creates an additional antiunitary A=U_PH K, where K complex conjugation, with A²=−1 on even parity. A commutes with the Hamiltonian and gives a Kramers doublet. A unique fully symmetric state, if present, must have Q=0 because PH maps Q→−Q, and must have even parity because an odd number of spin-1/2 modes cannot form a spin singlet. The even-sector Kramers obstruction excludes it. NB this is not ordinary physical time reversal, but accidental reality from the restricted onsite interaction algebra.

Numerical corroboration: equal unit coefficients H4=Σ(O_j+O_j†)+2Q² gives two degenerate lowest singlets E=−2. The real eigenbasis separates PH-related densities with orbital occupancies 1/3 and 2/3; a PH eigenvector can have half filling but is not unique. All quartic coefficients and other PH-preserving spin-invariant quartics obey the exact obstruction, not only this equal-weight failure.

## 2. Sextic escape, exact unique half-filled onsite gap

Break the accidental reality without breaking supplied physical symmetry by using the charge-8 spectator number:
    H_A=2Q² + Σ_j (O_j+O_j†) + i(n_4−1)(O1−O1†).
n_4 commutes with O1; each factor in last term is PH-odd, their product PH-even. Hermitian, rotationally invariant, gauge invariant, and parity preserving, of fermion degree at most six. This is an explicit symmetry-selective six-fermion repair; coefficients chosen rather than derived. No charged bilinear condensate is possible in a neutral gauge eigenstate, and all local densities are precisely half filled by PH and SU2.

Neutral even sector occupancy configurations:
    (0,0,0,0,0), (0,1,2,1,0), (1,1,0,2,0),
    (1,1,2,0,2), (2,1,0,1,2), (2,2,2,2,2).
Each has exactly one spin-singlet combination, and the four middle ones have one spin triplet each. The neutral odd sector contains only the all-single pattern and is annihilated by all the monomials. The 6x6 singlet Hamiltonian has exact energies
    -2sqrt2, -2, 1-sqrt5, 0, +2sqrt2, 1+sqrt5 .
The full neutral even matrix has in addition six −sqrt2 and six +sqrt2. Exact Gaussian-integer characteristic polynomial λ(λ+2)(λ²−8)(λ²−2)^6(λ²−2λ−4). Sum of absolute real and imaginary entries in any Hint row ≤6, and ≤4 for |Q|=1. Thus charged energies ≥2−4=−2 when |Q|=1 and ≥8−6=2 otherwise. Neutral odd block dimension32 exactly zero. This certifies global ground and gap exactly. Thus ground energy −2sqrt2, unique spin singlet at Q=0 even, and exact onsite gap 2sqrt2−2=.828427. Actual all1024 Fock basis state block spectra independently checked. Ground state spin raising norm1.65e-16, |<PH>|=.9999999999999998, every single orbital occupation .5 within3.4e-16. This is not just choosing an empty vacuum via a chemical potential: no explicit PH or gauge breaking and no degeneracy of the local symmetric ground. It is only an atomic cell, not yet a gapped mirror interface.

## 3. Propagator zeros and transfer to an adjacent mobile layer

For each spin-flavor annihilation mode c, exact atomic Euclidean frequency Green function
   G(iω)=Σ_add w_+/ (iω-Δ_+) + Σ_remove w_-/(iω+Δ_-)
with positive excitation gaps Δ and positive spectral weights. Unit PH symmetry and spin symmetry give equal add/remove spectral measures (the PH transformation swaps spin components). Therefore exactly G(0)=0 for every mode. All ten Lehmann sums verified; maximum zero residual2.23e-16 and positive minimum visible charged excitation gap2.5923591. Frequency slope coefficients −i dG are supplied in JSON; representative Im G/i slopes range in magnitude from .0000376 to .14112, emphasizing very disparate charge-penalty scales. A Green zero does not establish interacting gauge consistency.

Consider new adjacent free cell B with the same ten modes, no onsite Hamiltonian at one zero momentum. Couple real spin-preserving gauge-neutral hopping
   t T = t Σ_j(c_Aj† c_Bj+c_Bj† c_Aj).
Ordering A modes before B gives B operators with the A parity Jordan-Wigner factor: T=Σ_j [c_Aj† parity_A ⊗ c_Bj + parity_A c_Aj ⊗ c_Bj†]. Physical combined PH is staggered, U_PH,A times U_PH,B times parity_B, which leaves real hopping invariant. It acts on all even neighbor monomials as the original PH. Spin and U(1) conserved.

Let P project onto unique atomic ground times all 1024 B states, and R=(H_A-E_A)^-1 projected away from that ground. R acts on A only. Standard finite-dimensional degenerate perturbation/Feshbach expansion has second order K2=−P T R T P. PH and gauge/spin invariance make this purely scalar: two-hop virtual terms on B contain at most 2 fermion operators; offdiagonal flavor transitions forbidden, pairing charged, and individual density shifts are PH-odd. Computed explicitly on **all 1024 neighbor states** as K2=−.41536239329674635 I, residual 1.12e-16. Consequently strong-coupling elimination of the mirror surface layer cannot transfer a gap at second order. This directly explains how a local propagator zero coexists with mobile boundary-mode relocation.

At fourth order let A2=P T R T P=−K2 scalar, A4=P T R T R T R T P, B2=P T R² T P. Effective K4=−A4+A2 B2. Evaluate A4 using 372 two-hop words, 1884 nonzero atomic Gram entries; exact CAR signs retained. K4 commutes with Q, SU2 and PH, and its imaginary residual7.77e-18 (as predicted by the exact degree-four theorem). All 1024 neighbor states diagonalized by charge/parity: lowest E4=−.14894261176081647 is *exactly* a neutral even Kramers doublet, next levels −.148825775747385 near charged odd quartet. This demonstrates that even though original atomic layer has a unique sextic gap, transmitted Hamiltonian remains unable to select a unique symmetric neighbor state through fourth order. The symmetry proof holds for general atomic gapped PH-singlet ground and such local hopping, but the detailed spectrum is this supplied cell.

**The first transmitted splitting appears at sixth order and is severely suppressed.** Define W3 = T R T R T (|ψ_A>⊗|φ_B>), where φ_B ranges over the K4 ground doublet. Then A6_ij=<W3_i|R|W3_j>. The higher-order Feshbach terms folded with lower energic coefficients E2,E4 contain at most four B fermion operators and preserve the same symmetries, hence are real and scalar on the isolated Kramers doublet. Odd orders vanish by A parity. For completeness expand
   F(E)=E_A−t² P T (H_A−E_A+t T_Q−(E−E_A))^-1 T P
on the complement Q. At order t^6 the −A6 term has six B operators; terms involving E2 or E4 from resolvent energy dependence have at most four, and E2/E4 scalar on the specified eigenspace. Mixing to other K4 eigenspaces changes splitting only at higher order in t. Thus eigenvalue difference of −A6 gives leading splitting of this doublet. Computed with full 1024×1024 A-B arrays and block resolvents:
    A6=[ .125939113979923,  -i .00000124754764914067;
         +i .00000124754764914067, .125939113979923 ]
(up to numerical residual). Hermiticity residual5.56e-17, eigen difference 2.49509529826e-6. Hence the adjacent cell finite-model leading gap scales as
    Δ_B(t) = (2.4950953e-6) t^6 + O(t^8)
with atomic interaction units fixed and t→0. The sixth-order coefficient is numerical (not interval-certified), and the finite small-t perturbative statement uses isolated K4 doublet, not uniform infinite-system convergence. This is a quantitative demonstration of dangerous gap transfer suppression, not a prediction of a realistic mirror boundary gap. It offers a precise target: a spatially extended interaction needs to transmit sextic physics without the six powers of small physical overlap. A finite slab could relocate the mirror deeper into layers, and bulk/gauge propagators may respond to zeros in additional ways. No anomaly-free interacting 3+1 chiral lattice gauge theory has thereby been solved.

## Replay and limitations

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py (NumPy, SciPy, SymPy). Full standalone body executed; JSON includes root spectra, exact resonance Smith factors, ten mode Lehmann evaluations, all effective neighbor spectra and sixth-order matrix. Atomic exact spectrum proof above supported by Gaussian-integer characteristic polynomial and row bounds, not only eigensolver. No physical hardware or full CI. All onsite couplings, charge multiplet, PH symmetry and neighbor graph supplied. Note ordinary perturbative U(1) anomaly cancellation is necessary but not sufficient to demonstrate the actual mirror sector decoupled; the antiunitary obstruction specifically warns that extra artificial symmetries in simple local gapping ansatze can worsen this problem. Next: seek PH-relaxed but gauge/rotation symmetric quartic continuum-interaction designs with no trivial density gap, or nonperturbative overlap-spanning sextic terms localized around proper mirror wavefunctions, and verify complete coupled slabs and dynamical gauge spectral response.