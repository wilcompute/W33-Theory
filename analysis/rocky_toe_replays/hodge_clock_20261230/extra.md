# One photon in time versus independent quantum channels across space

## Relation to the repo and parallel work

Parallel commit 24436973256a0a617e8fe80d046fe66b5d1f29a4 ("Generate partners from swap histories, characterize wave-source stresses and test phase coupling") constructs three-wire one-excitation partial-swap histories with signed half-traces, global comparison and a supplied coherent routing architecture. Its reflection-walk clock is coherent rather than classical waiting alone. The question here is what a one-excitation history can and cannot distribute to independently controlled observers. This is separate from prior repo causal-break witnesses (analysis/toe_20261116_qutrit_causal_break_discriminator.py, analysis/toe_20261116_qutrit_SWAP_causal_break_memory.py, analysis/2026_11_03_two_slot_quantum_memory_choi.py; actual coherent memory restores entanglement with a reference after a trace/reprepare) and analysis/w33_single_photon_recursive_self_entanglement_20261023.py (mode capacity versus Choi time history). The new constraint is a sharp simultaneous channel fidelity bound even when one photon has arbitrarily many internal modes and global encoding is allowed.

## Model and operational witness

Prepare $n$ independent maximally entangled $d$-dimensional reference/input pairs. Let $D=d^n$. A sender has all input halves, not the references. The only input-dependent system passed to $n$ mutually isolated receiving labs is one excitation in the direct sum of their occupied mode spaces, $\mathcal C=\bigoplus_{r=1}^n\mathcal C_r$. Equivalently the carrier lives in a one-particle sector of spatially separated Fock spaces. Its internal modes per lab are unrestricted. The sender may apply any CPTP encoder. Each lab may apply its own CPTP decoder from its local vacuum-plus-occupied space to a neutral $d$-level output, with initially independent auxiliaries. No further input-dependent classical/quantum communication, pre-existing shared entangled resources, or sequential transit among the labs are allowed. Shared input-independent classical randomness only convexly mixes protocols and cannot increase the bounds.

The test is the overlap of the joint channel's normalized Choi state with $n$ independent maximally entangled pairs,
$$F=\operatorname{Tr}\big[\rho_{\rm final}\bigotimes_{r=1}^n|\Phi_d\rangle\langle\Phi_d|_{R_r O_r}\big].$$
It includes every heralded trial, including vacuum outputs (not postselected on separate clicks). It tests simultaneous independent arbitrary quantum input/output transmission, not the existence of an isomorphic $d^n$ mode space or ordinary sequential state correlations.

In the number-dephased model (appropriate when local outputs cannot preserve/detect vacuum-occupied coherence), the claim is the exact attainable maximum
$$\boxed{F_{\rm SSR}^{\max}(n,d)=\frac{n(d-1+1/\sqrt n)^2}{d^{2n}}.}$$
For general coherent local decoding with independent phase resources, the conservative upper bound is
$$\boxed{F_{\rm coh}(n,d)\le n F_{\rm SSR}^{\max}(n,d).}$$
The latter is not claimed sharp. Both bounds are independent of available carrier mode count.

## Proof of the sharp dephased bound

Dephase the carrier into its $n$ possible occupied arms, so the final density operator is a sum of subnormalized arm branches. In branch $r$, receiver $r$ may get arbitrary quantum information; every other receiver has vacuum input and therefore a fixed, input-independent output state. These vacuum outputs can be relaxed to arbitrary pure states without losing an upper bound: expand each mixed vacuum output in a pure-state ensemble and average the resulting objective; local rotation of output and conjugate rotation of reference coordinates makes each fixed vacuum $|0\rangle$. Let $\rho_r$ be the normalized-Choi-convention (subnormalized) state on all references and the occupied output $O_r$, prior to appending the fixed other outputs. Trace preservation implies $\sum_r\operatorname{Tr}_{O_r}\rho_r=I_R/D$.

Write $e_{rk}$ for the reference word with digit $k$ at position $r$ and zeros elsewhere. Let
$$m_{rk}=\langle e_{rk}|\operatorname{Tr}_{O_r}\rho_r|e_{rk}\rangle.$$
Each $m_{rk}\le1/D$. The shared all-zero word satisfies $\sum_r m_{r0}\le1/D$; this is the crucial overlap constraint.

Contracting the fixed vacuum outputs with their target Bell projectors contributes $d^{-(n-1)}$ and projects the other reference digits to zero. The remaining Bell contraction and positivity Cauchy-Schwarz bound each matrix entry in absolute value by the geometric mean of its diagonal entries, which are no larger than the corresponding $m_{rk}$. Therefore
$$F_r\le d^{-n}\left(\sum_{k=0}^{d-1}\sqrt{m_{rk}}\right)^2.$$
Set $z_r=D\,m_{r0}$, $\sum z_r\le1$. Then
$$F=\sum_r F_r\le D^{-2}\sum_r(d-1+\sqrt{z_r})^2.$$
The sum is maximized at all $z_r=1/n$, since $\sum\sqrt{z_r}\le\sqrt n$ and $\sum z_r\le1$. This proves the bound.

Construction saturating it: let $|e_{rk}\rangle$ also denote the corresponding input/output computational word. Define one Kraus operator for each arm
$$K_r=\frac{1}{\sqrt n}|0^n\rangle\langle0^n|+\sum_{k=1}^{d-1}|e_{rk}\rangle\langle e_{rk}|.$$
For every remaining word $x$ of Hamming weight at least two add $K_x=|0^n\rangle\langle x|$. The sum of $K^\dagger K$ is exactly $I_D$; the arm maps output into the occupied receiver's qudit and fixed zero outputs elsewhere; the other maps may be implemented as reset outcomes in one arm. An explicit sender encoder uses $nd$ carrier modes (arm, local digit), and the local decoders measure occupation, returning digit if occupied and zero if vacuum. The entanglement fidelity is $D^{-2}\sum|\operatorname{Tr}K|^2$; each of the $n$ operators has trace $d-1+1/\sqrt n$, whereas reset Kraus traces vanish. Thus the optimal bound is attained by this finite physical-channel construction with one carrier excitation.

## Coherent bound without local number dephasing

For any coherent encoder and local decoder, let $\rho$ be its Choi state just before decoding. The blocks of $\rho$ in the decomposition into occupied arms form a positive matrix. Pulling back the product-Bell target through the decoder gives a positive effect $M$. Define the scalar block contributions $c_{rs}=\operatorname{Tr}[M P_r\rho P_s]$. They are a positive Gram matrix, for example via Hilbert-Schmidt vectors $M^{1/2}P_r\rho^{1/2}$. Thus $|c_{rs}|\le\sqrt{c_{rr}c_{ss}}$ and
$$F\le\left(\sum_r\sqrt{c_{rr}}\right)^2\le n\sum_r c_{rr}.$$
The diagonal sum is exactly the fidelity of the same protocol after inserting occupation dephasing. The previous sharp bound applies, proving the stated coherent upper bound. This allows local phase coherence but excludes independently transmitting new information or shared entangled auxiliary channels. Coherent occupation mixing cannot restore ideal parallel transmission.

## Numerical comparison and exact serial escape

Two qubits: dephased optimum 0.3642766953; coherent upper 0.7285533906.
Two qutrits: dephased optimum 0.1809488179; coherent upper 0.3618976358.
Three qutrits: dephased optimum 0.0273363556; coherent upper 0.0820090668.
Four qutrits: dephased optimum 0.00381039476; coherent upper 0.01524157903.

The standalone script executes eight saturating channel constructions with n=2..4 and d=2..5, explicit channel maps into the nd one-excitation modes and onto independent receiver outputs, direct Choi overlap checks for input dimensions up to 27, and 240 randomly generated global encoder plus arbitrary local CPTP decoder protocols (including coherent vacuum-occupied decoding). Trace-preservation residual is at most 1.78e-15; direct Choi overlap residual is at most 1.39e-17. Every random case obeyed both bounds, as expected from the analytic proof.

Now change the causal architecture. Let one photon have $d^n$ distinguishable internal modes labeled by $n$ digits and pass in sequence through $n$ receiving stations. Initially it carries an arbitrary joint state on these digits, including entanglement with the independent references. At station $r$ use a supplied coherent interaction swapping its $r$th mode digit with that station's fresh initialized output memory. The carrier excitation itself is not consumed. This gives the exact basis transformation
$$|a_1,\ldots,a_n\rangle_C|0,\ldots,0\rangle_O\mapsto |0,\ldots,0\rangle_C|a_1,\ldots,a_n\rangle_O.$$
The resulting independent-channel joint fidelity equals one. The script verifies 145 basis identities across six finite families, computing their exact effective identity map. This uses external receiver quantum memories and interaction gates, and causal transport between the stations. It does not bypass the simultaneous bound. A photon with $m$ modes cannot perfectly preload $n$ arbitrary qudits unless $m\ge d^n$. Indeed composing encoder and decoder Kraus operators produces a Kraus representation in which every operator through an $m$-dimensional single-carrier bottleneck has rank at most $m$; $|\operatorname{Tr}K|^2\le m\operatorname{Tr}K^\dagger K$ gives $F\le\min(1,m/d^n)$. This auxiliary bound is conservative but proves the necessary mode scaling. Sequential workflows that supply a fresh input only after an earlier one leaves are not subject to this preload requirement.

## Experimental discrimination and scope

This provides an operational answer to the distinction between "a photon displaying temporal correlations" and "one locally available carrier implementing independent concurrent channels." A test could prepare independent heralded reference/input Bell qutrit pairs, deliver the claimed carrier over independent spacelike receiving arms with outputs isolated until the test completion, and estimate the product Bell projector over all event-ready trials. For two qutrits the thresholds are 0.18095 with occupation dephasing, or 0.36190 conservatively without it. Local occupation measurements, timing, side-channel exclusion and calibration of reference/receiver entanglement are essential. A high-fidelity result above the threshold would falsify the defined one-excitation-only mediator, not merely a particular internal mode model. A low result is not evidence that all photons are one photon.

Ordinary many-photon quantum field theory does not impose this occupied-arm constraint. A proposed one-photon ontology that retains ordinary multi-excitation Fock sectors or adds hidden jointly accessible memory can evade the result, but then it must specify its new operational predictions rather than count the mode labels alone. This is a distinction of experimentally testable resources, not a metaphysical disproof or new photon observation. No hardware was run.

For theoretical context: Wiseman and Vaccaro, *Entanglement of Indistinguishable Particles Shared between Two Parties*, https://doi.org/10.1103/PhysRevLett.91.097902 (operational particle entanglement under local particle constraints); Bartlett, Rudolph and Spekkens, https://arxiv.org/abs/quant-ph/0610030 (reference frames and superselection); Schumacher, https://arxiv.org/abs/quant-ph/9604023 (entanglement fidelity). The explicit finite-n joint channel fidelity formula here is directly derived, not attributed to those papers.

