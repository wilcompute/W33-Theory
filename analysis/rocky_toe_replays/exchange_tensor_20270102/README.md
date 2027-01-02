# Exchange returns, clocks and tensor modes

Run `python -B verify.py` with NumPy, SciPy and SymPy from this checkout. Six independent programs regenerate the adjacent data in temporary storage. Comparisons use relative tolerance 1e-6 and absolute tolerance 1e-8. Keep the dated sibling directories. No physical observations enter these tests.

## What actually follows

The static coefficient can be realized with two returns. Local endpoint invariance almost determines a wave equation. Raw records violate that invariance. These are conditional results and a microscopic obstruction. There is no derivation here of dynamical general relativity, a value of G, or a selected vacuum.

### 1. Two returns on one cone

Use the four displacements X in record_space_20270101/cone.py and its positive branch coin $C(n)=i\sum J_j n_j$, with real quaternion units $J_j$, $n_j>0$, $|n|=1$. For lattice spacing h use the shift after the coin, $H=(U^\dagger-U)/(2ih)$ and $L_D=H^2$. Its frozen squared symbol is $\sum n_i^2\sin^2(hk_i)/h^2$. Give its scalar companion the same principal symbol and the local mode density $\rho=1/\prod n_i$, choosing
$$L_0=\rho^{-1/2}\sum_i\delta_i^\dagger\rho n_i^2\delta_i\rho^{-1/2}$$
with centered differences. This density is the inverse velocity ellipsoid Jacobian. The scalar ordering is a choice. The two operators act on half densities.

Here is why the smooth spin response should persist beyond one sinusoid. Set $D_i=\mathrm{diag}(X_{\cdot i})$, $R_i=J_iD_i$, $\alpha_i=iR_i$. The R commute with every J and obey the negative Clifford relations. Expanding the shift gives
$$H=-i\sum_i\left(\{D_i,C\}\partial_i/2+D_i(\partial_i C)/2\right)+O(h)
=-i\sum_i\alpha_i(n_i\partial_i+(\partial_i n_i)/2+n_i\mathcal A_i)+O(h),$$
$$\mathcal A_i=-\sum_{j\ne i}J_i J_j(\partial_i n_j)/(2n_i).$$
For the orthogonal coframe $dx^i/n_i$ the fully antisymmetric spin connection vanishes since each coframe form wedges to zero with its derivative. The remaining divergence term on half densities is exactly the displayed half derivative. The extra connection commutes with the Clifford action and has traceless internal curvature, so its field strength drops out of the traced first heat correction. This argument assumes the smooth continuum sector before short heat time, away from zeros of n.

Use diagonal heat kernels per component divided by their common leading density. The scalar and twisted Dirac square coefficients follow from $E+R/6$ with spin scalar endomorphism $-R/4$ in the negative Laplacian convention, see [Vassilevich](https://arxiv.org/abs/hep-th/0306138). Thus
$$K_0=1+tR/6+\cdots,\qquad K_D=1-tR/12+\cdots.$$
Take the positive amplitude ratio $a=\sqrt{K_D/K_0}$ and dress the scalar transfer symmetrically,
$$T=a^{1/2}e^{-t L_0}a^{1/2},\qquad (1-T)/t\longrightarrow L_0+R/8.$$
Then the mixed form $8\langle A,(1-T)B\rangle/t$ on scalar fields in volume measure (conjugate by $\sqrt\rho$ in the code convention) gives the integral of $8\nabla A\cdot\nabla B+RAB$ without putting curvature into either walk. This is the static score for the previous complementary clock fields $A=2p,B=2q,N=A/B$. Matching the earlier shell potential $\eta R/3$ gives $\eta=3/8$. This matches a generator only, not a finite-step shell measure. Heat time is a spectral probe. The ratio can exceed one.

**Selection test.** Replacing the square root by power b gives $L_0+bR/4$. In three dimensions a common local rescaling $g\to e^{2s}g,(A,B)\to e^{-s/2}(A,B)$ changes the integrated mixed gradient term to first order by $\int AB\Delta s/2$ before multiplying by eight, on a closed domain. The potential contributes $-b\int AB\Delta s$. Thus local scale independence selects exactly the amplitude exponent. The normalized condition $A+B=2$ fixes this scale, so extending to arbitrary representatives is an additional hypothesis. This calculation does not establish independence under rescheduling.

local.py measures Fourier sidebands of both diagonal returns to first order about $n=(1,1,1)/\sqrt3$ with unit tangent u and cosine wavevector q. Here $\rho'=0$ and $R'=2\sum q_i^2u_i/\sqrt3$. For $u=(-2,1,1)/\sqrt6$ the inferred potential at axial q is -0.1178468 against -0.1178511. returns.py compares integrated quadratic corrections with the frozen background subtracted. The average of the two heat coefficients should be R/24, a different diagnostic from the half difference R/8. Both use one periodic valley, exponent cutoff 42 and a two-time extrapolation at N=1024. These are perturbative checks. A coin phase tangent $i[D_0,C]$ from diagonal conjugation preserves local probabilities but changes the coherent response to about +0.975 at N=512 and t=0.2. Probability data alone cannot fix this coupling.

### 2–3. What must become invisible to get two waves?

record.py finds six hollow reciprocal frequencies minus four independent marginals, leaving just two parameters. A possible larger record uses a signed branch and a pair of ports separated by a hidden third letter distinct from both. With rows $Y=(\pm1,X_i)$, the positive joint distribution near uniform
$$P=(1+YhY^T)/64,\qquad h=Y^TPY$$
uses the all-ones matrix for 1. It carries ten symmetric entries. This is an encoding, not evidence that the dynamics populates this family.

Suppose only closed second differences are observable. In Fourier space the curvature combination in record.py kills $G(k)\xi=k\xi^T+\xi k^T$. Conversely choosing a basis with k along axis zero, its 0i0j components recover the entire transverse block, so its kernel at nonzero k is exactly im G. This explains the four redundancies without assuming field equations. But an endpoint clock shift changes P by TV 0.045625. Also reversing two actual exchanges in the five-dimensional sector changes output probabilities by as much as TV 0.167705. Coarse observation or an additional microscopic symmetry is essential. Arbitrary order is physically detectable in these examples.

ward.py solves for every real self-adjoint homogeneous degree-two symbol K on symmetric records obeying $KG=0$. Equating cubic coefficients gives the following exact dimensions.

| dimensions | initial | endpoint invariant | signed spatial permutations and time reflection | also swap time with space |
|---|---:|---:|---:|---:|
| 3 |126|1|1|1|
| 4 |550|10|2|1|

In four dimensions all ten are accounted for by
$$ (Kh)_{ab}=\epsilon_{acef}\epsilon_{bdgh} k_e k_g M_{fh} h_{cd} $$
where the last h in the epsilon index is a dummy index and M is symmetric. Antisymmetry gives the identity and the code verifies independence by stacking evaluations. Spatial symmetry leaves $M\propto\mathrm{diag}(-c^2,1,1,1)$ on the wave branch. The relative sign and c require physical input. With unit speed, at sampled momenta (2,1,0,0), (1,1,0,0), (3,1,2,2), (0,1,1,0) the exact kernel dimensions after removing endpoints are 0,2,2,0. The positive Euclidean choice gives four zeros. Rotations and boosts preserving M relate all nonzero null directions, and the same reduction works separately for the two non-null classes.

Using staggered differences $2\sin(k/2)$ and speed squared 1/3 from the isotropic walk, the transverse recurrence preserves both encoded polarizations through 100 updates with error below 4e-15. The recurrence is supplied. Connected transfer links force equal linear source weights if the weighted current is conserved under every independent transfer, by the incidence kernel. Coupling to all energy including the waves' own stress has not been shown.

The scale argument in section 1 and this endpoint quotient are distinct. A spatial conformal change generally has a nonzero transverse block. Declaring both to be gauge operations on the same h would remove additional information. A viable joint model needs a separate scale compensator or an explicit map from normalized clocks to records, as well as an evolution that preserves the quotient. No nonlinear constraint algebra was imposed or recovered.

### 4–5. The missing tick and a defect generated by relaxation

Use the triplet, crossing and tilt from clock_covariance_20270102/defect.py. Write the two-tick product as W=AB. At the crossing momentum both factors are imaginary Hermitian involutions. For a doublet F with $WF=\lambda^2 F$, the autonomous one-tick operator and its frame are
$$T=\begin{pmatrix}0&A\\B&0\end{pmatrix},\qquad V=2^{-1/2}\binom{F}{BF/\lambda}.$$
Equal branch norms follow from unitarity. This lift chooses an explicit intermediate state. Changing the physical factorization can change holonomy.

**Why the sign is protected on this slice.** The bare right quaternion units from section 1 fail for A. Let $p_i=|R_i|$ be the unsigned port permutation fixing the fifth (central) label. Use $Z_i=R_i\otimes \mathrm{triplet}(p_i)$ on both ticks. The double transpositions commute and square to identity. They relabel each port transposition by conjugation, and the shift signs at the chosen momentum change at most by a common sign which cancels in A. Thus the Z commute with both factors and retain the quaternion relations. berry.py checks all coin basis generators and a bare counterexample.

The antiunitary $Q(f,g)=(\bar g,-\bar f)$ squares to -1 and sends T to its adjoint, preserving each unitary eigenspace. It commutes with the real Z. On the isolated doublet, $Z_3$ splits two lines with eigenvalues $\pm i$. Both Q and $Z_1$ swap them. Their product preserves each line and squares to +1. Each therefore admits local real frames with sign transition functions and both signs agree. This restricts holonomy to plus or minus identity. The actual sign is measured by multiplying polar factors of adjacent overlaps.

All ten radius and mesh pairs give a half turn in both lines. Sampling only W gives 0.480754 turns at radius 0.1. Detuning momentum or unbalancing the weights spoils pinning. Doubling the winding or displacing the loop gives trivial holonomy. For one adiabatically occupied line a periodic total state requires an antiperiodic angular envelope, hence half-odd-integer rotor momentum. Filling both gives determinant +1. No microscopic rule for odd occupancy or identification with the previous electric link has been established.

quench.py evolves random unit phases on a periodic 40 by 40 grid for 1200 steps by normalizing five times each phase plus its four neighbors. The eight seeds leave 2,6,6,10,6,6,8,6 cores. Only seed zero is spectrally tested. Map the phase to the previous two coin parameters with radii 0.145 and 0.125. This is dissipative external texture evolution with one-way coupling. It supplies the crossing center but no core locations.

| seed zero test | result |
|---|---|
| cores and winding | (14,24) negative and (32,39) positive |
| lifted half traces around cores and ordinary square | -1, -1, +1 |
| two lowest chord distances | both about 0.0000474 |
| next chord and uniform minimum | 0.1063 and 0.1206 |
| weight within radius eight in localized basis | 97.65% and 96.85% |
| longitudinal velocity expectations | +0.7283 and -0.7609 |
| conjugated texture | -0.7503 and +0.7169 |

The nearly degenerate subspace is localized by a projected position marker. The direction tracks winding while the sign holonomy tracks parity only. Net chirality is zero. These finite results leave open pair annihilation, other valleys and backreaction. They predict no particle masses. In particular the parallel pass e46f6fa44 on copying histories and wave lengths reports sensitivity to the length prescription and a large field residual. No fitted lengths from that study enter here.
