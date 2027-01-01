# Deterministic family coefficients from ordered tetrahedral records

## Input and scope
Use fixed tree collision amplitude q=1/16 and depth list (2,1,0), with no fitted continuous parameters. The latest parallel [Pass13177](https://github.com/wilcompute/W33-Theory/blob/d9d492e5c0e167fa8c40d0116e0bab841e3c3a7a/analysis/PASS13177_FIVE_PLACES.md) confirms the fixed depth and height 1/8 but finds per-charge depth unsuccessful. We specifically replace order-one complex Gaussian coefficients of [Pass13176](https://github.com/wilcompute/W33-Theory/blob/c9762086ca9890527fe101d103cecf913b93fcbe/analysis/toe_pass13176_depth2.py) by the actual six qutrit vacuum rays in [vacuum_flags](https://github.com/wilcompute/W33-Theory/blob/7903aa760e526c54e04df3e69a58bc9871e24d0f/analysis/rocky_toe_replays/vacuum_flags_20261231/README.md), not substituting a fit for microscopic coefficients.

The E6 27 contains two candidate 5bar slots per family; the heavy pairing removes three of six. The E-twisting mechanism itself is established ([Bando and Kugo](https://arxiv.org/abs/hep-ph/9902204)). The reduced family tensor Y(h) (diagonal 9h, off-diagonal cyclic remaining component) and six rays h_j=omega^(p*j²+k*j)/sqrt(3), p=1,2, k=0,1,2 are existing comparator choices; our coupling to actual geometric records is new. We do not claim that this tensor is a unique physical E6 Yukawa operator.

## Ordered exchange geometry yields a genuine phase

Take the three star edges e_i from one vertex of the tetrahedron and their three opposite edges f_i. The filled rank-three Slater ground state Psi of the uniform tree Hamiltonian is common. Let H_e be the real one-body edge Hamiltonian obtained by doubling the weight of one specified edge. All H_e couple incident edges only. A single simultaneous dwell gives the record Psi_i=e^(-i t H_ei) Psi, where the one-body time evolution acts on all three orbitals. At fixed t=pi/32 (relative quarter phase of the uniform gap16), determinant overlaps between all six synchronous quenches are real to <1e-12. Symmetry explains the cancellation: each ordered edge pair can be exchanged by a tetrahedral permutation, so the overlap equals its conjugate.

Now take consecutive edges around a chosen cyclic orientation and apply two dwells:

    Psi_i = exp(-it H_e(i+1)) exp(-it H_ei) Psi
    Phi_i = exp(-it H_f(i+1)) exp(-it H_fi) Psi.

Their overlaps A_ij=<Psi_i|Psi_j>, B_ij=<Psi_i|Phi_j> are the determinants of 3x3 orbital overlap matrices. The gauge-invariant cyclic Bargmann phase arg(A01 A12 A20) is **-0.42497668369 rad**. Changing time sign conjugates every record, yielding +0.42497668369, with matrix residual <1e-12. This is a new finite model in which an oriented, coherent geometric phase emerges from sequential real local Hamiltonians rather than independent complex random coefficients. See [geometric-phase literature](https://arxiv.org/abs/quant-ph/9907080). The sequence orientation and dwell duration are supplied, not spontaneously selected.

## Deterministic flavor falsification and sparse escape

For attenuation matrix D=diag(q²,q,1) and the geometric record overlaps A,B, use Hadamard products with family tensor Y:
- X(h)=A.*Y(h), W(h)=B.*Y(h).
- M_u=D X(h_u) D.
- Heavy 3x6 table H=[X(h_a)D, r W(h_b)D], with r in {1,1/16,1/8}.
- Shared light nullspace Q from complete QR, with HQ=0 verified to <1e-13 on every heavy table.
- M_d=D [X(h_d)D,W(h_e)D]Q/sqrt(2).

The heavy and Yukawa heights range over all five independent categorical ray choices; no continuous coefficient or parameter is optimized. Models are: bare six rays (A=B=all ones), real static Slater overlaps, common-time single-quench overlaps, and ordered-history overlaps. Compare nine held-over quark targets (five mass ratios, three magnitudes, |J|) using deliberately broad factor-of-three intervals. Exclude zero/rank-deficient or degenerate spectra (relative singular-value spacing <1e-9), for which mixing eigenvectors are not identifiable. Across the original six-ray models and r<=1/8, maximum |Vus| never exceeds .01749 versus target .225, and |J| never exceeds 3.68e-7 versus ~3e-5. Equal height yields at best 8/9, no complete hits. This is a failure of the specific deterministic architecture, not all possible E6 couplings. On the six-ray ordered model at r=1/8, reversing time exchanges the counts of nonzero signed J exactly (3627 versus 3735 forward, 3735 versus 3627 reversed), while leaving the |J| extrema invariant. The fixed orientation may bias a modeled CP sign count, yet is itself an input and both directions together are conjugation symmetric.

A sparse escape: enlarge the six vacuum-selected rays by the three coordinate rays (not winners of the old matter vacuum). This permits texture zeros without adding continuous fit freedom. Exhaust all 9^5=59,049 tuples each at r=1/16 and r=1/8. At r=1/16, best is 7/9. At r=1/8, exactly **four** tuples achieve all nine within factor 3 (after degeneracy exclusion). A genuine passing example is:

| mass/mixing ratio | deterministic value | prior target |
|---|---:|---:|
|u/t|1.5383e-5|7e-6|
|c/t|.0039199|.0036|
|d/b|.00052363|.00095|
|s/b|.00697318|.019|
|b/t|.01634593|.013|
|Vus|.14690757|.225|
|Vcb|.08394688|.041|
|Vub|.00133519|.0037|
|abs(J)|1.44831e-5|3e-5|

This is a finite categorical success, not a blind prediction or a selection theorem. The nearest-in-log-distance candidate is different and slightly outside factor3 in bottom/top; it is retained only as a diagnostic. A sparse ray must be dynamically preferred to turn this into a physical model. The full census covers 219,186 quark tuples including reverse control, 170,676 with identified nondegenerate spectra.

## Full target incompatibility test

For each of the four quark-passing candidates, carry the same exact light nullspace into the leptonic sector. Choose two independent ray heights per charged lepton and Dirac neutrino matrix (81 each), one Majorana height from the nine rays, and use the same prior seesaw rule. That is 59,049 leptonic height choices per candidate, 236,196 in total; 228,096 are finite and nondegenerate after screening. The seven tests are e/tau, mu/tau, tau/b, squared-tangent solar and atmospheric angles, sin² theta13, and neutrino squared-gap ratio.

**No candidate passes all seven**, and each hits at most six. The nearest solutions give atmospheric squared-tangent .1814 or .1929 versus 1.278. This is an explicit counterexample to identifying those four quark successes with a complete flavor solution. Overall, 455,382 deterministic tuples were considered, of which 398,772 have admissible identifiable numerical spectra. Absolute mass scale, gauge coupling normalization, full E6 coefficient dynamics and the physical orientation law remain unresolved.

Run `python overlapflavor.py` (NumPy), writes `overlapflavor.json`. The complete verifier was executed on Linux. The supplementary per-candidate all9 values were then re-evaluated directly. Numeric near-zero values, rank cutoffs and extrema are not exact arithmetic. There is no fitted continuous flavor coefficient, and no claim of laboratory or full-model verification.

Cross-platform reproducibility correction: explicit relative singular threshold 1e-10 replaces the machine-epsilon-dependent rank decision, and values below 1e-12 are treated as numerical zero for the diagnostic nearest-log ranking. The original pass admitted 312 additional essentially rank-deficient quark fits on Linux; the fixed cutoff removes them. All four categorical quark successes and zero simultaneous lepton successes remain unchanged.
