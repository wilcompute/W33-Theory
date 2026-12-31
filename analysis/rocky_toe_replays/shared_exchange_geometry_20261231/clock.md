# Native screened quantum link: Gauss energy from exchange and flux transfer through two virtual scales

Baseline master 27f07baf99970fab28e5318021f13fc9a46ec78e (Life 0.111), previous screened ternary clocks and energy_flux_clock.md. The latter supplied the kinematics and erasure cost of a relative phase dressed by integer flux. Here the flux register itself is made of the same six-qutrit screened singlet block as the matter clocks. We derive an actual microscopic positive exchange contact whose leading effective energy is precisely the integer-budget Gauss penalty; then construct static microscopic perturbations whose complete leading effective Hamiltonian produces coherent transfer between different dressed flux values. The finite-dimensional model is not a derivation of gravitational energy or electromagnetism.

## 1. A local native quadratic charge is affine in clock energy

Each screened block has H0=C_total+P_sym01, rank-three singlet ground P, parent gap one. Within the residual four qutrits define Q_1=T_2+T_3, Q_2=T_4+T_5, with T_i the SU(3) generators on constituent i, normalization tr(T^a T^b)=δ_ab/2. The previous clock levels n=0,1,2 use the simultaneous disjoint pair-swap eigenvalues z1,z2=(-1,-1),(+1,-1),(-1,+1), so n=(z1+2z2+3)/2. The residual four constitute an SU(3) fundamental in the overall singlet. Therefore

    P Q_1² P = 7/3+z1,  P Q_2² P = 7/3+z2,
    P (Q_1+Q_2)² P = 4/3.

Take the native weighted charge Q_u=Q_1−2Q_2. Combining these exact identities gives

    P Q_u² P = 55/3+3z1+6z2 = 28/3+6n.

This is the algebraic reason a product of two screened charge responses can yield exactly a product of two integer clock labels, rather than a generic interaction.

## 2. Microscopic positive exchanges induce the Gauss constraint energy

Use three identical six-qutrit blocks A,B,L, where L is the flux register. A's label is n_A'=2−n_A so that the physical constraint in the previous energy-flux model is n_A'=n_B=E (the L label). All three block parents remain on. For each A-L and B-L interblock contact, choose physical pair-coupling coefficients

    w_ij=u_i u_j+2,  u=(0,0,1,1,−2,−2).

Every one of the 36 pair weights is nonnegative (range 0 to 6). The added uniform full-block coupling is proportional, up to a scalar, to T_total,A·T_total,L; this annihilates the product singlet code on either side. It therefore changes neither the leading excitation matrix element nor second-order effective interaction, while making the microscopic pair coefficients nonnegative. Both contact strengths are g. Remove identities when discussing virtual energies; no physical constant shift is required.

For traceless local generators on a screened block, the exact ground-space covariance is

    P T_i^a T_j^b P = δ_ab M_ij/8,
    M_ii=4I/3, M_ij=(S_ij−I/3)/2 for i≠j.

A residual constituent generator sends the code into a global adjoint at energy three with unchanged pair selector. A two-block weighted contact therefore sends the bare product code to excitation cost six. Its first-order compression is scalar by erasure protection. Its second-order effective logical term is exactly

    K2(w)=−(1/12) Σ_(i,j,k,l) w_ij w_kl M_ik⊗M_jl.

Cross terms between the A-L and B-L contacts vanish at second order because the other outer block is touched only once and its traceless single-site compression is zero. Inserting the chosen w and charge formula yields each pair contribution

    −(28/3+6n_i)(28/3+6E)/12.

The constant and linear terms and the remaining squares can be supplied by native local exchanges, not an abstract interblock penalty. Any diagonal function on these three energy levels is a linear combination of I,S23,S45 inside the screened code. In particular the required local counterterms (in units g²) are

    C_A=C_B=(3/2)n²+(14/3)n+(28/3)²/24,
    C_L=3E²+(28/3)E+2(28/3)²/24.

Their sum plus the two virtual interactions is EXACTLY the target leading-order energy

    H_pen=(3/2)[(n_A'−E)²+(n_B−E)²].

The coupling scale of this effective energy is g². All native parent swap coefficients remain positive for sufficiently small g after these local counterterms. The leading constraint Hamiltonian has rank-three zero-energy sector |q,q,q>, q=0,1,2, and gap 3g²/2. This is a microscopic derivation of a local integer energy-budget penalty in the supplied screened architecture, not a derivation of why a universal physical Gauss law must hold.

The flux centered energy is also native:

    (E−1)² = (I−S23)/2

on the link clock. A tunable coefficient κ therefore charges one unit of energy κ for either nonzero signed flux (E−1=±1). It can be realized by adjusting the S23 coefficient, retaining positive total swap coupling for small κ. The physical total matter budget on the aligned sector is n_A+n_B=2, and changes of q transfer an equal and opposite amount between A and B together with a link shift.

## 3. Direct third-order native triangle has genuine flux-transfer amplitudes

Consider a triangle of single physical swaps A-B, B-L, L-A with each swap touching screened residual constituents. Choose two different sites in each block to meet its two incident edges. Starting and ending in the bare code, each of the six edge-orderings has denominator 6²: after the first hop two blocks are adjoints; in a contributing second hop the shared block must return to its singlet sector before the final edge can complete the return. By contracting the eight SU(3) color indices using the covariance law, the triangle contribution to the third-order effective operator is

    K3_triangle = M_(a1,a2) ⊗ M_(b1,b2) ⊗ M_(l1,l2) /48.

Here each contact strength is h; the term scales as h³. The numerator comes from 2³ vertex factors, one color index sum of eight, three 1/8 covariance factors and six orders; denominator is 36. Local color covariance is independently verified by 1024 full physical matrix checks on the 729-dimensional individual blocks, maximum residual 1.12e-16. No 18-qutrit dense matrix calculation is implied.

For example, take the locally incident sites (3,5) in all three blocks. On the rank-three budget-aligned subspace the off-diagonal matrix elements in the chosen real energy basis are

    0→1: −.000920711955 h³
    1→2: −.000325520833 h³
    0→2: +.000920711955 h³.

The sign depends on the energy eigenvector conventions; physical rates depend on interference and absolute coupling. There are 64 tested triangle site choices with both consecutive transitions nonzero. The direct double transfer is also real and cannot simply be discarded when claiming a single-unit ladder. Pairwise or one-block diagrams cannot directly change all three labels after projection. This is a discrete screened analog of a gauge-dressed flux move; it is the projected third-order contribution, not yet exact commutation of the whole microscopic Hamiltonian with the integer constraints.

## 4. A combined static model with two calculable virtual scales

A separate combined construction avoids claiming that one isolated third-order diagram dominates a larger static model. Retain the same positive penalty weights w and choose dW with two additional unit physical cross swaps at local indices (2,3) and (4,4). Supply the following static positive contact strengths/matrices:

    A-L and B-L : g(w+η dW)
    A-B         : g sqrt(η) dW

where η>0 is a small dimensionless control. In second order in g, *all* pairwise diagrams (including mixed w,dW on the same contact) are included exactly by K2. Let D1=K2(w+dW)−K2(w)−K2(dW), D2=K2(dW). The full 27-dimensional logical Hamiltonian in units g² is

    H(η)=H_pen + η V1 + η² V2,

where before local counterterms V1 embeds D1 on A-L and B-L and D2 on A-B; V2 embeds D2 on A-L and B-L. Correct their diagonal on the three budget-aligned labels by a link-local native counterterm. Specifically, the first term removes P_G V1 P_G; the second removes both P_G V2 P_G and the diagonal of the second virtual effective term computed next. These counterterms are exactly realizable as linear combinations of I,S23,S45 on L, with coefficients in JSON. The first is (6.7604167,1.8871528,3.0538194); the second (1.6342661,.7015400,−.1104267). Couplings remain positive at sufficiently small microscopic g. This coherent construction uses no externally scheduled gate after choosing the static couplings.

Write Q_G=I−P_G. Since P_G V1 P_G is zero after the chosen correction and V1 changes at most two of three labels, the first nontrivial dressed transfer between the aligned states arises through the *second* virtual scale:

    K_G = −P_G V1 Q_G H_pen^(-1) Q_G V1 P_G + P_G V2 P_G.

In the three aligned states its diagonal is zero by construction, and the computed off-diagonals are

    K_G(0,1) = −.473586949128,
    K_G(0,2) = −.022438091340,
    K_G(1,2) = 0.

These are derived matrix elements, not an assumed transition graph. The graph is connected, though it is not the uniform nearest-neighbor ladder. The transfer scale is now g²η². Direct full 27-dimensional diagonalization of H(η) at six η values verifies the asymptotic low-band matrix: its canonical projected effective matrix divided by η² converges to K_G. Representative results:

    η       Gauss-band gap/g²    worst bare Gauss overlap
    .002    1.4977398           .999995797
    .02     1.4774446           .999573322
    .05     1.4438043           .997265616
    .1      1.3882515           .988610694

At η=.05 Weyl's inequality also guarantees a gap ≥1.00472187 g² using the actual perturbation norm of this leading model. This is a protection of the dressed low band with a quantifiable bare-subspace admixture. It does not imply exact gauge symmetry of the full native Hamiltonian.

With the physical centered link-cost coefficient κ/g²=.05 η² max|K_G,ij|, full 27-dimensional unitary evolution beginning at |0,0,0> gives at the selected time 3820.9612/g² probabilities .00537187, .99040508, .00239030 in |000>,|111>,|222> respectively. Maximum bare Gauss leakage over 51 tested times is .00410955. Thus a link flux changes coherently while both matter labels change together, even though each constituent contact is only physical two-body exchange. These are calculations of the complete leading H2 model, not exact physical 18-qutrit evolution. The microscopic remainder is O(g³) at fixed η from virtual color excitations; resolving evolution over time O(1/(g²η²)) requires g sufficiently small relative to η² (with constants depending on the finite contact norms), not merely g≪1.

## 5. Energy and memory scope

In the aligned bare subspace the dressed relative phase states Σ_q exp(2πikq/3)|q,q,q>/sqrt(3) retain exact one-known-physical-qutrit erasure recovery, since each block individually corrects a single physical erasure. Losing the entire link block still destroys all off-diagonal history coherence, exactly the tree capacity obstruction in energy_flux_clock.md. The finite-g dressed band need not inherit exact erasure properties; no recovery circuit is claimed for its virtual admixtures.

The physical microscopic Hamiltonian is time independent, hence its total interacting energy is conserved. The supplied integer resource is an approximate energetically selected Gauss constraint in the low-band dynamics, not an exact microscopic local symmetry. Flux energy, renormalized matter budgets and the actual dressed interaction must be counted together. The triangle process and combined construction are two model-scoped mechanisms for real screened link transfer, not a derivation of a Newton constant, gravitational field equation or continuum photon. Exact microscopic gauge invariance and scalable multi-link loops are now precise next targets.

Primary context: gauge protection by energy penalties https://arxiv.org/abs/2001.00024 and https://arxiv.org/abs/2007.00668; finite spin quantum link matter https://arxiv.org/abs/2305.06368. Standalone clock.py passed with NumPy/SciPy. Repository context checked before construction.
