# Collective interacting mirror doublets: pure quartic two-cell singlet, real charge transfer and collective Green response

The prior sextic five-charge onsite atom has a unique mirror singlet but breaks canonical particle-hole (PH) to lift a pure-quartic Kramers degeneracy. Increasing its coupling arbitrarily does not decouple the full Wilson wall: in the strong limit eight charged Weyl cones reappear. This pass asks whether genuinely collective local interactions among neighboring mirror atoms can instead remove the onsite degeneracy **without any sextic term**, and what charge transport and Green functions then do. The result is an exact symmetry-preserving interacting dimer, not a full chiral phase.

## 1. Anticommuting information operators from the exact pure-quartic doublet

Use the same five Weyl charges (-9,-5,-1,7,8), two spin components each. The prior chiral_5 atom supplied five explicit gauge-/spin-/parity-invariant quartic monomials T_i, H4=−Σ_i(T_i+T_i†). Remove the sextic term and set

  H_Q=H4+40(Q²+S²).

This Hamiltonian has only Majorana grades zero and four, and canonical antiunitary PH conjugation c_j→c_j† squares to −1 on the 10-complex-mode Fock space. Its exact neutral even spin-singlet ground energy is −2, a doublet, next singlet energy 1−√3. The remaining sectors are separated by the supplied penalties; using ||H4||≤20 and Q²+S²≥3/4 outside neutral singlets gives outside energies ≥10. Thus the exact atom gap above the doublet is d0=3−√3.

In the six-dimensional neutral-singlet basis of prior work with Gram diag(1,2,2,2,2,1), choose ground-doublet column basis

 U=[[-2,-1],[-1,-1],[-1,0],[-1,-1],[1,0],[0,1]],

with Gram B=Uᵀ G U=[[12,6],[6,6]], det B=72. Let n_f be total spin occupation at flavor f. Project the centered physical bilinears X=n_0−1 and Y=n_1−1−(n_0−1)/2 to this doublet. Exact Gram-self-adjoint projected matrices are

 X_d=[[0,−1/3], [−2/3,0]],
 Y_d=[[-1/3,−1/6],[1/3,1/3]].

They anticommute and square respectively to 2I/9 and I/18, both traceless. Thus these simple physical occupation observables furnish two noncommuting logical axes on the protected Kramers doublet. They are PH-odd, gauge-neutral and spin scalar. They do not act as Pauli axes on the entire physical atom.

## 2. Pure-quartic two-cell dimer removes the accidental Kramers obstruction

Place two adjacent mirror cells A,B with Hamiltonian

 H_d=H_Q(A)+H_Q(B)+J[X_A X_B+4Y_A Y_B], J>0.

Products of centered bilinears on distinct cells are pure Majorana grade four; no sextic term or onsite quadratic mass is used. This is local on the two-cell neighborhood, conserves both local charges, both spins, total parity, and canonical PH, now squaring to +1 on 20 complex fermions. Under projection P onto the product of atom doublets, the dimensionless interaction is (2/9)(σ_x⊗σ_x+σ_z⊗σ_z), with exact eigenvalues −4/9,0,0,+4/9 and unique entangled Bell singlet ground. Thus the pair can collectively evade the single-cell Kramers obstruction.

The result survives beyond formal first-order projection. Physical ||X||≤1, ||Y||≤3/2, so ||J(X_A X_B+4Y_A Y_B)||≤10J=ν. At J small, min-max isolates the four lowest eigenstates from the others by d0−2ν. The Schur complement gives a negative semidefinite correction bounded by ν²/(d0−2ν), and the sorted low eigenvalues lie between the corresponding projected eigenvalue and that eigenvalue minus the bound. Therefore the exact ground-doublet-product splitting is at least

  4J/9 − 100 J²/(d0−20J) > J/4     for 0<J≤1/500.

The full Fock space (dimension 2^20=1,048,576) has unique ground and positive global gap >J/4. Along sufficiently small J the unique ground remains neutral on each cell, both local spin singlet, and even parity; those are exact conserved sectors of H_d. At fixed such J, tiling a tangential lattice with independent copies gives a strictly local pure-quartic gapped mirror-layer model with gap uniform in number of dimers. It has an explicitly enlarged two-cell unit and does not preserve all one-cell translations/rotations; coupling to an actual Wilson bulk or neighboring dimers is not covered by this simple product construction.

## 3. Real charge transfer with preserved staggered PH

Introduce genuine flavor- and spin-preserving CAR hopping of strength t between the two mirror cells,

 V_t=t Σ_{f,σ}(c_A,fσ† c_B,fσ+h.c.).

Its norm ≤10|t|. It preserves global charge Q_A+Q_B, global spin, and parity; local charges need not remain conserved. Define antiunitary staggered PH by C c_A C^−1=c_A†, C c_B C^−1=−c_B†. The hopping is invariant: the sign from different sublattices cancels fermionic reordering. Onsite quartics and intercell density products remain invariant. This PH squares to +1 (canonical all-mode PH on 20 complex modes, composed with B parity, which is invariant under canonical PH). For J≤1/500 and |t|<J/80, the full dimer ground remains unique by min-max, with certified gap at least J/4−20|t|>0. It retains zero global charge, total spin singlet and even parity, and its PH symmetry enforces <Q_A>=<Q_B>=0.

There is nevertheless genuine fluctuating charge transfer. At J→0^+, the normalized doublet-product singlet is (u1_Au2_B−u2_Au1_B)/12 because det B=72. Its |vac_A,full_B> component has amplitude −1/6 (and opposite component +1/6). Hopping one fixed mode from full B to vacuum A yields a specified charged intermediate occupation configuration. No distinct neutral ancestor with two particles on A and eight on B can yield the same final configuration, because the charge set contains no opposite pair (two A particles cannot have zero charge). Thus this matrix element cannot cancel and the hopping acts nontrivially on the projected Bell ground. The exact dimer ground converges to this singlet for J→0^+ by the four-level Schur estimate and its unique projected gap. Hence for sufficiently small positive J the full CAR hopping still maps the exact ground |ψ_J> nontrivially into sectors with nonzero Q_A.

Let R_J be the reduced resolvent of H_d above its unique ground. It preserves local charge sectors when t=0. Ordinary finite-dimensional isolated-eigenvalue perturbation then yields

 Var(Q_A)=t² ||Q_A R_J (V_t/t)|ψ_J>||² + O(t³),

with strictly positive coefficient for all sufficiently small J>0. Since global charge is exactly zero, <Q_A Q_B>=−Var(Q_A). This provides a local, globally neutral, entangled and charge-transferring interacting primitive; a static product of individual charge singlets cannot reproduce this virtual transfer. It is not a proof of a propagating charged mirror mode or gauge-field response.

## 4. Staggered PH: onsite Green zeros versus full collective matrix

Let G_{ij}(0) be the normal zero-frequency single-fermion Green function in a fixed flavor/spin of the unique gapped dimer ground. Its exact Lehmann expression is

 G_{ij}(0)=<b_j|R_-|b_i>−<a_i|R_+|a_j>,
 a_i=c_i†|ψ>, b_i=c_i|ψ>,

where R_± are positive resolvents in the global charge ±q sectors. Anomalous contractions vanish because no q_i+q_j=0. PH maps a_i to η_i b_i up to the common ground-state phase, η_A=+1,η_B=−1, and R_+ to R_-. Antiunitarity gives <a_i|R_+|a_j>=η_iη_j <b_j|R_-|b_i>. Therefore the exact identity is

  G_{ij}(0)=(1−η_iη_j)<b_j|R_-|b_i>.

In particular every same-sublattice zero-frequency block vanishes exactly, but cross-sublattice matrix elements are not symmetry-forbidden. These are **collective** Green functions: if G_AB=u≠0 (real for the present real Hamiltonian), the full two-site matrix at zero frequency has eigenvalues +u and −u and is invertible. Zero onsite diagonal Green responses are not zeros of the collective matrix. Periodically repeating isolated dimers in real space leaves those two-site eigenvalues at each doubled-cell momentum, even though local entries vanish. This is a new explicit reason not to diagnose mirror decoupling or momentum-space singularities solely from local atom data. The prior exact Wilson inertia obstruction concerned the full charge-resolved inverse, not diagonal elements.

## 5. Full CAR numerical controls

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Reconstructs onsite quartic doublet, exact projected density matrices and spectrum, and builds the actual 20-mode two-cell CAR Hamiltonian in total Q=0,S_z=0 occupation sector (5026 states), including all ten charge-transfer hopping terms. Four-state product-doublet initial block, sparse Hermitian eigensolver, seven J,t controls. Exact atom gap and small-coupling global bounds are analytic; at larger couplings only neutral-sector spectra and residuals are claimed. At J=.002,t=1e−5 the rigorous global gap lower bound is .0003; the observed neutral gap is .00088826285 and local charge variance 9.37e−15. Increasing t to .001 at the same J gives variance 9.37e−11; ratio after dividing by t² agrees within 2e−6. At J=.05,t=.1 the numerical neutral gap .0218500, Bell overlap .9997407, local charge variance 9.35917e−7 and ground residual <1e−9.

Three independent J,t controls compute all five spin-up flavor Green matrices via sparse charged-sector linear solves with verified residual. At rigorous J=.002,t=1e−5, q=−1 cross G_AB≈−1.133096e−9 while both diagonals ≤2.25e−14. At J=.05,t=.1, q=−1 cross G_AB≈−1.1252721e−5 with diagonal max≈2.02e−13. This robustly illustrates nonzero collective Green eigenvalues despite onsite zero symmetry. The cross values are numerical resolvent results, not exact rational sign certificates. At intermediate couplings we do not infer global uniqueness from neutral-sector diagonalization alone.

Literature context: https://arxiv.org/abs/0901.3402 on mirror anomaly matching and decoupling; https://arxiv.org/abs/2307.12223 on interlayer interacting symmetric mass generation and Green zeros; https://arxiv.org/abs/1011.2273 on Green-function topological invariants. This derivation is specific to the supplied five-charge pure quartic atoms and nearest-neighbor density interactions. It establishes a new collective primitive beyond the sextic onsite atom, but not a full interacting Wilson-surface spectral gap, translationally symmetric single-cell phase, or dynamical anomaly transfer.
