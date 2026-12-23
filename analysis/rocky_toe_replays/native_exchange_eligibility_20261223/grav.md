# Direct angular collision projector: cofactor circuits eliminate timed-burst overhead, at a many-body price

Continuation of [exact positive angular designs](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/polar_fugacity_arithmetic_20261222/grav.md) and the preceding autonomous two-state collision activation report. That work proved a sharp stationary activity divergence for flattening a fixed native collision matrix via reversible proportional-rate internal gates. This report goes outside that class: instead of flattening the binary collision Gram indirectly, construct exactly the required Gram from a new family of momentum-preserving reactions. Primary background: [Bobylev, Vinerean and Windfäll, discrete velocity models and conservation laws](https://doi.org/10.3934/krm.2010.3.35) and [Bernhoff, discrete velocity models for mixtures without nonphysical collision invariants](https://doi.org/10.1007/s10955-016-1624-7). Repository context and prior exact radius 9/27/45/63 angular weights were retrieved; no priority claim about Cauchy–Binet or discrete Boltzmann design.

## 1. Exact direct BGK construction

Take any rational antipodal velocity sphere with integer representatives p_i, common |p_i|=R, i=1..M, each direction ±p_i/R of equilibrium weight w_i=a_i/2. Assume a_i>0, sum a_i=1 and sum a_i p_i p_i^T=R² I/3. No higher angular-design assumption is needed for the collision theorem. Work in covariance-normalized species fluctuations, splitting into normalized even and odd coordinates e_i^±=(e_{p_i}±e_{−p_i})/sqrt(2). The desired BGK collision matrix at unit rate is Q=I−P, where P projects onto number and the three momentum invariants. In these coordinates, the even block is

 Q_even = I−sqrt(a)sqrt(a)^T,

and the odd block is

 Q_odd = I−B(B^TB)^-1 B^T, B_i=sqrt(a_i)p_i.

### Even block: binary opposite-pair collisions

Take every unordered pair i,j and reaction (p_i,−p_i) ↔ (p_j,−p_j). Each conserves energy and zero total momentum. Its covariance-normalized stoichiometry is 2(e_i^+/sqrt(a_i)−e_j^+/sqrt(a_j)), with equilibrium forward/reverse flux r_ij=a_i a_j/4. Summing the positive Gram contributions yields exactly Q_even. Odd perturbations are unaffected. This already gives exact finite-activity isotropic stress relaxation at zero wavenumber. Streaming mixes the parity blocks, so the odd block is needed for all finite-wave responses.

### Odd block: integer cofactor circuits

For each unordered 4-set S, define the coefficient c_i=(-1)^(index i in S) det(P_{S\i}) for i∈S, zero otherwise, where P has rows p_i. By Laplace expansion sum c_i p_i=0. Ignore the all-zero vector; divide by gcd g_S of absolute nonzero coefficients to obtain a primitive integer vector h=c/g. Supply a reaction whose initial occupations comprise |h_i| particles of direction sign(h_i)p_i and whose final occupations consist of their negatives. Both sides have exactly L=Σ|h_i| particles and total momentum zero. Equal sphere energy ensures exact energy conservation. Its stoichiometry is purely odd and equals 2 Σ_i h_i e_i^-/sqrt(a_i) in covariance-normalized coordinates.

Choose equilibrium forward/reverse flux

 r_S = (product_{i∈S} a_i) g_S² / [4 det(B^T B)].

This coefficient is rational and positive wherever c is nonzero; there is no rate fit. To prove exactness, define u_{S,i}=c_i prod_{j∈S\i} sqrt(a_j). Append arbitrary real x as the fourth column of B. Cauchy–Binet applied to [B,x]^T[B,x] and the block determinant identity give

 det(B^TB) x^T Q_odd x = Σ_S det([B,x]_S)² = Σ_S (u_S^T x)².

Since this holds for every x, Σ_S u_Su_S^T = det(B^TB) Q_odd. The rate choice makes each normalized Gram exactly u_Su_S^T/det(B^TB). Thus even and odd together give the exact entire Q.

Four exact collision invariants remain, regardless of whether the native binary pair-reaction rank is complete. For an arbitrarily high positive rational angular quadrature of degree D, the previous resolvent convergence theorem now applies without a conditional binary-rank assumption and without externally scheduled burst errors. Finite D still has streaming anisotropy at sufficiently high order. Full continuum retarded/quantum/gravitational dynamics is not derived.

## 2. Exact finite particle-counted activity bound

The supplied mass-action forward and inverse constants are r divided by the appropriate product of equilibrium species weights raised to the input multiplicities. Falling-factorial transition rates satisfy detailed balance for product-Poisson occupations conditioned on conserved quantities. This follows by cancellation of factorials for each forward/inverse reaction. No internal activation scheduling is needed.

Even bidirectional event activity is (1−Σa_i²)/4 and particle-counted activity (counting both particles per event, not again for their two outputs) is (1−Σa_i²)/2.

For odd primitive circuits, weighted activity is 2 Σ_S r_S L_S. Since integer |h_i|<=h_i² and each contributes 4r_S h_i²/a_i to the corresponding normalized diagonal,

 2 Σ r_S L <= 2 Σ r_S Σ h_i²
             = (1/2) Tr[diag(sqrt(a)) Q_odd diag(sqrt(a))]
             = (1−3Σa_i²)/2.

Consequently

 **total equilibrium particle-counted activity <= 1−2Σa_i² < 1**

at rate-one BGK normalization, uniformly over sphere radius and angular order! If macroscopic time counts each exchanged particle once and a streaming attempt costs O(1), the previous proportional-rate gate divergence is absent in this construction. It transfers the cost from frequent sequential collisions to rare simultaneous high-multiplicity collisions. Hadamard yields arity L<=4R³ (usually lower after dividing gcd). Large reaction orders require sufficiently many particles available in a local cell and extremely specific high-order rates. The uniform activity theorem is not a bound on quantum circuit depth, elementary pair-exchange compilation, waiting time with finite particle capacity, or microscopic Hamiltonian norm.

A coherent local number-conserving comparator for every individual reaction is the controlled swap between its two Fock configurations (or Hermitian creation/annihilation monomial plus adjoint on a truncated bosonic occupation sector), which exactly commutes with total momentum and number and free single-shell energy. The odd reaction is simply a simultaneous reversal of velocities in a selected zero-momentum cluster. This identifies reversible conserved primitives, not a derivation of stochastic rates from an isolated time-independent Hamiltonian. In fact any bounded Hamiltonian starting from a diagonal population observable/state produces zero initial population derivative: the diagonal of [H,rho] vanishes. The nonzero linear Markov rate requires coarse-graining, reservoirs, random unitary pulses, or another limit. For fermionic particles, repeated occupations require extra spatial/internal labels; bare single-mode CAR cannot realize these arbitrary large multiplicities. Do not interpret this comparator as a derived quantum radiation gas.

## 3. Exact two-body obstruction persists at all four refinements

For two distinct antipodal representatives p,q, suppose both sums p+q and p−q have only one unordered velocity-pair realization on the complete sphere. Then no nontrivial native binary collision can contain both representatives: if the representatives appear on the same side it needs another realization of the signed sum, and if opposite sides, rearrangement gives another realization of the signed difference. A binary collision with both an antipodal pair on one side has zero total momentum and only even fluctuation stoichiometry. Thus every binary collision Gram has a zero in the corresponding off-diagonal odd entry. If p·q≠0, the desired Q_odd entry is nonzero. This also excludes every pure-odd reaction with arity at most four: an odd coefficient vector with <=4 absolute sum is a signed zero-sum relation among at most four representatives. Two directions cannot cancel except when antipodal, excluded by representatives. A three-term relation with total arity three is impossible on an odd integer sphere by coordinate-sum parity. A three-direction relation of arity four would require unit directions satisfying ±2p=±q±r, impossible by strict norm convexity. Four directions of total arity four require the binary pair-sum equality just excluded.

All four tested shells have odd integer radius; direct exact integer pair-sum census gives:

|R|representative pairs|missing entries (unordered) with nonzero target|Frobenius norm lower bound|operator norm lower bound|
|---|---:|---:|---:|---:|
|9|1275|168|.356782|.0499595|
|27|12561|3960|.642264|.0509349|
|45|32385|13380|.820051|.0513536|
|63|105111|49440|1.052249|.0491148|

The lower bounds are from the sum of squares of the missing target entries and ||matrix||>=||matrix||_F/sqrt(M); operator lower bound also takes largest missing entry. This scopes the no-go to a direct binary collision Gram (or pure-odd arity<=4 plus arbitrary even-only channels), no assertion on dressed nonlocal/composite dynamics or approximate low-degree probe matching. The similar .05 bounds at these four radii are evidence, not an asymptotic lower bound.

## 4. Exact replay of the native 102-direction shell

For R=9, enumerate 249900 four-sets of the 51 antipodal representatives: 249810 nonzero and 90 all-zero determinant circuits. Minimum primitive arity=4; maximum=2172 (Hadamard bound 2916). The full 51×51 even and odd Gram identities are independently checked with integer arithmetic. Specifically if a_i=A_i/D, multiply the odd identity by the denominator to check each entry:

 27 Σ_S (prod_{j∈S} A_j)c_i c_j
 = R^6 D^3 A_i delta_ij−3 R^4 D² A_i A_j (p_i·p_j).

All 5202 exact entries passed. The combined mean bidirectional particle-counted activity was .51370818, with .24586202 events per normalized kinetic time (including all odd/even collision channels). Compare the previous autonomous gate construction, which needed over 4400 events on R=9 at static flattening error .001. Here static BGK is exact.

But high arity is substantial: truncating this PARTICULAR decomposition retains the following fractions of full odd trace:

arity cap 4: .0017204; 8: .0190825; 16: .0583526; 32: .141703; 64: .247660; 128: .417600; 256: .609214; 512: .792228; 1024: .910320. Not a lower bound on all alternative high-arity decompositions; it falsifies simply removing tiny-rate large circuits from this construction, since high-arity events contribute substantially to linearized fluctuation replacement despite tiny activity.

The standalone Python verifier embeds previously certified exact rational angular shell weights; exhaustively reconstructs the R=9 circuit Gram, primitive arity/flux histogram and all four native missing-pair patterns. Numerical operator bounds and truncated trace fractions follow from exact counts. This pass advances finite-activity isotropic kinetic response under a collective collision assumption. It does not establish autonomous bounded-arity composition, a realistic quantum collision interaction, gravitational constraint closure or continuum Einstein gravity.
