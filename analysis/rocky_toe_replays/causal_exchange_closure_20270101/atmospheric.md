# Relative non-Abelian family holonomy removes the deterministic atmospheric obstruction

## Context and boundary

Builds on [heightbranches in the latest exchange packet](https://github.com/wilcompute/W33-Theory/commit/ddf8eb6c157422076b45892ee7989ba4b4655255), where the six chirp vacuum rays are selected by an exact three-record local parent and sparse coordinate-ray defects can arise conditionally. That pass enforced symmetric up and Majorana couplings and found three broad nine-target quark successes at fixed amplitude q=1/16 and height ratio r=1/8. Of 2,566,485 deterministic lepton extensions, none simultaneously hit seven magnitude targets; atmospheric mixing was the overwhelmingly dominant remaining discrepancy. The parallel [Pass13178](https://github.com/wilcompute/W33-Theory/blob/f13bab323cb67837d4b35fe52eea438ebd6794a3/analysis/PASS13178_WALK.md) reports a plausible Gaussian order-one flavor cloud at q=1/16; its model and coefficients differ from our deterministic target tests. E6 spare-set twisting is established ([Bando and Kugo](https://arxiv.org/abs/hep-ph/9902204)). Non-Abelian holonomy of degenerate eigenspaces is established ([Wilczek and Zee](https://doi.org/10.1103/PhysRevLett.52.2111), [discrete Wilson loop control](https://arxiv.org/abs/1012.5384)). The present new construction computes it on the **actual heavy-pairing nullspaces** and tests a physically relative neutrino route.

## Exact geometric connection on the E6 spare pool

Three families supply six candidate light 5bar slots. For the nine allowed height vectors (six ground chirps, three sparse defects), use the previous geometric determinant overlap tensors X(h)=Y(h).*A, W(h)=Y(h).*B. With D=diag(1/256,1/16,1), the supplied heavy table is

    H(a,b)=[ X(h_a) D, (1/8) W(h_b) D ].

Its 3D light subspace is the nullspace in the common six-mode pool. Generate all 9×9 heavy configurations; orthonormal frame Q_ab has H Q=0 and Q†Q=I within 1e-12. Connect two different light subspaces i,j using the unitary polar part of their actual overlap, U_ji=polar(Q_j†Q_i). If Q_i→Q_i G_i, then U_ji→G_j† U_ji G_i. Around closed path L the Wilson product transforms by conjugation at the initial frame. No free Euler angles enter.

The two distinct heavy bases of the earlier surviving quark tuples are (8,0),(8,2); 0..5 denote chirps p=1,2 and k=0,1,2, 6..8 coordinate rays. For each base, test seven geometrically specified loop words: same-chirality cyclic k rotation, coordinate-defect e0,e1,e2 cycle, chirality triangle, two mixed squares, and two diagonal cycles. Their shortest overlap singular values lie at or above .066625, so none crosses a subspace cut locus. Replay tests inverse path and random independent unitary frame changes on all 14 loops; gauge and inversion residuals <4e-15. Mixed loop pairs do not commute: the largest Frobenius commutator norms for the two bases are 2.12118 and 2.48102. Hence these are genuine non-Abelian transports, not merely independent geometric phases.

### Six-mode physical geodesic control

For adjacent frame overlap SVD Q_j†Q_i=U diag(cos θ) V†, let principal aligned columns X=Q_i V, Y=Q_j U. In each nonzero principal angle plane define Z=(Y−cosθ X)/sinθ and anti-Hermitian generator

    G = sum_k θ_k ( Z_k X_k† − X_k Z_k† ).

The physical six-mode unitary exp(G) maps Q_i into Q_j and restricts to exactly U_ji. Its norm action ||G||=max θ is the finite geometric control cost (units of hbar), not the prior perturbative exchange count. Along segment P(s)=exp(sG) P_i exp(−sG), whose complement has supplied gap Δ, Hamiltonian H(s)=Δ(I−P(s))+ i G/T implements exact counterdiabatic transport over time T. Products return the code exactly, implementing the Wilson unitary. All 14 endpoint simulations passed norm errors <1e-8, including near-zero principal angles. This is an engineered local-in-time six-mode Hamiltonian, not a derivation of its couplings or exchange scheduling. A single geodesic step may mix all modes.

Without counterdiabatic control, the co-moving Hamiltonian has constant product T H_rot=ΔT(I−P_i)−iG, so the actual finite-time bare evolution is calculated exactly as exp(G) exp(−i[ΔT(I−P_i)−iG]). Over the 14 loops, worst leakage amplitude and effective unitary error decrease with ΔT:

|ΔT|worst leakage amplitude|worst effective error|
|---:|---:|---:|
|16|.31868|.29166|
|64|.05499|.07302|
|256|.01609|.01871|
|1024|.000423|.004650|

These are finite-gap numerical histories, not a uniform adiabatic theorem on a macroscopic lattice.

## The necessary physical caveat: common gauge transport cancels

A common unitary acting on both charged-lepton and neutrino eigenvectors leaves U_l† U_ν exactly unchanged. This no-go is checked in all 153 flavor batches. Any gauge-basis change or identical Wilson loop on an entire lepton doublet cannot solve atmospheric mixing. A **relative physical route** is required. In our old table convention, the lepton left field uses Q^T, so a light-ket Wilson matrix W_L acts in the dual lepton coefficient space as W_L*. The proposed relative neutrino coefficient is

    M_ν' = W_L* M_ν W_L†.

A complex symmetric Majorana matrix remains symmetric under this congruence, and all Takagi singular values are unchanged. Charged-lepton and quark terms remain at the same base height. Under independent base frame rotations Q→QG this prescription is exactly covariant, and test observables are basis invariant. One potential low-energy interpretation is to put the relative family holonomy into the flavor coefficient of the Higgs-contracted neutral Majorana Weinberg operator ([Weinberg 1979](https://doi.org/10.1103/PhysRevLett.43.1566)); since that coefficient acts only in family space, electroweak gauge invariance of the dimension-five operator need not be broken by a distinct neutrino coefficient. This is compatibility at the effective-operator level. It does not derive why the neutral channel actually follows that geometric path, nor claim that transporting one doublet component alone would be electroweak gauge invariant.

## Conditional deterministic escape from the atmospheric no-hit result

Recompute all three *previously passing* symmetric-up quark tables; confirm all nine quark magnitude targets still inside factor-three intervals. Do not optimize continuous coefficients. For each candidate, retain the same light frame and all deterministic 9² charged-lepton, 9² Dirac-neutrino and nine symmetric Majorana base heights; coherent rank-one coefficient lambda=0,1,9. For each such ensemble use 17 fixed path words: seven single loops, their inverses, two orders of composing the chirp cycle with the coordinate cycle, and identity. All route families were declared before scanning. Total 153 ensemble batches, 8,753,589 identifiable lepton+loop tuples (up to repeated observable tables when only the quark up ray changes). The target numbers and broad factor-three rule are inherited from earlier tests. No new experimental parameter estimation.

**387 tuples hit all seven lepton magnitude targets with all nine quark targets already preserved, including 103 with lambda=0.** Identity gives zero hits across all nine identity controls. This is the first simultaneous 16-of-16 discrete factor-three compatibility within this series of comparators. It is not a measured or blind-predicted spectrum: the path and height labels are supplied categorical alternatives, successes were located by a finite target comparison, intervals are very broad, physical dynamics selecting the successful route are open, and absolute masses and physical CP selection are not derived.

An illustrative post-census witness is base (8,0), quark labels [8,0,3,6,1], lepton labels (2,7), neutrino Dirac labels (4,6), Majorana label7, lambda9, mixed-square inverse [(8,0),(8,1),(6,1),(6,0)] closed back to base. Its lepton ratios are

|observable|value|prior target|
|---|---:|---:|
|e/tau|.000336331|.00028|
|mu/tau|.0233124|.0588|
|tau/b|1.15171|1.6|
|tan² solar|.620002|.4430|
|tan² atmospheric|1.32925|1.278|
|sin² theta13|.0239901|.022|
|neutrino squared-gap ratio|.0563478|.0296|

Without relative transport the *same* example has angular values (2.85606,.0636677,.150016); thus the atmospheric observable changes by a factor of about 20.88 while the masses do not move. The selected quark values remain u/t 1.53814e-5, c/t .00391959, d/b .000660267, s/b .00785105, b/t .0141477, Vus .151155, Vcb .108065, Vub .00137904, absJ 1.52324e-5. The very broad quark intervals are still the criterion, not a precise CKM fit. A base-unitary Fourier gauge change independently reproduces the three lepton angles to 2.3e-16. On the same mixed-square inverse route with finite bare adiabatic transport at ΔT=64, polar part of the projected amplitude gives angular values (.595994,1.29658,.027783) with worst-input survival .997634. At ΔT=1024 these are (.618449,1.32718,.0242126), survival .999999906. Polar rotation discards nonunitary attenuation; actual leakage was computed separately, and suppression here requires the supplied gap and dwell.

The new lead is to derive neutral-specific **relative non-Abelian transport** from the microscopic height/record interaction, not to insert a free rotation in a PMNS table. Common transport is provably useless. A gauge-compatible dynamical mechanism, excitation costs for coherent sparse defects, physical choice of loop, tighter out-of-sample constraints and full lepton-number/CP phenomenology remain open. The sparse defects still require a non-vacuum operation in the previous exact chirp selector.

Replay: `python atmospheric.py` (NumPy, SciPy); writes atmospheric.json. Full Linux run passed all assertions.
