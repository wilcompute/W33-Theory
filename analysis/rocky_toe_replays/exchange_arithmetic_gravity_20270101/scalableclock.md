# Chiral square-root clock: uniformly controlled interval rates without a vanishing detuning budget

The previous [reciprocal local history clock](../reciprocal_volume_witness_20270101/recipclock.md) realizes a splitting approaching \(gE\tau/T\), but its two relevant bright energies both receive a negative second-order shift. At fixed endpoint interval \(\tau\), increasing the coordinate count \(T\) makes the singlet fraction \(p=\tau^2/(4T^2)\) small, and an ordinary path parent has spectral gap \(O(T^{-2})\). Its sufficient small-coupling error estimate then gives one inverse clock gap scaling as \(T^4\).

The intervening parallel [opposite-volume clock](../orientation_index_20261231/clock.py) at dd03ac15 tested a distinct exact signed three-address permutation and relational reversal; its signed tick reversal is not the same as a scalar clock rate. The [coherent-growth packet](../coherent_growth_20261231/memory.md) at aa0d1523 preserves histories through determinant-amplitude recovery with explicit sign controls, not through an autonomous constant-gap interval comparator. This pass attacks the interval-rate resource problem directly. Established history-state graph limitations are discussed by [Bausch and Crosson (Quantum 2, 94)](https://quantum-journal.org/papers/q-2018-09-19-94/), and the general continuous-symmetry/erasure tradeoff by [Faist et al. (PRX 10, 041018)](https://arxiv.org/abs/1902.07714). No priority claim is made for those general background ideas.

## 1. Local violation ports, rather than a positive-ground doublet

Each direction-port state ket is \(|i,n_i\rangle\), with the outgoing pure spinor \(n_i\). Let D1 be the rectangular incidence matrix of propagation differences and onsite orthogonal-direction lock rows. The earlier positive parent was \(K=D_1^\dagger D_1\), with unique coherent history \(\psi\). On two independent record registers take

\[
D=\begin{pmatrix} D_1\otimes I\\ I\otimes D_1\end{pmatrix},\qquad H_A=D^\dagger D,\qquad
\Psi=\psi\otimes\psi.
\]

The comparison map \(B\) retains the two address labels and extracts the spin singlet amplitude. Thus \(B^\dagger B=Q_s\) is a genuine projector, and \(p=\|B\Psi\|^2=\det\rho=\tau^2/(4T^2)\). Ordinary spin exchange generates \(Q_s=(I-S_{12})/2\). The comparison requires the two direction records in a shared interaction region and an explicit sink port.

Instead of literally penalizing each failure with a positive energy, make each constraint row an accessible violation port on the opposite sublattice of a chiral Hamiltonian:

\[
L(c)=\binom{D}{cB},\qquad
\mathcal H(c)=\begin{pmatrix}0&L(c)^\dagger\\L(c)&0\end{pmatrix}.
\]

Here \(D,c\) have energy units and \(H_A\) units of energy squared; the numerical tests normalize their scale to one. All address transport components are still individual local constraint transitions. This is a rectangular linearization on an enlarged one-excitation port space. The signed nonzero spectrum is exactly \(\pm\sqrt{\operatorname{spec}_{>0}(H_A+c^2Q_s)}\), with the usual extra zero modes of a rectangular bipartite graph. Arbitrary global Hilbert-space locality or nearest-neighbor physical routing of these ports is not assumed proved.

Crucially, every virtual history excitation comes paired with its opposite energy relative to the central band, so the static second-order detuning which broke the previous weak clock is canceled by chiral symmetry. No geometry-dependent detuning is supplied.

## 2. Relative accuracy is uniform even as the singlet probability tends to zero

Write \(d>0\) for the nonzero gap of \(H_A\), and let \(\lambda\) be the lowest eigenvalue of \(H_A+c^2Q_s\). For \(c^2<d\), the Rayleigh quotient of \(\Psi\) and positivity give

\[
0\le\lambda\le c^2p,\qquad \lambda_2\ge d.
\]

Feshbach elimination of the excited history space yields

\[
\lambda=c^2p-c^4\langle\Psi|Q_s P_\perp
[H_{A,\perp}+c^2Q_{s,\perp}-\lambda]^{-1}
P_\perp Q_s|\Psi\rangle.
\]

Since \(Q_s\) is a projector, \(\|P_\perp Q_s\Psi\|^2=p(1-p)\). Therefore

\[
c^2p\left(1-\frac{c^2(1-p)}{d-c^2p}\right)\le\lambda\le c^2p.
\]

For \(c^2<d\), \((1-p)/(1-c^2p/d)\le1\), giving the clean uniform nonperturbative certificate

\[
\boxed{\sqrt{1-c^2/d}\le
\frac{\Delta_{\rm clock}}{2c\sqrt p}\le 1},\qquad
\Delta_{\rm clock}=2\sqrt{\lambda}.
\]

This interval is valid for every \(p>0\), however small. At \(p=0\), \(B\Psi=0\), so the prepared source is exactly stationary, not a spurious negative self-energy clock. If \(\varphi\) denotes the lowest squared-Hamiltonian eigenvector, then its high-history probability is at most \(\lambda/d\) by expectation of \(H_A\). Hence the actual source has overlap at least \(1-\lambda/d\) with the two central chiral eigenvectors jointly. This is an overlap certificate, not a proof against arbitrary erasures.

Choosing \(c\le\sqrt{(2\epsilon-\epsilon^2)d}\) guarantees relative rate error at most \(\epsilon\), with no additional factor of \(\sqrt p\) in the allowed coupling. A path clock with \(d\sim T^{-2}\) at fixed \(\tau\) now has sufficient inverse-gap cost \(O(T^2)\), improving the previous \(O(T^4)\) sufficient estimate. This is a construction upper bound, not an optimal resource lower bound.

## 3. Exact flat-band weighted compression removes chronology from the finite-coupling spectrum

For a history using M direction types with known occupation probabilities \(q_i=n_i/T\) (here \(n_i\) denotes the count, rather than the direction ket), compress the address space to those types. A type-weighted elementary constraint row for each pair i,j is

\[
r_{ij}=\sqrt{q_j}\langle i,n_i|-\sqrt{q_i}\langle j,n_j|.
\]

Add one orthogonal direction pin \(\langle i,n_i^\perp|\) per type. Their outer-product sum is exactly

\[
K=I-|\psi\rangle\langle\psi|,\qquad
\psi=\sum_i\sqrt{q_i}|i,n_i\rangle.
\]

There are M(M−1)/2 link rows and M pin rows. This uses no explicit rank-one interaction in the enlarged linearized Hamiltonian. For fixed M=4 on a repeated tetrahedral history, the number of ports is constant and the protecting squared-parent gap is d=1 regardless of T. If all T directions differ, the complete graph has O(T²) links: the compressed architecture is not a universal ordered tape. The multiplicity weights are supplied, and coherently computing/loading them from exchange history is an open physical step. The isometry that groups addresses by type preserves the singlet comparator on the prepared history but does not preserve chronology as an independently editable memory.

In the flat-band parent, the two-copy squared spectrum is 0,d,2d. The Schmidt support of \(\psi\) has address rank at most two, and the total-copy-symmetric space with both addresses in this support is invariant under \(H_A,Q_s\). Since both spins are singlet in the comparison port, both addresses must then be antisymmetric. For rank two, the resulting comparison projective direction b has rank one and is a product of an address singlet and spin singlet. Its marginals on either full address-spin record are \(I_4/4\). Consequently the squared overlaps of b with the 0,d,2d bands are, respectively,

\[
p,\quad \tfrac12-2p,\quad \tfrac12+p.
\]

The determinant lemma gives the exact low eigenvalue equation, confirmed by symbolic expansion:

\[
\boxed{
\lambda^3-(3d+c^2)\lambda^2+
(2d^2+\tfrac32c^2d)\lambda-2c^2d^2p=0.
}
\]

The smallest root is the physical central squared frequency for \(p>0,c^2<d\). It depends solely on p, so arbitrary pure-type mixtures with the same endpoint ratio have identical central frequencies in this flat comparator, even at finite coupling. For p=1/4 a dark factor decouples; at p=0 the prepared null source remains stationary.

Twenty-one arbitrary or fixed-multiset flat parent instances are compared against the cancellation-free numerical cubic root; the three orderings 0011, 0101, 0110 all yield gap .161683476502 at c=.20. The same orderings in the chiral path parent give .1618297405, .1623892705 and .1622980895 respectively. Chiral symmetry by itself does not erase chronology; the flat weighted compressed parent is essential.

A further exact small-p calibration follows by rearranging the cubic:

\[
\frac{\lambda}{p}=\frac{2c^2d^2}
 {2d^2+\tfrac32c^2d-(3d+c^2)\lambda+\lambda^2},
\quad
\lim_{p\to0}\frac{\Delta_{\rm clock}}{2c\sqrt p}
=\frac1{\sqrt{1+3c^2/(4d)}}.
\]

After calibrating this multiplicative response at a fixed matter energy, the remaining relative error falls as O(p); its upper bound is

\[
1\le\frac{\Delta_{\rm clock}}{2c\sqrt p}\sqrt{1+\frac{3c^2}{4d}}
\le
\left(1-\frac{(3d+c^2)c^2p}{2d^2+\frac32c^2d}\right)^{-1/2}
\]

when the latter denominator is positive. With c=.25,d=1, fixed \(\tau=1\), and T=128 the residual calibrated ratio is 1.000000666235; at T=1024 it is 1.0000000104099, and at T=2²⁰ it agrees with one to about 1.0e−14 (floating precision). These are actual roots of the exact polynomial, evaluated by stable bisection, not simulation of a million-step tape. The constant calibration depends on c and therefore on matter energy when c=gE. A single scalar calibration cannot exactly restore linear E for all energies at finite coupling. The limit \(c^2/d\to0\) restores that form uniformly for a bounded energy band.

At T=128 fixed interval and 1% uncalibrated relative error, the rigorous sufficient inverse-gap exposures are about 37,344 for the local path and 916.53 for the constant-type flat clock. The preceding positive-ground path certificate required about 2.72e9. The linear-in-T exposure of the compressed clock is simply a fixed precision-rate clock, not computational acceleration by stored record count.

## 4. Actual reciprocal matter interaction and central-band geometry preference

Let h be the positive dimer matter exchange h=J(I−X), with eigenvalues 0,E=2J. Since H(c)=H(0)+cV, the total Hamiltonian

\[
H_{tot}=I_m\otimes[\mathcal H(0)+CI]+h\otimes(I+gV)
\]

has c=gE in an energy block, with the very same matter bond coefficient generating the bare matter energy and the comparison. C is a supplied constant offset chosen large enough that the whole Hamiltonian is positive. The clock is in a central band, NOT the ground after shifting, and its preparation requires the record constraints or a selected initialization protocol. This is an explicitly supplied comparison extension of one bond, not yet derivation of physical gravity or universal coupling.

In the actual 480-dimensional matter+clock simulation, J=.85,g=.10 gives central gap .1690829823 versus .17 (relative rate .9946057784). Starting the prepared source and coherent equal matter-energy superposition, the comparison exposure transfers .990396955 of the excited-matter clock to the singlet output port. The normalized matter coherence remaining is 1.083708e−5. Independent full Hamiltonian propagation agrees with the conditional prediction to 1.3e−14. No measurement or externally fixed matter energy is used to manufacture this coherence loss.

Allow a quantum geometry record to choose between a balanced tetrahedron and two direction types with a coherent hopping eta=.001. For fixed energy E, the lowest central negative branch favors the longer interval. At E=.25,.5,1,2, the corresponding balanced-geometry weights are .974681,.993320,.998318,.999591, respectively, in the actual coupled eigensolves. The full ground-state weights are instead about one half: the high negative singular bands dominate. This is a central-branch backreaction, not a derivation of vacuum selection. In particular merely adding a constant to a chiral Hamiltonian does not make its central branch the dynamical ground state.

## 5. Genuine limits: locality and protection

For a uniform-history Laplacian on an ordered tape of T sites with maximum degree Dmax, jump radius R and each edge rate ≤J, use the centered linear coordinate f_i=i−(T−1)/2 as a variational vector. Its norm squared is T(T²−1)/12 and its quadratic form ≤(Dmax T/2)JR². The gap obeys

\[
\lambda_2\le\frac{6JD_{max}R^2}{T^2-1}.
\]

Thus no bounded-radius, bounded-degree, bounded-rate propagation Laplacian on the original ordered tape gains a constant gap merely by adding a few extra short links. Four independent random-neighbor controls verify the bound. The compressed four-type architecture avoids this obstruction by retaining only exchange sufficient statistics. It does not preserve the full history tape.

There is also a direct coding tradeoff: if a clock code exactly corrects erasure of any r sites, then the Knill-Laflamme compression of every operator supported on at most r sites is scalar. A matter-conditioned interaction with such clock support remains scalar on the clock code, term by term, and cannot generate a first-order relative clock frequency while maintaining exact protection. Higher-support gates, virtual corrections, approximate covariance or recovery are needed. The explicit two-dimensional four-spin singlet code verifies all twelve single-site Pauli compressions below 8e−16, while one physical pair swap has logical eigenvalues −1,+1. This is consistent with the earlier opposite-orientation and protected clock observations. No claim is made that the chiral record port code itself corrects unknown erasures.

## Replay and boundaries

Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scalableclock.py. The JSON fixes 16 arbitrary weighted flat direction sets, 5 chronology pairs, the exact null control, 10 fixed-interval growth scales, 4 locality bounds, the full reciprocal tests and explicit four-spin protection comparison. All calculations use NumPy and SymPy; the cubic identity is exact while the spectral tests are numerical. The main new result is the uniform relative clock-error inequality for the chiral constraint-port construction, with a provably improved sufficient scaling and exact endpoint-only dependence on the compressed flat parent. This solves a concrete detuning/rate-budget difficulty without requiring an increasing penalty, but exchanges the previous ground-state selection for a prepared central branch and supplied weighted record compression. It does not prove first-class gravitational constraints, a local spacetime matter stress law, or a protected universal time dynamics.
