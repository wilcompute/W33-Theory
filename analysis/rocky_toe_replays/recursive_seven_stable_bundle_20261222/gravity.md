# Scalar lattice: exact normal bracket, failed finite spatial closure

This fixed-geometry matter control isolates a danger in deriving an exchange deformation algebra. Latest master checked a2848c95. Background: [Bahr–Dittrich, discrete gauge symmetry](https://arxiv.org/abs/0905.1670). It is not an obstruction to full Regge/Einstein dynamics with additional geometry generators, or a new physical field law.

On periodic nearest-neighbor sites with canonically paired q_i,p_i and spacing a (work in cell units), take
H[N]=Σ_i N_i p_i²/2 + Σ_i (N_i+N_{i+1})(q_{i+1}−q_i)²/(4a²).
Define D[β]=Σ_i β_i (p_i+p_{i+1})(q_{i+1}−q_i)/(2a) with β on edges.
Direct differentiation at both endpoints gives EXACTLY
{H[N],H[M]}=D[β], β_i=(N_i M_{i+1}−M_i N_{i+1})/a.
Delta lapses at neighboring vertices generate any individual edge D. In particular one obtains the correct local continuum structure on this bracket without assuming the full infinitesimal algebra.

However D edge Hamiltonian vector fields on q are A_i=(e_i+e_{i+1})(e_{i+1}−e_i)^T/(2a). For n≥5, the matrix commutator [A_i,A_{i+1}] has row i, column i+2 equal to +1/(4a²), while every linear combination of the original edge A_j has zero there. Thus D–D fails as an exact finite spatial subalgebra even though H–H closed onto D exactly. This also gives an operator-norm gap ≥1/(4a²) for those delta-supported normalized edge choices, not a smooth-sector estimate. Overall sign may reverse when writing Poisson generators rather than commutators of their action matrices; support obstruction is unchanged. Adding a diagonal edge stiffness w and independent positive cell kinetic coefficients r replaces the edge p average by (r_i p_i+r_{i+1}p_{i+1})/2 and multiplies by w_i. It cannot erase the distance-two coefficient where these are positive, unless truly dynamical geometry cross brackets or new generator supports supply compensation.

For smooth midpoint β, A[β]q=β q′ + a²(β q‴/6+β′q″/4+β″q′/8)+O(a⁴); apply the centered expansion to both smooth compositions and get [A_β,A_γ]q=(βγ′−γβ′)q′+O(a²). With β=sin x, γ=cos x, q=sin 2x the reference is −2cos 2x; maximum errors at 32,64,128,256,512 points were .210915,.054139,.013624,.003412,.000853, with final ratio 3.99835. This is modewise convergence, not a uniform constraint closure proof. A candidate should independently check H–H, D–D and mixed brackets, including the matter plus metric cross terms and high frequency sectors.

gravity.js checks 180 exact BigInt H–H cases and the five smooth-resolution controls. No repo write.