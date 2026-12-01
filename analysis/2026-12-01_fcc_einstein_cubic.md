# Einstein cubic on the FCC cone and the first completion across its cutoff

The [continuum field map](2026-12-01_fcc_continuum_vertex_pullback.md) transports the free FCC graviton and scalar and photon interactions to canonical continuum form inside a protected chart. This calculation adds the Einstein–Hilbert cubic graviton vertex. It obeys the off-shell cubic Ward identity even when its three-leg cutoff partially suppresses the vertex. At the next order a quartet with protected individual momenta exposes a failure of the naive cutoff. On that fixture, eliminating the discarded continuum graviton channel generates a quartic exchange term and an induced gauge transformation that restore the Ward identity.

The continuum self-coupling is imported here. The result gives a concrete low-sector completion on one off-shell momentum configuration. It does not derive the microscopic theory or a globally closed interacting FCC action. [Deser, *Self-Interaction and Gauge Invariance*](https://arxiv.org/abs/gr-qc/0411023)

## The Einstein cubic and its FCC Ward identity

Use the Einstein–Hilbert first-derivative form, up to a total derivative,

$$
2\sqrt{-g}\,g^{\mu\nu}
(\Gamma^\rho_{\mu\sigma}\Gamma^\sigma_{\nu\rho}
 -\Gamma^\rho_{\mu\nu}\Gamma^\sigma_{\rho\sigma}).
$$

The common flat volume factor is suppressed. The replay expands the inverse metric and density, and polarizes the term of degree three as \(C_3\). The factor two makes the polarized quadratic term agree with the repo's Fierz–Pauli Hessian \(K_{\rm FP}\). The quadratic and cubic checks use off-shell covectors and independent tensor polarizations. Let \(k\) be the displacement covector. The linear and first nonlinear variations are

$$
\begin{aligned}
(\delta_0 h)_{ij}(k)&=i[k_i(g\xi)_j+k_j(g\xi)_i],\\
(\delta_1 h)_{ij}(k+p)&=i[(\xi\cdot p)h_{ij}
             +k_i(h\xi)_j+k_j(h\xi)_i].
\end{aligned}
$$

The off-shell identity is

$$
C_3(\delta_0h,a,b)+
\langle K_{\rm FP}b,\delta_1a\rangle+
\langle K_{\rm FP}a,\delta_1b\rangle=0 .
$$

Apply the existing FCC congruence to transport the three tensor arguments and the gauge parameter. Transport the nonlinear variation back through the inverse edge map with the five shape-coordinate variations set to zero. The pulled-back cubic and first nonlinear transformation carry the same symmetric three-leg weight. Multiplication by this common weight preserves the cubic Ward identity, including in the smooth transition region. A check with cutoff weight \(1/2\) compares two nonzero terms of magnitude about \(20.31\) and obtains an absolute residual below \(2\times10^{-12}\). At unit weight the original FCC displacement identity and continuum cubic are recovered.

## Intermediate momenta expose the cutoff at fourth order

In the continuum parameter chart, the bracket determined by the first-order commutator at flat background is the usual vector-field bracket multiplied by the three-leg weight. On one-dimensional Fourier vector fields, suppressing the common \(i\), the bracket coefficient is \(q-p\). For input phases \(7/10,3/5,-13/20\), all three legs are protected and the total is protected. The first intermediate sum \(13/10\) lies outside the cutoff, and the other two intermediate sums remain protected. The ordinary Jacobi terms here are \(39/200,-15/16,297/400\). Removing the first term gives a nonzero coefficient \(-39/200\). The naive projected, field-independent parameter bracket therefore fails Jacobi. This witness leaves room for a field-dependent bracket or higher operations.

There is also a direct action variation. Take one gauge mode and three tensors with respective spatial Fourier phases \(0.7,0.6,-0.65,-0.65\) along one primitive axis and zero time phase. The continuum Einstein quartic comes from the next terms in the same metric expansion. With all quartet inputs protected, a simple product weight on the quartic would leave it unchanged. The term \(\delta_1 S_3\) instead loses the \(0.7+0.6\) channel. The complete continuum quartic Ward residual on the fixture is \(3.3\times10^{-14}\). The naively filtered residual is \(0.51944\). Smoothness of the cutoff at its boundaries cannot fix this witness because only exact zero and unit weights occur.

## Tree elimination supplies a missing channel and transformation

Consider a comparison construction that retains the discarded off-shell continuum channel \(t=k+p\) as an auxiliary high field before eliminating it. In a fixed orthogonal gauge complement, write \(P\) for the projection and \(J_{qr}\) for the cubic current sourced by the two other low fields. Its quadratic-order response is

$$
h_{qr}^{\rm high}=-(P K_{\rm FP}P)^{-1} P J_{qr}.
$$

The inverse is on the six-dimensional gauge complement at the sampled spacelike \(t\); there is no pole there. Eliminating the mode gives the tree quartic exchange contribution between pair currents. Its linear variation with the chosen gauge leg is \(C_3(\delta_0h,a,h_{qr}^{\rm high})\). On the fixture it reduces the residual from \(0.51944\) to \(0.40371\). The action term by itself leaves an off-shell discrepancy.

The effective low-field gauge transformation also changes. It contains the low part of \(\delta_1(\xi,h_{qr}^{\rm high})\), plus the effect of the compensating high displacement needed to remain in the chosen gauge slice. Explicitly, split \(\delta_1(\xi,a)\) at momentum \(t\) into its transverse part and a pure high displacement \(\delta_0\Theta\). The compensating contribution uses \(-\delta_1(\Theta,b)\) and \(-\delta_1(\Theta,c)\) when those products are low. Their variation of the low quadratic action gives the remaining terms required by the cubic identity. Including the induced contact and both transformation contributions reduces the residual to \(5.1\times10^{-14}\).

This shows why deleting a channel via a cubic cutoff differs from eliminating it in an action with symmetry. The auxiliary comparison channel uses the continuum Einstein operator at \(t\), outside the original matching chart. Its choice and its gauge treatment are explicit. Extending the repair to all crossings, including timelike or on-shell discarded channels, and making the field-dependent algebra and quantum measure consistent remain open.

Run the [replay](toe_20261201_fcc_einstein_cubic.py) to regenerate the [cubic Ward, Jacobi and quartic completion certificate](../data/toe_20261201_fcc_einstein_cubic.json).
