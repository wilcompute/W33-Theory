# Why the mass produced by exchange sources the same clock: coarse graining and incidence transport

## Scope, preceding work and primary context

The preceding joint mass/geometry packet (4c86e60b14; Life 0.214 render 38017cc797) derives exchange-generated signed ladder and qPascal gap hierarchies and conditional common-cone propagation. Its gravity section shows that fixed-incidence curl-Poisson normal brackets generate excessive spatial transformations. The current question is whether a local clock law, rather than an independently supplied mass coupling, connects these results to geometry. We also reviewed parallel weak-kinetic/Schur work 22a3edd9fe and earlier signed exchange/routing work b1f9172bdc. This packet gives a conditional answer to the clock-coupling problem and exact local canonical incidence moves, then exposes a conflict between arbitrary local diagonal lapse and move covariance.

An important existing result must be credited: `analysis/rocky_toe_replays/reciprocal_lapse_clocks_20261231/source.md` derives geometric-mean lapse dressing and exact local energy response by postulating a site-energy differential identity; it applies it to SSH hierarchies and classical scalar binding, and finds that the geometry energy must redshift too. The earlier `sourced_curvature_exchange_mass_20261231/mass_response.md` derives the selective weak/strong-link sensitivities for SSH. These are not new here. New directions are the independent **Schur selection** of the lapse law without postulating that Ward identity, the actual signed collision/qPascal hierarchy's species-dependent selective gravitational response, the integral face-subdivision/diagonal-flip symplectic construction, and the diagonal-clock covariance obstruction across those moves. Related prior embedding controls in `shared_lapse_and_dynamical_response/joint/README.md` do not establish exact finite incidence-changing canonical transport.

Primary context:
- Zych and Brukner, [Quantum formulation of the Einstein equivalence principle](https://arxiv.org/abs/1502.00971), internal rest, inertial and gravitational mass-energy operators must coincide.
- Luttinger, [Theory of Thermal Transport Coefficients](https://doi.org/10.1103/PhysRev.135.A1505), local energy source via a gravitational potential as a response formalism.
- De Goes et al., [Subdivision Exterior Calculus for Geometry Processing](https://geometry.caltech.edu/pubs/DDMD16.pdf), subdivision of commuting cochain complexes.
- Seslija et al., [Discrete exterior geometry approach to structure-preserving discretization of distributed-parameter port-Hamiltonian systems](https://doi.org/10.1016/j.geomphys.2012.03.002), simplicial incidence/Dirac structures.
- Barham et al., [A mimetic discretization of the macroscopic Maxwell equations in Hamiltonian form](https://arxiv.org/abs/2108.07385), splitting metric-dependent energy from metric-free Poisson algebra.

No measured value of G, active gravitational spin-two source, observed particle masses or full equivalence principle is claimed.

## 1. The geometric-mean lapse follows from exact zero-frequency coarse graining

Assume that a local positive clock rate n_x multiplies the onsite energy at x, and that an elementary Hermitian exchange H_xy between records x,y is dressed by a symmetric positive function f(n_x,n_y), with f(n,n)=n so uniform clock scaling redshifts the whole update. Now eliminate one virtual record z by zero-energy Schur complement. Its dressed energy denominator is n_z H_zz; two hops to it have dressing f(n_x,n_z)f(n_z,n_y). Demand that eliminating this intermediate record is covariant with the same endpoint clock law:

    f(x,z) f(z,y) / z = f(x,y).

This must hold for arbitrary allowed positive clock rates and all elementary two-hop paths, including backtracking (which contributes to an onsite shift). Put y=x; symmetry and positivity imply f(x,z)^2/z=x, hence exactly

    f(x,y)=sqrt(x y).

Conversely this law satisfies the identity for every triple. It is thus uniquely selected in this class by the requirement that virtual-record elimination does not alter the clock law. No differential Ward identity was assumed to select f. This is conditional on zero-energy Schur compositionality, positive symmetric multiplicative local dressing, and uniform clock normalization; it does not derive those principles from exchange eligibility alone. Removing backtracking or symmetry changes the uniqueness question. The arithmetic endpoint average has the same infinitesimal expansion but fails 80/125 tested rational clock triples, whereas the geometric mean passes all. Example x=1,y=4,z=9 gives arithmetic 65/18 after mediator elimination versus the direct 5/2.

The full matrix identity is exact: let H act on retained R and virtual A records and put S=diag(sqrt N_R,sqrt N_A), H_N=S H S. Provided H_AA is invertible,

    Schur_A(H_N;0)=S_R Schur_A(H;0) S_R.

At finite spectral parameter E the actual reduced pencil is instead

    F_N(E) = S_R [H_RR − H_RA(H_AA−E N_A^-1)^-1 H_AR] S_R − E I.

Thus auxiliary clock rates survive at finite frequency. The reconstructive norm is (for reduced vector u, coupled block V and auxiliary dressed C)

    ||full psi||² = u† [I+V(C−E I)^-2 V†] u = −u† F_N'(E)u.

This is why dropping energy dependence of a Schur complement may lose the clock/energy normalization even when the zero-energy effective couplings have the correct dressing. 24 exact rational block matrix controls verify all three identities; all 24 also detect finite-energy dependence on the eliminated clock.

A compatible local-clock interpretation is the row generator K=N H, as if each record evolves at its own tick rate. For static N it is Hermitian in the weighted inner product N^-1, not the ordinary Euclidean norm, and the normalized variable phi=N^-1/2 psi has Hamiltonian S H S. For dynamic N(t), the minimal real diagonal norm-compatible connection is

    i psi_dot=N H psi + i (dot S) S^-1 psi.

Direct differentiation of phi gives exactly i phi_dot=S H S phi. Other norm-preserving rotations in the normalized frame can be supplied; no uniqueness of the entire dynamical connection is claimed. 40 numerical time-local derivative tests give max residual 7.95e−15.

## 2. Every exchange-generated level redshifts as its energy, if the same clock applies to every microscopic operation

For H_N=S H S with N=e^Phi, the exact local site derivative is dH_N/dPhi_x={P_x,H_N}/2. The spectral Ward identity (basis of energy eigenstates; degeneracies handled by operator projection) is

    <a|delta H_N|b>=(E_a+E_b)/2 <a|delta Phi|b>.

This is the earlier site's energy Ward law, now following from the independently selected Schur-covariant dressing. For a single eigenstate E, its local source is E |psi_x|², summing to E exactly. This also controls off-diagonal energy matrix elements in coherent superpositions, not just three diagonal mass ratios. For a chiral spectrum, adding a positive-energy particle to a filled negative sea has a positive source; removing a negative-energy particle (a hole) has the equally positive chiral-partner density, after vacuum subtraction. This is a free quasiparticle calculation. Binding geometry and all other sectors must share the external clock for the *total* dressed energy to gravitate; the prior scalar comparator already showed the failure if geometry energy is omitted.

Apply the general identity to the actual signed collision ladder D=hI+3 sqrt(2) N with the single negative edge, and qPascal-3 incidence Jordan ladders of length 1,3,5 at primitive unit coefficients. Use the chiral Hermitian Hamiltonian [0 D;D^T 0]. Singular-vector pairs are stable even for tiny gaps; no fragile numerical subtraction of oppositely signed near-zero levels. Uniform lapse scales all gaps exactly. Local Ward residual ≤6.7e−15, particle/hole normalized source residual ≤2.1e−16, and weighted norm equivalence residual ≤4.5e−14 across the three cases, including a weak matching qPascal control with smallest gap 4.81e−9. These are the actual preceding exchange-gap comparators, not fitted lepton masses.

A critical alternative: suppose only direct matching h or only raising λ is redshifted. Then the gravitational-to-rest mass ratio becomes the logarithmic derivative of that gap with respect to h or λ, rather than one. Hellmann-Feynman, or Euler's theorem for energy homogeneity, gives the exact sum of the two ratios as one, but neither is separately universal.

| Model | matching-only response (light, middle, heavy) | raising-only response |
|---|---|---|
| signed ladder | 4.92863, 2.56956, 1.27218 | -3.92863, -1.56956, -.27218 |
| qPascal-3 | 4.94931, 2.82712, 1 | -3.94931, -1.82712, 0 |
| qPascal-3, h=.1 | 4.99950, 2.99833, 1 | -3.99950, -1.99833, 0 |

The last asymptotes to the exact tunneling-order response 5,3,1 versus −4,−2,0 derived from the leading powers h^l/λ^(l−1). In particular a supplied raising-only clock can make a positive-energy excitation have an opposite-sign response. This is a falsifier of *that coupling*, not of physical gravity. Deep hierarchy makes recognizing the common clock especially important.

The signed ladder's previous conditional common-cone completion has E_g(k)²=g²+|k|²+O(k⁴) in units c=1. Uniform-lapse source g and inertial coefficient g therefore coincide at rest; a slowly varying clock gradient gives the leading semiclassical acceleration -grad Phi independently of g, for adiabatic wavepackets with wavelength much longer than the lattice spacing and variation scale large compared with internal extent. To check that coefficient, the actual FCC velocity sum and Wilson term were used for signed-ladder masses, and the same supplied propagation completion tested for qPascal. The finite-difference inverse inertial mass times the source converges to one as |k|/g→0; at .005 the deviations are ≤2.2e−5 for signed and ≤9.6e−4 for qPascal. This is a band-curvature test rather than an actual freely falling wavepacket evolution. There is no derived common cone for bare qPascal; the previously known wrong-sign signed bare middle branch demonstrates why the conditional propagation construction matters. Rest-source equality alone does not establish the full weak equivalence principle for the raw graph.

## 3. Local incidence-changing canonical transport: subdivision and diagonal flip

Use the actual periodic 3D cube complex with d0, D=d1 and d2, and curl Poisson J=[[0,D^T],[-D,0]]. Choose one oriented square face f, split its boundary into two two-edge paths c1 and c2, and introduce an oriented diagonal. The new face boundaries are (c1,−1) and (c2,+1); their sum equals the old face. No field energy, metric or clock enters this elementary incidence identity. The move increases the rank of D by one, adding one electric-magnetic canonical pair while retaining the old harmonic sector.

Let e_f be the face coordinate and define the integral unimodular matrices, adding one row and column,

    R=[[I,e_f],[0,1]],
    C=[[I,0],[-c2,1]].

The new incidence satisfies exactly R D' C = D ⊕ 1. The compatible gradient d0' and cell-boundary d2' obey C^-1 d0'=[d0;0] and d2' R^-1=[d2,0]. Thus the old exactness and both constraints survive. The canonical transformation from old complex plus auxiliary pair to new complex is

    E'=C^-T E_aug,
    B'=R^-1 B_aug.

Writing T=diag(C^-T,R^-1), the full Poisson operator satisfies J'=T J_aug T^T. An energy tensor W on the old plus auxiliary variables transports to W'=T^-T W T^-1; it follows J' W' T=T J_aug W and H'(T z)=H(z), exactly. This is not merely a chain-rank equivalence: it intertwines the full linear Hamiltonian flow and energy. With unit old/auxiliary metric, only eight matrix entries differ from the new identity metric. The required Hodge transformation is a derived consequence of canonical energy preservation, not a diagonal reset. A complementary diagonal split uses a different T; their transition T_b T_a^-1 is an exact local canonical 2-2 flip of the triangulated square, preserving its Poisson operator and transformed metric.

The verifier tests all 81 faces at 27 cells plus 30 sampled faces each at 64 and 125 cells, two split diagonals per face: 282 exact canonical and energy/Gauss identities, 141 exact diagonal flips. Transformed metric and original energy match identically on random integer constrained states. Naively resetting the metric to the new diagonal identity produces nonzero doubled-energy defects up to 83 in these tests. This is an elementary face move in a 3D cubical cellulation (a subdivision/refactorization), not a construction of all tetrahedral 3D Pachner moves, not an autonomous orientation-selection Hamiltonian, and not a derivation of Newtonian curvature. Its quantum canonical realization would use an appropriate metaplectic transformation on the nondegenerate active oscillator sector; no finite compact-register implementation is asserted.

## 4. Can that move preserve arbitrary locally varying diagonal clock rates?

If clock readings are physical and the incidence move is an equivalence of the two representations, its rate operator must be transported with the field: N'=T N T^-1. If both N and N' are diagonal in their own cochain coordinates, then from N'T=TN all input rates contributing to one nonzero output row must be identical. In this face split, E'=E+c2^T a on old edge coordinates (a is ancillary E), and B'_f=B_f−b (b is ancillary B). If the new conjugate pair shares one clock, a and b have the same reading. Exact diagonal clock covariance forces the two old edge clocks in c2 to equal the old face clock.

Requiring covariance for both diagonal choices AND both complementary triangular ancestry choices ties the four edges of every face to its face clock. The edge-face graph of the connected cubic lattice is connected, hence **all clocks coincide**. The conclusion is about simultaneously insisting on every supplied elementary subdivision identification, one shared ancillary-pair clock, diagonal clock operators in both bases, and covariance as endomorphisms on the full field coordinates. It is not a general impossibility of local lapse in dynamical spacetime; dropping the shared-ancilla constraint, restricting admissible moves, or allowing non-diagonal transported endomorphisms can evade it.

The natural alternative is the exact transported clock N'=T N T^-1, usually non-diagonal, still positive and self-adjoint relative to W' when positive diagonal N was self-adjoint relative to the original unit Hodge metric. This follows W' N'=T^-T N T^-1=N'^T W'. Thus the same field geometry change that transforms the Hodge tensor also transforms the clock. Smooth local lapse variations can give small non-diagonal corrections; forcing their deletion would not exactly preserve dynamics. This identifies a specific possible origin for nontrivial clock connections in changing geometry, and separates clock universality within a local exchange operation from demanding global synchronization.

## 5. What is established, and what remains

The most concrete result is not that mass "must" gravitate in nature, but that the exchange's virtual coarse-graining law fixes a natural metric-clock prescription **if zero-energy compositionality is required**. Its source is then the same Hamiltonian energy that produces the exchange-generated gap. Hierarchical gaps respond universally only when all microscopic terms and binding energy use that common clock; selective scaling gives large species-dependent or opposite-sign responses. Local incidence changes admit exact canonical transports once auxiliary pairs and Hodge transformation are included. The new diagonal-clock obstruction means genuinely dynamical geometry may require clock frame/endomorphism transport rather than one independently assigned scalar rate per cochain.

Missing: derive the Schur compositionality condition from autonomous exchange eligibility; generate the physical clock-support and incidence move law instead of supplying it; extend to nonzero-frequency/dynamical coarse graining, finite compact quantum registers and all 3D Pachner moves; derive active universal stress-energy sourcing of physical spin-two geometry, not only the lapse response or scalar mass-product attraction; derive the gravitational coupling and test mathematical/experimental predictions. The supplied move may preserve energy exactly (pure description change) or change it if the local metric law is changed. A graph count change should not automatically be interpreted as curvature or mass.

## Replay

Python 3, NumPy, SciPy, SymPy. Run

    python -B verify.py

which executes four standalone verifiers (with subdivision helper imported by transported_clock.py) and rewrites frozen JSON.
