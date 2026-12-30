# Finite carrier modes, arbitrary routing conflicts, and operational q-Pascal

## Prior result and scope

The previous exact entanglement-assisted occupied-arm bound (master 5b9aeb17, analysis/rocky_toe_replays/dual_dynamics_20261230/extra.md) assumed arbitrarily many internal modes per active arm and at most k simultaneous arms. Recent parallel Pass13153/54 distinguishes light-mediated dependence, shared light and classical comparisons. The following operational result is independent of any proposed dynamical origin of light or shared information. It adds finite internal capacity and arbitrary one-shot compatible routing sets, including graph and matroid constraints, to the earlier Pascal law. It uses the established dense-coding comparator of Bennett and Wiesner (https://doi.org/10.1103/PhysRevLett.69.2881) in combination with teleportation (https://doi.org/10.1103/PhysRevLett.70.1895). The support-polynomial theorem and its sharp proof are derived below.

## 1. Exact finite-mode support theorem

Prepare independent maximally entangled reference/input pairs of dimensions d_i, with total D=product d_i; the sender receives the input halves. Sender and receiving labs may initially share arbitrary entangled reservoirs independent of the fresh inputs. Recipients are causally isolated during output formation. The only input-dependent channel is an occupation-dephased one-shot signal, whose occupied arm set S belongs to a nonempty downward-closed family F (if S is admissible, so is every subset). Arm i either has a unique fixed vacuum or an occupied signal space of dimension M_i; it does not receive a separate input-dependent flag except the occupied/vacuum distinction. All labels and modes within that occupied signal are quantum, including coherence and entanglement across occupied arms. Recipients may apply any local quantum decoder. Joint Bell fidelity F_B tests that every intended reference/output pair is maximally entangled, without postselection.

Define the effective nonzero-letter capacity c_i=min(M_i^2,d_i^2-1). The exact maximum is

\[
\boxed{F_B^{\max}=D^{-2}\sum_{S\in\mathcal F}\prod_{i\in S}c_i.}
\]

This is a weighted independence polynomial evaluated at the arm capacities. For the uniform matroid (all subsets of size at most k), it is a truncated weighted Pascal polynomial; for arbitrary conflict graphs it is their independent-set polynomial. No arbitrary number of shared entangled qudits can improve the bound.

### Proof: bounded occupation plus no-signaling

For any positive operator rho_AB with dim(A)=m, the operator inequality rho_AB <= m I_A tensor Tr_A(rho_AB) holds. To verify it, write rho as a sum of rank-one outer products, and each vector as sum_a |a> |v_a>. For any test vector with components x_a, Cauchy-Schwarz bounds |sum_a <x_a|v_a>|² by m sum_a |<x_a|v_a>|², itself at most m sum_{a,b}|<x_a|v_b>|². Summing proves the inequality. Equivalently, replacing the signal by independently maximally mixed A costs at most a factor m^2 in any positive-test expectation.

Split the arms into capacity-limited L (M_i² < d_i²−1) and saturated H (all others). Write a branch S = R union B with R subset L and B subset H; fix R. Let tau_{R,B} be the subnormalized joint marginal of all references and all remote reservoirs after the sender's branch operation, tracing its transmitted signal and residual systems. Its sum over every branch is exactly (I_ref/D) tensor sigma_remote, by no signaling, even if the branch choice steers those reservoirs.

For the actual all-Bell test in branch (R,B), drop the Bell tests on the occupied saturated arms B. The local occupied decoder there may now be replaced by a fixed vacuum decoder without affecting retained marginal probabilities. For all occupied limited arms R, replace their joint dimension m_R=product_{i in R} M_i signal by a maximally mixed state, costing at most m_R² by the operator inequality. This replacement factors into local mixed states because the joint signal space is a tensor product. All other arms are vacuum. For fixed R this hypothetical decoding is one common CPTP map Phi_R on tau_{R,B}, independent of B. Denote the output omega_{R,B}. The branch contribution is bounded by

\[
m_R^2\operatorname{Tr}\!\left[\left(\prod_{i\in L}P_i\right)\left(\prod_{i\in H\setminus B}P_i\right)\omega_{R,B}\right],
\]
where P_i are the commuting Bell projectors.

Let F_R={B subset H: R union B belongs to F}. Skip empty F_R. The union of retained saturated-arm Bell tests over B in F_R is the projector J_R onto joint Bell-failure patterns T in F_R, by downward closure. Thus after summing over B, the previous expression is bounded by

\[
m_R^2\operatorname{Tr}\big[(\prod_{i\in L}P_i)J_R\,\Phi_R((I_{\rm ref}/D)\otimes\sigma_{\rm remote})\big].
\]

Here the positive operator sum_{B} tau_{R,B} <= (I_ref/D) tensor sigma_remote makes the replacement rigorous. The reference state is now independent of the decoders' joint output state, even when outputs are mutually entangled. Tracing each independent maximally mixed reference against P_i gives I_out/d_i² and against I−P_i gives (1−d_i^−2) I_out. The last expression is therefore exactly

\[
D^{-2}\prod_{i\in R} M_i^2\sum_{T\in\mathcal F_R}\prod_{i\in T}(d_i^2-1).
\]

Summing R proves the theorem. This argument is stronger than either a total signal-dimension bound or the earlier infinite-mode union bound alone: it simultaneously enforces local dimensional capacity and routing feasibility.

### Sharpness

Supply teleportation resources of dimension d_i and independent maximally entangled dense-coding resources of dimension M_i for each arm. Teleportation generates independently uniform generalized Pauli correction labels w_i among d_i² possibilities. Vacuum communicates the zero correction. An occupied M_i-dimensional quantum signal reliably communicates M_i² different classical labels using dense coding; designate c_i=min(M_i²,d_i²−1) distinct nonzero correction labels for that arm. Send the chosen correction labels exactly when all labels belong to their local available sets (including zero), and their nonzero support belongs to F. Otherwise send vacuum everywhere (then at least one nonzero label is uncorrected and its Bell test fails deterministically). The number of successful correction words is exactly the support sum. This assumes ideal teleportation, dense coding and supplied resources, not a real experimental implementation or resource-free single-particle universe.

Two independent qutrit targets and at most one occupied arm give:

| occupied mode dimensions (M1,M2) | sharp fidelity |
|---|---:|
| 1, 1 | 3/81 = 1/27 |
| 1, 2 | 6/81 = 2/27 |
| 2, 2 | 9/81 = 1/9 |
| 2, 3 | 13/81 |
| 3, 3 or greater | 17/81 |

For two independent pure qutrit channels with one carrier, the previous bound 17/81 is attained already at three internal modes per arm using arbitrarily supplied entanglement. No additional modes increase it. A mode count is a Hilbert-space dimension, not a detector click count.

## 2. Correlated loss and the weighted support polynomial

Suppose A is a random availability set fixed independently of the fresh inputs and sender operation: an erased signal becomes indistinguishable from ordinary vacuum and no extra input-dependent herald is emitted. The surviving support must lie in F∩2^A. Conditioning on A, then averaging, yields the sharp formula

\[
F_{B,\mathrm{loss}}^{\max}=D^{-2}\sum_{S\in\mathcal F}\prod_{i\in S}c_i\ \Pr(S\subseteq A).
\]

The teleportation/dense-coding protocol above attains it without knowledge of A at the source: all selected required labels must arrive and every erased nonzero correction fails the corresponding Bell test. For independent input-independent transmission efficiencies s_i, replace c_i by c_i s_i.

An illustrative network of two independent sets of three receivers, each allowing at most one simultaneous occupied arm, gives F_B=(1+3c)^2 / d^12. At d=3, M=2, c=4, this is 169/531441. The corresponding allowed sets form a partition matroid. A uniform two-arm quota would be less restrictive, because it would allow simultaneous occupations in the same conflict group. These one-shot families can encode routing or shared-channel constraints, but we do not claim arbitrary adaptive repeaters or feed-forward network scheduling obey the formula without further proof.

## 3. An operational origin of Gaussian binomial and Fibonacci laws

Take n ordered arms with geometric independent efficiencies s_i=q^i, i=0,...,n−1, 0<q<=1, and identical targets and mode budgets c. The sum over j occupied arms becomes precisely

\[
\sum_{|S|=j}\prod_{i\in S}c q^i
=c^j q^{j(j-1)/2}{n\brack j}_q.
\]

Here the Gaussian binomial coefficient is the polynomial defined by the finite product product_{r=1}^j (1−q^{n−r+1})/(1−q^r), extended at q=1 by continuity. This identity follows by choosing ordered indices and the standard Gaussian binomial recurrence. Thus ordinary Pascal appears for uniformly surviving arms while q-Pascal appears from geometrically varying availability, with q a supplied physically measurable loss ratio rather than a fundamental constant inferred by fitting.

Now impose a path conflict graph: adjacent arms cannot be occupied simultaneously. For ordered indices i_1<...<i_j with gaps at least two, set i'_a=i_a−(a−1). These form ordinary j-element subsets of n−j+1 slots. The shifted sum yields

\[
\sum_{\substack{|S|=j\\S\text{ independent path}}}\prod_{i\in S}c q^i
=c^j q^{j(j-1)}{n-j+1\brack j}_q.
\]

At q=1, the simultaneous success numerator is sum_j binom(n−j+1,j)c^j, obeying Z_n=Z_{n−1}+cZ_{n−2}, with Z_0=1, Z_1=1+c. The characteristic growth root is (1+sqrt(1+4c))/2. With one occupied mode per arm (c=1) this becomes the golden ratio phi exactly, and the numerator is Fibonacci F_{n+2}. Thus the appearance of phi in a Pascal-related information hierarchy has a direct operational meaning as the asymptotic growth of compatible correction supports in a nearest-neighbor exclusion network. It is not a derivation of the physical constants e, pi or phi from one underlying TOE, nor an identification of the toroidal polyhedra with these networks; it is a concrete independently testable combinatorial link.

For d=3 and M=2, c=4, the n=16 path count is 5,467,345, producing the joint fidelity 5,467,345 / 1,853,020,188,851,841. It remains a severe restriction, despite unlimited shared reservoirs.

## 4. Verification and remaining questions

Standalone communication.py uses exact Fraction arithmetic to enumerate 826,664 correction words from 48 random mixed-dimension downward-closed routing families with correlated losses. All agree with the closed support polynomial. It checks 16 path sizes against the weighted recurrence, 540 rational Gaussian-binomial/exclusion identities up to n=12, and dense-coding basis orthogonality for dimensions 1 through 8 (residual 8.5e−16).

The random quantum controls build 96 fresh-input/remote-entanglement examples with independently random global sender isometries and local decoders, mixed saturated/limited arms, no-signaling residual 1.81e−16 and no bound violation. An additional 64 one-arm qutrit experiments with two occupied modes directly verify the positive-operator replacement comparison (max residual 6.94e−17) and the 5/9 bound. These numerical controls do not certify all possible channels; the operator proof does.

The result is sharp only in the occupation-dephased, isolated-recipient model. Coherent superpositions of distinct occupied subsets, multiple number sectors in one arm, input-dependent erasure flags, causal communication among recipients, and adaptive multi-stage schedules need separate treatment. For an experiment, physically calibrate the mode dimension, availability and number-dephased distinction; do not select trials based on detections. The theorem does not falsify an ontology of one photon which permits simultaneous multiphoton occupation sectors in ordinary QFT, nor derive matter, gravity, or the TOE.

Primary references: Bennett and Wiesner, dense coding (1992), https://doi.org/10.1103/PhysRevLett.69.2881; Bennett et al., teleportation (1993), https://doi.org/10.1103/PhysRevLett.70.1895. The novel support law is specific to the supplied communication model; no claim of priority beyond the project is made.
