# Geometric winding-triplet boundary matter with gauge-invariant mirror pairing

Baseline 02adb49 (Life v0.90); parallel work includes fibre-exchange access, corrected inspiral, clockless conserving qutrit exchange and Wilson string pairing. The prior winding packet established exact internal chiral zero modes and rotation charges J=(-1,0,+1) for winding three. These charges are a real U(1) representation (two opposite charges and neutral) and pass cubic and mixed gravitational perturbative anomaly tests. We now exploit that reality to build a local spatial slab regulator with mirror-only gauge-neutral pairing. This is a new exact free-spatial comparator, plus a small genuinely dynamical CAR gauge control, not a complete interacting chiral Standard Model. Majorana domain-wall mass mechanisms are established: [domain-wall fermions with Majorana couplings](https://arxiv.org/abs/hep-lat/9705001), [lattice fermions with Majorana couplings](https://arxiv.org/abs/hep-lat/9709058), [single massless Majorana fermion on the domain wall](https://arxiv.org/abs/hep-lat/9712009). The exact finite-slab mass formula, arbitrary static gauge zero-mode test, and identification with the analytic winding J multiplet are the deductions specific to this packet.

## 1. Local finite Wilson slab and gauge-invariant mirror term

Take three physical lattice momentum coordinates k, extra open chain j=0,...,L−1, spin 2 and two extra-orbital channels tau. The one-particle Wilson Hamiltonian for each flavor is, in lattice units at tuned Wilson mass m=-1,
    H_W(k)=[[−σ·s,T],[T†,+σ·s]],
    s_i=sin k_i, M=Σ_i(1−cos k_i), T=M I−S,
where S is the strictly lower one-step shift along the extra chain. T maps minus channel j to plus j+1, with negative unit hopping. At M=0 there are exact unpaired plus orbital at left j=0 (physical mode with negative Weyl sign), minus orbital at right j=L−1 (opposite Weyl sign), and L−1 unit dimers. This is a finite open-slab Wilson regulator, one additional supplied coordinate, and local finite-range Hamiltonian in physical and extra lattice coordinates.

Let flavor swap F_{q,q'}=δ_{q,-q'}, q=-1,0,+1. It is symmetric and FJF=-J. The local pairing on the rightmost minus orbital is Δ ψ_R^T (iσ2)F ψ_R/2 plus Hermitian conjugate (an irrelevant overall phase/sign can be absorbed in Δ). The spin factor is antisymmetric; flavor factor symmetric, satisfying CAR. Every paired term carries total charge zero; neutral flavor admits Majorana pairing, opposite charges admit a real Dirac-pair contraction. This coupling preserves the geometric U(1), CAR and fermion parity, but deliberately violates separate fermion-number conservation. Hence Nielsen-Ninomiya assumptions for independent complex number-conserving Weyl fermions are relaxed, not contradicted. It works for this REAL charge set, not a generic anomaly-free chiral representation lacking a symmetric invariant pairing.

In the Nambu convention where holes are charge-swapped and spin-time-reversed, the normal spin time-reversal symmetry (the extra chain T is real) gives
    H_BdG(k)=ν_z H_W(k)+ν_x Δ P_R,
where P_R is the orthogonal projector onto the rightmost minus orbital, tensored with spin/flavor identity. Nambu coordinates are redundant; they are not additional physical Weyl flavors. Take finite Δ>0.

## 2. Exact band dispersion, absence of unwanted zeros for all momenta

Let H_chain=[[0,T],[T†,0]], K=ν_z H_chain+ν_x ΔP_R (orbital, layer and Nambu only). The tangential term −ν_z τ_z σ·s anticommutes with both chain term and pairing, yielding
    H_BdG²=|s|² I + K(M)².
K anticommutes with ν_y. After constant Nambu rotation, K is off-diagonal with blocks B and B†, where B=H_chain+iΔP_R. Its positive masses are singular values of B. Thus the exact full dispersion is E²=|s|²+m_j(M)². This equality is stronger than a numerical dispersion fit.

Any exact zero requires s=0. Then B u=0 implies, by imaginary part of <u,Bu>,
    Δ ||P_R u||²=0 => P_Ru=0 and H_chain u=0.
At all corners except origin, M=2,4,6 and T is invertible (det T=M^L). At origin M=0, ker H_chain contains one orbital on each boundary. The pairing projector eliminates only the mirror, leaving the physical left orbital exactly. Consequently for every positive finite Δ and L>=2 the only zero-energy momentum anywhere on the Brillouin torus is the origin. There is precisely one physical Weyl cone per geometric flavor there (the BdG doubling is particle-hole redundancy). The mirror mass at k=0 is exactly Δ, while interior dimers have unit mass; the physical zero state is strictly supported on one boundary site. This avoids the duplicate nodes of the earlier index-preserving Wilson attempt by using a separate dimension and CAR pairing that is gauge invariant in the real representation.

The verifier checks the full square identity at 36 generic momentum/width/pairing combinations (maximum residual 7.11e−15) and a 9³ momentum grid for twelve L,Δ combinations. No extra zero points are found, in agreement with the all-momentum analytic argument.

## 3. Exact inverse, ultra-suppressed physical Majorana mass and strong-pairing seesaw

For M>0 the inverse is elementary:
    B^-1=[[−iΔ (T†)^−1 P_R T^-1,(T†)^−1],[T^-1,0]].
Here the rank-one projector in the upper-left product acts on the minus-chain coordinates. Since T^-1=Σ_{r=1}^L M^-r S^(r−1), its norm is at most U=Σ_{r=1}^L M^-r. The rank-one upper-left term has exact norm Δ A, A=Σ_{r=1}^L M^(-2r). Hence, writing m_min=||B^-1||^-1,
    1/(Δ A+U) <= m_min <= 1/(Δ A).
These bounds are rigorous on the *entire* positive M axis. At fixed Δ and M→0,
    m_min ~ M^(2L)/Δ.
Equivalently a trial residual uses plus u_j=M^j and minus v_j=(i/Δ) M^L M^(L−1−j); then B(u,v)=i M^(2L)/Δ e_left, norm of trial >=1. This gives the same leading suppression, with no need for floating-point singular values at tiny masses. Exact zero-energy Feshbach elimination at s=0, treating M as independent parameter, first integrates all interior dimers (invertible upper-triangular block) and obtains boundary hopping M^L, then eliminates the mirror iΔ term to produce the physical scalar block i M^(2L)/Δ (equivalently Δ_eff ν_x in BdG convention). The verifier checks all 90 rational Schur complements and full inverses exactly.

At physical momentum near origin M=O(|k|²), so the induced Majorana term is O(|k|^(4L)); its correction to |sin k| in the lowest positive dispersion is O(|k|^(8L−1)). The usual finite-spacing lattice sine dispersion still has O(k³) corrections, which this pairing does not remove. The leading cone is shared with Maxwell only if its leading physical metric and speed have been matched as in the prior Hodge construction.

A different limit exposes the seesaw. For fixed M>0 and Δ→∞,
    m_min ~ 1/(Δ A).
In particular at the unwanted corners M=2,4,6, overlarge pairing produces arbitrarily light modes rather than clean mirror isolation. No exact zero appears at finite Δ, but the gap closes in this limit. This is the precise quantitative version of the known large-Majorana-mass issue, not an automatic construction for arbitrarily strong interactions.

For physical tangential refinement k=b p, dimensionless Hamiltonian scaled by b^-1 with fixed L and finite nonzero dimensionless Δ, the unwanted corner gaps diverge like b^-1. The induced physical-boundary mass is O(b^(4L−1)), which vanishes, and the leading physical dispersion is ±|p|. If Δ grows with refinement, the large-pairing corner seesaw requires bΔ→0 to maintain infinite physical corner gap. This is a free regulator continuum statement at tuned m=-1, not a proof that that tuning is radiatively stable, that the correct charged gauge field survives or that an interacting continuum limit is achieved.

## 4. Arbitrary static background gauge links shared across all layers

For a static physical U(1) gauge background acting through integer rotation generator J, use unitary tangential shifts T_i^{cov}. Let
    M=Σ_i [I−(T_i^{cov}+T_i^{cov†})/2] >= 0,
    D=Σ_i σ_i(T_i^{cov}−T_i^{cov†})/(2i).
Use these same tangential operators on all extra layers (extra-direction links trivial in this comparison). Then ker M consists exactly of simultaneous covariantly constant sections, since <u,M u> is a sum of ||(I−T_i^{cov})u||²/2. These are annihilated by D, and their orthogonal complement is invariant under self-adjoint M,D. In charge-swapped/time-reversed hole convention the static U(1) links transform consistently; mean-field BdG still has K=ν_z H_W+ν_x ΔP_R. The first square formula with |s|² is generally no longer valid because D and M need not commute, but the exact zero test remains valid: (H_W+iΔP_R)u=0 implies H_W u=0,P_Ru=0. On ker M orthogonal complement M invertible. Write layer spinors (u_j,v_j) and their equations
    −D u_j+M v_j−v_(j−1)=0,
    +D v_j+M u_j−u_(j+1)=0,
with v_(−1)=u_L=0. Since v_(L−1)=0, last minus equation forces u_(L−1)=0, last plus forces v_(L−2)=0, and backwards recursion forces all coordinates zero. On ker M, D and M are zero, so exactly the unpaired physical left boundary survives. Thus
    dim ker(H_W+iΔP_R) = dim ker M (including spin/flavor).

This is a stronger static zero-mode theorem than a momentum search. It does not guarantee nonzero physical charged zero modes at finite volume with nontrivial flux or holonomy; these can be absent when covariantly constant charged sections do not exist. Nor is absence of exact zero a continuum anomaly-transfer calculation. Gauge fluctuations, layer-dependent fields and interactions can change low spectra.

Verified on a 3³ physical torus with two extra layers and one charge/spin sector: flat and pure-gauge backgrounds have 2 covariantly constant spin dimensions and exactly 2 physical zeros; a uniform twist and random curved background have neither. Full B dimension 216 in each test. Lowest singular values in twist and random flux were .2667314 and .58571295 respectively.

## 5. Actual CAR and dynamical quantum-link control

The mirror pair operator is gauge invariant before choosing a background gauge; it creates or annihilates two opposite charges (or two neutral spin components) at one site. With a compact dynamical link each normal hopping dresses with an electric shift equal to its charge, while on-site pair creation needs no electric change. These facts survive canonical anticommutation and prove exact Gauss commutation for the indicated local Hamiltonian terms.

As a small independent quantum check, a two-site spinless comparator has q=-1,0,+1 modes at each site and a single Z3 electric link. The full Fock-link basis has 192 dimensions, the zero-Gauss sector 24. Fermionic hopping carries Jordan-Wigner/CAR signs and shifts electric value e by -q when transporting q from site 0 to site 1. At site 1 a pair creation/annihilation operator connects q=-1 and +1; it changes total particle number by two and preserves parity and total charge. The verifier constructs all 288 nonzero hopping matrix entries and 96 nonzero pairing entries, checks exact Gauss commutation for both, then evolves the vacuum with hopping, pairing and dynamical electric energy. Nine cases (three couplings, three times) have Gauss residual below 6e−16. The electric coupling changes charge-pair occupation and electric-field expectations; e.g. at t=2, zero electric coupling gives electric occupation .406632 while coupling 2 gives .1285875. This is genuinely reciprocal quantum evolution in a small CAR model with number-breaking gauge-neutral pairs, but not interacting 3+1D Weyl slab spectroscopy, no photon pole, no realistic chiral charge content.

## 6. Interpretation and replay

The analytic winding J triplet can be coupled to an exactly gauge-invariant free-spatial mirror-paired slab with one massless handedness per flavor, correct local Weyl slope, and no redundant exact zero for finite pairing. That is a constructive advance over the prior purely internal-index propagation obstruction. The crucial ingredient is that the J charge representation is real: the two charged modes can be mass-paired and the neutral mode has Majorana pairing. As a continuum gauge representation this is vectorlike in its charged content, not a realistic genuinely chiral anomaly-free spectrum. The mirror mass also breaks fermion-number conservation and relies on an extra supplied dimension and tuned Wilson mass. Quantum corrections can generate allowed physical boundary mass and shift critical parameters; demonstrating suppression under actual 3D dynamical gauge fluctuations remains open. The finite quantum-link control certifies gauge consistency of the interaction, not that quantum radiative mirror decoupling persists.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Uses SymPy exact rational identities and NumPy/SciPy numerical spectra/evolution. All assertions passed. No external publication by this worker.
