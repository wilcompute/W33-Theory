# Entangled reservoirs, loss, and the sharp Pascal law of independent channel delivery

## Scope and prior research

The previous pass (master 75944d6ada1a4120e291d053468be190935da0c9, Life 0.77, extra.py and extra.md) derived a sharp one-excitation parallel-channel fidelity threshold *without* shared entangled auxiliaries. For two independently controlled qutrit receivers that threshold was 0.1809488179, and a one-photon carrier traversing two stations in causal succession instead achieved fidelity one with nine internal modes. Prior repo work on qutrit teleportation and optical repeaters includes analysis/holonet_quantum_packet.py, analysis/holonet_teleport_demo.py, and analysis/w33_quantum_internet.py; retained coherent temporal memory is studied in analysis/rocky_toe_replays/recursive_records_reciprocal_thresholds_20261229/temporal.md. These establish supplied sequential gate/communication structures. The new question is whether *arbitrary initial entanglement and retained memory* can evade the independent simultaneous channel witness. They cannot, within the communication model below, although they improve its sharp threshold. This derivation also supplies exact loss and occupancy-histogram generalizations.

## 1. Model

Prepare independently maximally entangled reference-input pairs of dimensions $d_1,\dots,d_n$; let $D=\prod_i d_i$. The sender receives the input halves, not reference halves. The receivers are causally isolated from one another while their outputs are formed. They can share an arbitrary joint initial state with the sender, including arbitrarily entangled auxiliary reservoirs, but that state is initially independent of the freshly prepared reference-input pairs. The only input-dependent communication from sender to receivers is a routed carrier supported in at most $k$ simultaneously occupied arms. It is number dephased with respect to the occupied subset $S$. Within an occupied arm, arbitrary mode count and arbitrary quantum communication are allowed; an unoccupied arm presents its fixed vacuum. The recipients may decode with arbitrary local operations and their reservoir portions. No additional input-dependent signals or sequential passes between receivers are allowed until outputs are sealed.

Define Bell projectors $P_i=|\Phi_{d_i}\rangle\langle\Phi_{d_i}|$ on the independent reference/output pairs and joint fidelity $F=\operatorname{Tr}(\rho\prod_iP_i)$. This is an event-ready unconditional quantum-channel test, not particle-click postselection.

The central theorem is the exact, attainable entanglement-assisted maximum
$$\boxed{B_k=\frac{1}{D^2}\sum_{|T|\le k}\prod_{i\in T}(d_i^2-1).}$$
For equal dimensions $d_i=d$, this is the truncated Pascal/binomial expression
$$B_k=d^{-2n}\sum_{j=0}^k\binom nj(d^2-1)^j.$$
For two qutrits and one occupied arm, $B_1=17/81=0.2098765432$. For three qutrits, $B_1=25/729=0.0342935528$. For six qutrits, $B_1=49/531441$. Even unbounded internal mode count and even arbitrary prior entanglement cannot make one occupied arm function as multiple independent, simultaneous ideal quantum channels.

## 2. Proof by the no-signaling vacuum counterfactual

After the sender encodes and branches on occupied-arm set $S$, trace out all transmitted carrier modes and the sender's residual system. Denote the resulting subnormalized state on the references and all remote auxiliary reservoirs by $\tau_S$. No-signaling from trace-preserving sender operations gives the exact identity
$$\sum_S\tau_S=(I_R/D)\otimes\sigma_{\rm remote}.$$
Individual $\tau_S$ can exhibit steering and input-dependent conditional correlations; no assumption of branchwise independence is made.

In each branch apply a *hypothetical* vacuum decoder at every receiving lab, even those whose arm in reality is occupied. Denote the resulting subnormalized reference/output state by $\omega_S$. The vacuum maps are fixed local CPTP maps, since these decoders receive no current input-dependent data beyond the carrier. Thus
$$\sum_S\omega_S=(I_R/D)\otimes\sigma'_{\rm outputs}.$$
The remote outputs $\sigma'$ may remain entangled. In the real branch the probability of passing all Bell projectors is bounded by that of passing only the unoccupied receivers' Bell projectors: $\prod_iP_i\le P_{-S}=\prod_{i\notin S}P_i$. This latter probability is the same in the hypothetical vacuum decoding branch: local trace-preserving operations on the occupied receivers and their received carrier cannot change the other receivers' reduced states. Therefore
$$F\le\sum_{S:|S|\le k}\operatorname{Tr}(P_{-S}\omega_S).$$

The $P_i$ commute. Their joint eigenspaces are indexed by the set $T$ of failed Bell projectors. The projector $J_k=\bigvee_{|S|\le k}P_{-S}$ precisely tests $|T|\le k$, and $P_{-S}\le J_k$. Thus
$$F\le\operatorname{Tr}\left[J_k\left((I_R/D)\otimes\sigma'_{\rm outputs}\right)\right].$$
For any reference subset, partial trace of each Bell projector against its independent maximally mixed reference gives $I_{O_i}/d_i^2$. Likewise the failed projector gives $(1-d_i^{-2})I_{O_i}$. Hence every exact failure pattern $T$ in this joint test has probability
$$D^{-2}\prod_{i\in T}(d_i^2-1)$$
even when the outputs are arbitrarily entangled. Summing proves the bound. This is a no-signaling argument rather than a dimension-count estimate; it does not assume the sender uses a classical message or a particular reservoir state.

**Sharpness.** Supply ordinary maximally entangled teleportation pairs between sender and each receiver. A product Bell measurement gives uniformly distributed generalized Pauli correction labels $w_i$ among $d_i^2$ outcomes. If at most $k$ labels are nonzero, use occupied arms to send exactly those nonzero labels as orthogonal photon modes; vacuum means zero correction. Everyone then corrects perfectly. If more than $k$ labels are nonzero, at least one failed correction remains. It is orthogonal to the target Bell state, so the all-Bell success probability on that branch is zero. The chance that at most $k$ labels are nonzero is exactly $B_k$. The construction can pad unused occupied arms with transmitted dummy zero labels if exactly $k$ are required. This attains the upper bound without needing coherent carrier information: the reservoir contains teleported qudits and the carrier routes classical correction labels. It does not derive that reservoir or its resource cost.

For exact single excitation across $n$ possible arms without occupation dephasing, the Cauchy bound from the previous packet still applies, now with arbitrary reservoirs. The scalar Gram of coherent occupied-arm blocks against the pulled-back Bell test is positive, hence the total fidelity is no larger than $n$ times its dephased diagonal sum:
$$F_{\rm coherent}\le n B_1.$$
For two qutrits it is $34/81=0.4197530864$, for two qubits $7/8$. This is not claimed sharp. It assumes exact one excitation, not coherent superposition of multiple occupancies or zero and one.

## 3. Exact loss law generalizes the Pascal polynomial

Let $A$ be a random subset of available receiving arms fixed by independent-of-input physical losses. Neither an erased occupied signal nor a never-sent signal yields any input-dependent side flag beyond the same local vacuum. The source may not use a separate communication channel to report erased attempts. Given $A$, only $S\subseteq A$, $|S|\le k$ can carry information, so the same projector argument gives the conditional bound with $T\subseteq A$. Average over $A$:
$$\boxed{B_{k,\rm loss}=D^{-2}\sum_{|T|\le k}\left(\prod_{i\in T}(d_i^2-1)\right)\Pr(T\subseteq A).}$$
Attainment needs no knowledge of $A$ at the sender: teleport and transmit the nonzero correction labels if their support has size at most $k$; success iff every required arm survives. The proof allows correlated loss across arms, provided the availability set is independent of the current inputs and sender's operation. Known independent environmental availability flags are harmless if they do not distinguish the sender's attempted transmissions.

For independent arm survival $s_i$, the bound is the sum of coefficients of degree 0 through $k$ in
$$\boxed{D^{-2}\prod_{i=1}^n[1+(d_i^2-1)s_i z].}$$
This is a genuine operational weighted-Pascal hierarchy, rather than a coincidence of numbers. For two qutrits with independent survivals 4/5 and 3/4 and one excitation, $B_{1,\rm loss}=67/405=0.1654320988$. For a complete independent single-photon erasure probability $\lambda$ it reduces to $(1-\lambda)B_1+\lambda/D^2$. Correlated loss requires the joint survival probabilities, not a product of mean efficiencies. Loss which carries extra input-dependent heralded flags before outputs form is a different model.

## 4. Sharp bound from state-dependent occupation histogram

Suppose the occupied-arm count $K$ is arbitrary and may depend on the input, teleportation outcomes, hidden strategy, or sender's instrument. Its *unconditional observed histogram* is $p_j=\Pr(K=j)$, measured in the actual dephased instrument. No assumption of input-independent contamination is necessary. Splitting trials with $K\le j$ from the rest, the union-projector argument bounds the success contributed by the first group by $B_j$. The second group's success is at most its mass. This holds for every $j$:
$$\boxed{F\le F_{\rm hist}=\min_{0\le j\le n}[B_j+\Pr(K>j)].}$$
Unlike a conditional weighted average of $B_j$, this inequality is valid when count selection depends on the inputs.

It is sharp even at arbitrary specified $p$. Under the teleportation comparator let $W$ be the number of nonzero correction labels, whose CDF is $B_j$. Assign the occupation count $K$ to the correction word using the optimal coupling of these two integer distributions, transmitting corrections whenever $W\le K$ and padding with dummy zero labels to reach $K$ (if $W>K$, fail deterministically). To show the coupling optimum, the unavoidable unmatched mass for each threshold $j$ is $P(W>j)-P(K>j)$. These are sufficient since permissible pairs $W\le K$ form a nested-neighborhood bipartite flow graph: the minimum cut for any set of demand indices is determined by its lowest index, hence threshold tails are all possible obstructions. Equivalently greedy decreasing-$W$ matching to available $K\ge W$ achieves that maximum flow. Residual masses can be coupled arbitrarily. Therefore maximal success is $1-\max_j[P(W>j)-P(K>j)] = F_{\rm hist}$.

For example, if two-qutrit all-pair fidelity is 0.9, at least 0.690123 of trials must have two occupied arms in this model, regardless of whether the extra emissions were state dependent. If the multi-arm fraction were separately known to be input-independent mixture with an otherwise one-arm protocol, the stronger necessary fraction would be $(0.9-B_1)/(1-B_1)=0.8734375$.

## 5. Postselection and causal memory

If arbitrary trial selection after outputs are fixed is allowed at acceptance rate $a$, then $a F_{\rm cond}\le B_k$. This tradeoff is sharp: accept only the successful teleportation correction supports to achieve $F_{\rm cond}=1$ at $a=B_k$, thin those successes for $a<B_k$, or add orthogonal-output failures to reach any $a>B_k$. Accepting only after photon/no-click events can consequently give apparently perfect conditional results even under the restricted one-excitation hypothesis. The protocol needs independent event-ready trials, and all unsuccessful events must be included. Postselection information may be announced after outputs are fixed, not used as an extra correction channel.

The bound also supplies a rigorous test against temporal-memory loopholes without assuming IID trials. On each event-ready trial prepare fresh mutually independent reference/input pairs, independent even conditional on all previous completed trial history. The sender and labs can carry arbitrary auxiliary entangled memories from earlier runs. Conditional on the past the same no-signaling theorem applies. With
$$Z_t=1_{\{\text{all Bell tests pass and }K_t\le j\}},$$
we have $E[Z_t|\mathcal F_{t-1}]\le B_j$. Hence, for $u>0$, the conditional moment-generating factor is at most $1-B_j+B_j e^u$. Iteration and Chernoff optimization give, for a predeclared $z>B_j$,
$$\Pr(N^{-1}\sum_t Z_t\ge z)\le\exp[-N D_{\rm Bern}(z\Vert B_j)].$$
This holds for arbitrary causal memory and adaptive strategies, provided fresh inputs and the isolated output deadline remain valid. No assumption of independent hidden histories or reset internal carrier state is needed. For two qutrits and $j=1$, observing joint-pass rate 0.5 takes 74 ideal binary trials to reach the conservative one-sided $2.87\times10^{-7}$ bound. At rate 0.9, the bound gives 14 trials; if all pass, 10 trials. These ideal figures presume exact calibrated occupation and Bell tests, no SPAM uncertainty, and a preregistered test. They are not a proposed optical hardware sample budget.

## 6. Replay and limitations

The standalone code directly contracts generalized Bell inputs and corrections for dimensions 2 through 6 (90 Bell outcomes), with probability, correction and basis orthogonality errors below 1.8e-15. It exhaustively counts 541,132 teleportation Bell outcome words across six finite mixed/homogeneous dimensions, checks independent and correlated loss in 74,376 exact correction-mask cases by fraction arithmetic, and tests 32 random rational occupancy histograms via an exact greedy coupling and independent SciPy linear programs, agreement within 1.4e-16. It also constructs 96 fully coherent random global encoders initially entangled with remote reservoirs, then number-dephases the occupied branches and applies arbitrary random local occupied-arm unitaries, explicitly checking the no-signaling joint marginal to 1.12e-16 and the vacuum-counterfactual inequality. These are computational controls and exact combinatorial certificates, not hardware data. The symbolic no-signaling theorem is the universal justification; the random numerical controls alone are not.

This constraint is independent of distinguishability labels of the carriers: only the actual local occupied arm subsets and causal communication structure enter. Bosonic indistinguishability does not erase the distinction between simultaneously occupied disjoint arms and a single excitation in their direct sum. A metaphysical single-photon ontology that reproduces ordinary multiphoton occupation sectors, includes additional shared input-dependent signals, or allows sequential transit between the receivers is outside the null model. Such variants require their own operational predictions. Ordinary QFT already supports multi-occupation sectors and provides the standard alternative. The construction does not show all photons are one photon, discover new physics, derive an autonomous reservoir, or solve the TOE.

References: Bennett et al., *Teleporting an unknown quantum state via dual classical and Einstein-Podolsky-Rosen channels*, https://doi.org/10.1103/PhysRevLett.70.1895; Wiseman and Vaccaro, *Entanglement of indistinguishable particles shared between two parties*, https://doi.org/10.1103/PhysRevLett.91.097902; Bartlett, Rudolph and Spekkens, *Reference frames, superselection rules and quantum information*, https://arxiv.org/abs/quant-ph/0610030. The sharp occupied-arm threshold, loss formula, and count-histogram coupling are directly derived for the stated model rather than attributed to those sources.

