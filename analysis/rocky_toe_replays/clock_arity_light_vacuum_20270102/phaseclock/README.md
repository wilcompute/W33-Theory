# Clock arity, weak spatial curvature, and a phase-mode escape with a cost
This packet extends the exact fixed-activity quantum clock force in Life 0.216. The important new result is an operator-level distinction between the readiness required by an internal exchange and readiness required by a two-site exchange. It can supply the missing weak-field spatial multiplier, rather than inserting a spatial metric in the clock force. It also yields several falsifiers. The host geometry, activity conditioning rule, low-energy matter kinetic convention, and finite sectors remain supplied.

## 1. Exact arity Ward identity for active clock sets
Let H_c=J Σ w_xy (I−SWAP_xy) on a connected n-vertex graph with uniform k-active Dicke ground |D>. Define p_r=(k)_r/(n)_r, the expectation of R_S=∏_{x∈S} n_x for |S|=r. For a weak static source m, a=L^+m, the previous exact one-density resolvent gives |δD>=−ε/J Σ_x a_x n_x|D> (mean-zero a). We compute

    <D| R_S Σ_y a_y n_y|D> = (p_r−p_{r+1}) Σ_{x∈S} a_x,

because if y is in S its occupation factor is redundant and otherwise it makes an (r+1)-fold product. Therefore

    δ <R_S> = −2ε(p_r−p_{r+1}) Σ_{x∈S} a_x/J
    δ log <R_S> = (n−1)/(n−r) Σ_{x∈S} δ log <n_x>.

This exact FIRST-ORDER finite-Q identity holds for all graphs and any subset with p_r>0 and r<n. In the large-n limit each participating clock contributes one fractional activity variation. arity.py tests every available subset up to arity four in twelve full quantum sectors (through 252 clock states) and direct finite differences. This is not a presumed independent Bernoulli product: global conservation gives the n-dependent factor.

## 2. Internal one-clock readiness versus spatial two-clock readiness
Use identical eligibility principle for each local operation: every participating cell clock must be active. For an operator h_x acting within one cell use n_x h_x; for a transport operator h_xy involving two cells use n_x n_y h_xy. Internal geometric degrees that create an onsite Dirac mass share the one cell clock. At homogeneous p the projected mass rate is p and hopping rate p_2. In the actual weak, quasi-static clock response, normalize these rates by their unsourced values. Let Φ=δp_x/p. For a slowly varying source, adjacent endpoint variations agree to leading order. Then

    N_t = 1+Φ + O(Φ²)
    N_space = 1 + 2(n−1)/(n−2) Φ + O(Φ², gradients).

For a previous common-cone Dirac comparator with its background scales normalized, the weak local dispersion is E²=N_t² m² + N_space² |k|². Identify metric inverse spatial component g^ij=(N_space/N_t)^2 δ^ij and g_tt=−N_t² in this model. We obtain the weak PPN spatial coefficient

    γ = 2(n−1)/(n−2)−1 = n/(n−2) → 1.

This is the spatial curvature contribution missing from fixed-host lapse-only coupling (γ=0). The usual weak light bending is 2(1+γ)GM/b, and the corresponding leading Shapiro delay has the same multiplier. See C.M. Will, https://arxiv.org/abs/1403.7377 . lensing.py independently integrates eikonal rays in the linearized clock-dependent coordinate-speed field and verifies the factor. It does NOT derive the PPN metric beyond these weak source assumptions, absolute units, common cone, or field dynamics.

Reciprocity: take a full quantum clock sector and a weak arbitrary matter probe V composed of n_x h_x and n_x n_y h_xy. In second degenerate perturbation, the cross term −P(V_src R V_probe+V_probe R V_src)P is exactly the above arity response as an OPERATOR on matter. arity.py implements actual two-component Dirac nearest-neighbor hopping and onsite mass in a 240-state tensor Hilbert space and compares exact Feshbach cross operator. No classical clock approximation is made for this coefficient. In particular this is not prescribing separate metric fields by hand.

Caveat: previous common lapse Ward required all matching and raising terms controlling an INTERNAL mass to share the same clock. If a geometric mass relies on virtual propagation spanning cells of different arity, it need not redshift like a one-clock internal gap. Need actual source/energy-localization law and a common causal kinetic cone before physical identification.

## 3. A nonlinear falsifier, and a scale issue in stacking clocks
At half activity particle-hole complement carries a source ε to −ε up to additive constant and maps n_x to 1−n_x. Consequently the single activity expectation is exactly odd about half: no ε² term. For fixed external source linear Newtonian Φ, with N_t literally normalized single readiness, g_tt=−(1+2Φ+Φ²+O(Φ³)). Conditional PPN β is 1/2, NOT GR's one. Full source backreaction/clock metric dynamics can change this and are needed. lensing.py verifies the exact finite complement identities. An illustrative independent, evenly externally perturbed stack of L multiplicative rates (1+Φ/L)^L gives conditional β=1−1/(2L), but has bare readiness probability 2^{-L}; it is not the self-consistent product-source model. Do not infer that stacking derives GR.

A sharper separate model: L independent identical conserved clock layers, each with its own SWAP Hamiltonian, and each excitation requires activity in a subset A of layers. Its physical first-order gap is p^{|A|} m_A, hence one might try to obtain hierarchy by the number of participating layers. But the EXACT mixed response for A,B is

    χ_AB(x,y) = 2 Σ_{s=1}^{|A∩B|} C(|A∩B|,s) p^{|A|+|B|−2s} c^s
                     ∫_0^∞ [ (exp(−J L t))_{xy}−1/n ]^s dt .

Reason: a product readout excites some nonempty subset of its layers; only common excited layers overlap, and the total excitation energy is a sum of graph-Laplacian frequencies. layer_force.py verifies by full tensor spectral resolvent in independent 2- and 3-layer systems, and computes the infinite cubic heat kernel using exponentially scaled Bessel functions. In d=3 the s-layer static kernel decays as distance^{2−3s} with usual heat-kernel continuum factor. Numerical coefficients agree for separations up to 64. The monopole term s=1 is universal in space but weighted by |A∩B|. In terms of normalized physical energies p^{|A|}m_A, p^{|B|}m_B the pair attraction coefficient is

    −2 c |A∩B|/(J p²) times G(x,y) E_A E_B.

Hence identical nonzero gravity between all species, including same-species pairs, forces their readout layer sets to coincide (all self sizes and all pair intersections equal). Generating distinct mass ratios merely by requiring different subsets of independent clock layers violates equivalence directly. This is an exact structural falsifier, not a numerical observation. Different layer interactions, shared clocks, or actual internal geometric energies can escape.

## 4. A speed match at a fixed background is not a gravitational common cone
For the earlier odd paired mediator charge path, hopping t^N divided by the tridiagonal determinant is the exact leading transfer, with the calculated retained residue. If microscopic hop and gap have clock exponents a and b, the weak induced path velocity exponent is N a−(N−1)b. Electric coefficient at order t²/Δ and magnetic around t⁴/Δ³ give quadratic Maxwell speed exponent (6a−4b)/2 = 3a−2b. With two-clock intersite hopping a=2 but one-clock detuning b=1, N=5 charge speed exponent is six and ring speed exponent four, even when their magnitudes happen to match at p=1. With both a=b=2 every homogeneous virtual effective velocity inherits two, including finite residue, but then the detuning must follow the same spatial readiness. gauge_arity.py differentiates the actual paired determinant/residue and tests the weak exponents. This is an explicit new universal metric discriminator of the previous common-cone scaling, not a full dynamical gauge assertion. A local source rule must determine which degrees are internal and which belong to participating spatial cells rather than choosing their exponents after the fact.

## 5. Escape the conserved-density dynamic no-go by changing the clock variable
The previous one-bit conserved density clock has a quadratic pole. Two internal clock carriers with a fixed total number can instead have a NONconserved relative phase, while conserving their total number. Use spin S from two Schwinger boson modes of fixed total occupation 2S (or symmetric qubits). Easy-plane ferromagnetic exchange with one positive hard-axis imbalance penalty and small in-plane pin has actual finite Hamiltonian

    H = (J/S) Σ_(xy) [S²−S_x·S_y] + (U/2S) Σ (S_z)^2 + h Σ (S−S_x).

Linearize about the x-oriented coherent phase with q=S_y/√S, p=S_z/√S, [q,p]≈i. The leading canonical quadratic Hamiltonian is

    1/2 qᵀ(JL+h)q + 1/2 pᵀ(JL+U+h)p.

This is the standard easy-plane / type-A Goldstone mechanism; compare Watanabe–Murayama https://arxiv.org/abs/1203.0609 and easy-plane spin models https://arxiv.org/abs/1301.2025. Our application is to local clock readiness. At zero pin the phase source susceptibility and pole satisfy

    χ_qq=1/(Jλ(k)),   ω²=Jλ(k)(U+Jλ(k)).

Thus χ has a Newton-like inverse Laplacian while ω∼sqrt(JU)|k|. The *phase*, unlike the conserved number, has a nonvanishing f-sum as k→0; it evades the prior density obstruction without violating it. The source readiness can be R_x=(1+S_y/S)/2, a positive clock observable preserving two-mode total number but not relative activity. It is no longer the conserved density of the previous clock force, and does not on its own produce spin two.

easy_plane.py works on FULL finite spin chains (S through8, 83,521 states) using sparse resolvent and exact uniform rotation Ward χ(q0)h=<S_x>/S. At fixed J=1,U=2,h=.2, order approaches unity and nonuniform pole means/static susceptibilities approach the quadratic predictions; e.g. at S8 first nonzero mode ratios are .99013 and .97006. This is a finite explicit pin/control and not a thermodynamic proof of spontaneous symmetry breaking. Source readiness pair expectation is (1+<S_y(x)S_y(y)>/S²)/4. In-plane inversion makes its even pair term's first response to an odd phase source zero; exact finite calculations verify. Its *normalized* weak two-clock exponent is 2/(1+correlation), not exactly two. At S8 fixed stiffness inferred gamma=.93882. The earlier conserved-density result was exact and should not be conflated with this harmonic asymptotic repair.

A fundamental cost appears if both c=sqrt(JU) and the normalized static force coefficient g_clock=1/(SJ) are fixed while S grows. Then J~1/S, U~S. The harmonic relative-angle variance at nonzero graph mode λ obeys

    <q²>/S = (1/(2S)) sqrt((U+Jλ)/(Jλ))
             >= c*g_clock/(2 sqrt(λ)).

It does not vanish by large spin alone. The full finite spin controls with J=1/S,U=.25 S,h=.2/S show persistent relative fluctuations and inferred gamma .83045 at S6, rather than unity. A controlled classical phase limit at fixed c and nonzero attraction is not automatic. In this variant fixed total two-mode number does not fix global relative orientation.

## 6. Phase reference and shift-invariance price
A local source depending only on phase differences is invariant under global phase shift; at linear order its Fourier form factor vanishes O(k), so its static susceptibility is bounded despite χ_qq~1/k². Thus genuinely local shift-invariant derivative readout does not give a monopole attractive scalar force. A relative phase of TWO clocks is invariant under the common shift, but its own uniform orientation is free. A relative phase-lock term κ(q_A−q_B)² introduces a relative gap sqrt(2κU) and screening. Without it, a nonneutral source can rotate the free relative zero mode, so a stable clock orientation, time-dependent constraint or neutralizing condition is needed. phase_response.py tests exact two-clock harmonic block resolvents and periodic inverse Laplacian/derivative/locked responses through 128³ sites. This is a concrete tradeoff, not a proof that all relativistic gravitation must have a massive scalar.

## Replay
Modules here: arity, lensing, layer_force, easy_plane, phase_response, gauge_arity. Each outputs its corresponding JSON. NumPy/SciPy. Some eigensolver/quadrature/ODE diagnostic errors require explicit small numerical tolerance; exact arity, spectral identities and symmetries checked directly. The findings do not derive a complete TOE. They sharpen what a physical theory must supply: an actual energy/clock eligibility law, source backreaction and constraint tensor, a universally clock-dressed common cone, and non-fitted internal excitation energies above the genuine matter vacuum.
