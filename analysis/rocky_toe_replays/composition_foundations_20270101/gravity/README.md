# From local direction records to curved frame transport: exact chronological Bianchi identities and an operational curvature comparator

**Scope.** We investigate a different problem from fitting an ADM Hamiltonian: what local rule transports neighboring directional records consistently, and what observable can distinguish geometric curvature from an arbitrary Berry phase? The coframe records, commuting neighbor-address shifts, and tangent metric signature are supplied. This is a finite nonlinear connection reconstruction, not autonomous geometry selection or a derivation of Einstein evolution. The torsion equation itself is established discrete-gravity mathematics; the results here are the local solvability certificate, chronological consequences, explicit phase versus fidelity distinction, and detailed tests in the exchange framework.

Replay: `OPENBLAS_NUM_THREADS=1 python cartans.py` and `OPENBLAS_NUM_THREADS=1 python lorentz.py` (NumPy/SciPy, no external data). Each generates the correspondingly named JSON in its own directory.

## 1. Why a pointwise metric-to-Berry-frame map cannot be the physical gravitational connection

The prior causal holonomy packet (Life 0.195, `causal_holonomy_20270101/bridge`) established that real and complex edge controls generate independent Hodge-band rotations on the tetrahedron and the toroidal pair. The parallel record-space packet ff584329c7 derived a rank-nine cone parametrization and compared heat coefficients to scalar curvature. The new parallel six-clock packet d8c844edaa gives five preferred Lorentzian Hodge complex structures; moving-blank packet 02f92615cf finds two very different transport laws and stresses that ordering information cannot be freely discarded.

Suppose one identifies the physical local connection with a Kato/Berry connection pulled back from a pointwise map P(g(x)) into a band-projector space. Its curvature is

```
F_ij = P[partial_i P, partial_j P]P
     = P[P_,a,P_,b]P (partial_i g_a)(partial_j g_b).
```

It is quadratic in first derivatives of the metric variables. It cannot equal the Levi-Civita curvature for arbitrary spatial fields: the latter depends also on second derivatives and need not vanish when the metric gradient vanishes at a point. More sharply, consider a conformal coframe e_i(x)=exp(f(x_1)) delta_i. Every pointwise map depending only on the local coframe or metric is constant along x_2,x_3, hence its F_23 vanishes. The actual orthonormal-frame Levi-Civita connection in real 3D is

```
omega_i^a_b = delta_i^a f_b - delta_ib f^a,
F_12 = f''(E_21-E_12),
F_23 = (f')^2 (E_32-E_23),
F_31 = -f''(E_31-E_13),
R = exp(-2f)[-4 f'' - 2(f')^2].
```

(The positive orientation basis has E_ab = matrix unit.) The finite local torsion reconstruction below reproduces the missing curvature. At f=.17 sin(x) and x=.23, h=.025, the computed |F_23| entry is .02734475, versus exactly zero for any such pointwise pullback. This no-go does not apply to nonlocal or derivative-dependent projector transport, or to an independent dynamically generated frame. It shows why neighboring directional records, not just each cell's cone/metric, must enter.

## 2. A local nonlinear transport rule from two-history comparison

Let E(x) be a nonsingular matrix with columns e_i(x), representing direction/displacement records in each tangent frame. Let t_i=he_i. The Lorentz metric in 4D is eta=diag(-1,1,1,1), or the Euclidean metric in spatial 3D. Seek U_i(x) in SO(3) or SO^+(1,3), mapping the neighbor frame at x+h i to the frame at x. Impose exact equality of translated two-step paths:

```
t_i(x)+U_i(x)t_j(x+h i) = t_j(x)+U_j(x)t_i(x+h j).
```

This is the finite zero-torsion equation of Chamseddine–Mukhanov, [Discrete Gravity, arXiv:2109.03752](https://arxiv.org/abs/2109.03752), equations (23), (27). We use it as a supplied operational comparison principle, not as a claimed new lattice geometry. Unlike preselecting every rotation or holonomy, it determines outgoing rotations from a cell's coframe and its forward neighbor coframes. No global solve is required.

In d dimensions there are d^2(d−1)/2 independent rotation parameters and exactly as many antisymmetric pair-displacement components. At equal coframes and identity rotations, the derivative is

```
B(E) : (Omega_i) -> Omega_i e_j - Omega_j e_i.
```

This is invertible for any nonsingular E and any nondegenerate signature. If it vanishes, the tensor T_ijk=<e_k,Omega_i e_j>_eta is symmetric in i,j and antisymmetric in j,k. Following the two transpositions around all slots gives T=-T, hence T=0 and Omega=0. The dimension equality proves surjectivity. Changing coordinate indices from E to standard basis gives determinant

```
det B(E) = det B(I) (det E)^[d(d−1)/2].
```

Indeed the covector index transform of the input has determinant power d(d−1)/2, and the alternating pair transform of the output has determinant power d(d−1); their difference gives the exponent. In our conventions det B(I)=-2 in 3D and 16 in 4D. Replayed on 97 random nonsingular 3D and 48 nonsingular 4D coframes. Therefore the implicit-function theorem furnishes a unique smooth solution near identity for sufficiently close neighbor records. This is local uniqueness, not a global solution for arbitrary strongly differing frames or a global logarithm.

### Explicit 3D convergence ball, not merely an implicit-function assertion

In Euclidean 3D write Omega_i=[v_i]_cross and use the vector norm on all three v_i. For E with singular-value bounds M=||E||, m=sigma_min(E), let c=M/m^2. Taking the standard coordinate basis in the linear system shows ||B(E)^-1||<=c: the v-index transformation uses ||E||, and the pair-output transformation uses ||wedge^2 E^-1||<=m^-2; at E=I the least singular value is 1.

Let delta=max_i||E(x+h i)-E(x)|| in operator norm, and F(v) be the unscaled torsion residual. Then ||F(0)||<=2 sqrt(3) delta. On ||v||<=r, the elementary rotation derivative formula

```
d exp(K(v))[K(u)] = integral_0^1 exp((1-s)K(v)) K(u) exp(s K(v)) ds
```

gives norm at most ||u|| and difference from K(u) at most ||u|| ||v||. Thus ||DF(v)-B(E)||<=2(Mr+delta), using sum over the three pairs and (a+b)^2<=2(a^2+b^2). Set r=4 sqrt(3)c delta and require

```
delta <= [4 c (1+4 sqrt(3) M c)]^-1.
```

Then Phi(v)=v-B(E)^-1 F(v) maps the closed ball into itself and is a contraction of Lipschitz constant at most 1/2. Banach's theorem proves exact existence, uniqueness in this ball, and convergence of the fixed inverse feedback correction. At 70% of that sufficient bound, 64 random nonsingular coframes with distinct random neighbor perturbations converge to residual <=2.23e-16; all iterates remain inside the certified ball.

A local positive penalty E_tor=||F||²/2 has at an equal orthonormal coframe the exact Hessian I+|I_3><I_3|, where |I_3> is the vector of its nine entries: eight eigenvalues 1 and one 4. The positive restoring force therefore really corrects connection errors in this chart, not a mere fitted constraint. **But** minimizing over all links yields zero energy for every sufficiently smooth coframe: all local torsion constraints can be solved independently. Torsion recovery alone does not produce an elastic or gravitational action for the coframe itself.

## 3. Exact finite first and second Bianchi identities from chronological exchange words

For an ordered plaquette, define

```
P_ij = U_i(x) U_j(x+h i),
W_ij = P_ij P_ji^-1,
A_ij,k = (P_ij-P_ji)t_k(x+h i+h j).
```

Under exact torsion comparison, two three-step words differing by the last two directions have **identical transported displacement**, independent of the first-link orientation. Two words differing by their first two directions have translational difference exactly A_ij,k. Walk the six permutation words of a cube cyclically:

```
ijk -> jik -> jki -> kji -> kij -> ikj -> ijk.
```

The three alternating last-two differences vanish; the other three first-two differences telescope. Hence for each distinct triple, without small-curvature or commutation assumption,

```
A_ij,k + A_jk,i + A_ki,j = 0 .       (finite first Bianchi)
```

This is a soldering identity on actual compared histories. Each A is generically nonzero; treating all count-equivalent paths as *identical transported displacement* would require every individual A=0. That is stronger than Bianchi. For arbitrary directions in continuum this would eliminate generic curvature: R(u,v)w=0 for all w independently extending u,v implies R(u,v)=0. On a particular fixed coordinate basis only a subset is required, so do not claim every such finite path equality implies flatness.

A second identity needs no torsion assumption. Along the same hexagon let P_word be the full three-link rotation transporter. The matrices P_word P_next^-1 are the oriented face holonomies conjugated to the common base by the shared prefix. Their ordered product telescopes exactly to I, the group-valued finite rotational Bianchi identity (see established lattice work [Exact Bianchi identities in Regge gravity, arXiv:gr-qc/0107031](https://arxiv.org/abs/gr-qc/0107031)).

These two identities expose two different roles for chronology: loop products keep orientation; translated paths keep direction records. A closed address alone does not certify either. Nonzero A for individual histories is compatible with all local consistency equations.

The near-identity branch gives U_i=I+h omega_i+O(h²) with smooth expansion. The leading zero-torsion equation fixes the ordinary torsion-free metric-compatible connection. For smooth coframes the plaquette expansion then gives W_ij=I+h² F_ij+O(h³); at leading order the smooth O(h²) correction on opposite edges cancels, leaving F_ij=partial_i omega_j-partial_j omega_i+[omega_i,omega_j]. Accordingly A/h³ tends to F_ij e_k; the finite first identity gives the classical algebraic Bianchi relation.

## 4. The actual numbers and the six-clock signature

The 3D tests use one-axis conformal, multi-axis conformal and nonorthogonal sheared profiles at 3 points and 4 resolutions (36 independent local cubes). All 36 are genuinely nonlinear solves. Max unscaled pair torsion residual 7.63e-16, finite first Bianchi 7.66e-17, second Bianchi 2.89e-15, exact word-difference identity 1.17e-16; direct smooth frame-rotation covariance residual 5.56e-16.

| h | max connection error | max curvature error | max scalar error | max individual path discrepancy |
|---|---:|---:|---:|---:|
| .2 | .0192512 | .0802289 | .479094 | .00118291 |
| .1 | .00991078 | .0413589 | .243454 | .000140832 |
| .05 | .00501924 | .0209190 | .122439 | .000018169 |
| .025 | .00252464 | .0105104 | .0613646 | .00000230349 |

For 4D, the same tensor argument is valid in Lorentzian signature and there are precisely 24 equations for 24 unknowns. The script separately solves conformal and sheared Lorentz coframes at two points and four resolutions, checking **all four coordinate triples** (64 first and second cube identities). SO^+(1,3) metric-compatibility residual <=4.45e-16, torsion <=4.45e-16, first Bianchi <=1.49e-16, second <=1.56e-15.

| h | max curvature error | max scalar error | max path discrepancy |
|---|---:|---:|---:|
| .2 | .0488584 | .288395 | .000886028 |
| .1 | .0233787 | .143605 | .000114137 |
| .05 | .0114101 | .0715119 | .0000144016 |
| .025 | .00563333 | .0356652 | .00000180609 |

Crucially these are not just independent abstract six-clock rotations. For the supplied Lorentz coframe, order the six oriented area coordinates (01,02,03,23,31,12). There is a symmetric area pairing Q=[[0,I],[I,0]] of signature (3,3), and the metric-derived Hodge J=Q diag(-I,I), so J²=-I. The exact induced six-dimensional action A(U) has entries U_ai U_bj−U_aj U_bi. Since det U=1 and U preserves eta, A(U)^T Q A(U)=Q and A(U)J=JA(U). Checked on every local 4D link, max residuals 6.67e-16 and 4.45e-16. These are genuine transported areas of the Lorentzian frame. The parallel d8c844ed six-clock construction gave the same form signature and five possible Lorentzian Hodge structures by choosing a blank. We now have a conditional bridge to curved neighboring frame transport: an oriented frame/coframe with a chosen time metric whose areas obey exactly this duality. A dynamic choice of blank, physical unit of time, and equality of the distinct cone calibrations remain open. Real Lorentz boosts act noncompactly; a six-amplitude positive-Hilbert-space unitary cannot directly realize arbitrary such boosts without carriers, conditioning or additional degrees of freedom.

## 5. Signed curvature is measurable by coherent correction, but not by return probability alone

For spatial 3D let b^i=E^-T unit_i be reciprocal tangent vectors, n_ij=b^i×b^j. Use actual spin lifts of U_i, then form the spinor plaquette S_ij (SU(2)). In a small chart S=cos(theta/2)I−i sin(theta/2) n_hat·sigma. For the probe whose Bloch vector is m=n_ij/||n_ij||, a_ij=<m|S_ij|m>.

Define the finite curvature by F_h=(W-W^T)/(2h²), its vector f_h=vee(F_h), and scalar R_h=2 sum_i<j b^i·F_h,ij b^j (using cyclic pairs gives the same value). Then exactly,

```
R_h = (4/h²) sum_ij ||n_ij|| Re(a_ij) Im(a_ij).
```

Proof: f_h=sin(theta)n_hat/h², b^i·[f_h]_cross b^j=−f_h·n_ij; and Re(a)Im(a)=−cos(theta/2)sin(theta/2)n_hat·m. This equality is insensitive to the common SU(2) lift sign because it is a product of real and imaginary parts. It needs an oriented tangent-frame probe and a coherent identity reference (e.g. interferometer comparison), not an external curvature target. It returns the *signed* scalar from an actual round-trip exchange amplitude, not from a scalar fitted to a predetermined metric response. Finite exact agreement on all 36 cube tests is <=6.44e-15.

By contrast, average spinor gate fidelity against identity is (|tr S|²+2)/6; its loss is (2/3)sin²(theta/2). It is exactly unchanged under reversal of the loop. As h→0, loss/h⁴→||vee F||²/6. The independent refined tests have this scaling, whereas the phase product is quadratic only in the step length and is linear in the signed curvature at leading order. Thus an orientation-blind recovery success functional (e.g. probability of correct transported frame) leads to a curvature-square diagnostic, not by itself Einstein's signed scalar. One can define a linear curvature observable by preserving phase, but it takes a separate principle to make it the law of action with ADM time dynamics, coupling and volume. This sharply distinguishes deriving curvature from exchange, deriving gravitational energy, and deriving evolution.

## 6. Reciprocal spinor propagation: a no-go for scalar density alone and an exact local repair

The established unsymmetrized discrete Dirac construction in Chamseddine–Mukhanov requires a scalar measure matching the inverse-coframe operators on each link (eq.45). For generic torsion-free curved coframes, that stronger edgewise condition cannot hold: a positive scalar only changes lengths, not directions. On the one-axis conformal profile with f' nonzero, the y-directed reciprocal vector transports to b^y−h f' b^x+O(h²), despite e(x+h y)=e(x). Therefore no scalar endpoint density weights can make its transformed direction equal b^y for all sufficiently small h. In the finite test above at x=.23, h=.025, the normalized vector misalignment is .00413406. On finite n=5 and n=7 sheared 3D tori, maximum misalignments .251099 and .179735. This is a failure of that specific per-edge matching prescription, not the impossibility of a Hermitian spinor Hamiltonian.

Let B_i(x)=sigma·b^i(x), central covariant difference D_i=(S_i T_i−S_i(x−hi)^†T_i^-1)/(2h), and mu=det E>0 for the chosen orientation. In ordinary discrete L² of rescaled spinor chi=sqrt(mu) psi, choose

```
H_chi = −(i/2) sum_i (B_i D_i + D_i B_i).
```

Equivalently the forward edge hopping is −i [B_i(x)S_i(x)+S_i(x)B_i(x+hi)]/(4h) and the reverse hopping its adjoint. This is strictly local, exactly Hermitian and exactly covariant under local spin frame conjugation. Because continuum torsion-free connection obeys sum_i (partial_i B_i + [Omega_i,B_i]) = −sum_i B_i partial_i log mu, the smooth limit is precisely mu^1/2 times the curved Dirac operator on psi times mu^-1/2. Thus no invalid edgewise measure matching is needed. At finite size 250 and 686 spin states, Hermiticity residual exactly zero and smooth gauge conjugation residual <=4.45e-16. The actual spinor-action convergence errors under h=.2,.1,.05,.025 are .010703,.002689,.001032,.000488. No removal of lattice Dirac doubling or interacting fermionic continuum is claimed here. The local principal frame is the same coframe from the torsion comparison; independently supplying a gauge transporter is no longer needed in this comparator.

## 7. What still fails to give full gravity

The finite Bianchi identities are exact **kinematic** identities, not a Hamiltonian constraint algebra. The naive pointwise Ricci contraction of F_h can be nonsymmetric at finite resolution despite both Bianchi identities: the largest antisymmetry in 3D at h=.2 is .01249, decreasing to .001470 at h=.025. Shifted, frame-transported expressions cannot all be replaced by their coincident-point continuum contractions. A finite gravitational Hilbert action or equivalent dynamics with exact refoliation constraints has not been obtained. This is consistent with established restrictions on discrete diffeomorphism in curved Regge calculus ([Bahr–Dittrich, arXiv:0905.1670](https://arxiv.org/abs/0905.1670)); exact uncontracted Bianchi is much weaker than nonlinear first-class closure.

The proposed local torsion restoring energy only selects the connection, not the metric; a separate microscopic law would have to select both coframe dynamics and an oriented phase response with the correct sign and normalization. Nonetheless the missing bridge is now concrete: a phase-sensitive local chronological comparison supplies signed curvature, whereas simple error-count suppression cannot distinguish it. The exact consistency condition is not equality of every path, but cancellation of the corresponding ordered discrepancy around a cube. The coframe selection and reciprocal action are the next targets, along with a mathematically defined exact finite analogue of the *contracted* constraints.

Primary context beyond the references above: [Poincare Invariance in Discrete Gravity, arXiv:2409.07536](https://arxiv.org/abs/2409.07536), and [Improved and Perfect Actions in Discrete Gravity, arXiv:0907.4323](https://arxiv.org/abs/0907.4323). We reviewed the relevant recent parallel reports ff584329c7, d8c844edaa and 02f92615cf for context, and the prior bridge results, but do not claim to have rerun their code.
