# An exact quantum-history phase for the tree kinetic invariant

Builds on the parallel `tree_exchange_20261231` ADM determinant identity and our `tree_record_collision_20261231` three-fermion tree ground state. The latter is the fixed-three-particle filled negative subspace of the six-edge one-body Hamiltonian `-sqrt(Z) D^T D sqrt(Z)`, with tree probabilities `prod(z_e)/T(z)` for 16 trees. Slater/determinant background: Klich's [full counting statistics trace formula](https://arxiv.org/abs/cond-mat/0209642). Here we generate rather than insert a quadratic pair-dependent phase, using a finite Weyl bus and two orderings of exactly the same elementary controls.

Let bus X shift an integer label modulo Q, and Z multiply by exp(2 pi i b/Q). For each edge e conditional on its fermion occupation n_e, supply X^(u_e n_e) and Z^(u_e n_e), for signed integer local fractional-rate velocity encoding u_e. Write a_e=u_e n_e and S=sum a_e.

* History I applies X_e then Z_e in increasing edge order.
* History B applies all X_e then all Z_e.

Both have precisely the same elementary gates and shift the bus by S. The first accumulates the exponent b S + sum_i a_i sum_(j<=i) a_j. The second accumulates b S + S^2. Their difference is minus the sum of unordered distinct-edge products. Therefore the relative unitary B^dagger I on the full fermionic Fock and arbitrary bus input is

    B† I = exp[-i theta P] tensor I_bus,
    P = sum_(i<j) u_i u_j n_i n_j, theta=2 pi/Q.

No explicit pair Hamiltonian, projection on tree occupations, bus reset or postselection occurs in this phase identity; it applies to superpositions too. A controlled interferometer measuring the relative operator supplies a phase-sensitive expectation. A single shared bus has finite extent (one tetrahedron); extending it between distant tetrahedra is not implied. The two distinct orderings, occupation-controlled shifts, and Weyl structure are inputs, not autonomous consequences.

Take z(s)=z(1+s u) componentwise. Differentiating the weighted spanning-tree count,

    E[P]= T''/(2 T).

Put A=D Z D^T, M=A^-1 D diag(z*u) D^T. For K=1/2 g^-1 dot(g) with g=A^-1 and unit lapse, the mixed matrix is -M/2. Hence

    E[P] = [(tr M)^2-tr M^2]/2,
    tr(K^2)-(tr K)^2 = -E[P]/2.

In particular this coefficient is not the positive variance of the normalized tree state. Both its signs occur in a single Weyl exchange mechanism. At unit weights, the pure dilation u=(1,1,1,1,1,1) gives -3/2; opposite edge rates (1,0,0,0,0,-1) give +1/8; adjacent-edge variation (1,-1,0,0,0,0) gives +3/32. The phase is global on a fixed occupation history but detectable relative to the other ordering. A different rate history with zero spatial volume motion can yield a nonzero phase. For trace-free tangents the sign is nonnegative, whereas pure dilation is negative.

The actual finite interferometric amplitude is F(theta)=E[exp(-i theta P)]. The unbiased-in-the-limit signed observable Im F/(2 theta) approximates the kinetic invariant with the rigorous error bound theta^2 E[|P|^3]/12 (Taylor remainder for sine). Reverse the schedule comparison and F complex-conjugates. At Q=4093, pure dilation produces estimator -1.49999469777 (error 5.30e-6), opposite-edge shear gives +0.124999950905 (error 4.91e-8). Signed integer velocity can be scaled to rational velocities by a common denominator and adjusting phase normalization quadratically. This is a comparator and microscopic phase observable, not an argument that physical evolution uses one of these orderings.

The replay tests 5920 exact modular bus-basis cases (all 20 three-particle occupation patterns, eight bus dimensions including composite dimensions, four signed velocity patterns and every bus basis label). It verifies the determinant and signed trace identities symbolically with integer/rational arithmetic on 28 settings and tests 140 complex phase estimates and their error bounds. Run `python action.py` for the JSON.

## Limits and next target

This construction solves the narrower problem of how an indefinite kinetic response can appear in a *unitary relative history phase* despite the positive Fisher metric no-go. A naive amplitude norm or single uninterrupted Hamiltonian survival experiment has nonnegative quadratic loss. Ordering-sensitive relative phases need not. The order comparison is an externally chosen coherent circuit; one must still derive why actual native histories are compared this way, how encoded rates emerge as physical extrinsic curvature, how spatial holonomy supplies the curvature potential with the correct coefficient, and why there is an action/constraint principle at all. The present local Weyl protocol does not fix G, the Lorentzian light cone, spatial diffeomorphism constraints, or the GR continuum dynamics.
