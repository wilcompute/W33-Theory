# A finite-step Wilson domain wall with an exact interface doublet

This is a separate control related to the [parallel regulated Singer walk](https://github.com/wilcompute/W33-Theory/blob/b8a90ca143ea23c9b46c1abd4f7e637306ed3f7f/analysis/TOE_20261205_NATIVE_REGULATOR_BRIDGE.md). The present construction is on its cubic covering lattice, not a claim that a cyclic finite Singer quotient already realizes a physical domain wall. It is a free 3D AIII bulk with a 2D boundary Dirac mode, not an interacting 3+1D chiral gauge theory. See [Schnyder et al.](https://arxiv.org/abs/0803.2786) for symmetry-class topology.

## Palindromic strictly local step

Take mutually anticommuting Hermitian Dirac matrices α₁,α₂,α₃,β and Γ that anticommutes with all four. Let C_j=−iα_jβ, S_j the conditional one-link shift on the C_j=+1 subspace, and B_j=S_j β S_j†. In momentum space B_j=cos(p_j)β−sin(p_j)α_j. Define R=exp[−iθ(m+3)β/2], A_j=exp(iθB_j/2) and

    U = R A1 A2 A3 A3 A2 A1 R.

Each A_j equals S_j exp(iθβ/2) S_j† exactly, hence this is a finite product of onsite and finite-range gates. The palindrome makes Γ U Γ=U† exactly, including nonuniform m(z), because Γ reverses each factor and the list is its own reverse. This is a spectral sublattice symmetry, not axial gauge chirality.

To first order the generator is H=Σα_j sin p_j + β[m+Σ(1−cos p_j)]. Let B=|m+3|+3. Expanding the product in powers of θ and bounding each homogeneous term by the corresponding exponential scalar majorant gives ||U−I+iθH||≤(θB)² exp(θB)/2. Also ||U−I||≤θB by telescoping. The squared H is scalar and multiaffine in the three cosines (the squares from sin² and the Wilson mass cancel); its minimum is the minimum of corner values (m+2r)². At θ=.025 and m=1,−1,−3,−5,−7 the bound gives an all-momentum 0-quasiphase gap and excludes −1. The odd spectral generator K=(U†−U)/(2iθ) has ΓKΓ=−K, and ||K−H||≤θB² exp(θB)/2. The straight Hermitian interpolation from H to K thus stays gapped. The 3D winding of the normalized four-vector (sin p₁,sin p₂,sin p₃,m+Σ(1−cos p_j)), orienting the positive-mass pole with the three sine coordinates, is 0,−1,2,−1,0 for these masses: sum (−1)^r over corners whose mass is positive. This supplies a topological statement for an exact finite step rather than only its small-θ generator.

## Exact zero-quasiphase interface solution

Set transverse momentum to zero, write μ(z)=m(z)+1, and take a single infinite interface between m=−.5 on the left and +.5 on the right. The step reduces to U=M exp(iθB_z) M, with onsite M=exp[−iθμ(z)β/2]. If Uψ=ψ then φ=Mψ satisfies exp(iθB_z)φ=exp(iθμ(z)β)φ. For ζ=(I+exp(iθμ(z)β))φ the equality is equivalent, by the Cayley formula on each side, to

    [tan(θ/2) B_z − tan(θ μ(z)/2) β] ζ = 0.

Both Cayley operations are nonsingular in this regime. Multiplying by β gives a pure conditional one-link shift, since βB_z=exp(i C_z p_z). The C_z=−1 spinor obeys ζ[z−1] = r(z) ζ[z], with r(z)=tan(θ μ(z)/2)/tan(θ/2). Its r_left<1 and r_right>1 give decay in both directions. The opposite C_z sector grows and is excluded. Recover ψ by multiplying ζ by 1/[2 cos(θ μ(z)/2)]. The allowed C_z eigenspace has rank two: an exact normalizable zero-quasiphase doublet at a single infinite interface. This proof is for noninteracting free evolution at zero transverse momentum.

The NumPy/SciPy replay checks the unitary and palindrome identities; a periodic two-wall control gives four small |K| eigenvalues with maximum .0034960, .00014034, and .0000010841 at N=24,40,64, with the next value above .50. At p=.005,.01,.02 their |K|/p is about .99815,.99813,.99807. These finite periodic spectra test hybridization and dispersion; the infinite-interface zero follows from the exact recursion, not simply an eigenvalue tolerance. Run `OPENBLAS_NUM_THREADS=1 python3 replay.py`.
