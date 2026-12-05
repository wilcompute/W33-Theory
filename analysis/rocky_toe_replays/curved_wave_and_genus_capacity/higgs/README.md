# Connected global gauge group and a mass-rank gate for the new Tian–Yau Higgs comparator

The [newest parallel spectrum](https://github.com/wilcompute/W33-Theory/commit/5494515621a927e2074d1cd6ae64fab9cd4aab4c) gives the order-three Wilson breaking to the trinification Lie algebra, with three net families per 9-dimensional block and enough vectorlike L multiplets for the chosen two rank-one VEVs. This note works out the connected global group and a necessary matter mass condition. It assumes the usual embedding of the connected trinification subgroup of simply connected E6, and the Hodge multiplicities of that report; it does not recompute compactification Yukawas or solve neutral F and D terms. See the primary [Tian–Yau physical Yukawa calculation](https://doi.org/10.1103/PhysRevD.111.086007).

## The quotient is the usual Standard Model Z6

Take the 27 branching as Q=(3,bar3,1), Qc=(bar3,1,3), L=(1,3,bar3), up to conventional exchanges and dualizations. The kernel of the simply connected trinification cover acting on these blocks is precisely the diagonal cubic center: the three center ratios must all equal one. Since the E6 27 detects its center, it is faithful for the simply connected E6 action, and this is also the kernel of the map to its image in E6.

For the two rank-one VEVs e3 e1^T, e3 e2^T, preserving both forces g_L e3=t² e3 and the first two right basis vectors to have that same phase. The connected stabilizer upstairs is explicitly parameterized by
```
(C, A, t) -> (C, diag(t^-1 A,t²), diag(t²,t²,t^-4)),
C in SU(3), A in SU(2), t in U(1).
```
A triple maps to the diagonal cubic center iff t^6=1, C=t² I3 and A=t³ I2. Thus the connected group is exactly (SU(3)×SU(2)×U(1))/Z6 with the familiar central identification. Charges in units of 6Y are Q=(1,1,−2), Qc=(2,2,−4) and L by columns = two doublets of charge −3, one doublet of charge +3, two singlets of charge 0 and one singlet of charge 6. This fixes the normalization using the quark doublet. Other bundle quotients, disconnected groups, or global conditions imposed beyond this embedding are not addressed.

## More vectorlike states do not by themselves give the vacuum

On the two rank-one VEV ansatz, *all* L flavor matrices have the same left direction and all conjugates have the common conjugate direction. The derivative of each polarized determinant cubic vanishes, even with arbitrary flavor coefficients, because it needs two independent rows (likewise for conjugates). This is the matter-cubic mechanism used by the parallel result. Now let a frozen neutral background induce an arbitrary m×n vectorlike mass matrix M (m counts L, n counts conjugates). The first and second selected right column directions are linearly independent; the matter F terms for the above ansatz require M annihilate both conjugate flavor VEV vectors and M^T annihilate both L flavor VEV vectors. Therefore rank(M)≤n−2. For the reported L candidates this is ≤2 for (7,4) or ≤4 for (9,6), unlike a generic full-rank mass matrix. Pair counts alone do not meet this condition. The bound is only for the stated aligned, matter-cubic and quadratic truncation; it does not rule out a different rank of vacuum ansatz or cancellations involving additional terms. It identifies the neutral-background mass-matrix test to do before inferring a physical Higgs vacuum.

Replay: `python replay.py` verifies the charge lists, central kernel, and saturating rank examples.
