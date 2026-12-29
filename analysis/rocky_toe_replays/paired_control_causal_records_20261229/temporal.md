# Three-state order gear and reversible label recovery

Read live master diff and prior temporal-switch work. The central question is whether a shared qutrit gear can keep the relevant temporal information without unbounded hidden storage. The following programmed local Hamiltonians give explicit affirmative and negative tests.

## Autonomous three-rail gear

Reuse stationary qutrit environment labels a,b prepared in independent uniform states. Let A=X^a and B=Z^b act on the same traveling qutrit; the two calls of either letter use the *same* environment register, not independent samples. The three chronological words BBAA, ABBA, AABB all use two calls of every letter. For rail r=0,1,2 their products on input |x> are

    ω^(2bx+2rab) |x+2a>.

Thus the output data error is common X^(2a)Z^(2b), but the rail phase is ω^(2rab). Prepare rail in uniform superposition: after processing, its value is the orthogonal Fourier trit |~h> for h=2ab mod3. All three phase classes can now be read exactly, unlike the qubit trine record from two histories.

One mobile head with five positions on each of three rails carries the data. Fix local edge hopping, dressed by the indicated one-environment gate U_(r,p), with coefficients J√((p+1)(4−p)), p=0..3. H is static Hermitian; each term supports the head edge and its adjacent environment only. In the partial-product frame, H=2J S_x of spin 2 on each rail. Hence exact endpoint transfer occurs at T=π/(2J), p_endpoint=sin^8(Jt); 2T returns the entire state. Couplings are programmed, no timed intermediate pulses. The two shared environments must physically be accessible at their assigned links. Maximum hopping √6 J should be included in the time cost; clock period is not a fixed primitive rate independent of path length. A permanent autonomous latch remains prohibited in this finite closed architecture by the previous analyticity argument.

The exact replay uses unnormalized symmetric four-bit Hamming-layer vectors, with forward coefficient p+1 and backward coefficient 5−p. This similar matrix has the same endpoint transfer. It checks H^5−20H³+64H=0 for J=1, the exact transfer polynomial I−2H²/3+H⁴/24, all 405 basis states, 81 forward arrivals and all 405 full revivals. This is the standard perfect-transfer mechanism ([Christandl et al.](https://arxiv.org/abs/quant-ph/0309131)) applied to actual order-word commutator phases, not derived schedule eligibility.

## Reversible record compression limits

The flag h has multiplicities 5,2,2 among nine equally likely Weyl labels. Reversible compression of basis labels (a,b) into h and a standalone residual R must keep at least five orthogonal residual states in the h=0 fiber. This lower bound is attained with an enumerated within-fiber index: three allowed flag sectors have residual dimensions 5⊕2⊕2; equivalently pad each to dimension 5 for a full tensor product. A unitary cannot delete that within-fiber label while preserving reversibility of all nine input states. The output channel after hiding both environments has Kraus rank nine (the nine carrier Weyls orthogonal even when some rail flags coincide), so a pure-environment Stinespring implementation of this specified channel needs at least nine hidden environment dimensions. The direct-sum mapping is a reversible classical-label compression, not a contradiction of that channel rank.

For any retained flag of dimension D with states ρ_ab correlated to uniformly distributed Weyl error labels, but independent of input, deterministic best entanglement fidelity is ≤min(1,D/9). Pauli-covariant twirl of arbitrary joint feedback on flag and carrier preserves fidelity and yields a flag POVM E_ab followed by Weyl inverse. Therefore fidelity is Σ Tr(E_ab ρ_ab)/9 ≤Tr(I_D)/9. The current three orthogonal phase flags attain 1/3 by choosing one representative inverse per class. Earlier qubit gear gives 2/9. No exact full-state heralding on the phase trit alone is possible: each class contains at least two distinct unitary errors, and a success Kraus with perfect full-input Choi map would need to invert both up to scalar simultaneously. Hence all restricted success operators vanish.

## Constructive full record with one reused gear + one fixed qutrit

If coherent access to the two stationary environments is retained, including inverse calls, there is a constructive upgrade reaching the bound and avoiding externally timed controls. This is a resource escalation compared to inaccessible previous environments. Use one qutrit G with Fourier-superposition basis r, plus a fixed empty memory qutrit R.

1. On the carrier perform the gear-controlled four-gate commutator Z^r X^a Z^(−r) X^(−a)=ω^(ra)I (operators rightmost first). The data is exactly unchanged. Inverse gear Fourier sends it to |a>.
2. SWAP G with R initialized in |0> and Fourier-prepare G back to |+>. This is a reversible export of a, not forgetting it.
3. Perform carrier commutator X^(−r) Z^b X^r Z^(−b)=ω^(rb)I. Inverse Fourier now gives G=|b>.
4. Use R,G as controls for inverse Weyl on carrier (Z^(−2b) X^(−2a) if correcting the prior common X^(2a)Z^(2b)). No measurement required. The carrier is recovered for every input, including reference-entangled states. Environment and fixed memory retain label information, plus any earlier order history; nothing is irreversibly erased.

The replay checks both commutators and the inverse correction on all 81 (a,b,r,x) basis tuples, 243 identities. For a fixed finite list of these gates, an engineered time-independent open history path with coefficient J√((p+1)(L−p)) for L gates implements the whole list with perfect transfer, by the same spin-L/2 construction. Each gate acts on the head carrier/gear and one environment or fixed memory; move/route the head to the register rather than allow arbitrary spatial nonlocality. This is a supplied program implementing reversible extraction, not autonomous generation of the program. With bounded max edge coupling the transfer time grows linearly in L. The two qutrit record dimensions 3×3=9 are sufficient and necessary for deterministic perfect recovery of the specified flagged uniform Pauli error channel *if only the record is retained*. If the old environments remain accessible, one could instead directly inverse their gates; the record-dimension bound is not a bound for that different resource model.

Run node dec29g_temporal.js. Exact integer cyclotomic computations, no floating-point matrix residual. The prior temporal record/clock construction and current live master comparison were consulted; new elements are orthogonal three-word gear, explicit compression dimension, and coherent environment interrogation through a reused gear.

