# Why finite positive penalties cannot turn six local waves into two gravitational modes

Supplement to gravity.md of this packet. The 24→5 local overlap lock gives a *constant* dark relative-coordinate mass scale. That success does not extend to energetically punishing the derivative gauge constraints on the new six collective metric coordinates. Work with ordinary independent symmetric h,p and positive free local Hamiltonian for each nonzero Fourier k,

  H0=(p:p+c²|k|² h:h)/2,

and add finite positive penalties α C²/2 + β||D||²/2, C=(kkᵀ−k² I):h, D=p k. This is an explicit alternative to the indefinite trace term of canonical Fierz-Pauli plus exact first-class constraints. It is often tempting to expect finite energetic constraint suppression to remove extra polarizations.

The exact eigenbasis has TT2 (both penalties zero), vector2 (D†D eigen |k|²/2), transverse isotropic trace1 (C†C eigen 2|k|⁴), longitudinal scalar1 (D†D eigen |k|²). The coordinate and momentum penalty operators commute, since C_grad k=0. Consequently the six frequencies squared are

  c²k² (twice),
  c²k²(1+βk²/2) (twice),
  c²k²+2α k⁴,
  c²k²(1+βk²).

All six remain gapless, with the same linear limiting speed c. At fixed positive α,β, the added local energy penalties do not enforce an exact low-energy TT-only phase. In a growing box L, k_min=2π/L; to gap the non-TT modes by a fixed frequency, α and β would need O(L⁴) growth, whereas even fixed relative speed separation costs O(L²). This does not rule out an exact gauge-sector restriction, genuine dynamical gauge redundancy, or stronger nonperturbative interactions that alter the low-energy degrees of freedom; it rules out this ordinary finite quadratic penalty mechanism. The analytic obstruction also applies to any bounded k-analytic finite-range weight multiplying the derivative penalties at k→0. Hamiltonian supplied, no physical gravity claim.

Replay node gravity_penalty.mjs: all 2232 exact operator eigenvector comparisons (floating rational/orthonormal residues) on 124 momentum directions, three radii; residual <1e−12. Sample α=5,β=7,c=1, L=8→512 demonstrates frequency ratios approaching one for all six.
