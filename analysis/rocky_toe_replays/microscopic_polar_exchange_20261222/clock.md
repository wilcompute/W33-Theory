# Interacting E8 clock regions: reversible synchronization, local readout loss, and rate-branch ambiguity

2026-12-22. Based on the exact periodic four-root clock subspace of the E8 Grover exchange walker (prior recursive clock packet, 3456dd3912f88610cc2c92befc92108ac424c104). Search of repository for synchronization found earlier optical/relay clock and clock/geometry work, including `analysis/w33_clock_distribution.py` and `analysis/2026-12-09_toe_exchange_holonomy/README.md`; the present benchmark uses the distinct actual periodic E8 spectral subspace. Primary context: [Castro-Ruiz, Giacomini, Brukner, entanglement of quantum clocks through gravity](https://arxiv.org/abs/1507.01955), [switching relational clocks](https://iopscience.iop.org/article/10.1088/1367-2630/abd1ac), [Bennett on reversible computation](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html). Coupled-clock entanglement and reversible garbage are established concepts; the new model-specific results concern exact readout capacity, branch dependence and a particular synchronization Hamiltonian on the already certified E8 clock sector. None derives gravity.

## 1. Covariant reversible clock alignment requires offset memory

In the periodic clock sector select the four root eigenphases and let |t> = U^t|0>, t∈Z_4, be the exactly orthonormal clock states. Generalize to a d-cycle. A desired synchronization preserves clock A's information and aligns B: |a,b>→|a,a>. This is rank-decreasing, not a reversible operation on the two clocks alone. For fixed a, the d distinct original offsets b are orthogonal and must remain orthogonal in any successful unitary output. With an initialized memory of dimension m, the successful target subspace |a,a>⊗M has rank m. Consequently the **mean success probability is at most min(1,m/d)** for a uniformly unknown offset at fixed a, by summing the projection probabilities over the d orthogonal evolved inputs. Exact synchronization needs m≥d. In particular without any new memory, it can synchronize at most one-quarter of uniformly unknown four-clock offsets on average if the reading a is preserved.

A dimension-d receipt suffices. On the entire three-register space define
s = r+b−a mod d,
S:(a,b,r)→(a,b−s,s).
The inverse recovers r=a−(b−s) from the output second coordinate and b=(b−s)+s. On the initialized r=0 subspace, |a,b,0>→|a,a,b−a>. The map is common-shift covariant: simultaneous increment of a,b increments both output clocks and leaves the stored offset unchanged. Thus it does not require a fixed phase origin. All 4,832 complete-domain permutation identities and common-shift checks for d=2,3,4,5,8,16 passed. It is a supplied reversible gate on the subspace, not a derivation from a native E8 scatter route.

For d=4 and uniformly sampled classical offsets, the receipt contains exactly two bits. If reused with an isothermal degenerate-memory reset at temperature T and no usable side information, Landauer heat floor is k_B T ln4; no universal energy cost for reversible alignment itself is inferred. This distinguishes synchronization and memory erasure. S brings offsets together while keeping their information elsewhere instead of destroying it. Closed unitary alignment of arbitrary unknown readings without such a receipt is impossible.

## 2. Integer relative rates: globally four readings, locally only three

Choose source B in its four phase eigenstates labelled r∈Z_4, with U_B|r>=i^r|r>, and receiver A initialized in |0>. Use the controlled rate update
C = ∑_r U_A^r ⊗ |r><r|_B,
with the simultaneous native U_B on the source. This is a supplied diagonal reciprocal-register model, not a Lorentz dilation. If the source is superposed over rates R with all stated probabilities strictly positive, at tick n the reduced receiver is a mixture with support nR mod4 in its exact time basis. Two local readings are perfectly distinguishable iff the support sets are disjoint. The full joint autocorrelation at elapsed k is ∑_{r:kr=0 mod4}p_r because source phase i^{kr}=1 on those terms. Hence joint capacity=min_{r∈R} 4/gcd(r,4) (gcd(0,4)=4). Exact finite enumeration of all 15 nonempty rate subsets confirms:

- R containing 0: local/global capacity1.
- R containing 2 but not 0: local/global capacity2.
- R={1} or {3}: both4.
- **R={1,3}: local capacity3, joint capacity4.** At n=1 and n=3 the receiver support is {1,3}; with equal source weights the two receiver states are identical. The global histories are still orthogonal.

This is an operational difference between one accessible local clock and a complete joint phase reference. Coherent rate uncertainty can reduce perfect local clock readability even with ideal unitary evolution and no uncontrolled noise. The rate-3 branch is a backward single shift modulo four, not physical negative proper time.

## 3. Continuous supplied coupling: zero mean interaction energy can still destroy coherence

Choose centered receiver phase generator Q_A=j−3/2 on j=0,1,2,3; source generator Q_B with two populated eigenvalues ±1 (e.g. twice its centered j on middle two states). Use time-independent H=H_A+H_B+g Q_A Q_B, with H_A=(π/2)Q_A and H_B any diagonal source generator whose isolated tick gives U_B up to global phase. All generators commute. Source equally superposed over ±1, receiver uniform in its phase eigenbasis. The two conditional clock rates are π/2±g per tick. Define overlap function
F(x)=| (1/4)∑_{j=0}^3 e^{ijx} |²=[sin(2x)/(4 sin(x/2))]², with continuous limits at zeros of denominator.
After n ticks the exact receiver reduced purity and ideal nominal reading fidelity are
P(n)=(1+F(2ng))/2,  Fidelity(n)=F(ng).
The joint clock-source entanglement eigenvalues are (1±sqrt(F(2ng)))/2, and the entanglement entropy follows from them. For small |ng|, F(x)=1−(5/4)x²+O(x⁴); hence purity=1−(5/2)n²g²+O(n⁴g⁴). The mean interaction energy is identically zero under the supplied initial state and conserved Qs, but its RMS is |g|sqrt(5)/2. Mean energy alone fails to quantify coupling-induced loss of clock readability.

At g=.1 (dimensionless), n=4 purity .70589546 and nominal fidelity .81486927; n=8 purity .50020693 and fidelity .41179092, entanglement .99970144 bits. Noninteger conditional rates usually destroy even the first perfectly orthogonal local tick: overlap of a uniform d=4 phase clock after one shift ω with its input vanishes only when e^{iω} is a nontrivial fourth root. A mixture with any other occupied rate cannot be orthogonal to its initial receiver state. This is a benchmark of a supplied discrete operational clock readout, not a prohibition on relativistic time dilation or other clock preparations. On the full coupled system all evolution is reversible; readout loss comes from the restricted receiver marginal.

**Exact branch obstruction for true fractional rates.** With N=j, H_0=(π/2)N and H_1=(π/2+2π)N generate the identical integer-tick U (using a consistent sign convention). Their integer histories are identical. For a proposed fractional lapse factor 1+δ, the two dilation unitaries differ by exp(−2πiδN). At δ=1/4, their output states on the uniform phase clock are exactly orthogonal because their overlap is the four-root sum, zero. They may be distinguishable even when the original unitary, geometry and every integer-tick clock observable agree. Selecting a branch is additional physical structure; the native exchange update alone cannot define fractional proper-time coupling if the coupling is specified as rescaling a logarithm. This gives a direct conditional-clock extension of the familiar logarithm ambiguity and does not rule out a branch-selecting microscopic Hamiltonian or a genuinely discrete interaction.

## 4. Exact reference-invariant synchronization Hamiltonian: strong locking slows correlated motion and cannot shift directionally

On two four-cycle clocks choose the supplied local hopping and alignment interaction
H = −J(U_A+U_A†+U_B+U_B†) − K∑_t|t,t><t,t|, K,J>0.
It commutes with common shift U_AU_B and with reflection (t_A,t_B)→(−t_A,−t_B). In the total common momentum p=0,π/2,π,3π/2 sectors, a relative coordinate r=t_B−t_A gives a 4-cycle kinetic matrix with Fourier eigenvalues d_l=−2J(cos l+cos(p−l)), l=0,π/2,π,3π/2, plus −K times the rank-one r=0 projector. The lowest bound energy E_p lies below min d_l and solves exactly
1=(K/4)∑_l(d_l−E_p)^−1.
Let a_l=(d_l−E_p)^−1. Its synchronization probability is (∑a_l)²/(4∑a_l²). Special sectors:
- p=π: E_π=−K and perfect alignment.
- p=±π/2: E=(-K−sqrt(K²+16J²))/2.
- p=0: E³+K E²−16J²E−8KJ²=0, lowest root.
Large K gives energies −K−8J²/K (p=0), −K−4J²/K (p=±π/2), −K (p=π), up to higher even perturbative orders. Ground state relative-match tends to 1, but dressed synchronized band's width ~8J²/K tends to zero. Strong locking is not fast clock propagation. Numerical replay at J=1, K=32: relative-match .9921898323 at p0; width .2499849787, width*K≈7.999519317. At K=128: relative-match .9995117193; width .0624999851.

Moreover choose the dressed localized synchronized states |t~> as common Fourier transforms of the four lowest eigenstates. Reflection gives E_{π/2}=E_{3π/2}. Their adjacent transfer amplitude under this same supplied H is
<t~+1|e^(−iHT)|t~>=(e^(−iE_0T)−e^(−iE_πT))/4.
It has magnitude≤1/2, so **the maximum possible adjacent transfer probability is 1/4**, saturated at a suitable T. Strong relative alignment together with translation/reflection symmetry does not generate a directional periodic shift of the common clock, even in the isolated dressed band. An orientation-sensitive primitive, explicit shift, or other interactions are required. A stationary common-momentum eigenstate is synchronized relationally but supplies no progressing common-time label; choosing a packet superposes its different momenta and exposes the bandwidth limitation. This is an exact restriction of this ring synchronization mechanism, not a no-go for all clock models.

## 5. Scope and replay

Run `node dec22x_clock.js`. All 15 rate-subset capacities, 4,832 permutation/inverse checks and 4,832 common-shift covariance checks are exact integer identities. The interaction/dephasing and relative-binding spectra use explicit closed formulas, checked numerically over supplied parameter ranges; root residual and adjacent-transfer bound checked. No full repository CI/hardware, no proof interactions arise from actual E8 microscopic local exchange, no derivation of gravitational coupling, Lorentz dilation, or a physical TOE. The result connects the existing exact clock memory, synchronization receipts, conditional phase shifts and strong-lock kinetic suppression, but labels each modeling input.

### Additional branch-energy check on the reversible alignment gate

Common-tick covariance has a sharper limit when one wants actual energy conservation. In the Fourier basis of the three modular clock/receipt registers, the above linear permutation S sends indices (p,q,h)→(p+h,q−h,q) mod d, since the inverse coordinate map is (A,B,R)→(A,B+R,A−B). Thus p+q is preserved modulo d, but the ordinary integer sum need not be preserved. Assign the clock Hamiltonian branch H=(2π/d)N to each A and B (degenerate receipt, no energy assigned to it). For d=4, exact count of all 64 phase-index inputs yields 44 unchanged clock-energy transitions, 10 increases by 2π, and 10 decreases by 2π. For the two clocks initially in p=q=0 energy eigenstates and the receipt initialized to |r=0> time state (uniform Fourier amplitudes), the output clock-energy increase is 0 with probability 1/4 and 2π with probability 3/4, mean 3π/2. Thus the covariant unitary is not energy-conserving for this chosen additive branch even though it commutes with the common integer tick. A physically energy-conserving implementation on arbitrary input states would need an additional work/energy account or a different interaction. Aligning actual time-basis inputs has uniform phase populations and does not by itself carry this mean increase. The discrete covariance and branch-energy histogram are checked exactly in the extended JS replay. This is not absolute thermodynamic work assigned to an E8 physical device; it is conditional on a selected Hamiltonian branch.
