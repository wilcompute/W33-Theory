# Full normal-chain embedding of the genuinely chiral five-charge atom

The preceding activation/record dynamics work constructed a real geometric triplet with mirror pairing; the subsequent five-charge packet gave a unique neutral, parity-even spin-singlet atom with no Majorana bilinear, using a sextic term to break an accidental quartic particle-hole Kramers symmetry. Here we embed that interacting atom into a full finite Wilson normal chain and obtain a uniform-in-thickness, quantitative low-band theorem. The charge multiplet is (-9,-5,-1,7,8); all linear and cubic anomaly sums vanish and no bilinear pairing is gauge-neutral. For the exact atom H_A, its neutral singlet ground E_A≈−2.521459251 and certified gap d_A>1010/1081 were obtained from six-dimensional rational root isolation (previous chiral.py/md). The atom is multiplied by g>0.

## 1. Separate the unpaired mirror chirality, not the whole layer

Use L normal cells A_j,B_j (j=0,...,L−1), with two spin channels per flavor on each chirality. Wilson normal hopping is B_j†(J A_{j+1}−M A_j)+h.c. for 0≤j<L−1 and −M B_{L−1}†A_{L−1}+h.c. For a supplied tangential twist k, use M=Σ_i(1−cos k_i), D=σ·sin k, s=|sin k|, and +D on A, −D on B, same for all five flavors. J=1 in the numerical comparator. This is a fully interacting normal chain with one tangential unit cell and boundary twists; it is **not** a claim that different momentum sectors of an extended interacting slab are independent. In an extended local lattice the atom acts onsite, so momenta can mix.

Put gH_A on the **unpaired** B_{L−1} modes only, with the supplied −D retained. This projector is just the local chirality projector on the last layer; it is not a nonlocal momentum-space projector. The other chirality on the last layer remains a member of the J-dimer chain.

Temporarily omit B_{L−1}. The rectangular normal coupling matrix T has entries T_{j,j}=−M, T_{j,j+1}=J. Its single normalized zero vector is z_j=(M/J)^j / sqrt(Σ_{r=0}^{L−1}(M/J)^{2r}). Thus the A-sublattice physical mode has exactly Hamiltonian D. The other singular values of T are at least J−|M|: TT†=(J²+M²)I−JM(path adjacency) and ||adjacency||≤2. The full truncated free Hamiltonian squared is block diagonal with eigenvalues s²+singular-value², because ±D anticommute with the offdiagonal normal hopping. Its other modes are gapped by J−|M| for |M|<J. Filled negative modes have a unique many-body Fock vacuum with excitation gap at least this bound, preserving charge and even total parity.

Decompose A_{L−1} into its physical mode and orthogonal massive modes. The mirror boundary bond becomes

  V_z=−v Σ_{f,σ}(B_{L−1,fσ}† z_{fσ}+h.c.),
  v=M z_{L−1}=M(M/J)^{L−1}/sqrt(Σ_r(M/J)^{2r}),

and a separate bulk-mirror bond V_b with single-channel amplitude η=|M|sqrt(1−|z_{L−1}|²). On fermion Fock space the norm of each normalized single-channel hopping is one (eigenvalues −1,0,0,+1 on the two modes), so ||V_z||≤10|v| and ||V_b||≤10η.

## 2. Uniform finite-thickness many-body low-band theorem

Consider the bath consisting of the gapped normal modes plus the interacting mirror atom. Before V_b is switched on, its unique vacuum gap is at least min(J−|M|, g d_A−5s). The atom spin term −2 sin(k)·S annihilates its singlet ground; its norm is ≤5s (each independent flavor has spin energies ±s and maximal occupation imbalance one). By min-max, adding V_b leaves the ground unique whenever

  Δ = min(J−|M|,g d_A−5s)−20η >0.

The bath gap is ≥Δ. This uses no extensive perturbation on the interior: the norm cost comes from one boundary bond of ten channels, independent of L. The ground remains neutral and parity even along the interpolating gapped path because the Hamiltonian preserves these symmetries.

At V_z=0, the 10 physical modes give a 2^10=1024-dimensional low Fock band, with free energies from the Weyl Hamiltonian D. The width is W=10s; the energy separation to all states with excited bath is at least δ=Δ−10s. Let ν=10|v|. If δ>2ν, the lowest 1024 states of the **full interacting normal-chain Hamiltonian** are separated from all other states by at least δ−2ν. This is exact min-max and requires no independent-momentum factorization of the interaction. The low-band states are distinct from bath/mirror excitations.

Let P project to the bath ground (tensored with the entire physical Fock space), and P⊥=1−P. Since the bath ground has definite parity, PB_{L−1}P=0 and PV_zP=0. For each exact low energy λ, the P⊥ block is separated by δ−ν from λ (upper bound on low energies by min-max, lower bound on the bath-excited block). Schur complement gives

  ||P⊥ψ_λ|| ≤ ν/(δ−ν) ≡ ε.

The induced energy-dependent correction has norm ≤ν²/(δ−ν). Sorted low-band eigenvalues λ_j obey

  a_j−ν²/(δ−ν) ≤ λ_j ≤ a_j,

where a_j are the bath ground energy plus free physical Fock energies. The upper bound follows by restricting min-max to P, the lower by the Schur complement inertia and its norm bound at λ. Thus the physical band is asymptotically the free Weyl Fock band under thickness increase, with corrections O((M/J)^{2L}) for fixed near-origin M, and the next band remains separated uniformly in L. For any pair of low-energy eigenstates, the mirror elementary annihilator matrix element satisfies

  |<ψ_i| B_{L−1,fσ} |ψ_j>| ≤ 2ε+ε²,

from PB_{L−1}P=0, expansion into P and P⊥, and unit operator norm. This bounds each mirror low-energy spectral transition amplitude, not a volume-uniform sum over an extended surface. At M=0 the mirror low-energy amplitude is exactly zero.

For small fixed k, M=O(|k|²), s=O(|k|). The energy correction is O(|k|^{4L}), while the individual mirror transition amplitude is O(|k|^{2L}) and the gap remains positive for sufficiently small k. This is a genuine interacting five-charge projected mirror repair in the specified near-origin full normal-chain comparator. It excludes relocation among the normal layers in this rigorously controlled region, rather than inferring it from the isolated onsite gap. It does not control Brillouin corners, arbitrary tangential many-body coupling, gauge-field dynamics or topological anomaly flow.

## 3. Strong whole-layer interaction has a different exact limit

At M=0, every B_j is matched to A_{j+1} by a J-dimer except B_{L−1}; A_0 is the physical unpaired mode. If one freezes both A_{L−1} and B_{L−1} by making a supplied whole-layer gap large, the chain's decoupled limit leaves B_{L−2} also unpaired. The mirror relocates exactly to the previous layer. In contrast freezing only the unpaired B_{L−1} preserves all J-dimers, leaving exactly A_0. This is a simple but important distinction between two different local interaction placements. At nonzero M, the whole-layer argument is a strong-coupling comparator; it does not claim every finite whole-layer coupling relocates a zero. See prior literature Golterman et al. https://arxiv.org/abs/hep-lat/9309015 and Poppitz/Shang https://arxiv.org/abs/0901.3402 for related mirror failures in lattice gauge settings, and https://arxiv.org/abs/2608.29963 for Majorana-chain numerical SMG tests (not the same multiplet or construction).

## 4. Executable controls

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Reconstructs the full 1024-dimensional atom and its exact singlet gap comparator; tests the rectangular chain zero vector, massive singular spectrum, folded spinful Wilson spectrum, low-band bounds for 36 combinations of L=1..32, momenta including zero, and matched-versus-whole-layer removal. All assertions pass. Includes fully interacting CAR simulation of the atom coupled to one complete spinful exterior flavor (4096 total Fock states, exact selected charge-sector diagonalizations at four t). The four lowest near-atom energies obey the same gap/leakage theorem with two active channels. At t=.05 second-order spectral shifts match the exact energies within 2.45e−10; maximum physical-state leakage amplitude 0.000958 vs bound 0.11986; largest tested mirror annihilator matrix element between low states 0.000468. This smaller actual interacting simulation is not claimed to diagonalize the exponentially huge full ten-channel chain: its general 1024-dimensional low-band claim is the analytic perturbation result above.
