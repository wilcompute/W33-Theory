# Minimal hidden-clock capacity and a falsifiable temporal-memory witness
## Scope and research lineage
The prior integer-time locality packet `analysis/rocky_toe_replays/nonlinear_clock_and_covariant_matter_20270102/outside/README.md` proved that the native gapped Dirac walk has no exact finite-range static logarithm or same-two-channel fractional tick, and constructed a q-phase cyclic dilation. We now prove a **sharp lower bound on the added channel density**, even with an arbitrarily inhomogeneous microscopic substep, local distributed encoding, and only an initialized code return rather than a global qth-root requirement. We also derive a finite-ring locality/storage tradeoff and a multi-time operational signature of the actual clock, including a control distinguishing memory from quantum coherence.

Repository searches at 5b611a46 covered `cyclic clock fractional local root`, `Eisenstein clock Laurent polynomial`, `clock root hidden memory`, `temporal self entanglement process tensor`, and `fractional tick`. Related earlier work includes the reciprocal-record counter construction (`analysis/rocky_toe_replays/reciprocal_records_autonomous_exchange_20261229/clock.md`), phase-branch records and energy underdetermination (`analysis/rocky_toe_replays/relational_exchange_foundations_20261229/phase_branch_records.md`), and native temporal process witnesses (`analysis/TOE_20261215_TEMPORAL_NATIVE_PROCESS.md`, `analysis/toe_20261104_three_time_qutrit_process_tensor_witness.py`). The new result is not merely another example of a memory-bearing process or another all-branch logarithm obstruction.

Primary context: Gross, Nesme, Vogts and Werner's [index theorem](https://arxiv.org/abs/0910.3675) describes net quantum information flow, while the Dirac walk here has determinant winding zero. Arrighi, Facchini and Forets' [discrete Lorentz covariance paper](https://arxiv.org/abs/1404.4499) introduces a clock quantum walk with internal-state enlargement; our theorem concerns a different, exact local code-return root and its necessary channel density. Zimborás, Farrelly, Farkas and Masanes [derive locality and nonlocality results for QCA logarithms](https://arxiv.org/abs/2006.10707). For the operational controls, use Breuer, Laine and Piilo's [trace-distance backflow criterion](https://arxiv.org/abs/0908.0238) and Pollock et al.'s [process tensor](https://arxiv.org/abs/1512.00589). These are literature precedents and definitions, not claims of literature priority.

## 1. General local code return, not just a homogeneous root
Fix the native gapped one-particle walk
```text
U(k)=c e^{-ikZ}-isX,quad c^2+s^2=1,quad 0<c<1,quad s>0.
```
Write z=exp(ik), K=C(z), the rational function field. The Laurent symbol of U has determinant one and trace c(z+z^{-1}). On the integer line, let S be the translation operator; in real space
```text
U+U^{-1}=c(S+S^{-1}) I_2.
```

Consider an arbitrary finite-range unitary W on the integer line with D internal channels per site. Its matrix coefficients can vary at every site; no translation covariance, periodicity, fixed range-one gate, or tensor decomposition into payload and clock is assumed. Let E be any finite-range isometry from two-channel amplitudes into this enlarged system. Require only the exact encoded return
```text
W^q E=E U,qquad E^dagger E=I,quad q in Z, q >= 2.
```
The code may be changed during intermediate steps. W^q away from the code can be arbitrary. The claim is
```text
oxed{Dge 2q.}
```
Thus extra spatial cells or nontranslation-invariant intermediate controls cannot evade the local information-density cost in the stipulated infinite, finite-range model. No claim is made that the minimal internal states must literally be a tensor-product q-clock, or that intermediate encoded images must be orthogonal.

Construct the row of q isometries Y=[E,WE,...,W^{q-1}E]. Define the usual cyclic dilation C of U with q phase labels: its subdiagonal blocks are I_2, its top-right block U, all others zero. It is unitary, C^q=diag(U,...,U), and W Y=Y C. Hence the finite-band Gram operator G=Y^dagger Y commutes C:
```text
C^dagger G C=Y^dagger W^dagger W Y=G.
```
Every two-by-two block of G commutes U since G commutes C^q. It therefore commutes the scalar nearest-neighbor operator S+S^{-1}.

**Finite-band commutant lemma.** Any bounded operator B of finite band width commuting S+S^{-1} is translation-invariant, even when its internal matrix coefficients initially depend on each site. For outer diagonal r, the equation at y-x=r+1 is
```text
B_{x,x+r}=B_{x+1,x+r+1}.
```
The negative outer diagonal is similarly constant. Subtract these constant diagonals, which themselves commute S+S^{-1}, and descend through the remaining band; the width-zero case is the same adjacent equality. Consequently every G block is translation-invariant. This also shows why allowing a larger but finite spatial period does not help. Its Fourier symbol G(z) is a matrix over K and commutes C(z).

## 2. Irreducible companion forces full local rank
The two eigenvalues of U are the roots of
```text
lambda^2-c(z+z^{-1})lambda+1=0.
```
This polynomial is irreducible over K. Its discriminant has the form
```text
z^{-2}[c(z^2+1)-2z][c(z^2+1)+2z].
```
For 0<c<1 the two quadratics have distinct roots and no common roots. Its four simple zeros preclude a rational square even over C(z).

In the quadratic extension K(lambda), use the branch at z=0 with lambda(z)=z/c+O(z^3). The formal series exists because z lambda^2-c(z^2+1)lambda+z=0 has nonzero derivative -c with respect to lambda at z=lambda=0. This embeds the field into C((z)); the induced discrete valuation gives v(lambda)=1. The monic polynomial X^q-lambda is Eisenstein for this valuation: constant term has valuation exactly one, all lower nonconstant coefficients vanish. It is irreducible over K(lambda). Therefore any root mu of X^q=lambda has degree 2q over K, since K(mu) contains K(lambda).

The exact companion characteristic polynomial is
```text
P_q(X)=det(XI-C(z))=X^{2q}-c(z+z^{-1})X^q+1 .
```
Block elimination proves the identity, and the extension degree just proved gives irreducibility over K for all q. A nonzero proper invariant subspace of C(z) over K would factor its characteristic polynomial into nonconstant factors, a contradiction. Since G(z) commutes C(z), its kernel must be either zero or the full space. The latter is impossible because G_{00}=E^dagger E=I. Thus G(z) is invertible over K.

On any finitely supported q-phase two-channel input f, Yf=0 implies Gf=0. Fourier transform turns f into a Laurent polynomial vector; since G(z) is invertible over K, f=0. (Equivalently, determinant nonzero except at finitely many momenta.) Y is injective on finitely supported inputs; no uniform spectral lower bound for G on the full Brillouin zone is asserted.

If R_W and R_E are the respective finite spatial propagation ranges, set T=(q-1)R_W+R_E. Inputs on L consecutive sites use 2q L dimensions. All their Y images fit on L+2T sites of D channels each. Therefore
```text
2qL <= D(L+2T)
```
for every positive integer L. Sending L to infinity gives D>=2q. The standard companion C, with E embedding the phase-zero two-channel site, saturates D=2q and ranges R_W=1,R_E=0. If site dimensions vary, the same rank argument demands at least 2q average output channels over arbitrary long intervals (including a bounded edge margin).

**Full-root refinement.** If instead W^q=U tensor I_d globally on 2d channels, then W commutes U tensor I_d, hence commutes S+S^-1 and is translation-invariant by the same lemma. P_q(W(z))=0. The K-vector space K^{2d} is then a module over the field K[X]/(P_q), whose dimension over K is 2q. Thus d must be a multiple of q, not merely at least q. A restricted encoded return can have extra unrelated spectator channels, so the stronger divisibility is not asserted there.

**Interpretation.** At fixed local single-particle dimension D, microscopic exact autonomous equal sub-tick refinement is limited to q<=floor(D/2), even though the coarse tick has zero index. This is a joint locality/record-capacity constraint without choosing a preferred phase branch. It does not identify which clock subdivision nature chooses, set a duration, or calculate a fundamental mass. For the proposed five-channel readiness bypass in the other research front, a genuine fivefold equal subdivision of this particular walk would require at least ten local channels; mere branching into five readiness outcomes is not automatically such a subdivision.

## 3. Finite cyclic rings: memory deficiency requires macroscopic range
Suppose instead there are N sites on a cyclic ring and exact W^q E=EU as above, with shortest cyclic band widths R_W,R_E. Again T=(q-1)R_W+R_E. For D<2q,
```text
oxed{Tge minleft(
rac{N-2}{4},
rac{(2q-D)N}{8q-2D}
ight).}
```
Proof: if N<=4T+2 then the first bound holds. Otherwise G has band width <=2T and the outer-diagonal stripping argument works without identifying the two outer diagonals modulo N. Hence G is a Laurent polynomial symbol of width <=2T. The commutator [G,C] has width <=2T+1, and vanishing at every Nth root of unity now forces the Laurent polynomial identity because N>4T+2. Thus the same irreducibility argument makes the lifted G(z) invertible over K.

Use input f on L=N-4T consecutive sites. The lifted product Gf occupies at most L+4T=N consecutive sites, so cyclic projection cannot cancel different coefficients. Y_N f=0 implies G_N f=0 and hence lifted Gf=0, giving injectivity. Y_N f occupies at most L+2T=N-2T sites. Therefore
```text
2q(N-4T) <= D(N-2T),
```
which gives the second bound. The result is intentionally a conservative lower bound, not a claim of tightness. For fixed q and D<2q the interaction range grows at least linearly with N; a family of finite rings does not evade the infinite-lattice theorem at any uniformly bounded range.

The verifier independently scans all homogeneous root branch choices on odd rings at c=3/5: q=2,N=3,5,7,9 and q=3,N=3,5, totaling 339,394 choices. None numerically cancels both conjugate farthest-position Fourier matrices. The smallest combined tail was 0.006593... at q=2,N=9. This finite numerical branch census is not the analytic proof and does not exclude nonhomogeneous finite-ring roots beyond the proven range inequality.

## 4. Operational memory: one-clock readout cannot replace persistence
For the canonical companion C, begin the q-state clock in a uniform classical mixture or in the coherent uniform pure state. In the first j steps (0<=j<=q) exactly j of q possible initial labels wrap once; each wrap applies U to the same payload, and the others apply identity. Tracing the clock yields
```text
Phi_j=(1-j/q)id+(j/q)Ad_U.
```
A reset clock at every step instead yields (Phi_1^j). The distinction requires measuring the same payload process under a controlled clock-replacement intervention, not merely comparing spatial interference patterns.

At momentum k, the two U eigenvalues are exp(+-iE), E=acos(c cos k). For two opposite transverse superpositions of these eigenstates, their trace distance after j persistent microticks is exactly
```text
D_j=|1-
rac jq+
rac jq e^{-2iE}
ight|,
```
whereas for independent resets it is (|1-1/q+e^{-2iE}/q|^j). In particular at k=pi/2, E=pi/2, yielding
```text
D_j=|1-2j/q|,qquad D_j^{reset}=(1-2/q)^j.
```
The persistent map returns D_q=1, while the reset map does not. The maximum increase after the minimum is one for even q, or 1-1/q for odd q. This violates divisibility by positive trace-preserving payload-only maps over the revival interval, by trace-distance contraction. Comparing persistent and reset outputs for a single transverse input at q steps gives trace distance exactly
```text

rac{1+(1-2/q)^q}{2} -> 
rac{1+e^{-2}}2 approximately 0.567668.
```
Thus replacing time records is operationally detectable even though the unperturbed one-step map is exactly the same. For the coherent initial uniform clock and a pure transverse payload there is intermediate clock-payload entanglement: the two reduced eigenvalues are ((1pmsqrt{1-4t(1-t)sin^2E})/2), t=j/q. At k=pi/2 the entropy is the binary entropy h2(j/q), maximal at mid-cycle, zero at the end. This is precisely temporal memory reappearing as accessible coherence, not a proof that physical separated photons are identical.

## 5. Stronger than a two-time revival: full process coherence ambiguity and a q-state witness
**Payload-only process indistinguishability.** Even arbitrary adaptive multi-time instruments on the payload (including reference arguments) cannot distinguish a coherent uniform initial clock from its diagonal mixture in this particular architecture. Each C step permutes clock labels independently of the payload state; its block from one phase is either I or U. Thus a clock off-diagonal operator |a><b| tensor M with a!=b remains off-diagonal (labels advanced by the same permutation) even after arbitrary payload-only quantum instruments. Tracing clock kills every such term for every measurement transcript. The statement applies to all interventions confined to the payload, not just reduced maps Phi_j. A coherent clock can be entangled with the payload while the full observable payload multi-time process still has a classical hidden-phase realization. Hence neither a coherence revival nor this process tensor alone witnesses quantum temporal self-entanglement.

**Predictive memory witness.** At k=pi/2 choose a fresh transverse payload |psi> before every microstep. U psi is orthogonal to psi. Measure which output occurred, record the classical bit, and replace payload irrespective of the outcome. Over q steps the bit transcript has exactly one 1, in one of q positions uniformly distributed by the hidden phase. In the next q steps the same one-hot word repeats exactly. The two word variables have mutual information log2(q). Since the payload has been reset at the cut, any exact simulator that stores the phase prediction in its retained memory (with no uncounted external classical or quantum register) needs q perfectly distinguishable conditional states to produce those q distinct certain future transcripts. A d-dimensional quantum memory has at most d perfectly distinguishable states. Therefore the actual canonical process needs at least q states of predictive memory, independently of the algebraic locality proof for arbitrary roots. This witness does not assert all alternative encoded-return roots implement the same multi-time process.

**Coherence intervention.** A true quantum coherence test requires changing the clock itself, not unobserved payload operations. After one microstep, phase 0 carries U psi and phase 1 carries psi. Mix just those clock labels by a two-state Hadamard and postselect phase 0. The outcome has probability 1/q both for the coherent and dephased initial clock; the coherent case gives the pure normalized (psi+U psi)/sqrt(2), while the mixed clock yields the incoherent equal mixture of the two orthogonal payload states. The conditional trace distance is exactly 1/2. This is a concrete quantum-clock eraser test in contrast with the classical memory witness. An exact momentum k=pi/2 is available on a finite ring with period divisible by four; for a narrow wavepacket it becomes approximate.

The predictive-memory result assumes the interventions do erase the payload and all external schedule memory is counted. No universal statement about the entropy of time itself, the energy cost of a record, or single-photon cosmology follows.

## Replay and verification
- `python clock_memory.py`: 63 exact rational symbolic companion controls, exact discriminant and valuation series certificates, 8 nontranslation-invariant coded-return constructions with a spectator and nonorthogonal encoded intermediate images (max Gram translation residual <3.2e-14), 720 exact rational finite-ring bounds, 339,394 homogeneous root choices in small finite rings, 44 momentum/process comparisons.
- `python process_clock.py`: 24 adaptive-instrument experiments comprising 1,728 transcript branches, identical unnormalized payload outputs for coherent and mixed clocks; q=2..16 direct causal-break repeated transcript controls and clock eraser checks.
Both scripts write frozen JSON beside themselves. Analytic proofs above, rational checks and floating controls are distinguished. Code is standalone except the second imports numerical helpers from the first. No physical TOE or measured time quantization has been derived: these are explicit exact locality and process-information constraints on the candidate update.
