# Relative orientation from ordinary intercell spin exchange: an all-coupling comparison theorem

The prior flavor packet derived real selector-mediated tetrahedral biquadratic and signed-volume matrices; oriented ternary Fourier sectors ± were energetically preferred to the zero sector but exactly sign-degenerate. Here couple actual spin-one tetrahedral cells by ordinary antiferromagnetic exchange. No Ising orientation preference or sign bias is supplied as a microscopic term. An exact nonperturbative comparison theorem, a dynamical susceptibility identity, and a third-order scalar-volume coupling establish a preference for **relative opposite orientations**. This is not spontaneous selection of an absolute CP sign or physical generation masses.

## 1. Actual local spin cells and the matching exchange

Each cell contains four spin-one sites (81-dimensional physical spin tensor space). Its total spin singlet has three states, with D and B the physical two-spin exchange matrices of the previous packet, and signed volume A=i[D,B]=S1·(S2 cross S3). The supplied real two-selector/ternary-clock microscopic model creates the two conjugate oriented sectors k=+1,-1. Their lowest local spin/selector states are conjugates under physical spin time reversal together with clock conjugation. The selector and clock are spin scalar. A local singlet-protection penalty is introduced where needed; this is a modeling choice rather than an autonomous information law.

Couple two identical cells by

 H_AB=H_A+H_B+J V,
 V=sum_(i=1..3) sum_(a=x,y,z) S_i^a(A) tensor S_i^a(B),  J>=0.

This is a real, rotationally invariant antiferromagnetic Heisenberg coupling on corresponding vertices, not a product of preassigned clock signs. It commutes with each cell's ternary clock shifts; the Fourier labels thus define conserved comparison sectors. The sign of the physical exchange J and matching vertex graph are supplied, but the relative orientation ordering is derived. The spin-one local singlet expectation of every spin vector vanishes, so first order in J contributes no alignment.

## 2. Nonperturbative ordering by spin reflection

The following is an application of the matrix Cauchy technique underlying Lieb–Schupp spin-reflection positivity (https://arxiv.org/abs/math-ph/9910037). It applies to the actual unflattened local selector parents as well as the simplified scalar-penalty model below, provided the local sectors are physical time-reversal partners and the crossing spin bonds are matching with nonnegative strengths.

Represent the right-cell basis by its physical time reversed basis. A right spin matrix becomes -S^T (time reversal reverses all three spin components), while the right local Hamiltonian becomes the transpose of its conjugate-sector local matrix. Let A0 and B0 be the two local Hamiltonians after this reflection. The coupled Hamiltonian in these coordinates is

 H(A0,B0)=A0 tensor I+I tensor B0^T-J sum_i,a S_i^a tensor (S_i^a)^T.

Write a normalized two-cell vector as the coefficient matrix C with tr C†C=1. Its energy is

 tr(A0 C C†)+tr(B0 C† C)-J sum tr(C† S C S).

If C=U Sigma V† is a singular-value decomposition, define L=U Sigma U†=sqrt(CC†), R=V Sigma V†=sqrt(C†C). For each Hermitian S, weighted Hilbert-Schmidt Cauchy gives

 Re tr(C† S C S) <= 1/2 [tr(L S L S)+tr(R S R S)].

Explicitly the left expression is sum_ij sigma_i sigma_j (U† S U)_ij (V† S V)_ji; using 2 Re(uv*)<=|u|²+|v|² proves the bound. Since J>=0 the minus sign makes it a lower energy bound; the local terms match the average local energies of the two normalized coefficient matrices L,R exactly. Minimizing gives

 E(A0,B0) >= [E(A0,A0)+E(B0,B0)]/2.

Before reflection, opposite clock sectors become identical local Hamiltonians A0=A0 or B0=B0, while same-sign sectors become the mixed (A0,B0) case. Global time reversal implies the two opposite-sector energies agree. Consequently

 E_same >= E_opposite

for **all** J>=0, not merely at weak exchange. This is a nonstrict inequality in general; the strict weak-coupling coefficients below demonstrate actual selection for the tested local states. It is not a proof that the opposite sectors always win against unoriented k=0 cells for arbitrary large J, or that clock sectors evolve into the lowest energy configuration without a mechanism allowing sector transitions. The clock is conserved in this construction.

## 3. A general dynamic susceptibility alignment theorem

A separate perturbative identity shows exactly which virtual response distinguishes relative orientations. Let |+> be the singlet ground of one local sector, |-> its time reversal, with nondegenerate ground within each sector and a gap to excited states. Define imaginary-time tensor correlations for positive time tau,

 C_ij^ab(tau)=<+|S_i^a exp[-tau(H_+-E0)] S_j^b|+>.

In the time reversed sector the corresponding correlation is the complex conjugate: each of the two spin operators picks up a minus sign, so their signs cancel. The first-order exchange vanishes. The resolvent formula for second order, in units J², is the negative integral of the product of these single-cell correlations across the matching bonds. Therefore

 E2_same-E2_opposite
   = 2 integral_0^infty sum_(ijab) [Im C_ij^ab(tau)]² d tau >=0.

The imaginary part of the same-sector sum cancels by C_ij^ab*=C_ji^ba, and the opposite-sector product is |C|². With a singlet each intermediate spin vector connects only excited spin-one states, so the integral converges under the local gap assumption. This supplies a precise dynamical recovery-response interpretation: conjugate oriented cells can exploit the same matching exchange more strongly when their virtual phase correlations compensate. Equal-time spin-singlet two-site spin tensors are real (the spin scalar on distinct sites is Hermitian), so a static model with flat intermediate denominators gives zero second-order orientation splitting, even though it can have signed scalar chirality. A nontrivial imaginary-time spectrum is essential to this particular quadratic mechanism.

The verifier computes the full local 243-dimensional spin-selector matrices from the unflattened real microscopic selector parent at two selector gaps and three supplied spin-penalty gaps. In each of six cases, nondegenerate oriented local singlet grounds are verified, actual triplet virtual denominators retained, and E2,E3 obtained from full product spectral resolvents. For Delta_selector=100,Delta_spin=20 the same-minus-opposite second-order coefficient is 6.61564e-7; at Delta_spin=100 it is 3.10603e-9. The comparison is strictly positive in all six numerical controls, though tiny values at the largest gap should be understood as numerical rather than independently interval-certified strictness. The general nonnegative identity is exact.

## 4. Cubic scalar-volume interaction, including all repeated-site terms

To isolate an independent mechanism use a supplied flattened local protection Hamiltonian Delta_s(I-|psi_k><psi_k|), where psi_k is the spin-only limiting oriented ground of the earlier virtual selector model. This flattens all states outside the selected spin singlet to Delta_s. The spin-vector intermediate on each cell therefore costs Delta_s, and both cells are excited by each intercell exchange. For any process returning at order three with one final vector on each cell, the state immediately before the last exchange is again in the product excited sectors; the single-cell singlet intermediate component would not connect back with one spin-vector operator. Both denominators are 2Delta_s.

The second-order coefficient is -<V²>/(2Delta_s), independent of relative orientation by the equal-time discussion. The third-order coefficient is <V³>/(4Delta_s²), since the first-order return is zero. For three distinct matching vertices i,j,k the singlet rank-three spin tensor is fixed by rotation invariance:

 <S_i^a S_j^b S_k^c> = epsilon_abc <S_i dot (S_j cross S_k)>/6.

Contract the two cells' spin indices, then sum the six orderings of the three vertices. This produces precisely chi_A chi_B. Repeated-vertex terms contain no sign-dependent scalar-volume product (same-cell rank-three invariant reduces by commutator identities to orientation-even two-spin correlators), and the verifier explicitly computes every 3³ vertex-index and 3³ component-index term without assuming their cancellation. The distinct-vertex projected operator is exactly A tensor A, up to floating arithmetic; the **complete** repeated-and-distinct contribution yields the same relative sign splitting. Therefore

 E_same-E_opposite = J³ chi²/(2Delta_s²)+O(J⁴)

with chi=<psi_+|A|psi_+> nonzero. At the chosen prior local g0=h0=1, chi=-.48832837375, so the coefficient at Delta_s=1 is .11923230031. Computed orientation-independent E2=-3.28600080116 and E3_same=-1.40488445072, E3_opposite=-1.52411675102 (for Delta_s=1). This is a concrete virtual route to opposite relative chirality from ordinary real spin exchange, distinct from directly inserting an orientation Ising term.

The verifier also diagonalizes the actual 6561-dimensional two-spin-cell flattened model at Delta_s=1,10 and several J. At Delta_s=1,J=.005, exact same-minus-opposite energy 1.50156639e-8 vs cubic prediction 1.49040375e-8; at J=.1, 1.37109626e-4 vs 1.19232300e-4. At Delta_s=10,J=.005 the values are 1.49147623e-10 vs 1.49040375e-10. Stronger controls are only exact frozen local-spin comparators, not perturbative tests. This confirms the selection while retaining all physical spin states, not assuming Ising variables at the microscopic level. For the unflattened selector parent the actual third-order same-minus-opposite coefficients are positive in all six controls; at Delta_selector=100,Delta_spin=20 it is .0001858555. There the second-order mechanism also contributes and need not be discarded.

## 5. Coupled generation-like orientation networks and limitations

At weak exchange the leading relative orientation energy on a graph of identical already-oriented cells is antiferromagnetic Ising-like, with a coefficient that follows from the above virtual processes rather than an inserted phenomenological sign. At second order distinct intercell bonds cannot return a product of local singlets if the external endpoint has received only a single spin vector; in the flat model at third order distinct-bond loops can contribute on triangles, so a simple edge-Ising model neglects such connected network corrections. The following is explicitly the pairwise orientation model, not a full microscopic three-cell calculation.

For two cells the two degenerate minima are opposite signs. On a triangle of three equal pairwise bonds, all three preferences cannot be satisfied: the six minima have two signs of one handedness and one of the other. Their net sign is +/-1, not a uniquely selected family. Four complete-graph cells have six balanced minima with net zero. An odd five-cycle has ten minima with net sign +/-1. This is concrete frustration of coupled orientation, but not a derivation of three distinct generations or observed signed CP mixing. The global conjugation symmetry remains and in a symmetric mixture the net signed orientation vanishes. A real coupling can favor relative orientation without choosing an absolute sign or automatically producing spontaneous order.

The local spin singlets are not physical chiral fermions. No anomaly cancellation or Yukawa coupling is deduced from Heisenberg spin symmetry; including the actual anomaly-free charged matter and gauge interactions remains a separate task. In particular this is not a theorem of physical CP breaking in a finite vacuum. Scalar spin chirality is an established order parameter (https://doi.org/10.1103/PhysRevB.39.11413); our contribution is its relation to the supplied tetrahedral selector memory and the virtual orientation alignment generated by matching exchange.

## 6. Replay

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python flavor.py. Actual spin-one matrices, full projected rank-two and rank-three exchange sums, exact distinct-volume tensor identity and repeated-site relative checks, 12 coupled 6561-dimensional exact spin controls, six unflattened selector-response cases, four finite pairwise orientation graph enumerations. The prior eabe97f flavor invariant and preceding real virtual tetrahedral selector model are the repository baseline. Primary sources: https://arxiv.org/abs/math-ph/9910037 (reflection positivity), https://doi.org/10.1103/PhysRevB.39.11413 (spin chirality), https://arxiv.org/abs/1105.0675 (SW). All executable assertions pass. Physical masses, CKM/PMNS observations, sign selection, many-generation clock feedback and anomaly-compatible chiral matter remain unresolved.
