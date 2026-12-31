# A spin-dimer readiness reservoir, microscopic hopping sign, and the cost of compensating exchange

Baseline master f4106638b08882516198ff26672922c0e981157e (Life 0.120), previous attachment geometry.md. That pass derived a finite coordination theorem for positive candidate hopping but assumed a per-ready-port cost, an external set of available candidates and the hopping sign. Here a concrete underlying physical spin model supplies the readiness activation energy and direct hopping, a finite reservoir coherently activates/deactivates candidate leaves, and actual spin-exchange calculations reveal a nontrivial obstruction to identifying the desired selector directly with isotropic Heisenberg exchange.

## 1. Readiness and contact marker from the same native physical dimer

Place two spin-1/2 constituents at each candidate port i, with total spin T_i=s_i1+s_i2. Their antiferromagnetic contact energy is

    H_ready,i = c0 (s_i1·s_i2 + 3 I/4) = c0 P_triplet,i.

The singlet is inactive and costs zero. The triplet is active and costs c0>0 exactly. No separately postulated per-port chemical penalty is necessary in this comparator. Mark an attached active port by its spin deviation from the polarized triplet |t+>: define N_i=P_triplet,i−T_i^z. N_i has values (0,0,1,2) on |s>,|t+>,|t0>,|t−>. In the sector N_mag=Σ_i N_i=1, there is exactly one active port with |t0>, and all remaining active ports are |t+>; inactive ports are singlets. This conserved excitation is the attachment selector, which can only hop to an existing active port.

Take the physical transverse exchange between dimers

    H_XY = J/2 Σ_(i<j)(T_i^+ T_j^-+T_i^- T_j^+), J>0.

It is a sum of actual pairwise spin XY exchanges between physical constituents. It annihilates singlet leaf sites, commutes with each P_triplet, and conserves N_mag. On the one-marker sector its hopping amplitude is +J, because both triplet raising/lowering matrix elements are sqrt(2). There is no diagonal interaction on fully polarized active leaves. Thus the sign and the linear cost are direct physical consequences of the supplied antiferromagnetic dimer and transverse exchange coefficients; they do not need separate graph kinetic terms.

As in the previous geometry attachment model, supply the selector-dependent spin contact with a data port only when its marker is present. It is proportional to N_i in the constrained one-marker sector. The earlier physical screened port link yields the exact ground-space recoupling matrix element 1/d. Projecting the marker hop to the Bell-attachment band produces vacancy-interchange hopping +J/d. The controlled port contact, fixed candidate lattice and one-marker sector are still supplied; the new physical dimer is the source of the availability cost and token hopping, not a derivation of every part of the interaction.

## 2. Finite conserved reservoir creates and removes actual candidate leaves

A local singlet-to-polarized-triplet transition changes availability but not N_i. Let D^+=s_1^+−s_2^+. The local two-constituent operator

    A^+ = −[D^+ + {T^z,D^+}]/(2 sqrt(2)) = |t+><s|

is exact (the anticommutator suppresses the unwanted transition |t−>→|s>). Couple this operator to a finite oscillator reservoir a:

    H_birth=γ Σ_i(A_i^+ a + A_i^- a†).

This operator physically creates/removes a ready triplet while transferring one reservoir excitation. It is a supplied local selector interaction (up to three subsystems including reservoir), not a claim that unconditional isotropic pair exchange alone generates it. The total candidate-resource budget Q=Σ P_triplet + a†a is conserved, as is N_mag. If the reservoir energy is ω_R a†a, the actual availability cost at fixed Q is c=c0−ω_R. This is a microscopic difference of dimer and reservoir excitation energies, not an independent graph penalty. The finite reservoir can supply or accept candidate excitations coherently, although its initial energy budget is supplied.

On the physical constrained sector Q=M, N_mag=1, label configurations by ready subset R⊂{1,...,M}, marker h∈R, and reservoir occupancy M−|R|. Then the exact matrix is

    diagonal c |R|,
    marker hop h→j∈R with amplitude +J,
    add inactive j≠h to R with amplitude γ sqrt(M−|R|),
    remove ready j≠h with amplitude γ sqrt(M−|R|+1).

The marked site cannot be destroyed by the selective transition because A^-|t0>=0. These formulas are explicitly checked on full physical two-spin dimers and finite reservoir for M=2,3,4 (dimensions 48,256,1280). Conservation commutators below 5.6e-17, complete restricted-matrix residual below 4.5e-16, and code-invariant evolution residual below 2.3e-16. There is no supplied sequence of creation pulses.

When screened data ports are included in their leading Bell-attachment model, the geometry marker hops with amplitude J/d and permutes the free data labels. A readiness addition or removal on an unmarked site leaves the port data unchanged (the data register exists whether or not the contact is ready). This gives a concrete autonomous finite geometry/matter Hamiltonian at the projected level, not just a thermal sum over graph choices.

## 3. Finite coordination survives weak quantum candidate creation

For γ=0 and positive hopping, the exact previous vacancy-interchange theorem gives energy c m−(J/d)min(d,m−1) for m active candidates. If 0<c<J/d and M≥d+1, the optimal readiness is m=d+1. The availability is now a real local triplet excitation, and its cost comes from the two-spin dimer and reservoir. For positive J=1 and d=3, c=.15 is within the required interval.

We build the COMPLETE leading projected coherent selector/data Hamiltonian, including all ready subsets; total dimension M 2^(M−1) d^(M−1). Sparse diagonalization up to M=6,d=3, dimension46,656, verifies finite quantum birth rather than assuming m fixed:

    M      c      γ      probability m=4      expected m
    5     .15    .01      .9756604             3.986002
    6     .15    .001     .9994657             3.999910
    6     .15    .01      .9499048             3.989730
    6     .15    .04      .5831841             3.753541

The sharp finite coordination crosses over into a broad superposition as reservoir coupling becomes larger than the readiness energy differences. For M=5,c=.4,γ=.01, the inactive-preferred side has m=1 probability .795511; for c=.30 close to the threshold, m=4 probability only .589837. The marker requires at least one active candidate in this conserved sector, so zero ready sites cannot occur. This is finite-resource candidate readiness, not the number of simultaneously occupied contacts or a proof of spatial dimension.

If the bare hopping sign is reversed, the gain instead grows linearly as −|J|(m−1)/d, and all M available reservoir triplets are favored for 0<c<|J|/d. At M=5,c=.15,γ=.01 the maximal readiness m=5 occurs with .987994 probability. The two signs are physically different once attached data produce nontrivial transport holonomy.

## 4. Important negative result: plain isotropic exchange does NOT select the same coordination

Replace the transverse spin interaction by full positive Heisenberg J T_i·T_j. The transverse hopping is unchanged, but the unavoidable diagonal T_i^z T_j^z term now adds exactly

    J (m−1)(m−2)/2

on the one-marker sector: there are m−1 polarized ready spectators, each contributes pair value one, whereas the marker T^z=0 and inactive singlets contribute zero. This is the actual total longitudinal bond energy, not a removable constant across variable m. It is independently checked on every physical dimer sector in the first experiment.

The total projected energy becomes c m+J(m−1)(m−2)/2−(J/d)min(d,m−1). For positive c,J and d≥2 every increase beyond m=2 costs at least J in longitudinal energy and gains at most J/d in hopping, so no optimum larger than two is possible. At M=5,c=.15,γ=.01 full projected isotropic dynamics gives m=2 probability .961488 instead of the desired four. Thus the native positive hopping sign alone is insufficient; its microscopic diagonal response is essential. An unconditional assertion that ordinary isotropic exchange naturally selects qutrit coordination four is ruled out in this physical dimer architecture.

There is a related sign trap. If direct hopping is absent and positive exchange is mediated through a high-energy intermediate of energy Δ, second-order elimination gives negative hopping −J²/Δ. Two high-energy intermediates in series instead give a positive third-order contribution J³/Δ² (separate diagonal shifts occur). Actual finite one-marker matrices for both paths reproduce these signs and coefficients as Δ increases to 100. A naive virtual positive-contact implementation can therefore reverse the very sign that was responsible for finite coordination.

## 5. Physical polarizable mediator compensates the isotropic longitudinal term, but backreaction limits scaling

To repair the isotropic diagonal penalty without merely assigning a negative longitudinal edge term, add one physical two-level polarizable mediator to each *candidate* edge. Couple it locally by

    H_med(z_i+z_j)=Δ |1><1| + b (T_i^z+T_j^z) X_med.

The two terms b T_i^z X_med and b T_j^z X_med are local pair couplings to the mediator (T_i sums two physical constituents). In the one-marker sector each z_i=T_i^z is binary (0 or1). The exact lower mediator energy is

    f(s)=(Δ−sqrt(Δ²+4 b² s²))/2, s=z_i+z_j.

Its discrete cross coefficient is f(2)−2f(1), negative. Set J=1 and choose b to satisfy

    1+f(2)−2f(1)=0.

For Δ>2 there is an exact positive solution, with x=(3Δ²+(Δ−2)²)/(4(Δ−2)) and b²=(x²−Δ²)/4. Add the native linear field −f(1)T_i^z per edge incidence. Then the exact *dressed static diagonal* energy for each of the four binary z-pair cases is zero: the unwanted isotropic energy has been canceled by the actual polarizable mediator response and a linear field, not a bare negative product term. The parameters must be selected; this cancellation is not enforced by symmetry.

The mediator's ground state depends on s. Moving a marker changes the mediator state on all incident edges except the shared edge between origin and destination. In a complete M-candidate graph with m ready leaves, the resulting physical projected hopping is

    J_eff(m)=J r_21^[2(m−2)] r_10^[2(M−m)],

where r_ab is the positive overlap of the mediator ground states at s=a,b. It retains the positive hopping sign but generally reduces its magnitude. The overlap formula is verified on the entire physical selector+mediator matrix for M=3,4 and each allowed m=2..M, at Δ=5,10,30,100 (20 cases). At Δ=100, M=4,m=4, the physical dressed hop is .9906055863 with J=1, actual full low-band gap97.06446 and minimum dressed-space overlap .99998852. This is a calculation of physical selector/mediator backreaction without the additional port data or reservoir; combining the effective models requires separation of all excitation gaps.

This compensation introduces a new scalability obstruction. At fixed finite Δ and b, both r_10,r_21<1; hence for every m,

    J_eff(m)/J ≤ max(r_10,r_21)^[2(M−2)] → 0 as M→∞.

The mediators acquire a distributed record of the attachment marker, and the combined overlap decays exponentially with the number of candidate edges incident to the moved marker. At Δ=5 even the upper bound falls to .07584 for M=100 and 2.03e−6 for M=500. Thus exact static cancellation of unwanted readiness energy does not ensure scalable coherent geometry motion. A sparse mediator architecture, increased gap scaling with capacity, or correlated mediator recovery is needed. This is a sharp model-scoped distinction between eliminating diagonal energetic obstruction and retaining coherent attachment mobility.

The direct XY realization avoids that specific compensating-mediator record but has supplied anisotropic exchange. The mediator realization restores the desired leading diagonal physics from isotropic exchange with additional tuned degrees of freedom, not a universal automatic microscopic selection principle. Neither comparator derives the underlying candidate graph, controls the physical reservoir from scratch, or establishes a continuum gravitational coordination law.

Primary context: spin-dimer singlet/triplet bond operators https://arxiv.org/abs/1003.5261, triplon physics in quantum magnets https://www.nature.com/articles/nphys894, and frustrated high-field magnon effective models https://arxiv.org/abs/1304.4136. Repo context checked; standalone geometry.py passed.
