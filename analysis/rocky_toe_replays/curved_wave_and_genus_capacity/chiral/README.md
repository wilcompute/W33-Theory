# Chiral detours: rotated straight paths still close, but the rectangular cap can be flattened locally

The starting point is the [directed common-supercell counterexample](../../arithmetic_tower_and_staggered_tides/chiral/README.md). We used the same charge-six orbital assignment, magnetic cell, atomic padding, and (1/8) native normalization. We also checked the incoming [genus-changing stabilizer and Tian–Yau result](https://github.com/wilcompute/W33-Theory/commit/5494515621a927e2074d1cd6ae64fab9cd4aab4c). Its independent Wilson-spectrum selection on a compactification does not fix this interpolation of microscopic regulators.

## The tested complex detours fail

In the time-zero chiral block, replace the straight (D_s=(1-s)N+sR) by (D_s=(1-s)N+salpha R) with unit complex (alpha); from (alpha R) one could otherwise rotate to (R) without changing any singular values. This is a genuine different finite-range Hermitian path after reconstructing the lower block as the adjoint. The same two transverse twists as the baseline, held fixed, suffice for exact failures in both directions:

| Exact unit rotation (alpha) | root center ((s,z)) | Newton contraction upper | singular gap lower on boundary |
|---|---|---:|---:|
| ((399+40i)/401) | ((.545289241071,.008787417189)) | .032989 | (7.5542	imes10^{-7}) |
| ((99-20i)/101) | ((.638357701841,.016933119283)) | .044761 | (6.2585	imes10^{-7}) |

Both root disks have radius (2^{-19}). Their complementary minors have gaps (>.01540) throughout; image radii (4.215	imes10^{-7}) and (4.810	imes10^{-7}) strictly map into the disks. The code builds exact rational rotations with outward allowance for converting and multiplying their coefficients. Inverse residuals, near-unitary coordinate bounds, and a scalar Schur complement prove the roots rather than relying on plotted small singular values. The constant perturbation from order-128 native atomization (actual time range 255) is included. Thus the gap closing survives a simple nonzero complex-phase bypass and also any sufficiently small perturbation on the corresponding enclosing boundary. This does **not** show that all scalar phases or arbitrary coefficient trajectories, different orbital embeddings, or genuine projector-pairing paths fail.

The separate `scan.py` probes a broad phase range allowing all three spatial twists to vary; most phase rays have convincing numerical zeros. This is a diagnostic only, and no positive minima in that local search are all-toron lower bounds.

## A positive all-toron reduction of the rectangular endpoint

Use the same constant chiral basis as the finite rectangular comparator and write (S_0) for its onsite Hermitian involution. With (t,z) the time and longitudinal torons, respectively, the full Hermitian symbol is a time-diagonal anticommuting term of magnitude (sin t), plus the chiral offdiagonal block
[
D(t,z)= D_0(z)+ (1-cos t)S_0,qquad
D_0(z)=H_0+(1-cos z)S_0+isin z,I .
]
Here (H_0=K_2(1)) is the 512×512 Hermitian transverse Wilson kernel. All operators also depend on charged transverse twists. The sharp one-plane Wilson gap estimate used in the [exact strong-index check](../../conditional_photon_auxiliary_gravity/strong_rect_cert.md) yields (sigma_{min}(H_0)>1/2): with the uniform (16^2) fine flux, the charged plaquette defect is (epsilonle 2pi(6)/16^2<.148), so (H_0^2ge1-5epsilon>1/4). Wilson coefficients give (|H_0|le6). At (z=pi), or at (t=pi) for any z, at least 2 units of positive Wilson mass have been added. After left-multiplying by (S_0), the Hermitian part is ≥1 since the Dirac differences are anti-Hermitian and the sum of two unitary cosine shifts is at most 2. The scalar (isin z) term stays anti-Hermitian after multiplication by (S_0).

Let (b_w=(1-cos w)/2). First deform only the (t=pi) cap of (D=(1-b_t)D_0+b_t D_pi) from (D_pi) to (S_0) by a straight line. Next deform the Hermitian (z=pi) cap within (D_0) from (H_0+2S_0) to (S_0) the same way. Keep (isin z I) and the time-diagonal (sin t) term throughout. Finally flatten the (z=0) cap from (H_0) to the finite polynomial (p_{128}(H_0/6)), where
[
p_n(x)=x\sum_{j=0}^{n}{\binom{2j}{j}\over4^j}(1-x^2)^j .
]
The derivative is ((2n+1)\binom{2n}{n}4^{-n}(1-x^2)^n), so on the retained positive spectrum the minimum follows by evaluating at (x=1/12), where (p_{128}>.81961). The analogous negative spectrum has the reflected bound. This path changes neither occupied nor unoccupied eigenvectors of the (z=0) cap. It has transverse reach at most 257 fine cells and unit range in z and t.

The whole 4D bound is explicit, not a thick toron grid. For (|sin z|ge1/4) the scalar imaginary term controls the (t=0) chiral gap. If it is smaller, the weight of the far cap is <(1/60), and the Hermitian difference of the two z caps has norm at most 7, so the nearby cap gap stays above (1/4). At (|sin t|ge1/16) the anticommuting time term controls the full gap; otherwise the far time cap weight is <(1/512), and their difference has norm at most 16, so the cap floor (1/4) suffices. Thus every stage has full gap at least (1/16) at **all four torons**, including the seams. These are fixed uniform-background Hamiltonians, not a proof for arbitrary gauge disturbances.

This leaves the comparison with an explicit transverse projector instead of adding more endpoint interpolations blindly. If common-cell projectors (P,Q) can be identified with (sup|P-Q|<1) after a candidate intertwiner, the exact flat-reflection blend has squared gap at least (1-sup|P-Q|^2) because ([(1-s)(I-2P)+s(I-2Q)]^2=I-4s(1-s)(P-Q)^2). This is a certification target for a truly different detour, not evidence that the matching intertwiner has been found. For general direct rotation of projections compare [Kato, Perturbation Theory for Linear Operators, §I.4.6](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kato1.pdf#page=57).

## Replay

From this directory in the repository:

```sh
export OPENBLAS_NUM_THREADS=1
export PYTHONPATH=../../infrared_observable_crosschecks/roundoff:../../spin1_spectra_live_regge_native_winding:../../strong_index_worldsheet_regge_range
python scalar_rotation_cert.py positive --atomized
python scalar_rotation_cert.py negative --atomized
python caps.py
python scan.py
```
