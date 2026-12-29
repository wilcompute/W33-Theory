# Causal qutrit action–angle rods: exact inverse spectral metric, and a real-frame obstruction

Intake: preceding dec29x novel packet (general Stinespring binary port gives nine canonical pairs, six commuting nested-trace branch coordinates, fractional curvature on forgotten-input projector quotient). Incoming b11fa512db1b149e07c76b350735f5772be61e35 is a Pass 13139 reservation with no file changes. Its themes of round light, five-letter space and self-made alphabets are distinct; no result credited prior to arrival. Repo context includes [earlier random-unitary flagged metric](https://github.com/wilcompute/W33-Theory/blob/1f7ebb7651a3912ad4ca0f5d3a39bcba7b9640e5/analysis/rocky_toe_replays/finite_causal_metric_20261229/channel_record_geometry.md) and root's reciprocal optical rod reduction; this pass continues the general binary-port result rather than assuming random-unitary flags.

Mathematical precedents: [Kostant and Wallach, Gelfand–Zeitlin theory from the perspective of classical mechanics I](https://arxiv.org/abs/math/0408342), [Guillemin–Sternberg Gelfand–Cetlin quantization](https://doi.org/10.1016/0022-1236(83)90092-7), [Jakovčević Stor, Slapničar and Barlow, symmetric arrowhead eigenvalue decomposition](https://doi.org/10.1016/j.laa.2013.10.007), [Singular fibres of the Gelfand–Cetlin system](https://arxiv.org/abs/1803.08332). Standard non-Abelian geometric phase framework: [Wilson loop and Wilczek–Zee phase from a non-Abelian gauge field](https://www.nist.gov/publications/wilson-loop-and-wilczek-zee-phase-non-abelian-gauge-field). We apply known inverse spectral and integrable-system structures to an actual causal Stinespring phase space, and derive a separate real-frame obstruction through the native polar overlap connection. We do not claim first discovery of these standard mathematical constructions.

## 1. An exact metric from six commuting spectral records: three rods with a tetrahedral Gram

A single temporal qutrit with retained binary environment admits exact normalized isometry chart V=[S;Z], S=sqrt(I−Z†Z), with Z a complex 3×3 contraction. Q=S² is the unnormalized upper-branch density (the output/environment projector top block). Use actual eigenvalues rather than powers of traces of the three nested principal blocks Q_1,Q_2,Q_3. Denote the six eigenvalues as

    b=(ν, μ1,μ2, λ1,λ2,λ3).

On the open strict-interlacing chamber,
1>λ1>μ1>λ2>μ2>λ3>0 and μ1>ν>μ2. These six coordinates Poisson commute, by the nested trace argument in the prior packet or using their embedded spectral-projector gradients. They are independently measurable from retained branch tomography, not six simultaneously sharp quantum observables on one prepared unknown state: the classical parameter Poisson bracket is the Berry-induced bracket.

There is an elementary inverse spectral construction that turns these six actual branch coordinates into a real positive-definite matrix R. First set

    R_2 = [[ν, a],[a, μ1+μ2−ν]], a = sqrt[(μ1−ν)(ν−μ2)]>0.

Choose its two real normalized eigenvectors in descending eigenvalue order, with first component positive, as columns of U_2. In that eigenbasis select the next border coefficients

    w_i = sqrt[ - product_j(μ_i−λ_j) / (μ_i−μ_(3−i)) ] > 0,
    v = U_2 w,
    c = sum λ_j − sum μ_i,
    R = [[R_2, v],[v^T,c]].

Each radicand is strictly positive by interlacing. To prove the spectrum, in the basis where the upper block is diag(μ), the characteristic polynomial is
(t−c)prod_i(t−μ_i)−sum_i w_i² prod_(j≠i)(t−μ_j).
It agrees with prod_j(t−λ_j) at t=μ_i; leading and next-leading coefficients agree by the trace choice. The remaining difference has degree ≤1 and two distinct roots, hence is identically zero. R's principal spectra are exactly b and λ∈(0,1) prove 0<R<I. The maps b→R and R→b are inverse analytic maps on the chosen sign chart, hence six independent metric coordinates, not an arbitrary affine calibration.

Take three rods r_i=sqrt(R)e_i. At the real section of the isometry with Z0=sqrt(I−R), the actual upper branch columns S=sqrt(R) are these rods. Their Gram is R. Together with origin they form a nondegenerate tetrahedron with six squared edge lengths d_0i²=R_ii, d_ij²=R_ii+R_jj−2R_ij, volume sqrt(det R)/6. Those six distances exactly invert to R. This is a local real rod representation of the temporal branch spectrum; it does not identify physical space with the tetrahedron. Principal block order and the arrowhead signs are material-frame conventions. Different rod bases do not leave the principal spectra unchanged in general, so one cannot call these a basis-free spatial tensor without specifying the material labels.

There are in fact eight real representatives before fixing the three signs (a and the two w_i). Generally diagonal rod-axis sign flips modulo overall sign have four elements acting freely, leaving two inequivalent orbits of real representatives. Thus even restricting to real Gram matrices, complete nested spectra do not canonically select one signed relative rod architecture. The positivity choice above is a supplied local section, not an autonomous orientation law.

## 2. Explicit six canonical rod pairs without additional flags

The previous Stinespring result gave Berry form A=−Im Tr(Z†dZ)/3, curvature F=−(2/3) sum dRe Z_ab∧dIm Z_ab. For a simple eigenvalue b_j of Q_k, embed its spectral projector E_j in the full 3×3 matrix. Its differential is Tr E_j dQ. The Hamiltonian vector field is (with chart convention {Re Z,Im Z}=3/2)

    dZ/dt = i 3 Z E_j.

During its own flow the leading block Q_k commutes with E_j, so that projector is constant. The exact flow with dimensionless phase θ_j=3t is

    Z → Z exp(i θ_j E_j).

The six flow generators mutually commute as vector fields since the actions b_j Poisson commute; their matrix projectors need not commute. They preserve all six b coordinates and each is 2π-periodic. Start at the real section Z0(b)=sqrt(I−R(b)) and compose all six flows, updating the projectors from the current Q. This is an exact prescribed reversible chart Z(b,θ). The individual flow is implementable by a specified six-level unitary dilation of its current isometry, not a claimed unknown-state autonomous gate.

The Berry curvature of this twelve-dimensional slice is exactly

    F = (1/3) Σ_j db_j ∧ dθ_j.

Reason: the real θ=0 section is isotropic and six commuting symplectic flows preserve its two-form; contraction against ∂θ_j is −db_j/3; angular pairs vanish because actions commute. Thus all six pairs are realized, with three additional ambient pairs not used. One can even evaluate the connection on this chart in the chosen positive frame:

    A = (1/3) Σ_j (b_j−1) dθ_j.

For one flow U=exp(iθ E), M=Z†Z, replace Z by ZU. Then A changes by −Im Tr M dU U†/3. Inside the leading block M_k commutes with E and Tr M E=1−b. Every derivative of E is off-diagonal in its projector/complement decomposition and contributes zero to the trace. Thus only −(1−b)dθ/3 survives. Iterating the six flows yields the stated A from the real section's A=0. The loop phase of one angular variable is 2π(b−1)/3; its determinant record counterpart is three times this phase, consistent with the earlier global quotient integrality theorem. Unlike ADM momentum ranging freely over real values, θ is periodic; the cotangent coordinates here are local.

Write g=vec_sym(R) in a trace-orthonormal symmetric-matrix basis, J=∂g/∂b. Define local canonical momentum vector p=−J^{-T}θ/3. Then p·dg=−θ·db/3 and A−p·dg=d[Σ_j(b_j−1)θ_j]/3, hence F=Σ dp∧dg. This is an exact local paired metric and conjugate record-momentum representation using one binary port and a nonrandom-unitary Stinespring chart. It is not the same as the carrier-only Fubini–Study probe metric (previous pass found that metric response can be rank six but its entries do not commute). Rod meaning arises through branch Gram and its inverse spectral section, not by identifying every distinguishability metric with R.

24 random strict spectra were generated from actual Hermitian branch blocks, reconstructed, and run around actual six-angle flows in permuted order. All periodicity, flow commutation, spectral invariance and metric distance/Gram tests passed. Finite derivative checks of the 12×12 two-form give max residual 2.73e−7, Berry connection components 2.06e−10; second finite derivatives of the inverse-transpose canonical momentum chart give 8.14e−5 max residual, worse near ill-conditioned spectral interlacing and explicitly retained. The analytic formulas are exact and require strict interior. Eighteen discrete Bargmann loops (six eigenangles × three resolutions) check phases. The extra sign-orbit census checks 20 further spectra, 8 representatives each, two sign orbits.

## 3. Determinant/Pascal gluing hides non-Abelian curvature even at fixed entire metric

For actual isometries V_i (6×3), use overlap O_ij=V_i†V_j and its unitary polar factor L_ij when nonsingular. Under independent input-frame changes V_i→V_i U_i, L_ij→U_i† L_ij U_j. Thus Wilson loop product is conjugation-covariant. The frame-independent determinant/Pascal record from the prior pass has 20 amplitudes C(6,3) and actual overlap det O_ij; the phase of that overlap is precisely det L_ij. Its closed-loop phase therefore retains only the determinant of the non-Abelian loop, not the matrix itself. No assumption that distinct projectors provide an exact unitary transport of unknown data: O_ij is a contraction, and the algebraic composition defect is

    O_ij O_jk − O_ik = − V_i† (I−P_j) V_k,
    operator norm ≤ ||(I−P_j)V_i|| ||(I−P_j)V_k||.

Polar unitary link is the chosen comparison transport, not a loss-free physical channel by definition. We directly test both identities in the replay. A metric-compatible complex link is R_i^(1/2)L_ij R_j^(−1/2) in supplied common material coordinates; this preserves the positive Hermitian Gram between adjacent sites but does not automatically send real rods to real rods.

For the Stiefel connection B=V†dV, its curvature is the matrix two-form

    C=dV† (I−VV†) ∧ dV.

At any chart point and for the dimensionless instantaneous spectral-flow directions E,F (or sums of commuting trace-gradient directions), dZ=iZE and dS=i[S,E] because Q conjugates as exp(−iθE) Q exp(iθE). The complement is N=[−Z†;sqrt(I−ZZ†)], which satisfies N†dV=i Z E S exactly by the block-unitary identity. Consequently

    C(E,F)= S (E M F − F M E) S, M=Z†Z=I−Q.

The trace Berry curvature on a fixed-action torus vanishes exactly, so Tr C=0 in these directions. But the full matrix curvature need not vanish. This means local metric R and determinant Berry curvature can both be fixed while orientation transport has nonzero curvature. There is a simple exact rational witness. Let
B0=[[1,2,0],[2,3,1],[0,1,2]]/16,
S=(I−B0²)(I+B0²)^−1, Z=2 B0(I+B0²)^−1.
Take E=diag(1,0,0) (gradient of Q_11) and F=2Q_2 embedded (gradient of Tr Q_2²). These scalar Hamiltonians commute by the nested block theorem. The rational curvature matrix is nonzero, antisymmetric, trace-free, with C_01 exactly
288267328887472966227832475070566400 / 2091081431396217822991999245647826601.
Its Frobenius norm is .19514957631. Actual four-corner polar loops along these commuting flows, with all six branch actions constant to 3e−15, have norm(W−I)/ε²→.1951496 at ε=.005 and determinant phase essentially zero. Numerical skew part/ε² converges to the exact curvature up to the transport orientation convention. This produces concrete orientation curvature invisible to all six candidate metric readouts and to determinant curvature.

## 4. Sharp obstruction: even the traceless orientation curvature need not be real SO(3)

Repeat the rational Cayley construction with Hermitian complex
B1=[[1,2+i,i],[2−i,3,1+i],[−i,1−i,2]]/16.
Order the six nested trace-gradient matrices by increasing k, then l=1..k, with gradient l Q_k^(l−1) embedded. Take E as their sum with coefficients (1,1,0,0,1,0), F with (0,1,1,1,0,1). The underlying two scalar functions Poisson commute and preserve all six eigenvalue actions. The exact complex-rational matrix C has trace zero but determinant nonzero, imaginary with numeric value −0.0005261593874553134 i; full rational certificate frozen. Frobenius norm .71273474138. A real antisymmetric 3×3 matrix always has determinant zero (and a conjugate pair of imaginary eigenvalues plus zero). Determinant invariant under unitary conjugation means that this C cannot be made real antisymmetric by ANY local input-frame choice. Since already traceless, extracting a U(1) determinant phase cannot repair it. This excludes even reduction to U(1)×SO(3) of the natural connection on this fixed-action slice.

The exact rational test is decisive; the finite complex rectangle at ε=.1 has normalized Wilson trace imaginary −2.39376e−10, with sign/magnitude scaling towards −.000263 ε^6 as ε decreases. The phase determinant is only a tiny discretization contribution, tending to zero faster than area; both frame spectrum and real Gram are held fixed. This demonstrates what the Pascal determinant and the six metric coordinates omit.

Full 12D chart cannot admit a real-frame orthogonal connection without further splitting anyway: the trace Berry curvature is symplectic, not zero. Even after splitting the determinant line locally, the complex witness shows that loss of real orientability is not solely a trace problem. Simply restricting Z to real matrices makes its Berry two-form vanish and removes the canonical momenta. A successful physical geometry requires new dynamics or a constrained real-compatible submanifold that preserves the required conjugate coordinates, rather than interpreting the existing U(3) polar links as SO(3) spatial rotation automatically. Realifying doubles the ambient vector space; it would change the spatial rod model rather than solve this problem.

## Replay and scope

OPENBLAS_NUM_THREADS=1 python novel.py uses NumPy/SciPy/SymPy. Actual isometry charts, angular flows, six-dimensional Jacobians and canonical momentum pullback, tetrahedral Gram checks, orthogonal sign census, exact complex-rational curvature and determinant, 10 rectangular polar-Wilson loops, 18 Berry latitude loops, gauge covariance, direct overlap-composition defect and Hermitian compatibility tested. All assertions pass. This is a constructive local information-geometry/rod canonical chart and a precise obstruction to real spatial gluing from the natural overlap, not a derivation of Einstein dynamics, an autonomous orientation selector, a physical Lorentzian metric, or a completed TOE. The next target is a reciprocal interaction selecting real-compatible rods and preserving their six canonical pairs while producing the spatial constraint algebra. 
