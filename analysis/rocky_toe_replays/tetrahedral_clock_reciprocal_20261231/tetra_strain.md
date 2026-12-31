# Exact anisotropic strain invariant of the tetrahedral volume clock

Extends tetra_clock.py and earlier spin-frame response. Consider four spin-one SU(2) irreps in their three-dimensional global singlet. Opposite pair scalars are identical there. A=J0·J1, B=J0·J2, C=J0·J3 have sum −2I, and each spectrum −2,−1,1. Let X_i=A_i+2I/3 and anisotropic edge perturbation D=sum δ_i X_i with sum δ_i=0 (opposite edge weights combine in this sector). Normalize oriented volume Y=χ/sqrt(3), eigenvalues −1,0,1. The unperturbed clock gap is ω and H=ωY+D, scalar offset removed.

By permutation symmetry the anisotropic operators transform in the real two-dimensional S4 quotient representation. Tr Y² D vanishes, since Y² invariant and D has zero component under the permutations. Tr Y D² also vanishes because Y is imaginary antisymmetric in a real singlet basis and D² real symmetric. The real symmetric pair traces yield Tr D²=7 sum δ_i²; the permutation-invariant cubic polynomial is proportional to δ1δ2δ3 on the zero-sum plane. Setting δ=(2,−1,−1) gives D=3X1 and Tr D³=60, so coefficient 30. Consequently

 Tr H²=2ω²+7 sum δ_i²,
 Tr H³=30 δ1δ2δ3,
 λ³−(ω²+7 sum δ_i²/2)λ−10δ1δ2δ3=0.

The clock is *exactly equispaced* for every amplitude in any strain direction where one of the three effective anisotropies vanishes. If δ=(2a,−a,−a), the middle level is −20a³/ω²+O(a⁵), while the average gap shifts by 10.5a²/ω+O(a⁴). Thus the first-order anisotropic frequency shift vanishes; quadratic change is common to the gaps, while spacing asymmetry first appears cubically.

150 random stress controls, 24 exact zero-product directions, and six small-strain controls verify these identities. At ω=1, a=.00625 middle/a³=−19.98361 and average gap shift/a²=10.49785. The free spin-one volume spectrum agrees with preceding independent Fock result. The bare clock's microscopic splitting scales like t³/U² but ordinary edge inhomogeneity enters at t²/U. Hence relative microscopic anisotropy generally needs to be small compared to t/U; symmetry cancellation is not a proof of arbitrarily robust timing. These strain parameters describe couplings, not a fully dynamical gravitational metric or gravitational redshift law.

Replay python tetra_strain.py.
