# Exact sparse cyclic-clock generators and toroidal offset-program holonomy
December 22, 2026. Continuation of the preceding [self-renewing offset programs and energy-branch ambiguity](https://github.com/wilcompute/W33-Theory/blob/master/analysis/rocky_toe_replays/finite_mixed_coulomb_20261222/clock.md). Repository checks: `analysis/TOE_20261216_TRANSFER_RIGIDITY.md` proves a perfect-transfer bandwidth inequality for chains; `analysis/toe_20261214_hamiltonian_pascal_protected_clock.py` has a cyclotomic locality obstruction for an error-transparent encoded Hamiltonian, distinct from the present bare cyclic register; `analysis/w33_toroidal_packet_update_holonomy.py` proves a 30×14 period-matching drift, distinct from the following face-flat holonomy memory. Keyword search for clock/cyclotomic/sparse and Csaszar/holonomy/clock performed; no exhaustive history or priority claim. Context: [Gross–Nesme–Vogts–Werner, index of 1D QCA](https://arxiv.org/abs/0910.3675) treats the flow obstruction to a local shift on infinite chains. Here the finite single-register obstruction is exactly classified using elementary cyclotomic arithmetic.

## 1. Exact minimum hopping degree of a cyclic clock
Use the time basis |a>, a∈Z_d, and dual momentum |p>, with |a>=d^(-1/2)Σ_p exp(2πiap/d)|p>. A Hamiltonian H whose unit-time propagator is the one-step shift (sign chosen so evolution produces the desired orientation) commutes with it. The shift is nondegenerate, so H is diagonal in momentum; in units 2π/d (for the orientation e^{-iH}=shift by -1) its eigenvalues are
    E_p = p + d n_p, n_p integers.
Every such choice is an exact logarithm. Matrix elements in the time basis are Fourier coefficients of E. Let k≠0 mod d be a physical time-basis hopping distance, m=d/gcd(k,d) the exact order of α=exp(2πik/d). If the hop vanishes, then
    0=Σ_p E_p α^p = -d/(1-α)+d Σ_p n_p α^p;
so 1/(1-α) is an algebraic integer. When m=l^a is a prime power, Norm(1-α)=Φ_m(1)=l≠1; equivalently reduction α→1 in F_l contradicts (1-α)Σ n_p α^p=1. Thus *every* such hopping distance must occur. Φ_{l^a}(x)=Σ_{j=0}^{l-1} x^{j l^(a-1)}, so this prime-power obstruction is entirely elementary.

Let d=∏_{i=1}^r q_i be its maximal mutually coprime prime powers and M_i=d/q_i. The number of forced nonzero directed off-diagonal hops per time-basis state is exactly Σ_i(q_i-1). All other hops can simultaneously vanish: choose the integer CRT branch
    E_CRT(p) = Σ_i M_i [ M_i^{-1} p mod q_i ],
where the residue is in 0,...,q_i-1. Each summand is a periodic function of p mod q_i, with Fourier support only at distances k multiples of M_i. The nonzero Fourier coefficients are precisely the forced set, and E_CRT(p)=p mod d. Therefore
    minimum off-diagonal degree = Σ_i(q_i-1),
and its graph is the Cartesian product of complete graphs K_{q_i}. This is an explicit minimal-support exact logarithm, including positive spectrum and a unique energy-zero state at p=0. It is NOT bounded nearest-neighbor spatial locality on the original cycle: the necessary ring distance is at least max_i M_i floor(q_i/2); in particular for even d the antipodal hop d/2 is mandatory. For prime-power d, even ternary d=3^a, the graph must be complete. Bounded-degree exact single-register shift generators cannot have arbitrarily large d since q_i-1≤D, sum≤D and the factors are pairwise coprime (also d≤2^D). Additional clock registers, timed circuits, or an approximate shift may evade this specific hypothesis.

## 2. Unique positive energy branch under sparse-log and bandwidth variational principles
If degree is minimal, no mixed-order Fourier coefficients occur. The energy function on CRT momentum coordinates is then a constant plus a sum of independent one-factor functions. Normalize E(0)=0 and demand E(p)≥0. With other factors at zero, the ith summand difference from its own value at zero is an integer multiple of M_i and covers all residues M_i x modulo d as p_i ranges over Z_{q_i}. Hence its spread is at least M_i(q_i-1); its minimum must be attained at p_i=0. The total energy width is the sum of the factor widths. Equality forces each factor difference to take exactly values 0,M_i,...,M_i(q_i-1), assigned by the CRT congruence. Thus among degree-minimal positive logarithms with p=0 the ground, the minimum-width branch is uniquely E_CRT.
    W_sparse = Σ_i M_i(q_i-1) = d Σ_i(1-1/q_i)  (integer energy units).
The unconstrained minimum-width branch is the principal positive logarithm E=p with width d-1, unique under the same normalization. It has degree d-1. The two principles conflict for any d with at least two distinct prime divisors. Actual energy width is (2π/d) times these numbers per unit tick. Example: d=21, prime powers 3,7; minimal degree 8 (rather than 20), width 32 (rather than 20). d=42: degree 9 (rather than 41), width 85 (rather than 41). This is a mathematically valid conditional selection of an energy branch from two ordered objectives; neither the objectives nor a continuous time scale have been derived from the TOE.

The unique minimal-branch hopping graph also admits a factor-clock realization. A shift by one on Z_d becomes simultaneous shifts by one in all CRT residues. Its static Hamiltonian is the sum of single-factor logarithms, each acting on one register. In the physical ring this corresponds precisely to the mandatory long-distance hops. Thus a product-clock realization reduces coordination cost but does not erase the arithmetic obstruction.

## 3. Exact price of selecting the sparse branch: clock-offset extraction
The previous pass showed that the optimal energy-invariant probability of extracting an unknown uniform relative offset δ for two clocks of identical energy E is Σ_E n_E²/d³, where n_E counts ordered momentum pairs with equal additive energy sum. Similarly the optimal coherent battery-free entanglement fidelity is [Σ_E n_E^(3/2)/d^(5/2)]². These hold for any supplied branch.

For E_CRT, equality of two energy sums is equality of Σ_i M_i(x_i+y_i-x'_i-y'_i). Modulo q_i each parenthesized difference must be an integer multiple b_i q_i, with b_i∈{-1,0,1}, since the individual coordinates range 0,...,q_i-1. The equality then requires Σ b_i=0. The number of four-tuples with b_i=0 is q_i(2q_i²+1)/3, and with b_i=±1 is (q_i³-q_i)/6, obtained by convolution of the triangular sum multiplicities. Hence, writing CT for the coefficient of z^0,
    P_CRT = CT ∏_i [a_i+b_i(z+z^{-1})],
    a_i=(2+q_i^{-2})/3, b_i=(1-q_i^{-2})/6.
This is exactly the probability that independent, centered, lazy carry steps sum to zero. It is not a fitted approximation. For r≥1, each b_i lies in [1/8,1/6], and
    P_CRT = (1/2π) ∫_{-π}^{π} ∏_i[1-2 b_i(1-cos θ)] dθ,
so by 1-cos θ≥2θ²/π² (|θ|≤π), the upper bound is sqrt(π/(2r)). On |θ|≤1/sqrt(r), each term is ≥1-1/(6r), whose product is ≥5/6. This gives lower bound 5/(6π sqrt(r)). Thus P_CRT=Θ(r^{-1/2}).
If the physical mechanism conserves each factor energy separately instead of only their sum, shells no longer merge, and P=∏a_i with exponential decrease in r. The optimal coherent fidelity likewise factors as the product of one-factor fidelities.

| d | principal degree | sparse degree | principal P | sparse total P | sparse factor P | sparse total F_e | sparse factor F_e |
|---:|---:|---:|---:|---:|---:|---:|---:|
|6|5|3|.675926|.564815|.527778|.539921|.495296|
|12|11|5|.668981|.530093|.483796|.505055|.450496|
|21|20|8|.667423|.522298|.473923|.497016|.440232|
|42|41|9|.666856|.445389|.355442|.422703|.320732|
|105|104|12|.666697|.423855|.322268|.401663|.288187|
This clarifies an exact tradeoff between locality, energy width and the information extractable by energy-conserving controls. The discrete ticks alone do not choose a physical branch.

## 4. Autonomous path-generated clock-offset program: actual Császár torus
The fixed relative drift in the preceding pass was a supplied independent classical program. Now construct a route-generated program from the actual cyclic Császár triangulation: vertices i∈Z_7, triangular faces {i,i+1,i+3} and {i,i+2,i+3}. On its directed edges let the lattice displacement for positive steps +1,+2,+3 be (1,0),(0,1),(1,1) respectively, and reverse edges have opposite displacement. Every face sums to zero, so this is a flat integral 1-cochain. Any closed walk has lattice winding in
    Λ={(x,y)∈Z²: x+2y=0 mod7}=span_Z{(7,0),(-2,1)}.
Conversely every such winding occurs by taking signed ±1 and ±2 steps in the K_7 skeleton, so this is exact, not merely a subgroup bound.

Let a d-level clock pair have relative offset δ=a-b. Choose integer scalar response w(x,y)=s x+t y modulo d. For each local directed edge update A by max(w_edge,0) positive clock increments, B by max(-w_edge,0) positive increments, and a degenerate classical offset token by w_edge; no negative absolute tick count is required. Clock shifts commute with any diagonal momentum branch (including the selected CRT logarithm), and the token has degenerate energy. The route register can have a fixed translation-step permutation (with a direction register), or the update can be conditioned coherently on the selected local directed edge. Each edge operation is energy-conserving and reversible. Arbitrary integer w values are supplied local update counts; their implementation can use finitely many elementary positive shifts. No assumption that a clock freely runs at different physical speeds is needed.

At endpoint v with start 0 and initially synchronized clocks, choose reference route +1 repeated v times, hence deterministic reference offset s v. The remaining relative offset belongs to subgroup H generated by 7s and t-2s in Z_d:
    |H|=d/gcd(d,7s,t-2s).
A compressed program takes h∈Z_{|H|}, representing excess offset g h with g=gcd(d,7s,t-2s). On edge v→v' with label w_edge, update
    h' = h + (w_edge+s v-s v')/g mod |H|.
The division is integral for every edge (since t-2s and 7s divide the relevant difference by g). This update is a permutation; the external endpoint tells the deterministic part. The probe recovers δ=s v+g h and applies the previously proven work-free synchronization gate D_δ, then retains the token or transfers δ to the degenerate receipt. If the token is consumed, the receipt retains the information; if retained, it remains a reversible route memory. Subsequent offset regeneration may continue with the retained reference and the subsequent path, with appropriate zero-offset initialization of the next pair. No erasure of path information is asserted.

At a fixed endpoint, because *all* |H| offsets occur, the earlier lowest-energy shell Gram argument requires distinct offsets to have orthogonal exact degenerate program states whenever all non-clock side information available to the control is included and the common time a is unknown. Thus the program dimension bound is exact:
    minimal exact offset program dimension at a fixed endpoint = |H|.
For s=1,t=2 this becomes d/gcd(d,7). In particular d=7 gives no winding program needed, d=21 gives 3 states instead of 21 (one ternary register), d=42 gives 6 rather than 42. For d=21, seven directed +1 edges constitute a closed route with offset +7 and token +1; three repetitions reset the token. This directly ties a physical information-resource lower bound to torus winding rather than to an arbitrary independent offset source.

The route operations define a fixed local reversible update. They generate the offset automatically from the path, with no external δ innovation. They do not yet choose the route autonomously from the TOE, derive a relation between proper time and physical energy, or preserve the free-running clock interpretation under every synchronization action. If the route direction history is retained, it itself may serve as program memory; the bound concerns total accessible side information, not necessarily a separate register.

## 5. Replay
Standalone Node script verifies exact cyclotomic polynomial divisibility using BigInt, all degree lower-bound supports for the sparse branch through d=128, five varied integer branches per d, all carry-polynomial probabilities against complete pair counting, all 14 face-flatness identities, and reachable program-state census on eleven clock sizes and thirty scalar response choices per size. Executed in V8: 8,255 branch-support residue checks, 20,370 additional mandatory-support checks, 127 carry formula checks, 216,006 edge-transition tests and 330 complete route reachability tests. Each of the exact state counts is algorithmically checked and the formulas hold beyond the finite enumeration. No repository-wide CI or physical hardware execution.
