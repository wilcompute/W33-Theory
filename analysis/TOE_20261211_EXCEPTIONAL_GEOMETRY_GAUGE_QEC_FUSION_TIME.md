# Exceptional geometry, gauge topology, QEC, fusion and modular time — 2026-12-11

Scope: focused continuation of the preceding free FCC/D4 Wilson degree pass.
Reviewed 35 recent commit summaries and targeted source files, not the complete
weekly patch corpus. No existing files modified. All three scripts replayed
successfully on TheHeavyCrown after fast-forwarding master (exit 0).

## Exact geometry/QEC
- Normalized F4 root directions (two dual 24-cells): spherical 7-design;
  axis eighth-moment residual 1/256. Commensurate D4 shells of squared
  lengths 2 and 4, per-bond weights 8:1, leading-normalized scalar Fourier
  kernel k^2 - k^4/10 + k^6/180 + O(k^8). A subsequent literature search
  surfaced a Dec 2026 report explicitly describing the same 8:1 construction:
  https://www.academia.edu/183140449/Exact_D_4_F_4_Spherical_5_Design_and_Positive_Weight_8_1_Symanzik_7_Design_Isotropy_Axis_B_GW170817_UHECR_Cherenkov_Stratum_Lifts_and_Euclidean_Wick_Rotation_Quarantine
  Treat this as an independent reproduction, not priority.
- Scalar continuum stress from moment tensor; central-force displacement
  symbol full rank at nonzero k. No graviton or real-time positivity derived.
- Corrects scope of analysis/w33_gkp_clifford_coherence.py: 1152 orthogonal
  automorphisms, only 96 symplectic for fixed canonical J, 96 antisymplectic.
  All six discriminant permutations have 16 passive symplectic lifts.
  Canonical Weyl normalization sqrt(2*pi)*D4 encodes one qubit, not two
  qutrits. sqrt(pi)*D4 fails symplectic integrality in [q,p]=i convention.
  Stabilizer phase choices and finite-energy logical operations need separate
  verification. No active symplectic group census claimed.
- Torus R^4/(L D4): mod2 H1 and H2 images have order 576 (full group),
  48 (passive symplectic group). Full image is parabolic preserving
  two-dimensional mod2 Gram radical, canonically identified with
  D4*/D4 by doubling. No fault-tolerant transducer demonstrated.
  External toric code: https://www.mdpi.com/2624-960x/8/4/116

## Finite-volume gauge index
At mu=1 with unit flux in each of two coordinate planes of the D4 basis,
q=+/-1 yields index -1 at L=2,3,4; gaps 0.0716684,0.5023758,0.7014660.
q=0 yields index 0. L=3 SU2 perturbation eps=.03 gives index -2,
gap .5014117, max based-loop commutator norm .2719741,
perturbation norm .0458344, analytic bound .1448528 < initial gap.
Bound: sum of 12 oriented-link terms and adjoints, gamma(root) norm sqrt2,
link difference <= eps, denominator 12. Root-SU2 branching gives embedded
SU3/Spin10/E6 indices -2,-8,-12, not generic exceptional gauge simulations.
Fermion determinant alone is unbounded below at |mu|->infinity; no vacuum
selection, full interacting index theorem or continuum chiral measure claimed.
Free D4 context: https://arxiv.org/abs/2611.40592

## Fusion and time
Known level-one G2/F4 Fibonacci pair, E8 conformal embedding:
https://arxiv.org/abs/1901.09043. Verified 27 admissible pentagon blocks
(max residual 1.11e-16) and 24 signed block-braid hexagon checks
(3.14e-16). Diagonal multiplication channels (1,0,0,1) fixed by F tensor F;
conjugate braiding cancels. E6 pointed Z3 bicharacter identities and S
unitarity verified. No derivation of level selection or category from cubic.
Modular time context https://arxiv.org/abs/gr-qc/9406019.
For rho_g proportional to exp(-g ZZ), identical local states I/2 for all g,
probe |0+> QFI=4g^2, own-state QFI=0, commutator norm 2|sin(2gt)|.
Commuting ZZ chain confines support to closed one-neighborhood indefinitely.
No universal time scale or Lorentz cone derived.

## Replay
python analysis/toe_20261211_exceptional_geometry_qec.py
python analysis/toe_20261211_d4_embedded_gauge_index.py
python analysis/toe_20261211_exceptional_fusion_modular_time.py
All pass on the workstation (three scripts together, ~15s including fetch).
Full repository test suite not run.
