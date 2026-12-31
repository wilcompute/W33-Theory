# Exact unprojected native quintic CAR and finite-time gauge protection with unbounded electric links

## Main result

The previous multicell construction used endpoint projectors to obtain an exact two-mode fermion algebra on four selected affine states. This pass removes those projectors from the interaction itself. Each effective fermion annihilator has an explicit realization by just seven ordinary physical CAR monomials: four degree-three terms and three degree-five terms. Both the operator and its adjoint preserve the desired four-state subspace exactly. Thus the physical interaction contains only finite-body, finite-range operators, and the stationary parent does not have to be switched off.

In addition, a finite reciprocal quantum-gauge model on the tetrahedron has genuine magnetic plaquette dynamics, and a local strong-parent theorem now extends to *unbounded* compact electric links for finite time and bounded initial flux support.

## 1. Exact small-support synthesis of two invariant physical fermion modes

Use the previous affine code on nine physical modes, numbered 0 through 8. The selected four vectors are

    |00> = c_0 C_2,
    |10> = C_0/sqrt(3),
    |01> = C_1/sqrt(3),
    |11> = c_0† C_3/sqrt(2),

where C_d is the unnormalized sum of the three oriented parallel lines in affine direction d. Their physical occupations are 2,3,3,4. The effective number and parity therefore obey Nphys=2+n1+n2 and (-1)^Nphys=(-1)^(n1+n2).

Let A be any odd local operator decreasing physical occupation by one. Instead of requiring only its compression to the selected space, impose its complete action **and complete adjoint action** on each selected vector, including every possible component outside the desired subspace. For unnormalized input vectors these constraints contain 627 output coordinates, in physical occupations 1–5.

The exact integer synthesis matrix has 3,357 normal-ordered one-, three-, and five-factor annihilation monomials as columns. Four adjoint consistency relations are mandatory: the two neutral-to-hole amplitudes must agree with their adjoints, and the two interstitial-to-neutral amplitudes must agree with their adjoints. The relations are independent, so rank is at most 623. Modular elimination gives rank 623 at each of primes 257 and 509. Consequently **every action on these four input states satisfying the four consistency relations is realizable**. This is stronger than the previous 288-dimensional compressed action theorem.

Both standard effective CAR annihilator targets meet these relations. The verifier first found sparse exact solutions by choosing a rank-623 modular pivot minor and reconstructing its rational coefficients. It now directly checks the resulting exact sparse witnesses against all 2,508 integer equations for the four radical targets. All coefficient denominators are one in the radical normalization specified below. This independent certificate is not reliant on a numerical pseudoinverse.

Define M(k;m) as the physical operator applying the annihilators in the ascending list k, then the creators in the ascending list m, with CAR signs (i.e. rightmost operator acts first). Abbreviate a list without commas by its digits, e.g. M(14;5)=c_5† c_4 c_1. Then the complete unprojected physical operators are

    A1 = (sqrt(3)/3) [ M(14;5)+M(28;7)-M(036;57) ]
       + (sqrt(6)/6) [ -M(35;8)-M(67;4)+2M(034;16)+2M(068;23) ]

    A2 = (sqrt(3)/3) [ M(16;7)+M(23;5)-M(048;57) ]
       + (sqrt(6)/6) [ -M(45;6)+M(78;3)+2M(035;17)+2M(067;25) ].

They obey, on the full four-state encoded manifold,

    A1 |10>=|00>, A1 |11>=|01>,
    A2 |01>=|00>, A2 |11>=-|10>,

with other annihilator actions zero, and the adjoints are exactly the reverse transitions including all signs. Crucially these are equalities of physical vectors, with no projected equality or omitted leakage coordinates.

The operators need not satisfy a globally canonical CAR on the whole 512-dimensional physical Fock space. Their selected space is reducing for both operators, so their restriction gives exact two-mode CAR, with the correct physical fermion sign across cells. Since the four selected states lie in the native parent kernel, a stationary parent H0=ΔΣ(I-P_x) and any Hermitian bilinear formed from A_i, A_j† leave the selected tensor-product space invariant at all times. No endpoint projectors multiplying the hopping operators are needed.

The prior cubic anticommutator obstruction also proves that at least one fifth-degree monomial is necessary for these targets: sign-selective off-diagonal hole and interstitial maps cannot be independently obtained at cubic order. The present sparse witnesses reach that necessary maximal local degree. Their individual operator-norm upper bound from the sum of absolute coefficients is 4.18154. A link hopping term A_i† U A_j is thus at most five-body in the usual fermionic occupation count (ten physical CAR factors), with finite norm even for a unitary infinite rotor shift U. Onsite number bilinears can be built similarly.

The selected four-state register is the effective two-mode Fock space, not an independent arbitrary four-direction payload carried on top of each charge. It therefore does not yet implement an entire charged Dirac multiplet with separate protected flavor. This is not arbitrary physical loss transparency. The four-state selected space contains charged sectors which do not correct another independently tagged physical loss; a suitable outer protection code remains necessary. The parent and coefficients are supplied and not yet naturally selected by the exchange law. The result is an exact invariant physical transport algebra, not a proof that all of the native many-body spectrum is gapped uniformly.

## 2. Actual reciprocal quantum-gauge dynamics on a tetrahedron

Use a tetrahedron with four affine matter cells, six oriented edges, and four triangular faces. On each edge put an integer electric rotor E with unit raising/lowering operation. For the finite computation keep |E|≤M and use the open, noncyclic shift, which annihilates transitions outside the interval. This respects Gauss; there is no wrapping alias. We use two effective fermionic modes per vertex and total electron number four, so the charge is q_x=n_x−1. This is genuine physical particle-number displacement Nphys−3.

On each oriented edge use a supplied two-orbital hopping matrix T=(-σ_z-iσ_x)/2, both signs of directed transfer, and gauge shift; the onsite term is 1.3σ_z. This is a finite 3D simplicial comparator, not an isotropic extended 3D regulator. Add independent electric and magnetic interactions

    H_E = U Σ_l E_l²,
    H_B = -K Σ_f (W_f+W_f†)/2,

where W_f shifts the three oriented electric edges around the corresponding triangular face. Each cycle preserves the vertex divergence. Matter hopping changes one electric edge and physical charge simultaneously. The Hamiltonian uses the new unprojected quintic A operators for each effective CAR mode, so the many-body reduction is exact at all real times without switching the parent or projecting the hopping. The large full physical Fock space is not explicitly assembled; its exact invariant subspace is used.

To enumerate the Gauss sector, choose the three star-tree edges connecting vertex 0 to the other vertices. Enumerate electric values on the three chords and solve the remaining tree values from the integer divergence equation G E=q. Discard only those violating the specified cutoff.

| electric cutoff | Gauss sector dimension | matter transfers checked | plaquette transfers checked |
|---:|---:|---:|---:|
| 1 | 876 | 9,792 | 3,328 |
| 2 | 4,256 | 52,224 | 23,648 |

All 88,992 signed updates satisfy integer Gauss exactly. Every plaquette shift uses the actual oriented triangular face. Initial state is all sites neutral with one occupied valence mode and zero electric links. The full matter occupation and gauge configuration amplitudes evolve simultaneously; multiple opposite-charge pairs can form and annihilate.

At time 3 and cutoff 2:

| U | K | pair density per vertex | sum E² | mean plaquette cosine |
|---:|---:|---:|---:|---:|
| 0 | 0 | .124933 | 2.176644 | -.000510 |
| 1 | 0 | .057692 | .541314 | .061064 |
| 1 | 1 | .102132 | 1.561165 | .270716 |
| 4 | 1 | .028765 | .153414 | .045112 |

Thus a magnetic fluctuation interaction can increase the matter pair density under the supplied quench, while the electric interaction suppresses both matter and field excitation. No postselection, fixed background field, or conserved pair number is imposed. The maximum normalization error is below 1.7e-12. Positive and negative defect numbers exactly agree in every Gauss state.

The cutoff comparison is deliberately retained: at t=1.5, U=K=1, the M=1 and M=2 wavefunctions differ by norm .39372, and the M=2 probability beyond the M=1 sector is .04454. At U=4,K=1 the analogous values are .02871 and .0001793. The finite gauge demonstration is not a converged weak-coupling Coulomb phase or proof of a massless photon.

## 3. Extending strong-parent local protection to infinite electric registers

The previous multicell local estimate assumed bounded interactions including the electric term. An infinite compact rotor violates that assumption because E² is unbounded. The key is to separate unbounded **on-site** terms (on the link-register interaction graph) from bounded unit-shift interactions, and then truncate only a local neighborhood with a controlled error. Related rigorous frameworks include [Tong et al., Provably accurate simulation of gauge theories and bosonic systems](https://arxiv.org/abs/2110.06942) and [Nachtergaele, Sims and Young, time-dependent quasi-locality bounds with unbounded on-site terms](https://arxiv.org/abs/1810.02428). We use a direct elementary bounded-shift argument specialized to compact electric links.

Let N=Σ_x Q_x with Q_x=I-P_x commuting on distinct affine cells, and

    H=ΔN + U Σ_l E_l² + V,

where V is a bounded finite-range interaction sum of CAR hops and plaquette shifts. Each local summand changes an individual link electric eigenvalue by at most one. Assume a fixed finite time window and uniformly bounded initial support |E_l|≤M0, independent of total volume. The initial matter state may be any code state, including entangled states.

### A. A per-link amplitude tail independent of the number of links

Fix an electric link l. Split the Hamiltonian into a part preserving E_l and the remaining bounded terms that can shift it. The latter norm is bounded by j_l, the sum of norms of terms incident on l that change it. Pass to the interaction picture of the preserving part (which may be unbounded). Conjugation preserves the property of changing E_l by at most one. The nth Dyson term can therefore change E_l by at most n and has norm ≤(j_l |t|)^n/n!. Consequently,

    ||1_(|E_l|≥M) exp(-itH) 1_(|E_l|≤M0)||
       ≤ Σ_(n≥M-M0) (j_l |t|)^n/n! = T_l(M,t).

This bound also holds for the cut-off model in which each interaction is compressed to its locally allowed electric interval. It is independent of the total lattice size, Δ, and the electric coefficient U, since those enter only the preserving part. It is a specialization of occupation truncation methods rather than a new general tail theorem.

For an independent one-rotor control with hopping amplitude .3, electric coefficient 0 or 2, times .5 or 2, and cutoff M=2,4,6,8, the verifier compares to M=30 evolution and checks the tail bound and cutoff Duhamel bound (16 tests). These are illustrative finite-reference diagnostics; the analytic bound applies to the full unbounded link.

### B. Local electric cutoff error

In a finite spatial region B, compress each bounded shift term onto |E_l|≤M for the links it touches. The electric on-site energies and matter penalty are unchanged. The truncated state remains in that electric box. On such a state the difference between an exact interaction and its compression can act only on a boundary link |E_l|=M. The triangle inequality and Duhamel give the state-norm error

    ||(U_exact(t)-U_cut(t)) ψ|| ≤ 2 |t| Σ_(l in B) j_l T_l(M,t).

This conservative factor 2 also covers the Hermitian-conjugate shifts. It uses only the local initial support assumption; the rest of the initial state may have arbitrary correlations. The same argument applies to the number-averaged interactions V0 below, because on-site averaging preserves the link-shift range and norm.

### C. Spatial truncation, averaging and the joint limit

On the interaction graph of matter sites and electric link registers, ΔN+UΣE² is a sum of strictly on-site Hamiltonians. Their interaction picture preserves every bounded interaction term's support and norm. Hence standard Lieb–Robinson truncation estimates for bounded time-dependent interactions with unbounded on-site terms apply, uniformly in Δ and U. For bounded local observable O supported in X, replacing the full graph by a radius-R region B_R changes either the exact or averaged expectation value by at most C||O|| exp(c|t|−R), for fixed-dimensional lattices and suitable constants independent of total volume.

On B_R, cutoff |E|≤M, separate

    H_cut = ΔN+ V_total,
    V_total = UΣ E² + V_cut.

The integer N decomposition has Fourier indices m=-2,…,2 for each local matter hop, and zero for electric and magnetic terms. Let v be the sum of norms of bounded terms on the region, and v_tot≤v+|U| M² L_R, where L_R is the number of retained links. The primitive of the oscillating off-diagonal terms has norm ≤6v/Δ. Integrating the Duhamel comparison to the average once by parts gives

    ||U_I(t)-exp(-it(V_total)_0)|| ≤ (6v/Δ)(1+2v_tot|t|).

Combining exact and averaged spatial/electric truncations with this finite-box result gives the following conservative bound on the difference of local expectation values, for the same initial state:

    |<O>_exact - <O>_avg| ≤ ||O|| [
         2 C exp(c|t|-R)
       + 8 |t| Σ_(l in B_R) j_l T_l(M,t)
       + (12 v/Δ)(1+2v_tot |t|) ].

For fixed time and fixed local interaction strengths in D dimensions, choose R=O(log Δ) with a sufficiently large coefficient, and M=M0+ceil(log Δ) in units of a fixed primitive energy scale. Then v=O(log^DΔ), L_R=O(log^DΔ), v_tot=O(log^(D+2)Δ), and the factorial electric tails vanish faster than any inverse power of Δ. The resulting local error is O(log^(2D+2)Δ/Δ), independent of total graph volume. In the native initial zero-violation sector the average preserves N and hence zero violations exactly. Taking O=Q_x yields a local leakage-probability bound even with the unbounded rotor electric Hamiltonian.

This is a finite-time, state-dependent theorem, not an operator-norm bound uniformly over arbitrarily large initial electric fields. It is not global code fidelity, uniform thermodynamic spectral gap, indefinite fault protection, or a continuum photon theorem.

## Replay

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python nativegauge.py` (NumPy, SciPy). The frozen JSON includes the exact sparse radical coefficients, modular ranks and integer witness validation, tetrahedral Gauss basis and dynamics, cutoff comparison and rotor-tail controls. The physical interaction law, parent, face and graph choices, and numerical couplings remain supplied research assumptions.
