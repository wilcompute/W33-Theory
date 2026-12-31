# Reversible coherent repair of mobile charges: exact RK reduction and why equilibrium attraction is not yet a quantum force

The preceding packet force.py established V(q)/kT = -ln(Z_q/Z_0) for independent ternary link errors conditioned on divergence q, where Z_q=sum_{Be=q} x^wt(e), x=exp(-J/kT). A Metropolis charge-and-link update has coarse detailed balance with V. We now make the repair moves genuinely coherent using a local Hermitian positive-matrix Hamiltonian. This is inspired by the established general correspondence of [Henley (2004)](https://arxiv.org/abs/cond-mat/0311345) and [Castelnovo, Chamon, Mudry, Pujol (2005)](https://www.sciencedirect.com/science/article/abs/pii/S0003491605000096) between reversible stochastic processes and generalized RK Hamiltonians. The new project-specific calculation is the explicit ternary mobile-charge block, its projected conductance, finite-volume spectra, path counterexample, and native Heawood projection. We independently reconstruct these objects, rather than import the prior code.

## 1. Local Hermitian coherent parent

On any finite oriented graph assign ternary electric flux e_l and let B be the signed incidence matrix. Hold a fixed positive charge at a and let a negative charge occupy v (including v=a, where total source vanishes without deleting the two labels). Its Gauss equation is Be=delta_a-delta_v. For two configurations i,j connected by a local move, put w_i=x^wt(e_i), w_j=x^wt(e_j). Define r_ij=min(1,w_j/w_i). On that pair the coherent local term is

    h_ij = [[r_ij, -sqrt(r_ij r_ji)],
            [-sqrt(r_ij r_ji), r_ji]].

This is a rank-one positive matrix with zero vector (sqrt(w_i),sqrt(w_j)). All coefficients depend only on the links affected by the move. Sum these terms for shifts around each elementary plaquette (preserving charge sector), yielding H_loop, and for a hop of mobile negative charge along an edge together with the shifted electric register, yielding H_move. A shift around a loop has B times its signed incidence equal zero; the mobile hop along u->v shifts that link by +1, changing Be by delta_u-delta_v. Each is a local gauge-constrained operation. Conditional on its local basis data the off-diagonal term is a coherent exchange. Its unitary evolution is reversible and the Hamiltonian is real symmetric. Plaquette moves span the cycle space on the open square controls here. In a nontrivial topology, local plaquettes may preserve additional winding sectors; no claim that all sectors mix in general.

With v held fixed the normalized vector |phi_v> = Z_v^(-1/2) sum_{Be=q_v} sqrt(w_e)|v,e> is annihilated by H_loop. If moves connect that entire sector it is its unique zero-energy vector, since a zero vector must have coordinate ratios sqrt(w_i/w_j) on every move. Thus the entire static source free energy of the prior packet is *absent* from this parent's static quantum ground energy: each sector has minimum exactly zero, irrespective of Z_v. Adding all mobile terms produces H(D)=D H_loop+H_move, D>0. Its exact global zero vector is

    |Psi> = [sum_v Z_v]^(-1/2) sum_{v,e} sqrt(w_e)|v,e>.

The conditional loop configurations are connected, and mobile shifts connect the positions, so this vector is unique on the connected open-grid models. Its Born probability to find the negative charge at v is exactly Z_v/sum Z_v. A quantum state can therefore reproduce a classical attraction in its density, not its static energy. No environmental thermalization was used to prove the parent state; a protocol preparing that ground state is separate. It is essential not to infer a physical temperature or energy scale from this supplied amplitude law.

## 2. Exact projected Hamiltonian and the role of moving electric records

Let P project onto the span of the normalized states phi_v (one per source position). For nearest-neighbor v,u, let sigma be the bijective accompanying link shift between sectors and put

    C_vu = sum_e min(w_e,w_sigma(e)).
    R_vu = C_vu / Z_v.

Here R_vu equals the classical conditionally equilibrated Metropolis rate when its attempt frequency is set to one. Direct substitution yields the full projected coherent matrix

    (P H_move P)_vv = sum_u C_vu/Z_v,
    (P H_move P)_vu = - C_vu/sqrt(Z_v Z_u).

Its off-diagonal element is the geometric mean of forward/reverse rates with minus sign. It is not V(q) as an on-site term. There is no arbitrary magnetic phase in this comparator.

Instead if we choose a *bare* coherent gauge-respecting hopping with off-diagonal value -1 along each allowed basis move and no escape-rate diagonal, its projected matrix has diagonal zero and nearest-neighbor entries

    -A_vu = -sum_e sqrt(w_e w_sigma(e))/sqrt(Z_v Z_u).

This is the overlap of two probability square roots after the appropriate local gauge-record shift. Cauchy-Schwarz bounds 0<A<=1. The RK conductance obeys C_vu/sqrt(Z_v Z_u)<=A_vu (min<=geometric mean). Therefore the same error record gives two different admissible Hermitian transport laws, and their relative phases and dynamics need not agree. The difference in diagonal terms and a change in off-diagonal weight preserves gauge invariance. The positive parent is a special microscopic choice, not uniquely determined by the syndrome law.

The native Heawood projection enumerated all 14 source sectors of 6561 ternary fluxes: 91,854 joint basis states. For each of 21 links and 6561 possible initial fluxes the literal local shift was checked to be the same as the destination sector entry (137,781 checks per x). This does not diagonalize the full native Hamiltonian or assume that all winding sectors can be reached by geometric face loops. At x=.1,.4,.8 the projected Hermitian ground-vector residuals are 1.4e-16,1.9e-16,3.3e-16; exact projected charge coincidence probabilities .7272537,.1646225,.0716641. Bare projected hopping ranges .6860-.99965, .91366-.95811, .995685-.995686; corresponding RK projected lowest positive gaps .603907,.777654,1.461415. Thus the strong static concentration does not uniquely specify the transport mass or kinetic term.

## 3. Finite microscopic spectral replay

Open 1x5,2x3,3x3 square grids have 5,54,729 joint configurations respectively. For each grid at x=.1,.4,.8 we explicitly assembled H_loop and H_move via local plaquette and link update pairs, checked the fixed-sector and full mobile zero eigenvectors, and independently computed the low eigenvalues of the full D H_loop+H_move versus the n-by-n projected matrix. All Gauss checks are exact integer identities and all terms positive. For 2x3 and 3x3 the minimum positive fixed-sector gap is .585592 (3x3,x=.1) over the six tests. At D=100 the maximum low-band discrepancy is .00338905. The largest full zero-vector residual is 1.28e-15. The path has no fluctuating loop modes and projection is exact for any D.

Writing gap gamma for H_loop away from P, and v=||H_move||, the usual Schur complement gives a second-order correction bounded by v^2/(D gamma-2v) for low energies when D gamma>2v. Indeed the Q block of D H_loop+H_move is at least D gamma-v, and the low eigenvalues are at most v by the min-max principle; the complement resolvent is bounded by the reciprocal difference. The same expression bounds the displacement of the ordered low eigenvalues from those of PHP through the spectral min-max inequalities, given isolated low band. Numerical controls record the conservative row-sum norm where the denominator is positive. There is no uniform infinite-volume gap certificate.

## 4. Exact separation of coherent dynamics and physical attraction

For any real symmetric H, U(t)=exp(-itH) is symmetric. Hence |U_ij(t)|^2=|U_ji(t)|^2. In particular the coherent transition probabilities *between the normalized conditional source states* are reciprocal for arbitrary time. They cannot simultaneously reproduce a detailed-balance bias R_ij/R_ji=Z_j/Z_i different from one. This is not a claim that real quantum mechanics cannot have force or spatial bias for a moving wavepacket: it rules out identifying the two basis-transition probability laws, and emphasizes the role of initial phases, preparation, measurement or baths. The executable verifies this reciprocity for the finite grids and native projected controls at t=.7.

A path of L+1 vertices gives a particularly sharp counterexample. Each source has a unique tree flux, so Z_v=x^v and the thermal source potential is kT v ln(1/x). R_(v,v+1)=x; R_(v+1,v)=1. The coherent RK Hamiltonian has diagonal x at v=0, 1+x in the interior and 1 at v=L, with each nearest-neighbor offdiagonal equal to -sqrt(x). Its exact spectrum is

    0, 1+x-2 sqrt(x) cos(j*pi/(L+1)), j=1,...,L.

This follows by writing H=Q^T Q with Q having rows sqrt(x)|v>-|v+1>; QQ^T is the L-by-L ordinary tridiagonal with diagonal 1+x and offdiagonal -sqrt(x). The ground has |psi_v|^2 proportional to x^v. Thus an arbitrarily large classical linearly confining free energy has a bounded coherent kinetic band, constant bulk potential, and nonzero limiting gap (1-sqrt(x))^2 for x<1. The endpoint ground-state concentration is real but not a static confining energy. It excludes the proposed equality of the thermal repair surprisal with the RK coherent scalar potential even on a graph without frustration. The bare-hop comparator on this same tree is simply unit nearest-neighbor hopping with zero diagonal, independent of x.

A continuum version explains the mismatch. For diffusion with dimensionless stationary potential U=-ln Z and constant diffusivity D0, the reversible Fokker-Planck operator is L rho=D0 div(grad rho+rho grad U). Conjugating to a Hermitian operator gives

    H_sym = -D0 Laplacian + D0(|grad U|^2/4-Laplacian U/2).

This is a standard formal smooth-limit transformation, not a derived continuum limit of the finite graph. For a Coulomb U=-g/r in three dimensions away from the source, its Laplacian vanishes and the coherent scalar term is +D0 g^2/(4r^4), not -g/r. A singular origin requires boundary conditions and contact terms. For a classical linear 1D U, the coherent bulk scalar term is constant, agreeing with the path. Thus even positing a Coulomb-like syndrome free energy does not give a Coulomb Hamiltonian by mere reversible symmetrization. A Maxwell or metric kinetic law remains to be derived independently.

## 5. Local energy probe recovers a derivative, not the free energy

To see what genuinely can enter a static Hamiltonian, perturb the fixed-sector parent by epsilon times the local electric defect count E=sum 1[e_l!=0]. Ordinary first-order perturbation at a unique gapped sector ground gives

    delta E_q - delta E_0 = epsilon (<wt>_q-<wt>_0)+O(epsilon^2).

For b=-ln x, thermodynamic differentiation yields exactly

    d/db [-ln(Z_q/Z_0)] = <wt>_q-<wt>_0.

All grid controls verify the derivative independently by symmetric finite differences; the small grid actual diagonalization at epsilon=1e-4 verifies the static response. At the far end of 3x3 and x=.4, the dimensionless free energy is 1.698588 but the derivative is 3.956140. At x=.8 these become .048874 and .523665. They are not identical physical quantities. Integrating the response from b=0 (where each neutral sector has equal counts) reconstructs the full dimensionless free energy. This suggests a possible interferometric experiment using a slowly controlled parent and local-energy probe to accumulate the integrated relative dynamical phase. Such external calibration, adiabaticity, and weak spectroscopy are additional inputs, not an autonomous microscopic derivation of the force. A static response of a chosen Hamiltonian need not equal an equilibrium free energy. This is another direct connection between the previously separate time/energy ambiguity and error-correction force ambiguity.

Replay: OPENBLAS_NUM_THREADS=1 python forcequant.py > forcequant.json (NumPy, SciPy). All files standalone. The native projection is not a full quantum Heawood diagonalization; the open-grid results are exact finite-matrix controls with numerical spectral verification. No physical Coulomb law or Lorentz-invariant emergent force claimed.
