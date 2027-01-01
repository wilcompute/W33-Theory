# Reciprocal Ferrers record processor: protected polar and oriented fiber gates driven by the records themselves

This integrates two previously separate constructions in Life 0.183 (commit e024eaa97d98c9eec52af00263338406833f6a48): the native H27 clock and exact oriented SU(9) fiber controls (analysis/rocky_toe_replays/reciprocal_capacity_20270101/clock), and the local gauge record cascade whose reachable states are Ferrers diagrams and whose prescribed static exchange amplitudes give the maximal-spin binomial clock (../arrow). The previous autonomous clock required a separate spatial cursor and a dark-frame coupling profile. Here the actual fuel/record marks themselves drive the dark-frame processor; no separate cursor or external time-varying schedule is used. The previously published code reconstruction h27base.py and helper clock.py are retained for standalone replay. The underlying weighted spin-transfer construction is established [Christandl et al., PRL 92, 187902](https://arxiv.org/abs/quant-ph/0309131); the prior Ferrers identification and the following coupled processor are project-specific.

## 1. A reciprocal, static record-controlled internal Hamiltonian

Use the actual locally eligible paired gauge exchanges of the prior arrow packet on an N-by-L rectangle. One fuel mark is transferred into its receiving rail per allowed forward move; the reverse move is permitted only when descendant marks are absent. The history configuration is a Ferrers shape `j_1>=...>=j_L`, with r=sum j_i and M=NL cells. Every physical transferred cell has a local binary occupation projector n_c (sum over selected receiver rails, equal to 0 or 1 in the reachable sector). Thus

    r = sum_c n_c.

Retain the prior bounded paired-hop amplitudes J sqrt((j+L-i+1)(N+i-1-j)), J=J0/(N+L-1). On the maximal spin M/2 sector generated from the empty rectangle, the history Hamiltonian is exactly the rank ladder with links k_r=J sqrt((r+1)(M-r)). Local mark occupations individually need not preserve this collective sector, but their exact homogeneous sum r does.

Let K be any supplied invertible raw logical map with singular values in [0.93,50], including the actual native Fourier exchange T. Use three ancillary rails (input A, output B, bus E). The internal first-degree chiral Hamiltonian has off-diagonal D_r from A,B to bus,

    D_r = 8 [(r/(7M)) K , -(1-r/M) I],
    H_int(r) = mu [[0,D_r†],[D_r,0]].

This is EXACTLY a sum of local-mark-controlled contributions: each transferred cell contributes (8 mu/(7M)) K on its A-bus channel; each untransferred cell contributes -(8 mu/M) I on its B-bus channel. It requires neither a measurement nor a globally computed register holding r. The normalized version keeps the overall parent scale fixed; its cell coupling is Kac-normalized by M. A genuinely fixed microscopic coefficient version drops the division by M on all local terms (equivalently mu_eff=mu M in the formulas). Its extensive energy scale arises from adding more identical terms, and convergence is stronger.

The total Hamiltonian is time independent, H_total=H_Ferrers tensor I + sum_cell controlled local internal terms. A mark controls an exchange on the protected register, while that exchange in turn modifies the Hamiltonian felt by the moving marks. There is no passive externally prescribed trajectory. The new diagonal mark controls commute with all gauge Gauss operators and the fixed electric energy exactly: they inspect existing electric occupation without changing it; the original paired hops conserve them. The shared protected processor can be addressed by each mark, an architectural coupling that is supplied, and its class sums are not yet geometrically local in emergent spacetime.

For the code's native T, each paired exchange term acts on four physical spins; the new chiral parent is first-degree in T, not a spectral inverse square root or squared exchange Hamiltonian. For higher-order fiber controls K below, the microscopic support is inherited from those collective controls.

## 2. Exact gapped dark frame and no separate scheduling cursor

Write K=V diag(sigma) W†. For each singular mode, D_r acts in an independent two-rail input/output pair coupled to the bus. Let s=r/M, rho=sigma/7,

    theta(s)=arctan2(rho s,1-s),
    lambda(s)=8 sqrt((1-s)^2+rho²s²).

The dark state is cos(theta)|A,W>+sin(theta)|B,V>. Its orthogonal bright state couples to the bus with magnitude mu lambda(s). Since sigma in [0.93,50], lambda(s)>1 uniformly. At empty rectangle r=0, the A rail is dark; at full rectangle r=M, the B rail is dark. Parallel transport of the real singular-mode dark frame therefore applies polar(K)=VW† exactly; there is no dynamical phase in that zero band. This yields protected internal transport from the actual record resource progression.

The total history bandwidth grows as J M when both N,L increase. Consequently one cannot use the previous isolated-total-energy-band proof with a fixed normalized mu. Indeed the extensive positive and negative dark/bright history bands can overlap. A new local commutator bound avoids that issue entirely.

## 3. Fixed-penalty convergence despite extensive overlapping bands

Rotate the internal rails at each rank to the ordered basis dark, bright, bus. Let delta_r=theta((r+1)/M)-theta(r/M), V0 be the ideal rank hopping matrix with links k_r, A the real symmetric tridiagonal with links a_r=k_r cos(delta_r), and B the real skew tridiagonal with B_(r+1,r)=b_r=k_r sin(delta_r), B_(r,r+1)=-b_r. In each singular mode the full static matrix is exactly

    H = [[A, B†, 0],
         [B, A, E],
         [0, E, V0]],
    E = mu diag(lambda(r/M)).

Define C=E^-1 B and the approximate dark graph W=(I,0,-C)^T. A direct block multiplication gives the exact identity

    H W - W A = (0,0,-(V0 C-C A))^T.

The bright coupling cancels, and there is no B†C self-energy term: B couples dark to bright, C dresses into the bus, an exact chiral cancellation. W need not be a normalized isometry for the following Duhamel estimate. For transfer time t*=pi/(2J), arbitrary initial dark state, compare exact evolution with ideal V0 transfer. The coherent norm error is bounded by

    2||C|| + t* ||V0 C-C A|| + t* ||A-V0||.       (1)

This follows by comparing actual initial and final embeddings (I,0,0) with W, integrating the exact defect identity under two unitary evolutions, then comparing A with V0. The proof holds with no assumption about a globally isolated dark energy band.

### Analytic all-volume bounds

The functions theta, d=1/lambda and their required derivatives are uniformly bounded on compact s∈[0,1], sigma∈[.93,50]. Write constants C1>=sup|theta'|, C2>=sup|theta''|, D0>=sup|d|, D1>=sup|d'| there. Then |delta_r|<=C1/M, |delta_(r+1)-delta_r|<=C2/M², |d_(r+1)-d_r|<=D1/M. Also k_max<=J M and |k_r²-k_(r-1)²|<=J² M, extending k_-1=k_M=0.

Consequently ||B||<=2J C1, ||C||<=2J C1 D0/mu, and ||A-V0||<= J C1²/M. For the commutator [A,dB] only the diagonal and distance-two entries can survive. The upper distance-two entry is proportional to

    k_r k_(r+1) [cos(delta_r) d_(r+1) sin(delta_(r+1))
                  - d_r sin(delta_r) cos(delta_(r+1))].

The lower entry obeys the same kind of estimate. Their absolute values are bounded by J²(2D1 C1+D0 C2). The diagonal is the difference of two adjacent quantities

    k_r² cos(delta_r) sin(delta_r)(d_r+d_(r+1)),

so it is bounded by J²(2D0 C1+2D0 C2+2D1 C1), including the endpoints with missing links set to zero. Thus

    ||[A,dB]|| <= J²(2 D0 C1+4 D0 C2+6 D1 C1).

Finally V0 C-C A = ([A,dB]+(V0-A)dB)/mu, whose norm is <=const J²/mu with constants independent of N,L. Insert into (1):

    error = O(J/mu) + O(1/M).

This is uniform for all singular directions and arbitrary reference-entangled input. With fixed J0, mu>0 and N+L→∞, M→∞, it converges without growing the normalized penalty, even though the total history spectrum grows and bands overlap. With fixed unnormalized per-cell strength mu_eff=mu M, convergence improves to O(J/(mu M))+O(1/M). The pair-hop amplitudes remain bounded by the previous local J0 scale. The spatial uniform sum and prior Christandl-profile hopping are supplied; generic inhomogeneous mark couplings need not preserve the maximal-spin ladder.

The prior independent cursor could prove convergence by reducing its total bandwidth uniformly; this proof instead uses the actual slowly changing local dark frames and cancellation of their neighboring commutators, making the full Pascal/Ferrers many-record bandwidth permissible.

## 4. Finite full dynamics and genuine reciprocal record response

The verifier constructs small actual Ferrers graphs N,L=(3,3),(4,3), with their local eligibility edges and separate binary mark occupations, then constructs the exact rank-ladder isometry. The full coupled three-rail history Hamiltonian intertwines the compressed rank ladder and the full evolution independently. For larger systems use the exact representation reduction; every distinct singular direction (18 for T, covering all 27 protected modes) is evolved with its full finite chiral matrix, not an imposed dark projection. All tested coherent errors are below the directly computed rigorous finite bound (1), using standard sqrt(||A||_1||A||_infinity) operator norm bounds.

Fixed normalized mu=4, J0=1, actual T:

| N=L | cells | worst endpoint fidelity | coherent norm error | max midpoint internal-pair history TV |
|---|---:|---:|---:|---:|
|4|16|.9677362838|.18035586|.10635214|
|8|64|.9993853245|.02479455|.01409157|
|16|256|.9999810546|.00435264|.00177785|
|24|576|.9999969702|.00174064|.00052721|

At 576 cells the finite rigorous bound is .18227073 and final bus population ≤2.38957e-6; macroscopic transfer time 73.827427. Midpoint clock rank distributions differ among actual internal singular modes, proving genuine reciprocal backreaction, not mere externally scheduled gates; the dependence contracts toward the ideal binomial record clock in the controlled regime. The bare record cascade's binomial law is therefore not exact after coupling quantum matter.

Fixed UNNORMALIZED per-cell coefficient mu=4 tested separately via full dense eigenspectra: at N=L=16, worst endpoint fidelity .999994221872, coherent norm error .00240377544, rigorous finite bound .07121824102 and final bus occupation ≤1.89975e-10. No local cell coupling shrinks with volume in that model. The fixed coefficient includes the supplied shared-processor terms.

## 5. Oriented fiber gates arise from linear record coupling, not a preinserted unitary

The native clock R=1 plane has exact 7-even/2-odd reflection split. The preceding finite-field certificate proves full su(9) from two Hermitian controls: congruence-weighted reflection-even B'_1=P0(A0+T†A0T+TA0T†)P0 and orientation-odd O=iP0[A0,A1]P0. Denote either traceless norm-normalized control by F.

In the SAME static Ferrers processor substitute the raw map

    K_F(eta)= I - i eta F.

This is linear in the actual control, not a precomputed gate. Its polar unitary is exactly

    polar(K_F)=exp[-i arctan(eta F)].

Since all eigenvalues of F are real, singular values of K_F lie in [1,sqrt(1+eta²)]; for |eta|≤1 these fall well inside the same certified parent range. The entire record-driven gate theorem therefore applies. At eta=0, the derivative of the unitary family is -iF. The closed group generated by continuous eta for the two native controls consequently has the exact tangent su(9) Lie algebra proved previously; no approximate Lie-rank inference is needed for this continuous-family conclusion. The fixed finite-angle arctan generators at eta=.01,.1,.5,1 independently yield numerical rank80 (not an exact discrete-gate density certificate).

For each of the two actual controls and eta=.1,.5,1, reconstruct native matrices and simulate all nine singular directions on N=L=8. All six gate configurations have endpoint fidelity at least .99949901, common-phase norm error ≤.02238415, and polar formula residual <8.4e-15. These are simultaneous autonomous record-production and multiplicity-fiber logical operations. They are on the R=1 fiber; transport to the other clock eigensectors uses the previously native X conjugation. Arbitrary sequence selection remains a supplied control/computation program.

One cannot simply insert these fiber controls as uncoupled spectators during raw ternary T propagation: extended by the derived X frame their normalized commutator norms with T†T are .13147815 (even) and .26603163 (oriented). Thus the raw Fourier metric and the chosen fiber controls interact. The independent modules with their own raw maps avoid this failed assumption; they have not been proven to implement all gates concurrently from a single universal unscheduled fuel graph.

## 6. Where the ternary record and coherent Weyl algebra can coexist

The prior binary gauge-copy cascade extends to three receiver rails by letting the seed occupy exactly one of three rails. The same local parent/child eligibility enforces the corresponding selected receiver across the cascade; the local any-receiver marked projector n_c is independent of which of the three branches is selected, while still commuting with electric energy and Gauss constraints. This extends the prior construction algebraically; the present full simulations use the common Ferrers history register rather than a separately enumerated three-rail microscopic gauge-state basis.

If the seed encodes a qutrit's R eigenvalue, ideal record production implements a controlled basis-copy isometry, not quantum cloning. Data evolution and record label can both be retained coherently; the exact Weyl shift X requires the two-inverse ordered wrap for the j=1 sector, established previously. The present module realizes the constituent T or T† polar step concurrently with record formation; a full compensated multi-module Weyl route still needs the earlier coherent branch selection and ordered stages. Writing records while executing the total Weyl gate requires retaining or coherently erasing the branch tag. In the ideal encoded branch-plus-record subspace, a dressed Weyl shift can also act on all receiver labels by their cyclic permutation, preserving the center and total winding (supplied simultaneous record-rail control). Fiber operations preserve the label and therefore need not disturb these classical witnesses.

An exact informational obstruction prevents claiming a free standalone pure qutrit with a readable copy left elsewhere. If orthogonal tags survive for all three R phases, tracing them sends equal superposition to I/3, at trace distance 2/3 from the ideal pure qutrit (unitary output basis understood). For two branches the offdiagonal factor is their record overlap; orthogonal tags destroy that coherence. The entire closed process can remain reversible while local observation produces dephasing. On three one-mark receiver rails per row, every pair of sign branches has two differing single-rail witnesses; summing all three pairs gives 6L, saturating the corresponding fixed-M bound sum_pairs sum_rails |p_i^a-p_i^b|≤6 min(M,R-M) for M=L marks in R=3L receiver rails. A single binary rail cannot by itself distinguish all three labels, whereas the one-hot triple can.

Neither permanent halting nor an absolute time orientation is derived; the finite closed history remains reversible. Selecting a microscopic sequence of different gate modules without a supplied spatial/program record is open. The result is a reciprocal autonomous *per-module* processor and rigorous scalability theorem, not a completed physical TOE or full fault-tolerant quantum architecture.

## Replay and evidence

Run with NumPy/SciPy/SymPy and single-thread BLAS:
- python processor.py writes processor.json (actual Ferrers graph/rank intertwining, full reciprocal polar record dynamics and norm bounds).
- python fixed_cell.py writes fixed_cell.json (fixed microscopic mark strength, independent full dense eigenspectra).
- python fiber_record.py writes fiber_record.json (six full autonomous Cayley fiber simulations, numerical finite-angle Lie ranks and commutator tests).
- clock.py and h27base.py are standalone reconstruction helpers copied from the verified preceding packet. They are imported without running their own main.

Modular Lie ranks and the earlier exact singular interval are inherited from the published preceding packet; all new spectral/dynamics values are numerical, supported by the explicit analytic identities and uniform bounds above.
