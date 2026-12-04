# Block-reduced directed contour certificates for the two remaining charges

This extends the preceding complete certificates for charges +1, −3 and +2. It exploits an exact, twist-independent Bloch reduction of the native amplitude-zero m=1.5, r=2 Schur family. The magnetic phases depend on x only through the y-wrap factor with exponent iπqx/2. Thus x translation by p is an exact symmetry when qp is divisible by four. For −4 take p=1 and Fourier-decompose into four Gaussian-unit characters; for +6 take p=2 and use the two real sign characters. The Schur matrix dimensions per character are 48 and 96, respectively. The pencil, its two differentiated resolvents, and the seam projectors have the same direct-sum decomposition. Since the conjugating basis is constant in both toron angles, curvature and rank are the sums of the sector curvatures and ranks, not averages.

Each block uses the existing verified contour integration with a checked residual at every solve, one strip bound for z sampling, and the separate x/y analytic strip alias ceiling. In +6, the old magnetic shifts still identify the full family's spectra under toron translations by π, so an adaptive gap proof only needs a square of angular half-width π/2 in x and y, provided both Bloch signs are tested. The z range stays full.

Use the previously pinned native symbol and gap verifier on the Python import path. For reproduction from this directory set:
```sh
export PYTHONPATH=../../spin1_spectra_live_regge_native_winding:../../infrared_observable_crosschecks/roundoff
export OPENBLAS_NUM_THREADS=1
WORKERS=8 python block_grid.py -4 40 40 112 .143
python block_gap6.py 5 1
python block_gap6.py 5 -1
Q6_GAP=5 CHECKER=1 WORKERS=8 python block_grid.py 6 34 34 176 .09
python outer_alias.py
python branch_check.py -4
python branch_check.py 6
```

The q=+6 contour command using gap 5 is valid only if both sign-specific gap cover replays completed successfully. Partial rows do not enclose a full toron mean. The intended final step combines independently bounded curvature averages with the exact magnetic-translation branch restrictions (modulus four for −4 and eight for +6). Positive gap and integer invariants here are for this toron family only; no arbitrary gauge-field homotopy follows.

For the +6 checkerboard with even n, the dual frequencies are n times Z² and its translate by (n/2,n/2). In each coordinate the shifted exponential sum is 2 times exp(−nδ/2)/(1−exp(−nδ)); the combined two-dimensional absolute alias bound is therefore exactly twice the rectangular ceiling (as a bound, not an equality for the actual curvature). Magnetic period reduction makes the effective n in this formula 68, not 34.

The reduced q=+6 gap cover **completed** for both signs, 51,713 examined boxes and 25,857 accepted leaves per sector; it proves strict gap >5. The maximum guarded Gram residual was below 7.951e−5, against margin 2^-9. This replaces the earlier directed floor 3.59375 for this same model. It is valid for the full toron family by the exact Fourier and magnetic-period decompositions. The better gap reduces the inner z- and outer x/y-strip requirements.

## Completed −4 strong certificate

The directed 40×40 toron replay with 112 z nodes gave curvature mean −1 with disk radius 0.276884, and the outer toron-grid alias ceiling is 1.261644. The trace of the projector is 60 with radius less than 0.002087. Divide the rank by the magnetic-cell index 4 to obtain reduced rank 15; the flux is −1/4. Thus the exact magnetic-translation congruence restricts the strong integer to −1 mod 4, and the total radius about −1 is below 1.539. This isolates the **strong index −1**. Without the congruence this particular deliberately coarse grid would not isolate one ordinary integer.

## Completed +6 strong certificate

All 578 points of the 34×34 checkerboard were verified with 176 z samples per Bloch sign. The projector trace has real part 70 with disk radius below .003309. The reduced magnetic-cell rank is 35 at flux 3/8, and the exact congruence gives −1 mod 8. The guarded contour average and analytic checkerboard alias ceiling (below 3.324127) jointly isolate **strong index −1**; see the replayed branch-check output for the combined radius.

Together with the preceding three certificates, all five fixed native toron charges now have directed enclosures isolating the strong integer −1. This is not a certification of arbitrary gauge field paths or a microscopic chiral-fermion mechanism.
