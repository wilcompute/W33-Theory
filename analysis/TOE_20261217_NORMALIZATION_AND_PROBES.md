# Normalized tensors, forbidden couplings, logical phases and a spin-two test

Base be23598cc. Companion to [thermal selection](TOE_20261217_THERMAL_SELECTION.md). These calculations test separate hypotheses. No identification of the vectorlike thermal sector with supersymmetric compactification matter is assumed.

## What can be normalized on this geometry?

[Calculation](toe_20261217_canon.py), [all 56 independent entries per tensor](toe_20261217_canon.json). For a computable comparison keep the actual quotient intersection tensor from [the curved model](TOE_20261216_CURVED_RESPONSE.md), and use the standard embedding in the Kähler sector. This changes the gauge bundle. It supplies six Kähler-sector fields, in the representation convention of [Ishiguro et al., equations 2.3–2.7 and 4.3](https://arxiv.org/abs/2402.13563). It does not give the three nonsplit families. Work at classical large radius and strip off the common dilaton and external gauge normalization.

Take V=κ(J,J,J)/6, τ=κ(J,J,−)/2 and K=(ττᵀ/V²−κ(J,−,−)/V)/4. With K_ks=−log(8V), the matter metric is exp(K_cs/3)(8V)^(1/3) K. Choose the upper triangular frame F satisfying Fᵀ K F=I. Canonical normalization cancels K_cs and yields

    Y = κ(F,F,F)/(8V).

Check it both ways at 200 times the [chamber ray](toe_20261217_chamber_charges.json), at twice that scale and at the symmetric comparison point. Entries use Cholesky ordering. The eigenvalues of the contracted Gram Y_ikl conjugate(Y_jkl) are approximately 1.57191, 1.72876, 1.89916, 1.90163, 2.86222, 3.45196 on the chamber ray. The symmetric point gives 5/3 four times, 8/3 and 3. This shape dependence survives canonical normalization. The unit radial vector h=F⁻¹(2J/√3) gives exactly

    Y(h) = (3hhᵀ−I)/√3.

This follows directly from KJ=τ/(4V) and homogeneity. Its singular-value ratio is 2:1:1:1:1:1 everywhere in this classical cone. Radial alignment cannot generate a large hierarchy here.

For the actual two-arrow extension the [prior metric formula](TOE_20261217_ROTOR_MEMORY.md) and [matter homotopies](TOE_20261215_NATIVE_CUT_AMPLITUDE_RECURSIVE_FAULTS.md) still require a particular complex structure, a pair of extension classes satisfying the cup obstruction, and the harmonic matter metric. The relative coefficient is Γ_hol det(K_12)^(3/2)/det K in that convention. Even fixing the wall data does not specify the arrows. For fixed first arrow the second lies in a kernel of dimension at least six, with Γ quadratic on that kernel. Over the complex numbers it must vanish for some nonzero choices. Nonvanishing elsewhere requires evaluating the matter product. Neither the six-field calculation nor the earlier singlet pencil evaluates it. No measured masses or mixing parameters have been derived.

## A selection rule with a measurable algebraic consequence

[Operator and projection verifier](toe_20261217_rtest.py), [output](toe_20261217_rtest.json). In the supersymmetric interpretation use separate matter Ψ and Higgs H copies. The same-cubic light projection in [the earlier calculation](TOE_20261217_CONTINUOUS_PHASES.md) would permit Ψ³. Take the established [Z4 R symmetry](https://arxiv.org/abs/1009.0905) with matter charge 1, Higgs charge zero and superpotential charge 2. Then ΨΨH and the Weinberg operator are allowed, whereas Ψ³, Ψ⁴ and a bare Higgs mass are forbidden in the symmetry limit. This is an imposed symmetry. Ordinary matter parity alone does not remove Ψ⁴.

The script checks uniform charges up to order 24. With even order N, odd matter, complete matter multiplets and just the MSSM Higgs pair in the light doublet sector, the SU(3) and SU(2) mixed R anomalies differ by two. Universality requires N/2 dividing two. With these assumptions the candidates reduce to order four and matter charge 1 or 3. A mass matrix with off-diagonal entries a,b between charge-zero and charge-two triplets has vanishing zero-zero inverse block. With diagonal breaking c,d it becomes d/(cd−ab), so dangerous heavy exchange is sensitive to R breaking. This assumes appropriate massive partners. It does not solve doublet-triplet splitting, all anomalies, or FI cancellation. In particular [the repository's orbifold parity failure](../papers/forty_points/sec09_physics.tex) concerns a different set of vacua and is not cured by this imposition.

At fixed canonical site metric take the neutral Higgs pair v and two candidate down-type Higgs components. Form W with rows the allowed down-quark and charged-lepton couplings to this two-dimensional Higgs space after projecting to light matter. The light color and weak vectors are normalized kernels of rows (a,b), hence proportional to (b,−a). Both W rows have unit norm in units of the original coupling. The lepton row is the antisymmetric contraction with the light weak vector. Consequently the magnitude of the determinant is the down row contracted with that vector, which is exactly the earlier forbidden amplitude stripped of its superpotential coefficient,

    p=|det W|=2|v₁v₂| |sin((x_i−x_j)/2)| / ||v||².

This survives as a relation among allowed couplings even when the matter-only operator is forbidden. For a unit down Higgs direction the two squared coupling magnitudes sum to a value in [1−√(1−p²),1+√(1−p²)] by the singular values of W. The script tests all 2160 assignments at the same three angles for two choices of neutral VEV ratio. For equal magnitudes and the t=0.02 example p is 0.506752 or 0.873734. The angles are transposed into each chart for the algebra test. Dynamical stability was tested in one chart only. These are high-scale normalized model ratios, not individual measured Yukawas. Rigidly combining the toy thermal particle content and this supersymmetric selection rule would require a new loop calculation.

## The quantum memory can hide the entire graph

[Holonomy calculation](toe_20261217_holocycle.py) and [logical representatives](toe_20261217_holocycle.json). For the previous [120-qubit CSS Hamiltonian](TOE_20261217_ROTOR_MEMORY.md), rotate a support word w by U(t)=exp(−it Σ_{j in w} P_j/2) with P=X or Z. Conjugate the check Hamiltonian by U(t). The instantaneous gap is unchanged, and the ground-space projection of the generator is zero by single-error detection. At t=π a normalizer word closes the Hamiltonian loop and gives its logical Pauli up to phase in the adiabatic limit.

The 45 individual coefficient defects span all eleven logical X actions. The 21-dimensional binary kernel of the X check pairing within the grid code supplies eleven independent logical Z actions after reduction. Yet all 40 triad defects of weight 36 are stabilizers for both axes. They and their pair products are logically invisible.

Keep the 540 Z checks, change the X checks to global parity and twelve independent grid-code words found by a seeded search. The new X span meets the ten-dimensional hull in exactly the all-ones line. All X check columns are distinct, global parity excludes odd Z errors, and 1946 weight-four logical Z supports remain. The X distance remains 16 by the original code minimum and explicit surviving words. The new code is again [[120,11,4]] with 40 distinct triad actions spanning nine logical X bits. This changes the physical checks. The earlier barrier does not carry over.

The hull is doubly even. The Boolean function q(w)=weight(w)/4 mod 2 on it descends modulo complement since 120/4 is even. Triad XORs have weight 60 on the 240 edges and 48 on the 540 nonedges. Thus q of the pair is exactly the graph adjacency bit. The graph has binary rank ten. Boolean inversion on the nine logical coordinates gives 9 Z, 7 CZ and 39 CCZ terms, checked on every hull word. This is a logical circuit for a non-Clifford phase oracle. There is no claim of physical transversality or a fault-tolerant implementation of that oracle.

## A linear gravity test with a conditional laboratory constraint

[Spin-two verifier](toe_20261217_spinprobe.py) and [wave and force data](toe_20261217_spinprobe.json). Reconstruct adjacency from the logical phase oracle. Assume a four-dimensional Minkowski background with one linearized Einstein kinetic term per vertex, equal Planck factors and graph Laplacian Fierz-Pauli mass mixing μ² L. These are additional hypotheses. The previous graph heat dimension stays below four.

The exact Fourier-symbol nullities for massless off-shell, massless null, massive off-shell and massive on-shell probes are 4,6,0,5. Subtract the four gauge directions on the massless shell. Orthogonal diagonalization gives two massless polarizations plus 39 massive tensors with five each. The two massive levels have masses √10 μ and 4μ with multiplicities 24 and 15. Transverse traceless propagation obeys h''+(k²I+μ²L)h=0 with conserved quadratic energy. The test uses μ=1, k=0.7, single-site initial displacement and zero velocity. It checks the equation at 101 times. The model does not derive four dimensions or establish a consistent nonlinear multigravity completion.

For the same normalized internal source and detector profile p, linear unscreened static exchange gives

    V(r)=−G_N m₁m₂/r [1+α₁ exp(−√10 μr)+α₂ exp(−4μr)]
    α_j = (160/3) pᵀ P_j p.

Here P_j are the two massive spectral projectors. The coefficient includes the massive-to-massless conserved-source trace factor (1−1/3)/(1−1/2)=4/3. Uniform profiles decouple completely. Single-site sources give (32,20). Uniform support on any four-clique gives (12,0). With u uniform and c the clique distribution, p=u+(c−u)/√12 gives exactly (1,0). This profile is selected for direct comparison. [Lee et al.](https://arxiv.org/abs/2002.11761) give a 95 percent upper range of 38.6 micrometres for unit strength. For that one case √10 μ must exceed roughly 5.11 meV in natural units. A two-range fit needs instrument geometry and likelihoods. [Nonlinear screening](https://arxiv.org/abs/1304.7240) could also change the inference. Neither μ nor the profile is fixed by the code.

## Replay order

Use Python with NumPy and SciPy, plus SymPy for the operator and gravity checks. Run analysis/toe_20261217_ followed by each stem and .py. The stems in dependency order are cw, vacua, trapping, cooling, independent, frw, canon, rtest, holocycle, spinprobe. The [thermal note](TOE_20261217_THERMAL_SELECTION.md) distinguishes the preliminary entropy benchmark from the gas calculation. Each script writes its matching JSON. The source inputs at be23598cc should remain present.
