# The quantum force left by error correction: graph Coulomb energy, Jacobian twists and a coherent finite-record limit

## Motivation and distinction from preceding work

The previous native `meanforce` packet (Jan01q) derived a Coulomb **surprisal** from the classical local central limit of independent ternary link records. It identified a missing dynamical condition: actual quantum Hamiltonian source sectors should be spectrally identical after subtracting their electrostatic energy. The noncompact comparator achieved this using supplied canonical variables. Here we give a finite integer-link Hamiltonian approximation to that stronger condition, and identify the precise arithmetic obstruction to its exact realization at nonzero compactness. This is a new mechanism connecting the record-force question to weighted spanning trees and graph Jacobians. It does not claim to derive the input quadratic cost, the local loop list, or the physical coupling constants. Finite quantum link realizations and their relation to rotor models are established (Chandrasekharan and Wiese, [Quantum Link Models](https://arxiv.org/abs/hep-lat/9609042); [Confinement and Continuum Limits](https://arxiv.org/abs/hep-lat/9809084)); the project-specific step is the exact charge/twist decomposition and its finite-record Hamiltonian limit.

## 1. A finite local, reversible, gauge-preserving record law

Let a connected graph have signed incidence B (tail positive). Let each oriented link hold an integer record e in [-R,R]. This can literally be encoded by 2R binary records in their permutation-symmetric Dicke span (e is half the difference between the two occupation counts). A quadratic total-link cost is a sum of one- and two-record diagonal terms because (sum r_i)^2 = sum r_i^2 + 2 sum_{i<j} r_i r_j. It is supplied here in place of the earlier independent-record Boltzmann cost. In the finite link register let T shift e up by one when e<R and annihilate the endpoint e=R. Its inverse direction is T†; no cyclic wrapping is allowed. A normalized collective spin ladder on the symmetric records implements this shift, but normalization is an additional controlled operation.

For each oriented elementary loop f_p in ker B, let T_p shift all participating links around the loop. It is a contraction. Use one positive Hermitian local rule for each link and plaquette:

    H(S,R) = U/(2S) sum_l e_l² + KS sum_p [I - (T_p+T_p†)/2].

U,K>0 and the record scaling parameter S>0 are supplied. Every plaquette exchange preserves the actual integer Gauss constraint B e = Q. The loop term is positive because ||T_p||<=1; the Hamiltonian is local on the specified graph/plaquettes, reversible, energy-conserving and finite-dimensional. Repeated time-independent unitary evolution does not reset records or dissipate their entropy. A mobile charge may have a gauge-dressed link hop as in earlier packets, but our present spectral theorem concerns the static source sectors.

## 2. Exact decomposition into correction cost and compact coherent response

First let R=∞. Choose a rooted spanning tree and its fundamental integral cycle matrix C, with one chord coordinate for each cycle. Every physical integer record in a neutral source sector Q is uniquely e = e_Q + C n, n in Z^b (b the graph cycle rank), where e_Q is the integral particular flow along the spanning tree. Put A=C^T C and L=B B^T. The least-norm real correction for syndrome Q is E_Q = B^T L^+ Q. Since C has column span ker B, the exact orthogonal decomposition is

    e_Q + C n = E_Q + C(n + eta_Q),
    eta_Q = A^(-1) C^T e_Q.

Consequently the *full Hamiltonian* is exactly

    H_Q = U/(2S) Q^T L^+Q + H_perp(eta_Q),
    H_perp(eta) = U/(2S)(n+eta)^T A(n+eta)
                 + KS sum_p [I-(T_(a_p)+T_(a_p)†)/2],

where a_p is the integral cycle-coordinate vector of f_p. This is not an expectation-value identity. It is equality of self-adjoint operators in the exact source basis, so it retains every excited level, transition and thermal trace. The first term is the minimum real cost to correct the source syndrome: U/(2S) times its squared optimal restoration. For opposite point charges on a 3D cubic graph it is the graph-resistance Coulomb energy from the earlier work; its continuum large-distance pair force is attractive.

The remaining operator has an observable finite-coupling dependence on eta modulo Z^b. Thus integer correction and coherent propagation separate into a Coulomb cost and a **fractional cycle twist**, not simply the Coulomb law alone. For finite link range R, the source-dependent domain e in [-R,R]^E obstructs exact source-sector equivalence. It is precisely the Dirichlet compression of the infinite operator, since every blocked transition has zero off-diagonal matrix element and retains the same KS diagonal loop term.

## 3. Exact tree-count theorem for the quantized twists

The source map

    Z_0^V --> A^(-1) Z^b / Z^b,
    Q |--> eta_Q mod Z^b

has kernel L Z^V. Indeed, changing e_Q by any integer flow in ker B changes eta by an integer. If eta is integer, e_Q-C eta is an integral gradient. An integral gradient edge vector on a connected graph is B^T z for some integer z after subtracting its potential at the root. Thus Q = L z. Conversely if Q=Lz the integral particular flow B^Tz has eta=0. Surjectivity follows because the chord rows of C are the identity, so C^T: Z^E -> Z^b is onto. Taking Q=Be for any such e produces the desired residue. This is exactly the graph critical group or Jacobian; the classical correspondence between cut/flow discriminants and this group is established mathematics (Bacher, de la Harpe and Nagnibeda, [1997](https://numdam.org/articles/10.24033/bsmf.2303/)). We identify its operational meaning as the finite set of boundary-condition twists of a reciprocal quantum force model.

    number of twists = det(C^T C) = det L_reduced = number of spanning trees.

The second determinant equality follows from the unimodular spanning-tree incidence and Cauchy-Binet, or the integral-flow matrix-tree theorem. If Q'-Q = Lz exactly, translation of the integer electric basis by B^Tz maps the infinite rotor sectors onto each other and preserves their transverse components. Their spectra therefore differ by precisely U/(2S) times the difference of the two quadratic Coulomb costs, at *all* U,K,S. This assertion is sufficient, not a claim that different twists always give different spectra (for example a real reflection relates twists eta and -eta).

The executable independently constructs the integral spanning-tree cycles, Smith normal forms of both A and reduced L, enumerates the full group generated by source charge residues, and verifies that the class counts agree. The exact results are:

| graph | tree/twist count | Jacobian |
|---|---:|---|
| square | 4 | Z4 |
| two-square ladder | 15 | Z15 |
| cube | 384 | Z2 x Z8 x Z24 |
| tetrahedron | 16 | Z4 x Z4 |
| Heawood | 50,421 | Z7^4 x Z21 |

Every tetrahedral point-pair unit source has order four in the twist group. In the Heawood graph all 91 unit point-pair sources separate exactly by their Fano incidence bipartition: all 42 within one Fano side have twist order seven; all 49 across the sides have twist order twenty-one. Thus stacking seven identical same-side or twenty-one identical cross-side unit sources makes their compact transverse boundary twist trivial, *while leaving their nonzero longitudinal Coulomb energy*. This makes the native numbers 7 and 21 operational periods of quantized correction, in a literal integer Gauss model. The tetrahedron has sixteen twist labels, concretely Z4 x Z4, linking the prior 16-tree result to exact source correction sectors rather than a numerological count. The Heawood result concerns its underlying graph; a toroidal face-loop dynamics leaves two additional harmonic winding directions, so one must not infer a unique-well photon theorem there from the graph twist census alone.

## 4. Fixed-graph strong-mixer limit: quantum spectrum, not just Gibbs probability

Assume the loop coordinate vectors a_p generate Z^b (e.g. the elementary square loops on the simply connected grids; triangular faces of K4 similarly). Fourier transform n to angles theta in the cycle torus (-pi,pi]^b. The operator is

    H_perp(eta)=U/(2S)(-i∇+eta)^T A(-i∇+eta) + KS V(theta),
    V(theta)=sum_p [1-cos(a_p·theta)].

Multiplication by exp(-i eta·theta) removes eta locally and moves it into twisted torus boundary conditions; its removal globally requires integral eta. Because the a_p generate Z^b, the unique minimum is theta=0 modulo 2pi. Its Hessian D=sum_p a_p a_p^T is positive. The change of variable y=sqrt(S) theta yields the harmonic Hamiltonian

    H_osc = -(U/2)∇_y^T A ∇_y + (K/2) y^T D y.

Its oscillator frequencies are the positive square roots of the eigenvalues of UK A D, equivalently the nonzero square roots of UK F^T F for the edge/face incidence F=C[a_p]. The frequencies are independent of the source twist. For any fixed finite number of low levels, convergence as S->∞ follows by harmonic well localization and the min-max principle: compactly supported scaled harmonic eigenfunctions give the upper bounds, and outside any fixed small ball V has a strictly positive minimum, forcing bottom-energy states to concentrate near zero. On the scaled space the kinetic form gives local H^1 compactness and V bounds the second moment, so limits of the low eigenvectors are orthonormal and satisfy the oscillator form lower bound. A finite number of eta classes gives uniform convergence in charge at fixed graph after subtracting the exact source constant. No such volume-uniform statement follows from this argument. Established lattice-to-continuum spectral methods are discussed by Nakamura and Tadano, [JST 11 (2021)](https://ems.press/journals/jst/articles/323495); the present proof uses the simpler single confining well.

A stronger estimate on the infinite-rotor twist sensitivity follows by a fixed interior cutoff and the forbidden-region estimate. Divide H_perp by S to obtain semiclassical parameter h=1/S. The first finitely many eigenvalues are O(h); outside a fixed neighborhood of zero V-E is bounded below. The Agmon weighted gradient identity, with a Lipschitz exponential weight exp(c distance/h) and c small enough that its gradient quadratic cost is below that barrier, bounds the L² mass and gradient exponentially on the support of the cutoff derivative. Apply the cutoff to the first k eigenvectors of either twist; its support lies in a single torus chart, on which multiplication by a phase maps exactly to the other twist. Their Gram matrices and energy matrices differ from their original values by O(exp(-c S)) (polynomial factors in S can be absorbed into a smaller c). Min-max in both directions bounds every one of the first k transverse eigenvalues' twist discrepancy by C exp(-c S) for fixed graph, U,K,k, all sufficiently large S. By contrast, the anharmonic correction to the common harmonic levels is generically polynomial in 1/S. This explains why a coarse absolute oscillator error can coexist with almost perfect agreement of the charged and neutral shifted energies.

## 5. Finite records suffice for the low-energy limit

For Q_S/sqrt(S)->q and R(S)/sqrt(S)->infinity, the same low-spectrum limit holds for the finite link models. One constructive proof uses the infinite-sector bounded-energy low eigenspace. Its expected sum e_l² is O(S) from positivity of all loop terms, including for the scaled sources. Multiplying by a smooth cutoff chi(e/R) supported strictly inside the finite range removes probability O(S/R²). For every loop exchange e->e+f_p, |chi(e/R)-chi((e+f_p)/R)|=O(1/R). The discrete quadratic-energy identity comparing the energy of the cut-off eigenvector to the pairing of H with chi² times that vector therefore has additional magnitude O(S/R²), from the finite loop list and KS transition coefficient. For linear combinations of finitely many low eigenvectors the discarded norm is O(sqrt(S)/R); the same estimate gives a vanishing finitedimensional Gram and energy perturbation. Min-max yields upper bounds for the compressed finite eigenvalues, while compression yields the lower bounds from the infinite sector. Hence with, for example, R=ceil(S) as S grows, finite integer records realize the complete low-lying source-sector Coulomb shift in the limit.

    E_j(Q_S; S,R)-E_j(0; S,R) -> (U/2) q^T L^+ q

for every fixed j. This is a conservative, coherent Hamiltonian counterpart of the earlier static probability limit. It removes source dependence from the low transverse spectrum without treating the reservoir temperature as a microscopic energy. It does not claim a uniform high-energy or all-beta thermal trace limit; all finite models retain their supplied coefficients and cutoff.

On a growing ordinary cubic graph the limiting noncompact transverse frequencies give the usual two-polarization curl dispersion 2 sqrt(UK sum_i sin²(k_i/2)), if winding sectors are fixed and Gauss redundancy removed. That is the supplied local cubic graph's quadratic photon, not a derivation of spatial dimensionality or a fixed-finite-S Coulomb phase. Establishing a volume-uniform joint limit and deriving the quadratic cost from autonomous exchange remain open. In particular growing S scales the magnetic energy coefficient KS upward and the electric coefficient U/S downward; this is not a physical finite-coupling proof.

## 6. Computational evidence and boundaries

The code uses explicit finite integer link electric basis enumeration, exact Gauss checks and local plaquette shifts; it independently constructs the geometric oscillator from A and D, not from fitted numerical levels. It compares six lowest levels across 42 neutral and scaled charged sectors on square, two-face ladder and cube: 527,305 Gauss-compatible basis states and 2,515,897 forward local plaquette exchanges (summed over sectors). Very small S values are dimensionless interaction controls, not a noninteger number of physical records (R is always integer). For representative square and ladder points:

| graph | S | ground shifted difference | max six-level shifted difference |
|---|---:|---:|---:|
| square | 1 | .172445 | 5.496718 |
| square | 2 | .005334 | 2.721413 |
| square | 4 | 2.71024e-6 | .798014 |
| square | 8 | 4.56e-13 | 4.41659e-5 |
| ladder | 1 | .283619 | 1.609132 |
| ladder | 2 | .007908 | .420691 |
| ladder | 4 | 3.22661e-6 | .0021605 |
| ladder | 8 | 8.30e-14 | 4.65e-10 |

At ladder S=64, the six-level common oscillator discrepancy is still .0269201, while the charged-neutral shifted difference is at numerical roundoff. On the cube, with deliberately smaller finite cutoff for the rank-five cycle space, the ground shifted discrepancy improves .198125 at S=1 to .000205 at S=2 and 3.08e-6 at S=4, but the high six-level discrepancy has not converged; do not mistake the ground result for a full-spectrum cube certification.

Replay: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python recordforce.py > recordforce.json (NumPy, SciPy, SymPy). Exact integer Gauss and residue checks, numerical finite spectral calculations, fixed-graph analytic limit only. The pair source Coulomb force emerges from the minimum-norm correction geometry and independent transverse record fluctuations become coherent in a controlled scaling limit. No autonomous recovery schedule, observed constant, finite-coupling Coulomb phase, interacting continuum theory, spin-2 gravitational force or TOE is established.
