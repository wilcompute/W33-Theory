# Moving gauge-reciprocal matter from the strong-Wen endpoint

The previous local study recovered high neutral quartet conversion when the physical Wen stiffness dominated the atom. Local conversion alone does not imply propagation. Here the **complete exterior operator** is reconstructed in all charge and spin sectors, two such exterior matter cells are coupled by genuine gauge-covariant fermionic hopping, and reciprocal electric response is evaluated. An exact fourth-order electric transport law separately identifies a geometry-generated hierarchy for neutral composite transport.

## 1. Exact endpoint polynomial on the full exterior Fock space

At the strong-Wen limit g/K=k_e/K=0 of the preceding physical projected model, set K=1 temporarily. The exact atom/environment ground is Bell, whose complement has energy 4 except the double-Pauli Bell excitation, which has energy 8. Let W embed the entire 1024-dimensional exterior Fock space with that ground, and let P8 denote the 8-energy atom/environment projector. For the elementary normal CAR exchange V, R after an odd number of hops is I/4. In the even atom sector R=(I-P_Bell)/4-P8/8. Consequently, writing Z=V²W, C0=W†Z and C8=the 8-energy Bell row applied to Z, the entire fourth-order Hermitian effective operator is

 H4 = - Z†Z/64 + 2 C0†C0/64 + C8†C8/128.

This follows by substitution into the complete Schrieffer–Wolff expression, including the folded anticommutator correction. The two-hop map Z is computed directly from every exterior occupation with physical CAR signs, in the full local atom/environment Hilbert space. The code verifies C0=5I, so the second-order coefficient is -5/4 I. All symmetry-completing diagonal and off-diagonal fourth-order terms are included, not merely the minimal neutral conversions. The resulting H4 commutes with the exterior charge Q and spin Casimir S². It reproduces the previous .800679835568455 maximum neutral quartet probability in the separate ten-dimensional neutral Sz=0 projection. In general K, the coefficient scales as K^-3.

The physical Wen projector remains supplied at this endpoint even when g→0; it explicitly selects the doublet. This does not derive it from the bare atom. The endpoint is a controlled dimensionless strong-geometry comparator, not fixed-g physical matter.

## 2. Two moving matter cells with exact electric Gauss reaction

Use the above full exterior H4 on each of two distinct active-site matter cells (equivalent independent local Wen neighborhoods, not overlapping plaquettes). Couple their exterior modes by real single-fermion hopping -t sum_j(c_Lj† U^{q_j} c_Rj + h.c.) through one integer compact U(1) link, and add electric energy kappa E². Choose isolated boundary conditions and Gauss constraints E=Q_L=-Q_R; each matter transfer changes its local electric register by the exact charge. The resulting physical-sector Hamiltonian has the simple explicit representation

 H_mob = H4,L + H4,R - t V_LR + kappa Q_L²,

where V_LR includes all genuine fermionic CAR signs. The electric state has not been treated as a fixed background: it is coherently determined by local matter occupations in the Gauss sector. There are 5026 basis states in total Q=0, Sz=0. No local neutrality projection is imposed. The equality of physical gauge and reduced matter evolution follows from the one-link isometry; there is no magnetic loop.

This is a controlled finite two-site slowly moving bath limit: if local normal hopping h is weak, use physical exterior hopping and electric penalty proportional to h⁴/K³ (with the supplied dimensionless coefficients). The leading scalar h² local correction is irrelevant, and mixing of the slow exterior terms with eliminated local excitations is higher order. At fixed exterior hopping independent of h, the same clean local effective operator is not justified as the complete fourth-order dynamical bath theory. This model does not include the opposite Wilson wall or its gapless dispersion, so there is no new no-doubling or chiral continuum theorem.

Initialize the left in the normalized four-particle component of its local neutral conversion from vacuum at the time of its best transfer, and the right as vacuum. E=0 initially. Time units are the strongest local vacuum H4 matrix element, .0625 at endpoint K=1, multiplied by h⁴/K³ in physical units. The numerical controls are genuine many-body coherent dynamics under the complete operator. A crucial null is that local quartets can be independently created and annihilated even at t=0; the appearance of a right quartet simultaneously with an empty left does **not** establish transport. At t=0 that apparent transfer already reaches .6370404 in the 181-time scan. To distinguish actual dynamical influence, an additional controlled experiment prepares left vacuum rather than quartet, holding the right input fixed. Compute total variation distance between the complete right occupation distributions for the two initial left preparations. This is gauge invariant (occupation probabilities), zero for the uncoupled control, and a lower bound on distinguishability of the full right reduced state.

Electric fluctuation is likewise an actual dynamical diagnostic: in the 181-point scan at t=.2 local scale, raising kappa from zero to .1 local scale reduces max E² from 23.9285244 to .95645965. At t=1 the same change reduces max E² from 50.7435640 to 8.9264011. This shows genuine reciprocal suppression of charge motion by electric recovery energy, not merely a final-state charge selection. The finite-size experiment has no flux loops or photon, and does not establish ballistic composite propagation at arbitrary distances.

## 3. Exact leading direct neutral-composite transport through a strong electric link

For a distinct four-mode neutral quartet with component charges q1..q4, sum q_i=0, and no nonempty proper subset having zero sum, consider a configuration with the quartet on the left, empty target modes on the right, and zero flux. A pure intercell hopping path that transfers the whole quartet requires at least four elementary hops, and every proper intermediate subset changes electric flux. At strong electric penalty kappa the energy denominators to leading order are kappa times the squared partial transferred charges. No shorter path or lower-order folded neutral return can realize this particular occupation change. The four disjoint fermion hopping bilinears commute, so their chronological orders have the same overall CAR sign. The leading magnitude of direct quartet transport is

 |t_eff|=(t⁴/kappa³) C(q),
 C(q)=sum_(pi in S4) 1/[q_pi1²(q_pi1+q_pi2)²(q_pi1+q_pi2+q_pi3)²].

This is a transfer-channel hierarchy induced by the **electric recovery** term itself. It applies to the pure transfer vertex with dominant electric cost, ignoring finite local energy shifts at leading inverse kappa order. Local neutral conversion can also independently alter matter occupations without flux, so the expression is a coefficient of the direct four-hop transport channel, not the complete effective amplitude between endpoint configurations in H_mob.

For the two neutral quartets found previously in the microscopic five-charge atom:

 (-9,-5,+7,+7): C=3242/1620675=.00200040106745646;
 (-5,-1,-1,+7): C=1966/11025=.178321995464853.

Thus the second direct neutral transport coefficient is approximately 89 times larger for identical elementary hopping and electric penalty. The constants come from the exact 24 electric-flux histories with labeled spinful modes, even for repeated charges. Ordinary gauge conservation alone would not predict this hierarchy; the energy incurred in intermediate information/charge recovery states fixes the denominators. This connects the user's forces-as-error-correction idea to a testable model distinction rather than identifying all physical forces with recovery. In particular the result neither selects the physical coupling constant nor predicts particle masses.

## 4. Verification scope

Primary context: https://arxiv.org/abs/1105.0675 (complete SW), https://arxiv.org/abs/1905.00652 (open-chain Gauss elimination), https://arxiv.org/abs/2206.00685 (gauge Hilbert redundancies), https://arxiv.org/abs/2505.20436 (mirror constraints). The prior local complete fourth-order resonance and physical Wen projector are the project baseline; the new operator over all charged exterior sectors and moving two-cell comparator are genuinely additional. Replay uses OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python chiral.py. Exact rational electric path constants, full 1024 exterior operator, 5026-state two-cell charge/spin sector; all required microscopic charge conservation, CAR, spin symmetry, normalization and uncoupled signal-null checks. No inference of an interacting three-dimensional chiral gauge continuum, symmetric mirror gap, gravitational response or experimentally validated TOE is made.

### Final controlled propagation comparison

Six paired initial-state controls (121 sampled times each) independently isolate actual influence on the right exterior; the 15 unpaired runs use 181 sampled times each. Max right occupation total-variation distances between left quartet preparation and left vacuum preparation are:

 t/scale=0, kappa/scale=0: 1.05e-13;
 t/scale=0, kappa/scale=.1: 4.64e-15;
 t/scale=.2, kappa/scale=0: .37194523;
 t/scale=.2, kappa/scale=.1: .25812439;
 t/scale=1, kappa/scale=0: .38304245;
 t/scale=1, kappa/scale=.1: .42328533.

Thus independent local conversion is operationally separated from **actual reciprocal intercell information influence**. The electric penalty can either reduce or enhance this finite-time readout depending on hopping strength; it is not a universal monotonic information suppression theorem (electric field excitation itself is strongly suppressed in the tested cases). The 1024-state full local H4 has 2048 stored nonzero entries. Both constituent simulations ran successfully; the combined replay script includes precisely their parameter lists and the independently evaluated rational path coefficients.
