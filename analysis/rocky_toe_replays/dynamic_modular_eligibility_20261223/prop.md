# Synchronized compact charge lattices, discriminant gluing, and the exact modular sector obstruction

This extends earlier finite mixed-current Coulomb results (27,360-vertex exceptional fibre N) and the prior local Maxwell/Wilson self-duality no-go. Repo code search for Villain duality + unimodular found no prior specific result. Primary literature: [Phase structure of self-dual lattice gauge theories in 4d](https://doi.org/10.1007/JHEP06(2022)149), including electric and magnetic bosonic matter, and [Lattice quantum Villain Hamiltonians](https://doi.org/10.1007/JHEP05(2023)017), where integral Villain fields have compact conjugates. The following arithmetic is for the synchronized rank-one external compact sector, not a claim that the actual interacting fibre dynamically chooses a charge lattice.

## 1. Synchronizing compact flux and dualizing do not commute

For N equal compact sheets, parent integer flux lattice is Z^N with Euclidean sheet metric. Hard common external flux lives on D=Z·1 (primitive diagonal vector of norm squared N). Its dual lattice in the common line is D*=(1/N) Z·1, exactly the orthogonal projection of Z^N. In particular D* is not D; D*/D=Z_N. The one-period Villain theta duality makes the consequences quantitative:

    Z_D(β)=Σ_m exp(−2π² β N m²)
          =(2πβN)^(-1/2) Σ_q exp(−q²/(2βN)).

The actual dual coupling in diagonal integer units is β*_diag=1/(4π² Nβ). If one first dualizes every parent sheet (β* = 1/(4π²β)) and then forces its dual integer flux uniform, one instead obtains Σ_q exp(−N q²/(2β)). These exponents differ by N² for q≠0. The latter sum is just the q∈N Z sublattice of the correct dual sum. The omitted residue classes are exactly Z_N, not Gaussian numerical artifacts. The general statement is Poisson summation on an integral positive-definite sublattice; the dual of synchronized flux is the projected dual lattice, not another copy of the synchronized lattice. For the native N=27360, the exponent ratio is 748569600. As derived previously, electric dilution g²_diag=g²/N raises the Dirac-quantized magnetic coupling reciprocally, rather than diluting both simultaneously. If a diagonal effective self-dual coupling exists in this normalization, Nβ=1/(2π), not β=1/(2π). This is a charge-lattice theorem, not an unrestricted finite-fugacity deconfinement theorem.

## 2. Full classification of rank-two Dirac-unimodular synchronized charge completions

Let electric and magnetic vectors initially both have integral unit flux on every sheet, E=(1,0)⊗1 and M=(0,1)⊗1. Their inherited integral antisymmetric Dirac pairing is N J with J=[[0,1],[-1,0]]. This rank-two synchronized charge lattice L0=D⊕D is not self-dual under the pairing: discriminant Z_N². In units of (E/N,M/N), its integral symplectic dual L0# corresponds to Z² with form J/N, while L0 corresponds to N Z². An integral unimodular charge completion L0⊂Λ⊂L0# corresponds to a sublattice L⊂Z² of determinant N, or a maximal isotropic subgroup L/N Z² of order N of the discriminant form. Indeed L/generated charges has determinant N; the paired Gram matrix in any oriented basis is J. Conversely every index-N sublattice contains N Z² and has determinant N, proving completeness.

For N=27360=2^5·3²·5·19 there are σ_1(N)=63·13·6·20=98280 such sublattices. Each has unique column Hermite normal form [[a,b],[0,d]] with ad=N and 0≤b<a. We enumerate all exactly.

Demand that the *inherited normalized parent* electric-magnetic quarter-turn S=[[0,-1],[1,0]] act on a single completion. Then L must be closed under multiplication by i as submodule Z[i], hence an ideal of norm [Z[i]:L]=N. Inert primes 3 mod 4 have even exponents in such norms, and N includes 19≡3 mod 4 to the first power. Thus no completion is fixed. No rational rescaling of the inherited S was assumed; a different duality or additional charge coordinates are distinct constructions. Explicitly S²=−I acts trivially on sublattices, so they pair into 49,140 pairs.

The other standard finite-order modular rotation ST of order six (projectively three), T=[[1,1],[0,1]], would require an Eisenstein ideal of norm N. Inert primes 2 mod 3 must have even exponents; both 2^5 and 5^1 violate this. Again no fixed completion exists, and conjugating either generator cannot change the fixed-sector count. Exact HNF action verifies ZERO fixed S and ST sectors and every permutation relation S²=(ST)³=id on all 98,280 completion labels. This excludes unbroken standard normalized order-four/order-six EM modular rotation on any single ordinary rank-two unimodular completion of the synchronized parent. It does not forbid modular symmetry as a duality mapping different theories/sectors or an enlarged theory.

## 3. Modular orbits and a nonnumerological PSL2(19) bridge

Full SL2(Z) acts by left multiplication on lattice bases, restoring HNF. Smith first invariant s satisfies s²|N; dividing L by s gives cyclic quotient of order n=N/s². The orbit consists of kernels of primitive rows in (Z/n)² modulo multiplication by a unit, equivalently projective primitive lines, of size ψ(n)=n Π_{p|n}(1+1/p). Elementary SL2 moves connect each class, while Smith invariants are preserved. Exact six orbit census (each BFS uses S,T,T^-1):

|s|n|orbit|
|--:|--:|--:|
|1|27360|69120|
|2|6840|17280|
|3|3040|5760|
|4|1710|4320|
|6|760|1440|
|12|190|360|

The smallest possible full modular orbit contains 360 completion labels. Since 190=2·5·19 is square-free, it is canonically P¹(F2)×P¹(F5)×P¹(F19) (sizes 3×6×20). The actual integer matrix permutations act independently on each projective line by the usual Mobius transformation, verified on every one of the 360 labels and both generators. The action of SL2(Z) reduces surjectively to SL2(Z/190) by elementary matrices and CRT; after quotient by centers the exact induced image is PSL2(F2)×PSL2(F5)×PSL2(F19), order 6·60·3420=1,231,200. The last factor is the established symmetry group of the abstract 57-cell. This is an actual group action in the minimal modular completion orbit, not a numerical identification with that polytope: here it acts on its 20 projective points, not its 57 cells. No 57-cell incidence equivalence is inferred.

A finite test of charge-lattice energies: under the supplied reciprocal harmonic comparator H(v)=||v||²/(2N) for v∈L, every S-dual pair has identical harmonic spectrum by orthogonality. Exact 2D Gauss lattice reduction finds the shortest nonzero vector length in every completion. In each orbit the smallest squared length is s², attained by exactly TWO completions (the ones containing s e1 and s e2); in particular s=1 has a primitive electric/magnetic pair of competing configurations. No single completion contains both primitive projected charges. Degenerate S partners cannot be dynamically distinguished by this harmonic energy alone. No physical mixing amplitudes are derived.

For a transparent possible mixing comparator, take Markov update (I+S+T+T^-1)/4 on the 360 sector labels. It is symmetric, aperiodic, connected and has uniform unique stationary distribution. Direct simulation from one label gives total variation .64245 after 30 steps, .11781 after 100, .000903 after 300, 3.31e−11 after 1000. This is a supplied sector-space random walk, not a proof that local gauge matter changes superselection sectors, nor a source of physical time. It demonstrates that algebraic completion-sector enlargement can carry a self-dual permutation action rather than forcing single-sector invariance.

## 4. Concrete reciprocal-charge escape through relative discriminant gluing

In the FULL parent integer sheet lattice a localized unit charge e_i splits orthogonally p=(1/N)1 and r_i=e_i−p. The relative root lattice A_{N−1}={x∈Z^N:Σx=0} has determinant N, discriminant Z_N, and r_i is its elementary dual weight. Indeed r_i·x=x_i for integral zero-sum x, and N r_i lies in A_{N−1}. The additive orthogonal sublattice D⊕A_{N−1} has index N in Z^N (the quotient tests total coordinate sum modulo N); Z^N is precisely its N-coset overlattice with simultaneous diagonal and relative weight labels. This is the exact gluing of the discriminant forms: for an electric and magnetic charge on the same parent sheet,

    p·p=1/N, r_i·r_i=1−1/N, e_i·e_i=1.

For distinct sheets r_i·r_j=−1/N, so total pairing vanishes as required. The respective Dirac phases cancel modulo 2π. More generally any two projected parent sheet vectors with sums e,m have diagonal pairing e m/N; their relative pairing is integral−e m/N. Hence naive projected primitive electric and magnetic charges alone have phase exp(2πi/N), not Dirac-mutually-local. The relative discriminant carries precisely the compensating phase. One primitive projected electric charge (coordinate (1,0) in L0#) can live in exactly one rank-one unimodular completion, L=Z(1,0)+Z(0,N), because containing (1,0) forces a=1 in HNF; its dual is the unique projected magnetic-charge completion. Requiring BOTH thus forces either extra relative degrees/discriminant sector, a modified global form of gauge symmetry, or abandoning unimodular rank-two locality. In the full parent Z^N both coexist consistently, and the missing relative contribution is an exact lattice-level reciprocal mechanism. This does not prove that the relative A_{N−1} discriminant spectrum survives as autonomous deconfined topological order after fields become massive; merely omitting it cannot justify treating both projected primitive matter sectors as mutually local. It gives a sharp gate for the actual compact fibre path integral.

## 5. Reproduction and interpretation

Standalone Node replay enumerates 98,280 HNF charge completions, checks S/T word relations and all finite-order fixed counts, all six connected modular orbits, exact shortest-vector shape via Gauss reduction (orthogonal S-pair equality), CRT projective labels and actions for 360 states, 20 harmonic theta Poisson comparisons (maximum relative residual 1.31e−16), and supplied modular sector walk. No physical time evolution of coupled Wilson fermions/monopoles, no full repository CI and no measured coupling. The important advance is that the native exceptional multiplicity fixes not merely a Gaussian kinetic dilution but an exact compact charge-completion obstruction and discriminant gluing law. The proposed next physical target is retaining the relative compensating sector under dynamical locking and deriving allowed Wilson/'t Hooft matter paths while preserving the ordinary parent charge pairing.
