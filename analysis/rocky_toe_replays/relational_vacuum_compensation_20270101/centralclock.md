# Selecting the chiral interval clock as a real low-energy protected doublet

Extends the preceding [chiral square-root constraint-port clock](../exchange_arithmetic_gravity_20270101/scalableclock.md) (the preceding packet containing scalableclock.py). Its chiral spectrum is \(\pm\sqrt{\operatorname{spec}(H_A+c^2Q_s)}\), with dark zero modes on the excess port space. The two small nonzero eigenvalues \(\pm r\), \(r=\sqrt\lambda\), encode a clock gap \(2r\approx gE\tau/T\). The central pair was not a ground doublet: the high negative singular bands dominated even after shifting by a constant. The following supplies a new fixed polynomial selector with a dynamical sign tag, so that both members of the useful pair become the lowest two energy states including all the dark ports. It also gives an explicit flagged-erasure-transparent implementation of the reduced active comparator. Neither the tag nor the code nor the quadratic selector is yet a derived elementary exchange law.

## 1. The obstruction to a tag-free fixed scalar spectral filter

At fixed coupling c and parent gap d, an endpoint proper interval can remain fixed while the count T grows; then p=\(\tau^2/(4T^2)\) tends to zero and the useful r tends to zero like T^−1 on the compressed flat parent. A scalar filter \(f(H_D)\) with f analytic near zero and independent of p cannot simultaneously satisfy both

* \(f(+r),f(-r)<f(0)\) for all sufficiently small positive r, and
* linear-order clock splitting \(|f(r)-f(-r)|\sim kr\) for nonzero fixed k.

Indeed the first nonzero Taylor term of \(f(r)-f(0)\) must be even and negative for the first condition, so the odd splitting is order r³ or higher. Alternatively f'(0)≠0 puts one branch above the dark mode. For example \(H_D^4-dH_D^2+bH_D\) puts the desired branch above dark for all sufficiently small r if b is a fixed nonzero constant. A fixed quadratic folded-spectrum filter also cannot solve the simultaneous criterion. This does not prohibit p-dependent tuning, a genuinely nonanalytic effective function, extra Hilbert-space degrees of freedom, or filters targeting just one branch. Folded-spectrum methods more generally have established precedent (e.g. [Wang and Zunger DOI](https://doi.org/10.1063/1.466486)); the specific two-sign criterion here follows directly from the Taylor series.

## 2. Dynamical sign tag generates the correct cusp without a supplied nonanalytic matrix element

Introduce one auxiliary two-level tag with Pauli Z, and let

\[
\mathcal K=H_D^2\otimes I+aH_D\otimes Z+bH_D\otimes I,\qquad a>|b|>0.
\]

Here a,b have the same energy units as H_D and \(\mathcal K\) has energy squared; one fixed inverse energy scale converts it to a physical Hamiltonian. All numerical units set this common scale to one. \(H_D^2\) is assembled from length-two port processes, and \(H_DZ\) couples the tag to the same port adjacency. This is a supplied polynomial interaction of range at most two on the port graph plus the tag interaction; it does not assume a direct |H| operation or assert bounded-degree physical spacetime locality.

For a nonzero H_D energy x and tag eigenvalue z, the actual energy is \(x^2+a x z+bx\). Minimizing over the tag automatically produces the lower envelope \(x^2-a|x|+bx\), without measuring or classically assigning the sign. It is the extra two-state degree of freedom that bypasses the analytic scalar no-go.

Suppose a chiral pair ±r lies below all other nonzero absolute energies, and all higher singular frequencies are at least \(\sqrt d\). Take

\[
r<a-|b|,\qquad a+|b|<\sqrt d.
\]

Both optimal-tag small-branch energies \(r^2-ar\pm br\) are negative. Both wrong-tag energies are positive. Dark modes have zero energy, and every high-band energy is bounded below by \(|x|(|x|-a-|b|)>0\). Thus the selected doublet is the actual lowest pair of the full tagged Hamiltonian, and

\[
\boxed{\Delta_{\rm clock}=2|b|r,\qquad
\Delta_{\rm dark}=r(a-|b|-r).}
\]

A constant offset larger than \((a+|b|)^2/4\) suffices for nonnegative physical energy. The clock splitting is **exactly proportional** to the original chiral gap, and neither a nor b is tuned as a function of p. The separation to dark does vanish at r=0, as it should for the exactly null prepared trajectory. It scales as r, not r². If r∼T^−1 the retained clock inverse gap is linear in T and \(\Delta_{\rm dark}/\Delta_{\rm clock}\to (a-|b|)/(2|b|)\). This is not a nonvanishing absolute protection gap at infinite count.

In all 9 full 480D diagonalizations of the actual flat weighted incidence clock, with a=.55,b=.15, three histories and c=.05,.25,.5, the two lowest eigenvalues are exactly the predicted pair and the third is dark energy zero, within numerical tolerance. For p=.2083333,c=.5, the two energies are −.104642801388 and −.039732050259; clock gap .064910751129 and separation to the nearest dark mode .039732050259. The exact endpoint cubic from the previous pass extends the guarantee to T=2²⁰ at fixed proper interval 1,c=.5. There, r=2.18787893e−7, clock gap 6.5636368e−8, dark separation 8.7515109e−8, ratio 1.3333326. Only these algebraic reduced roots, not a million-address full clock, are tested at that scale.

This is a sharp mathematical selection rule for a prepared comparison geometry. It addresses the previous *central-only* energetic preference; it does not imply that an arbitrary local cooling law would establish the physical geometry/record history.

## 3. Ground-pair preparation, reciprocal matter coupling and real geometry ground response

Let \(\Gamma\) be the original chiral grading (plus on source ports, minus on violation and comparison ports). It anticommutes with H_D. Then the joint observable

\[
R=\Gamma\otimes X_{tag}
\]

swaps the two selected eigenvectors exactly, since \(\Gamma\) flips the H_D sign and X flips the optimal tag. \(R^2=I\). The supplied fixed product pulse \(\exp(-i\pi R/4)\) applied to the lower state creates a coherent quarter-turn superposition within the selected pair without coupling to higher eigenstates. Its R readout oscillates as \(-\sin(2brt)\), whereas the equal real superposition gives \(\cos(2brt)\). Both are tested at six actual times. At p=.25,c=.30, r=.14750459137. The auxiliary sign tag cannot be independently discarded while retaining the phase: for the two opposite relative-phase superpositions, loss of the tag yields identical unencoded clock reductions (trace distance zero), despite orthogonality of the full phase states. Joint readout or protection of the entire tagged comparator is essential.

For a positive dimer matter bond h=J(I-X), the two matter-energy values are 0 and E=2J. Write H_D(c)=H_D(0)+cV and c=gE as before. In the full conditional Hamiltonian replace c by gh in the polynomial above. The selector squared term contains h² and the cross term, but because h²=Eh on this dimer, it can equivalently be written as a constant clock term plus h times a clock operator. This retains actual reciprocal quantum coupling in the supplied dimer model. For general noncommuting matter terms or continuous energies, the h² term is not usually a mere linear renormalization; physical universal coupling remains open.

Allow the same actual two geometry projectors as the prior pass, with the identical full-port label spaces and a small coherent switch eta=.001. In each fixed positive E sector, treat the filtered Hamiltonian as the physical clock energy, rather than selecting a branch after diagonalization. Its actual *full* ground state now prefers larger endpoint interval:

| E | balanced-geometry ground probability |
|---:|---:|
| .25 | .97473858 |
| .5 | .99265757 |
| 1 | .99772138 |
| 2 | .99910546 |

The monotonicity has a simple source: the lower selected energy \(r^2-(a+|b|)r\) decreases with r when 2r<a+|b|; the exact flat-parent root r increases with p. The fixed spinor direction weights, graph switch, selector coefficients and the higher-support interactions are supplied. The test is conditional on an occupied matter energy block; the total vacuum may prefer unexcited matter and a degenerate null-clock band. No Einstein action or universal response is implied.

## 4. Entire tagged active comparator protected against a single flagged erasure during evolution

The full weighted flat comparator from the previous pass has an exact invariant active six-port subspace: source-side levels 0,d,2d and two violation ports plus the comparison sink. The rectangular map in that basis is

\[
L_\mathrm{act}=
\begin{pmatrix}
0&\sqrt d&0\\0&0&\sqrt{2d}\\
c\sqrt p&c\sqrt{1/2-2p}&c\sqrt{1/2+p}
\end{pmatrix}.
\]

Adding the autonomous sign tag makes an active Hilbert space of dimension 12; it contains the small bright pair and both high singular pairs (some directions are decoupled at p=1/4). The following explicitly protects that **whole active logical space**, not just the orientation bit, using the prime-q generalization of the standard three-share threshold scheme of [Cleve, Gottesman and Lo](https://arxiv.org/abs/quant-ph/9901025). This code is known; the contribution is its error-transparent integration with the actual sign-selected interval clock and reciprocal matter energy. Multi-body error-transparent dynamics more generally have precedent in [Vy, Wang and Jacobs](https://doi.org/10.1088/1367-2630/15/5/053002).

Use q=13 (one logical padding state high in energy) and the three-share code

\[
|j_L\rangle=q^{-1/2}\sum_{x\in\mathbb F_q}|x,x+j,x+2j\rangle.
\]

For any two retained sites s,t, with the remaining site u and coordinates \(y_s,y_t\), their complementary linear decoder maps

\[
(y_s,y_t)\mapsto\Big(j=\frac{y_t-y_s}{t-s},\quad z=y_s+(u-s)j\Big).
\]

For every logical input, that unitary sends the two retained sites to \(|j\rangle\) tensored with half of a fixed maximally entangled syndrome pair; the remaining site retains the other syndrome half and receives no logical information. For any logical observable O, each two-share physical lift \(O_{st}=D_{st}^\dagger(O\otimes I_z)D_{st}\) acts identically on the intact code and preserves it. This follows exactly from the displayed decoding; it applies to matter-clock observables by acting as identity on the syndrome in each matter-energy block.

Let \(n_i\) be the projection onto an occupied share subspace, with an orthogonal vacuum state representing a flagged erasure, and with pair lifts set to zero if either participating share is absent. Then a static occupancy-dependent logical interaction

\[
\boxed{\widehat O=\sum_{s<t}\left(1-\frac23 n_u\right) O_{st}}
\]

acts as O on the intact code (three equal lift contributions of weight 1/3). If exactly one site u is erased, only the complementary pair contributes and its weight is now 1. Thus the decoded logical matter+clock Hamiltonian after loss is precisely the same as before loss. The loss location need not be measured: the occupation flag enters the Hamiltonian automatically. For a sudden one-share erasure map, evolution and that erasure intertwine for arbitrary elapsed time, and the reduced logical dynamics remains unitary even if the retained logical input was entangled with matter. The occupation control is an actual supplied three-share interaction, not a violation of the lower-support continuous-symmetry obstruction.

The intact code is autonomously selected by the commuting generalized stabilizer projectors \(P_X,P_Z\), with \(P_X\) averaging common shift of all three shares and \(P_Z\) enforcing \(x_0-2x_1+x_2=0\). Their product is the exact code projector. The penalty \(\Delta(2I-P_X-P_Z)\) has unit-Delta gap outside the code; switch it off when any site is absent, as represented by the product of the occupancy flags. For positive shifted logical H and Delta exceeding its norm, the encoded clock doublet is the physical lowest pair in each fixed positive E block. These checks and the logical lift are explicit high-support control resources. The encoding map from arbitrary native histories to the six-port invariant active comparator is also supplied, in particular its p-dependent basis. No passive physical loss correction for the full arbitrary-address tape is implied.

## 5. Reproducible verification

In the q=13 implementation an actual sparse 2197-dimensional intact clock Hamiltonian (one fixed E=2 matter block) is diagonalized. Its four smallest energies are 2.9185043905, 2.9627557679, 3.0807594410, 3.1250108184, agreeing with the independently computed logical spectrum to 7.6e−15. The encoded active subspace omits the redundant dark zero ports of the complete clock. Section 2 separately tests the full unencoded comparator including those dark ports. Every physical two-share lift intertwines exactly with the code embedding in both matter-energy sectors.

For the loss tests, start a generic coherent state entangled across the two matter energies and all 13 logical labels. Propagate the actual intact physical Hamiltonian, erase one of the three shares (all three choices at times 0,.19,1.2,2.9,3.4), evolve the actual surviving two-share lift to time 3.4, and only then decode. All 15 tests agree with ideal unbroken logical+matter evolution to maximum amplitude residual 1.22e−12; the remaining syndrome and lost environment factor are input-independent. A negative control retaining the pair weight 1/3 after erasure produces infidelity .893192 for the same state (the clock/matter phase runs too slowly). Thus the unchanged rate is not inferred merely from storage erasure-correction; the occupancy-dependent evolution is essential.

Replay OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python centralclock.py. The code uses NumPy and SciPy and emits the frozen JSON. A globally selected clock branch, a coherent ground-sector pulse/readout, and one flagged-erasure-transparent matter-clock evolution are established in these finite comparators. Unknown coherent perturbations, multiple simultaneous losses, noise on the matter bond, arbitrary physical time-varying geometry, microscopic occupancy switches and universal gravitational coupling remain unresolved. The isolated gap to dark still closes as T grows at fixed proper interval; the code protection is exact against the specified erasure channel, not a finite-temperature self-correcting memory.
