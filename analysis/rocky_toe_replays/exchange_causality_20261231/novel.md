# Causal stabilizer geometry does not force complete positivity: a sharp non-Clifford temporal witness

We take seriously the project's idea of reading W(3,3) as one qutrit input and output (a temporal channel), rather than two independently physical particles. What consistency on those forty Pauli directions and forty commuting lines is sufficient to guarantee a real quantum evolution? A highly nontrivial obstruction appears: every stabilizer record, even with arbitrary ancillary stabilizer entanglement, adaptive local measurements, and arbitrarily long histories, can be reproduced by a positive **but not completely positive** candidate map. A single calibrated non-Clifford odd-parity test detects the violation sharply. This bears on the TOE's primitive information law: causal compositional consistency in the native finite stabilizer geometry does not itself imply the full quantum positive cone. It does not imply that observed photons violate quantum mechanics or that an unphysical transpose can be implemented.

Established mathematical inputs are the Choi criterion for complete positivity, odd-prime discrete Wigner/stabilizer calculus (Gross, [Hudson's theorem for finite-dimensional quantum systems](https://arxiv.org/abs/quant-ph/0602001)) and the resource theory of Wigner negativity ([Veitch et al.](https://iopscience.iop.org/article/10.1088/1367-2630/16/1/013009)). The qutrit strange state is a known magic state with negative discrete Wigner value at the origin (see [Constraints on magic state protocols](https://www.nature.com/articles/s41534-022-00551-1)). The positive transpose map and its depolarizing approximation are standard; we do not claim to discover either. The project-specific extension is the explicit temporal/W33 operational obstruction **for all stabilizer histories**, the optimized single-qutrit magic threshold, the finite-effect nonnegativity no-go, and the full exact-structure W33 census. Earlier repo work explores Wigner, stabilizer Choi and non-Clifford temporal control; the present test addresses a different requirement, positivity of the candidate process itself.

## 1. A family of positive but non-CP temporal laws

For a d-level carrier, define a linear trace-preserving map

    T_eta(rho)=eta rho^T+(1-eta) tr(rho) I/d,    0<=eta<=1.

Transposition preserves positivity on any isolated density matrix. The normalized Choi operator, with temporal input-reference system explicitly included, is

    J_eta=(T_eta tensor Id)(|Phi_d><Phi_d|)
         =(1-eta) I_(d^2)/d^2 + eta SWAP/d,

where |Phi_d>=sum_j |jj>/sqrt(d). SWAP has eigenvalues +/-1 on symmetric/antisymmetric subspaces of dimensions d(d+1)/2 and d(d-1)/2. J_eta is completely positive exactly when eta<=1/(d+1). For a qutrit, the antisymmetric minimum Choi eigenvalue is (1-4eta)/9, triply degenerate. For eta>1/4 the map is invalid as a quantum channel even though isolated positive input-output tests pass. Both Choi marginals are I/d and the trace is one, so the linear causal/normalization condition is satisfied. Beyond CP, no physical channel is being constructed.

## 2. All native stabilizer causal histories miss the failure

For an odd prime d, use discrete phase point operators on a single carrier

    A(q,p)=sum_x omega^(2px) |q+x><q-x|,    omega=exp(2pi i/d).

On n carriers tensor them. They are Hermitian, orthogonal under trace, each trace one. The discrete Wigner function is W_rho(q,p)=tr(A(q,p)rho)/d^n. Transposition acts exactly by A(q,p)^T=A(q,-p). Therefore transposing one subsystem of a many-carrier operator simply reflects that subsystem's momentum coordinate in Wigner phase space, including if it is entangled with others. Depolarization on it replaces its Wigner marginal coordinate by the uniform distribution while preserving the remaining marginal. T_eta acts as a convex mixture of those two stochastic transformations, for every eta in [0,1].

In the odd-prime stabilizer subtheory, allowable preparations have nonnegative Wigner functions; Clifford unitaries permute affine symplectic labels; Pauli measurement and conditioning act by nonnegative kernels (restriction to the outcome hyperplane and averaging the conjugate displacement); partial trace marginalizes; and random/adaptive composition preserves nonnegativity. These standard Wigner identities hold linearly for arbitrary Hermitian operators, without assuming matrix positivity of an intermediate operator. It follows inductively that **every finite causal stabilizer history built from these operations and any number of insertions of T_eta, on any selected subsystem and with any stabilizer ancillas, has a legitimate normalized nonnegative joint outcome distribution**. Entangled stabilizer references, feedforward, conditioning on nonzero-probability outcomes and reuse of the suspect wire do not help; the non-CP map is a perfectly valid stochastic phase-space rule in this restricted experiment class.

This is stronger than observing the stabilizer effects on a single Choi matrix. It means an apparent native temporal law may pass all available stabilizer operational consistency tests indefinitely while failing full quantum composition. For eta>1/4 it is not a quantum process; the formal calculation only defines a consistent restricted classical-probability comparator, not a physical realization of the bad map.

W33 supplies exactly forty maximal isotropic two-dimensional Pauli subspaces in F3^4. Each gives nine joint rank-one stabilizer projectors, for 360 outcomes. The verifier constructs all of them from the symplectic form and Weyl operators. It applies local transpose to each pure two-qutrit stabilizer input and tests all 360 projectors on each output: 129,600 pairs. All probabilities are nonnegative to numerical precision; each of the forty outcome distributions sums to one. This explicit census has multiplicities 32,256 zeroes, 81,648 at 1/9, 15,552 at 1/3 and 144 at one. Thus even the full native finite context list, with all two-carrier stabilizer probes, does not reject the fictitious process.

## 3. A single-qutrit magic effect gives the exact positivity threshold

On the two-qutrit temporal input/output space implement the reversible linear coordinate transform

    C |x,y> = |x+y, x-y>       (all arithmetic mod 3).

Its determinant is -2=1 mod 3, so this is a Clifford (linear basis permutation). It maps SWAP to identity on the sum coordinate and inversion/parity A(0,0) on the difference coordinate. Therefore

    C J_eta C^dagger = I/3 tensor [(1-eta)I/3+eta A(0,0)].

The normalized odd-parity eigenstate on the difference qutrit is

    |S>=(|1>-|2>)/sqrt(2),

the known strange magic state. Its A(0,0) expectation is -1. Measuring the effect I on sum and |S><S| on difference gives the formal purported probability

    p_magic=(1-4eta)/3.

This is negative **exactly** for eta>1/4, the true CP-failure threshold. At eta=1 the candidate would predict negative probability -1. The odd mode is the whole antisymmetric sector after this Clifford decoding; no multi-setting fitting is needed. A rank-one strange projector on the difference mode and one additional Clifford are sufficient. This is a falsification of the proposed non-CP law under expanded measurements, not an actual negative outcome that can be observed in the physical world. The W33 contexts alone cannot implement this readout.

More generally for any trace-one positive difference-mode effect E, p=(1-eta)/3 + 3 eta W_E(0), so rejection requires W_E(0)<-(1-eta)/(9 eta). The parity minimum W_E(0)=-1/3 is attained by |S>. This is the exact threshold on the relevant amount of negative Wigner response. A noisy effect E_nu=nu |S><S|+(1-nu)I/3 yields

    p(eta,nu)=(1-4eta nu)/3,    detection iff eta nu>1/4.

Its Wigner function becomes nonnegative exactly when nu<=1/4, so any Wigner-positive readout remains blind. The ideal strange state has Wigner -1/3 at one point and +1/6 at all others. Thus the required negativity is quantified, not merely asserted. In the noise family the same sharp threshold can be realized using a magic **preparation** instead of measurement: prepare the valid density operator C^dagger(I tensor E_nu) C/3, pass one carrier through the candidate map, then perform the stabilizer Bell projection |Phi_3><Phi_3|. Self-adjointness of T_eta and the Choi identity give formal probability (1-4eta nu)/9, again negative at the same threshold. This needs a single strange-state resource on one internal qutrit, a maximally mixed other mode and a Clifford preparation. With stabilizer-only preparation and readout the above general no-go remains in force.

## 4. Finite fixed positivity tests cannot guarantee universal CP, even if expanded beyond stabilizer

The previous counterexample has a structured, known channel direction; one magic effect suffices to reject it. Can a fixed finite set of such positivity checks enforce the whole CP cone? No, if the only requirement is that each measured effect have nonnegative probability. Here is an explicit proof within the restricted class of positive, trace-preserving maps.

For any finite list of nonzero positive effects E_l on the d^2-dimensional Choi space, conjugate the output of T_eta by arbitrary U in U(d), giving

    J_eta^U=(U tensor I) J_eta (U^dagger tensor I).

At eta0=1/(d+1), J_eta0^U is proportional to a rotated symmetric projector; its kernel is the rotated antisymmetric subspace. Every f_l(U)=tr(E_l J_eta0^U) is nonnegative and real analytic on the connected compact group U(d). The Haar average of J_eta0^U is I/d^2 (twirling one subsystem, whose partner marginal is I/d), so average f_l=tr(E_l)/d^2>0. Thus f_l is not identically zero and its zero set has Haar measure zero. A finite union of such zero sets cannot cover U(d). Choose a U for which every f_l>0. By continuity there exists eta>eta0 sufficiently close to eta0 with every effect probability still strictly positive, while J_eta^U has negative eigenvalues because unitary conjugation does not change its spectrum. T_eta followed by a unitary is still positive and trace-preserving on isolated inputs. This produces a non-CP positive map passing **any specified finite set** of nonnegative Choi-effect inequalities, whether those effects include non-Clifford observables or not.

Important distinction: finite informationally complete tomography plus reconstruction and an explicit matrix PSD test *can* certify CP in the ideal exact-data limit. The theorem refutes only the weaker operational axiom "all these predefined finite probabilities are nonnegative." A full probability table may be used to reconstruct J and infer an adapted negative-eigenvector witness. A theory using only a finite native set of probability-sign constraints must add some such positivity law, adaptive witness, or an independent complete quantum state/effect principle. This argument is not a claim that real-world CP tomography is impossible.

As numerical controls, rotate the transpose and choose eta just beyond the CP boundary yet within the positivity limits of three finite sets including all 360 W33 stabilizer effects, the calibrated magic witness above (against arbitrary rotation), and 20,100,300 random rank-one effects. The tested lists have 381,461,661 effects; minimum probabilities .02965,.01895,.02310, whereas minimum Choi eigenvalues are -.06360,-.02876,-.03954. These are deliberately nonphysical counterexamples to the weakened test principle, not candidate physical channels.

## 5. Verification

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python novel.py. Constructs forty points/lines of W33, 360 commuting-context projectors, all 129,600 local-transpose stabilizer probe/readout pairs, Wigner momentum reflection for all 360 entangled or product stabilizer probes (max 2.78e-17), seven Choi threshold controls and 35 noisy magic preparation/readout controls. The 3-qutrit experiment uses actual matrices for 120 randomly initialized/adaptive Clifford-transpose-measurement histories, 1,440 steps and 476 measurements; it encounters 115 genuinely nonpositive intermediate operators yet every Wigner distribution and stabilizer probability remains nonnegative to ~1e-16. The exact universal statement uses the analytic stochastic Wigner representation, not just these sampled histories. Three finite-effect failure examples and the Haar/analytic proof complete the result. No physical transpose implementation, new QED violation, experimental negative probability, or derivation of the actual Born rule is claimed. The significance is the explicit gap between reversible/native finite information-context composition and **complete positivity of quantum dynamics**; adding only more stabilizer clocks or geometry will not bridge it.
