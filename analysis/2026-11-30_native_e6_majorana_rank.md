# The native E6 neutral repair needs two distinct sterile rank conditions

The native E6 cubic leaves two protected neutral Takagi values per family. An added sterile Majorana sector can remove that obstruction. The full Majorana matrix must first lift both sets of sterile modes. Its singlet–singlet subblock then separately determines how many active neutrinos receive mass. In particular, a full-rank, purely off-diagonal sterile pairing can lift the steriles while leaving **all three active neutrinos exactly massless** in this truncation.

## The native cubic identifies the allowed directions

The frozen native cubic restricts to \(-H_u(SH_d+NL)\), with \(N\) labeled \(\mathrm{nc}\) in the field certificate. Its 45 terms contain no term with two \(S,N\) factors. Consequently the three independent symmetric bilinears \(SS,SN,NN\) lie in the kernel of the cubic contraction on \(\operatorname{Sym}^2(27)\), hence in its 351′ summand up to conjugation convention. They can couple to a scalar in the dual Majorana channel. This is a representation and operator calculation. The full \(27\oplus351'\oplus650\) model and its Majorana VEVs have prior treatments. [Native neutral obstruction](2026-11-29_native_neutral_mass_obstruction.md) · [E6 unification and neutral mass matrices](https://doi.org/10.1007/JHEP06(2024)018) · [E6 Majorana scalar channels](https://doi.org/10.1140/epjc/s10052-025-15043-7)

## Two different ranks in the heavy-light hierarchy

Keep the electroweak VEVs \(H_d,L\) zero in the neutral mass sector and align the large singlet VEV along \(S\). This selects the chart with \(N\) VEV zero. Absorb the common overall cubic sign into the coefficient convention. Let \(Y\) be an invertible symmetric family matrix, \(u\) the \(H_u\) VEV and \(s\) the large vectorlike scale. The remaining Dirac blocks are \(uY\) between \(S,H_d\) and \(N,L\), and \(sY\) between \(H_d,H_u\). Add a symmetric sterile Majorana matrix

\[
A=\begin{pmatrix}A_{SS}&A_{SN}\\A_{SN}^{T}&A_{NN}\end{pmatrix}
\]

on \((S,N)\). At \(u=0\), twelve heavy neutral modes in the three-family model require rank six for \(A\), since the vectorlike block contributes only six. A fixed rank defect retains additional states whose Takagi values are \(O(|u|\|Y\|)\) or smaller as \(u\) tends to zero, by the singular-value perturbation bound. This is a necessary condition to remove all extra modes at the chosen high scale. It does not rule out a separate light sterile sector in a different model.

For invertible \(A\), eliminating \(H_d,H_u\) at zero external momentum leaves \(A\) unchanged. The coupling to that pair enters only through \(H_d\), and the \(H_d,H_d\) entry of its inverse block vanishes. Eliminating \(S,N\) then gives the exact zero-energy Schur complement

\[
M_{\mathrm{active}}=-u^2Y(A^{-1})_{NN}Y^T.
\]

The nullities of \((A^{-1})_{NN}\) and \(A_{SS}\) agree. If \(x\in\ker A_{SS}\), then \(A(x,0)=(0,z)\). Invertibility implies that the map \(x\mapsto z\) is injective, and applying \(A^{-1}\) shows it maps into \(\ker(A^{-1})_{NN}\). Conversely any \(z\) in that last kernel gives \(A^{-1}(0,z)=(x,0)\), with \(A_{SS}x=0\). Thus the exact active rank is \(\operatorname{rank}A_{SS}\) for invertible \(Y\), and the nullity of the full neutral matrix is \(3-\operatorname{rank}A_{SS}\). In one family the inverse entry reduces to \(A_{SS}/\det A\). In three families a pure \(SN\) pairing with invertible \(A_{SN}\) gives an invertible six-dimensional sterile block and zero active mass. Adding \(NN\) alone to that pairing leaves this particular zero intact. At least two active masses require rank at least two in \(A_{SS}\). Canonical normalization by invertible kinetic matrices preserves these rank statements.

## Flavor is a separate condition

For a factorized Majorana spurion \(A=X\otimes F\), the active texture is proportional to \(YF^{-1}Y^T\). If the added family structure remains \(F\propto Y\), the effective masses retain the up-sector family texture at leading order. Moreover the full neutral matrix still factorizes into \(Y\) times a five-dimensional neutral matrix, so this alignment conclusion does not depend on truncating the heavy-light expansion. Nonaligned \(F\), extra electroweak VEVs or other symmetry breaking must be derived separately to produce independent flavor. This calculation supplies no scalar potential selecting the Majorana VEVs or normalization of physical Yukawa couplings.

The verifier reads the signed native cubic and field map, checks all four possible ranks of the sterile \(SS\) block by exact rational operations on the 15-dimensional mass matrix, and compares the one-family Schur estimate with full Takagi values at three hierarchies. Run `python analysis/toe_20261130_native_e6_majorana_rank.py`.
