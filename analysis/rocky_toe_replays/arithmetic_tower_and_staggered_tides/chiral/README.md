# A directed closing in the straight native-to-rectangular match

The comparison at master 764496c uses the 384-active-orbital native model per charge and the standard \(16\times16\) rectangular child lattice, sharing a \(4\times4\) magnetic macrocell and the same represented U(1) flux. On each macrocell subblock, put the six native boundary sites (in the ordered boundary basis used by the native replay) into child positions \((0,0),(0,1),(0,2),(0,3),(1,0),(1,1)\), without spin mixing. Pad the other ten child sites with atomic \(\Gamma_5\) and rescale the active native kernel by \(1/8\). Keep the remaining already-atomic bands separate. Use angle-independent embeddings and the seam gauge for both operators. This tests a definite local straight blend; its failure is not a claim about every orbital assignment, every scale, or all homotopies.

At zero time toron, the common anticommuting onsite time matrix gives a 512×512 complex chiral block \(D\). For charge \(+6\) and fixed represented transverse angles \(x=-1.8305008114425958\), \(y=-0.25837384742226066\), the straight line \(D(s,z)=(1-s)D_{\rm native}(z)+sD_{\rm rectangular}(z)\) has an exact zero within Euclidean radius \(2^{-19}\) of
\[
(s,z)=(0.5547310744713924,\,-0.010004807112317375).
\]
The small numerical singular value used to locate the crossing is not the certificate.

## Directed local proof

Use the rounded singular-vector frames only as invertible coordinate transforms. Check their near-unitarity by residual. In that basis isolate the final scalar by eliminating the 511×511 principal minor. Directed inverse residuals prove the minor gap exceeds .03979994 throughout the disk. Use the approximate real \(2\times2\) Jacobian of the diagonal entry as a fixed Newton preconditioner for the complex Schur scalar \(f\). Directed residual bounds cover coefficient construction, interval-defined gauge phases, products, endpoint Schur-resolve error, the real preconditioner, and the derivative estimates. The Newton map on the disk has Lipschitz bound .021321 and image radius below \(2.139\times10^{-7}\), less than the test radius. Thus it has a unique fixed point there and the exact Schur scalar vanishes. On the circle the original \(D\) has singular gap \(>6.1540\times10^{-7}\). Any smaller continuous perturbation on that circle keeps its nonzero determinant winding and hence forces a closing somewhere inside the disk.

The second replay covers the **actual finite-range active endpoint** obtained by the earlier native atomization with Chebyshev order 128 (time reach at most 255, same spatial reach); it is not limited to the exact rational-in-time Schur comparison. The difference at time zero is constant in the three spatial angles and at most \(6.648\times10^{-8}\) in the chosen normalization. Absorbing it in the directed source bounds preserves the closing inside the same disk; the map contracts by at most .021469 and its enclosed image radius is below \(5.420\times10^{-7}\). The boundary gap is \(>4.9618\times10^{-7}\). The shorter order-62 atomization is not covered by this particular certificate.

## Diagnostic and implication

A coarse longitudinal winding scan at zero transverse angles initially appeared to lose the integer. Finer sampling showed a phase-branch alias: the supposed loss disappeared. The directed witness instead uses nonzero transverse twists. Thus the fixed-transverse one-dimensional check is insufficient for the actual bulk path. This is an obstruction to this interpolation with quantitative margins; agreeing invariants still allow an alternative path. A useful next construction is an explicit pairing of the two-dimensional occupied transfer projectors, with a certified lower bound on the restricted intertwiner before lifting back into the full supercell.

Reproduce using the existing directed Gaussian-rational native Schur implementation on the import path:

```sh
export PYTHONPATH=../../infrared_observable_crosschecks/roundoff:../../spin1_spectra_live_regge_native_winding
export OPENBLAS_NUM_THREADS=1
python directed_root.py
python directed_root.py --atomized
```
