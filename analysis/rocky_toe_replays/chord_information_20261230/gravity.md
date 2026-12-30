# Relative quantum records: exact reconstruction of oriented stress and local Ward currents

Baseline: master b5620eade746 (parallel chord_exchange), following Life 0.70 and physical_discriminators_20261230/observers.md, vacuum.md. Reviewed Pass13151 rest section and chord_exchange README. The parallel work establishes controlled spatial-polytope geometric stationarity and weighted local correction, but its integration parameter is artificial and its births are supplied spatial constructions. The earlier 343-site observer comparator established that coherent matter changes energy whilst leaving all spatial entropies invariant. This pass addresses the missing momentum/current information and does not insert a new gravity action.

## 1. Even all scalar relative entropies cannot reconstruct oriented matter

Let a finite harmonic Hamiltonian be H=(p^T p+q^T K q)/2 with real positive K, and let the reference sigma be the ground state or the faithful Gibbs state at beta>0. Time reversal Θ (complex conjugation in position representation) preserves sigma. Each spatial restriction sigma_A is invariant under its subsystem time reversal. Thus for every spatial A, the scalar data

    S(rho_A), D(rho_A||sigma_A), Tr(rho_A K_A^mod), K_A^mod=-log sigma_A

are the same for rho and ΘrhoΘ^-1. This follows from invariance under conjugation of real traces, log and spectra; it is true for arbitrary states where the quantities exist, not merely Gaussian states. By contrast the operator for momentum density p_i D_alpha q_i, where D_alpha is central spatial difference, is odd under Θ and is nonzero in traveling coherent packets. No function of the complete scalar list above can reconstruct the sign of that conserved total momentum. In particular merely adding relative entropy to scalar entropy is insufficient to source T_0i in a preferred spatial foliation. Boosted cuts or genuinely time-oriented observations are required. This is a data-identifiability obstruction, not a claim against Jacobson equilibrium's first-order all-observer conditions.

For coherent states, rho_A is a local Weyl conjugate of the reference; every subsystem entropy stays fixed, while the relative modular energies depend quadratically on q and p with no q-p cross block. Thus the same argument is especially explicit for the earlier lattice test. Casini, Grillo and Pontello compute coherent-state relative entropy in the continuum wedge and discuss stress improvement terms (https://arxiv.org/abs/1903.00109); Jacobson's equilibrium paper explicitly scopes the first law to perturbations about vacuum (https://arxiv.org/abs/1505.04753). These are not claims that our lattice marginal is a continuum geometric wedge.

## 2. Oriented modular records recover actual lattice momentum

Fix the operators from *one reference state*, not the modular Hamiltonians of the perturbed states. On a translation- and reflection-invariant periodic harmonic lattice the exact one-site and nearest-neighbor two-site reduced modular Hamiltonians are

    K_i=(a q_i^2+b p_i^2)/2
    K_ij=[a_d(q_i^2+q_j^2)+b_d(p_i^2+p_j^2)]/2
           + a_o q_i q_j+b_o p_i p_j.

Additive constants do not matter. These coefficients follow directly from the reference covariance, not a fit to a matter packet or current. For mode frequency omega(k)^2=m^2+4 sum sin^2(k_alpha/2), X(k)=coth(beta omega/2)/(2 omega), P(k)=omega coth(beta omega/2)/2 (vacuum coth=1). Put x0,p0 the on-site covariances, x1,p1 the nearest-neighbor values. The one-mode modular map

    (a,b)=epsilon*(sqrt(p/x),sqrt(x/p)), epsilon=log[(sqrt(xp)+1/2)/(sqrt(xp)-1/2)]

applies to (x0,p0), and to the two pair normal modes (x0±x1,p0±p1); average and half-difference of the pair coefficients gives a_d,b_d,a_o,b_o. Assume all corresponding reductions faithful. Standard Gaussian marginal methods are treated by Eisler, Di Giulio, Tonni and Peschel, https://arxiv.org/abs/2007.01804. All our probes use actual reduced modular kernels.

Write D_i={q_i,p_i}/2 and br(A,B)=[A,B]/i. The canonical commutation relations yield, exactly as an operator identity,

    br(K_i−K_j,K_ij)=
       (a b_d−b a_d)(D_i−D_j)
       +(a b_o+b a_o)(q_i p_j−q_j p_i).

Therefore, with a common reference and common edge type, summation on positive alpha-oriented edges on a periodic lattice gives

    sum_i br(K_i−K_(i+alpha), K_(i,i+alpha)) = −2 (a b_o+b a_o) P_alpha,
    P_alpha = sum_i p_i (q_(i+alpha)−q_(i−alpha))/2.

The first coefficients telescope identically. This formula supplies a signed, oriented quantum record for momentum in *any* state with appropriate finite moments when the calibrated coefficient is nonzero. It is not a nonlinear function of entropies. It is an expectation of an operator commutator, operationally accessible via the signed derivative of a reference modular flow followed by a reference modular observable. It requires coherent reference preparation/control or equivalent tomography. Independently, modular commutators of a different tripartite ground-state type detect chiral central charge and orientation in quantum Hall systems (Kim et al., https://arxiv.org/abs/2110.06932, https://arxiv.org/abs/2110.10400); our result is a direct canonical lattice momentum identity using fixed reference operators rather than a chiral topological index, and no priority claim is made about general modular readout methods.

## 3. Constructive full quadratic Lie algebra from small reference reductions

Normalize Q_i=(a/b)^(1/4) q_i, P_i=(b/a)^(1/4) p_i, v=sqrt(ab). Then K_i=v(Q_i^2+P_i^2)/2. Define L_i B=br(K_i,B)/v; it rotates canonical coordinates L_i Q_i=−P_i, L_i P_i=Q_i. The pair modular cross coefficients in these coordinates are A=a_o sqrt(b/a), B=b_o sqrt(a/b).

We can recover every quadratic source operator, not only the signed momentum. Specifically, apply L_i^2 L_j^2 to K_ij: all one-site terms vanish and cross terms are unchanged, producing

    C=A Q_iQ_j+B P_iP_j.
    C'=L_i L_j C=B Q_iQ_j+A P_iP_j.

If (A+B)(A−B)≠0, then exact inversion gives

    Q_iQ_j=(A C−B C')/(A^2−B^2),
    P_iP_j=(A C'−B C)/(A^2−B^2).

Using L_i or L_j produces the two mixed edge bilinears. The commutator br(Q_iQ_j,P_iQ_j)=Q_j^2 yields the individual coordinate squares; either the same procedure with momenta or K_j then gives P_j^2. Onsite symmetric Q_j P_j follows from L_j. For any length-two path i-j-k with distinct endpoints, br(Q_iQ_j,P_jQ_k)=Q_iQ_k. Iterating along a connected graph constructs all distant bilinears, and onsite rotations produce all four combinations per unordered pair. Including three independent onsite quadratics gives N(2N+1) generators: the complete real Weyl-ordered quadratic Lie algebra isomorphic to sp(2N,R) on the canonical phase space. This proof assumes a common onsite calibration (or separate known positive onsite rescalings) and nonsingular cross coefficients on a connected generating subgraph. It does not assume the nondegeneracy for every possible vacuum or graph; as interactions vanish/special parameters are approached the inversion can be singular or ill-conditioned.

For N oscillators, represent a Weyl-ordered quadratic by O(G)=(1/2) R^T G R for real symmetric G in normalized coordinates R=(Q,P). Then br(O(G),O(F))=O(G J F−F J G) with the canonical symplectic J. The executable implements the actual nested commutators and rank construction in this representation, not by simply counting an asserted basis. This is an exact result about unbounded canonical quadratics on their common algebraic core (or finite-moment Gaussian-state expectations), not a finite qudit representation of a noncompact Lie group.

## 4. Local energy and momentum Ward identities in the same modular-generated algebra

Use physical lattice spacing and nearest-neighbor stiffness set to one, onsite m>0. For bond i~j let

    h_i=(p_i^2+m^2 q_i^2)/2+(1/4) sum_(j~i)(q_i−q_j)^2
    j_ij=(q_i−q_j)(p_i+p_j)/2, j_ji=−j_ij.

The two factors of j commute on that edge, so this is Hermitian. Direct canonical derivation gives dot h_i + sum_j j_ij=0 as an operator identity. For each axis the sum of j_ij on forward edges is −P_alpha in the chosen momentum sign convention; also br(P_alpha,H)=0, because the central difference skew matrix commutes with translation-invariant K. Thus oriented modular records exactly determine a conserved current, not merely a current proxy of uncertain conservation. The sign of P here is the canonical p grad q convention, not a choice of spacetime index raising.

There is also an explicit local momentum-flux identity. Define forward differences r_(beta,i)=q_(i+beta)−q_i, central differences (D_alpha q)_i=(q_(i+alpha)−q_(i−alpha))/2, backward differences (delta_beta^- f)_i=f_i−f_(i−beta). With momentum density pi_(alpha,i)=p_i (D_alpha q)_i (the factors commute), define

    Z_(alpha,i)=1/2[p_i p_(i+alpha)−m^2 q_i q_(i+alpha)
                            −sum_gamma r_(gamma,i−gamma) r_(gamma,i−gamma+alpha)]
    J_(alpha,beta,i)=−r_(beta,i)(D_alpha q)_i−delta_(alpha,beta) Z_(alpha,i).
    dot pi_(alpha,i)+sum_beta delta_beta^- J_(alpha,beta,i)=0.

Proof: use p-dot=−m^2 q+sum_beta delta_beta^- r_beta, q-dot=p, the discrete product rule
(delta^- A) B = delta^-(AB) − A_(i−beta) delta^- B, and the identity f D_alpha f = delta_alpha^-[f_i f_(i+alpha)]/2 for commuting f variables. The q-q and p-p products here commute and the equations hold for Weyl-ordered observables. This finite lattice stress flux generally need not be symmetric on the original placement grid, so it is not a proof of the proper relativistic symmetric improved stress tensor or a fully local spatial diffeomorphism constraint. But every term is a local one- or two-coordinate quadratic with at most a few edge distances, generated by the above modular algebra, and its divergence matches the true Hamiltonian momentum flow exactly. The resulting Ward tests are substantially stronger than fitting an energy scalar to a geodesic-ball area: they require actual oriented local currents to agree.

## 5. Numerical controls / limits

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gravity.py. Thirty vacuum and finite-temperature controls in dimensions one, two, three, with 32,144,343 sites and masses .1,.25,1,3,10. The minimum |A+B|=.0196101 and |A−B|=.0676424 are nonzero throughout the scanned controls; the calibrated momentum formula and cross inversion agree with direct random coherent-state means to maximum 9.70e−14, and local Ward energies and momenta to 1.21e−13 and 1.71e−13. All scalar one-site and bond relative energies are identical under momentum reversal.

Twelve explicit operator constructions on 5-,7-,9-site periodic graphs produce full ranks 55,105,171 respectively; every computed quadratic operator has residual below 2.85e−14. Local energy and momentum flux operator Ward residuals are below 2.6e−15 and 1.78e−15, with global momentum conservation passed. The additional Fock-matrix test directly verifies the oriented modular commutator on a 100-dimensional two-mode oscillator cutoff (36 safe input columns), residual 3.91e−14; cutoff-boundary terms are deliberately excluded. No hardware, gravity dynamics, QED or full CI tested.

The mathematical point for Life: there is a **specific constructive local repair** to the time-reversal blindness of entropy and relative entropy records. Keeping oriented noncommutative reference modular records is enough to reconstruct all quadratic stress-source operators on this harmonic model, including an exact local continuity identity. It thereby supplies a precise target for coupling lapse, shift and strain to *one* coherently calibrated source algebra. The underlying harmonic K, its reference vacuum/Gibbs state and access to local modular operations are supplied; we have not determined them from an exchange law, selected a stress-coupling normalization, derived a dynamical metric, or closed Hamiltonian/gravity constraints. An algebra of canonical observables is not the same as the hypersurface-deformation algebra. Future work should enforce the latter and test interactions and continuum improvements.