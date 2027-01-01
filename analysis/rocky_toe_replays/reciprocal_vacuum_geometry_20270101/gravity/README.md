# Serial exchange determinant, reciprocal source response and the finite-depth curvature obstruction

2027-01-01. Follow-up to the previous `exchange_cayley_20270101/clock/subdivision_limit.py` and the volume-response kinetic in `volume_mass_response_20261231/gravity.md`. The former gave a fixed-core local central-limit route from individual absolute-time exchange kernels to a spanning-tree determinant with squared weights. The latter obtained the continuum DeWitt kinetic from an affine volume Hessian and the Gaussian reciprocal pairing, with a supplied curvature action and unwrapped canonical variables. Here we derive the **exact finite-depth determinant as a positive random cycle-metric average**, establish quantitative bounds independent of graph geometry, compute two universal correction coefficients, and show how the very same historical law generates both conserved charge and loop-holonomy source responses. There is an important new limitation: this loop response is not a local spatial curvature law. The serial refinement does not by itself derive the Einstein action.

## 1. Exact cycle dual of the serial exchange coefficient

Let G be any finite connected oriented graph with n vertices, m edges and cycle rank g=m-n+1. Delete one vertex row from its signed incidence matrix B; let C be a fundamental cycle basis (m by g, columns of integer circulations), so BC=0. Orientations and the particular spanning tree used for C do not affect the resulting scalars. Write W=diag(z_e), z_e=J_e²>0. The previous serial refinement replaced each edge by ℓ identical elementary exchange steps, retaining the elementary kernel exp(-J_e |t|). Its normalized, rescaled probability density g_(ℓ,J) has characteristic function

    g_hat_(ℓ,J)(k)=(1+k²/(ℓ J²))^(-ℓ).

After integrating internal subdivision heights and removing the local factors (2/J_e)^ℓ, the remaining pinned core integral is

    Z_ℓ=integral_R^(n-1) product_e g_(ℓ,J_e)((B^T y)_e) dy.

Fourier transform converts the vertex integrals into the condition Bk=0. Parameterizing k=Cx by independent chord coordinates has unit Jacobian because the reduced tree incidence matrix is unimodular. Thus

    Z_ℓ=(2π)^(-g) integral_R^g product_e (1+(Cx)_e²/(ℓ z_e))^(-ℓ) dx.

For ℓ infinite the result is

    Z_∞=(4π)^(-g/2) det(M_0)^(-1/2),
    M_0=C^T W^(-1) C.

Cauchy-Binet gives the exact identity

    det(M_0)=sum_T product_(e not in T) 1/z_e
            =T_G(z)/product_e z_e,

where T ranges over spanning trees; nonzero complementary cycle minors have square one. This is the complement-of-tree (first Symanzik) polynomial. It independently recovers the earlier normalized fixed-core limit. This step is standard graph determinant technology; its interpretation as the exact dual of the subdivided virtual-history integral and the bounds below are our contribution.

### A positive random metric at every finite depth

Let X_e be independent Gamma random variables of shape ℓ, rate ℓ (mean one). Their Laplace transform gives, exactly,

    (1+k²/(ℓ z_e))^(-ℓ) = E exp(-X_e k²/z_e).

Every factor of the integrand is positive, so Tonelli permits exchanging the integral and expectation. Define the random cycle metric and the normalized determinant ratio

    M(X)=C^T diag(X_e/z_e) C,
    R_ℓ=Z_ℓ/Z_∞=E [(det M(X)/det M_0)^(-1/2)].

The determinant in the previous limiting construction is therefore not a bare finite-depth geometry: it is dressed by independent microscopic gamma fluctuations in the *dual cycle metric*.

The normalized determinant is a convex combination of products

    det M(X)/det M_0 = sum_T w_T product_(e not in T) X_e,
    w_T = product_(e in T) z_e / T_G(z).

Let p_e=Pr(e not in T). This is the cycle leverage of edge e; explicitly

    p_e=1-z_e B_e^T (BWB^T)^(-1) B_e,
    sum p_e=g.

The lower bound R_ℓ>=1 follows from Jensen, since the random determinant ratio has mean one and x^(-1/2) is convex. Applying Jensen inside the sum gives the first upper bound below. A sharper/equal upper bound follows from weighted AM-GM, det M/det M_0 >= product_e X_e^(p_e), and independence:

    1 <= R_ℓ <= product_e [ℓ^(p_e/2) Γ(ℓ-p_e/2)/Γ(ℓ)]
               <= [sqrt(ℓ) Γ(ℓ-1/2)/Γ(ℓ)]^g,  ℓ>1/2.

The last inequality uses convexity of log Γ and p_e in [0,1], since the logarithm at p=0 is zero. In particular, log R_ℓ <= (3g)/(8ℓ)+O(g/ℓ²) **uniformly over all connected graph geometries and positive weights** as ℓ grows. Thus the previous fixed-core limit now has a quantitative extensive error criterion: ℓ/g -> infinity is sufficient to control the *total* determinant ratio on growing graphs. Relative free energy per cycle has an O(1/ℓ) bound independently of volume.

Worst-case sharpness of the extensive condition: take a bounded-degree chain of disjoint triangles joined by bridges, one cycle per triangle. Each cycle block has normalized gamma mean of shape 3ℓ. With g triangles

    R_ℓ=[sqrt(3ℓ) Γ(3ℓ-1/2)/Γ(3ℓ)]^g,
    log R_ℓ = g/(8ℓ)+O(g/ℓ²).

So sublinear depth ℓ=o(g) does not guarantee a global determinant limit, even with degree at most four and uniform weights. The error is extensive, not a lattice-boundary artifact. This does not imply that local observables fail to converge; section 3 shows the opposite for the source susceptibility.

## 2. Explicit universal finite-depth correction and the tetrahedral shear split

Whiten the cycle frame using U=W^(-1/2) C M_0^(-1/2), so U^T U=I_g. Let P=UU^T be the cycle projection and p_e=P_ee. Then

    R_ℓ=π^(-g/2) integral_R^g product_e(1+(Ux)_e²/ℓ)^(-ℓ) dx.

The product of leading Gaussians is exp(-|x|²). Expand the log integrand relative to that Gaussian:

    (1/(2ℓ)) sum_e (Ux)_e^4 - (1/(3ℓ²)) sum_e (Ux)_e^6 + O(ℓ^-3).

Under Gaussian density π^(-g/2)exp(-|x|²), covariance of y=Ux equals P/2. Wick contraction gives E y_e^4=3p_e²/4, E y_e^6=15p_e³/8 and

    Cov(y_e^4,y_f^4)=(9/2)p_e p_f P_ef²+(3/2)P_ef^4.

Consequently there is a fully explicit expansion for every fixed graph:

    log R_ℓ = A/ℓ+B/ℓ²+O(ℓ^-3),
    A=(3/8)sum_e p_e²,
    B=-(5/8)sum_e p_e³ +(9/16)sum_ef p_e p_f P_ef² +(3/16)sum_ef P_ef^4.

For justification of the remainder at fixed graph, split the integral at |x|=ℓ^α for fixed small α<1/12. The inner Taylor remainders are bounded by Gaussian-integrable polynomials times ℓ^-3. For the outer domain use product_e(1+(Ux)_e²/ℓ)>=1+|x|²/ℓ. For |x|<=sqrt(ℓ) the integrand is bounded by exp(-|x|²/2); beyond sqrt(ℓ), radial scaling bounds the integral by a polynomial in ℓ times 2^(-ℓ/2). The same argument works on any compact interior set of positive core weights with a smooth local frame and finitely many derivatives in z, because the extra factors are polynomials in x and ℓ. This asymptotic expansion is not asserted uniform as graph size grows; the rigorous global inequalities in section 1 cover that case.

The coefficient A is the squared norm of the cycle leverage profile. At fixed g and m, A>=3g²/(8m), with equality when every edge has equal spanning-tree probability. Thus graph-specific information retained by finite-depth histories includes how unevenly the cycle rank is distributed over edge records. Exact controls:

| Core graph | T_G(z) | A | B |
|---|---:|---:|---:|
| Unweighted K4 | 16 | 9/16 | 21/512 |
| Weighted K4, z=(1,2,3,4,5,6) | 556 | 186969/309136 | 679385751/11945633312 |
| 7-cycle | 7 | 3/56 | 1/392 |
| Native 3-path Heawood optical theta (all 28) | 27 | 1/6 | 5/648 |
| Full Heawood | 50421 | 8/7 | 209/6174 |
| Two triangles plus a bridge | 9 | 1/4 | 1/36 |

The cycle rank and all entries used for these coefficients are exact rationals (no radical arithmetic required for squared projection entries). The verifier matches the 28 actual nonincident point-line three-path networks of the Fano incidence graph. It checks Fourier quadrature of the exact finite-ℓ kernel on five graphs through ℓ=256 and the exact gamma ratio of the unweighted seven-cycle down to ℓ=1.

### Finite-depth failure of the isotropic affine Hessian

This is the direct impact on the preceding gravitational kinetic candidate. Strip the known edge normalization and square the inverse of the dual partition as in the previous pass. The actual finite-depth recovered tree functional is

    T_rec(z,ℓ)=T_G(z)/R_ℓ(z)^2.

At the symmetric tetrahedron z_e=1, let Q=I-P be the cut projection. Its spanning-tree covariance matrix is

    S=diag(Q_ee)-Q∘Q,

where ∘ denotes entrywise product. Since derivative of p_e with respect to z_f at equal weights is -S_ef and the sum of p_e remains the fixed rank, gradient A is zero and

    Hess_z A = (3/4) S².

Direct exact calculation gives S eigenvalues 0 (uniform), 1/4 (opposite-edge differences, triplet), 3/8 (centered sums of opposite edge pairs, doublet). Therefore Hess A has exact spectrum

    0, (3/64)^(3), (27/256)^(2).

The original Hess log T on the same five directions was -1/4 on the triplet and -1/8 on the doublet. At equal weights the respective corrections to the Hess log T_rec are -3/(32ℓ) and -27/(128ℓ). The five centered gradients are zero, so these are also corrections to the Hess T_rec/T_rec in those directions. Uniform rescaling of all weights leaves R_ℓ invariant, so that sector's normalized affine Hessian is unchanged exactly. The two shear sectors have different relative first-order corrections, 3/(8ℓ) and 27/(16ℓ). Consequently no single scalar renormalization can recover the original affine DeWitt combination at all sufficiently large finite refinement depths under this fixed edge-to-metric map. The continuum determinant is recovered as ℓ grows; the anisotropy is genuine at finite depth and must not be hidden by assuming exact isotropy.

Independent direct finite-difference quadrature at ℓ=256 found

    Hess log R_ℓ triplet = 0.00018323881,
    Hess log R_ℓ doublet = 0.00041175071,

compared with 3/(64*256)=0.00018310547 and 27/(256*256)=0.00041198730. The reconstructed tree Hessian components are -0.25036648 and -0.12582350. This is a finite-depth correction to a conditional kinetic response, not a gravitational-wave prediction. The original metric assignment, affine connection and interpretation of a Hessian as kinetic energy remain separate choices.

## 3. Joint charge and loop source from one positive history law

Instead of defining curvature and charge separately, allow a scaled displacement offset a_e on each physical core edge and an external Fourier readout j_v at each unpinned vertex. The offset is in the y coordinate after serial refinement (the corresponding original path offset is sqrt(ℓ) a). Define

    Z_ℓ(a,j)=integral_R^(n-1) exp(i j^T y)
                  product_e g_(ℓ,J_e)((B^T y)_e-a_e) dy.

The complex Fourier readout is supplied, not claimed to be evolved quantum matter. A full vertex source must be neutral; the omitted vertex has the negative sum of j, so the formula is independent of absolute common height. Changing variables gives the exact all-depth Ward identity

    Z_ℓ(a+B^T η,j)=exp(i j^T η) Z_ℓ(a,j).

Fourier integration over y imposes the reciprocal constraint Bk=-j on the phase readout, an exact integer-free continuous Gauss law in history variables. When j=0 the edge response depends only on loop holonomies, not pure gradients. This law is not yet a compact quantum gauge constraint: k is a real Fourier variable and there is no link Hamiltonian here.

### Same kernel, complementary source geometry

Introduce L=BWB^T and K=W-WB^T L^(-1) B W=C M_0^(-1) C^T. Completing the Gaussian square at infinite refinement gives

    Z_∞(a,j)/Z_∞(0,0)
     = exp[-(1/4)a^T K a - j^T L^(-1) j
                        + i j^T L^(-1) B W a].

The weighted cut and cycle responses are exactly complementary:

    K + WB^T L^(-1) B W = W.

No independently chosen coefficients for these two response matrices occur in this normalized readout (although calibration of a,j and the actual physical action are not derived). Vertex charges have the inverse graph-Laplacian interaction, the loop source the transverse projected cost, and the mixed phase is precisely what the Ward law requires. The total Gaussian precision is the same squared edge weight law that produced the tree determinant. This is an operator connection between the volume determinant and reciprocal loop/readout geometry.

### Dimension-independent all-depth susceptibility bound

When j=0, the gamma average gives an exact normalized positive loop-source distribution. Let E_w mean expectation under the tilted probability with density proportional to (det M(X)/det M_0)^(-1/2) relative to independent gammas. Then

    Z_ℓ(a,0)/Z_ℓ(0,0)
      = E_w exp[-(1/4) a^T C M(X)^(-1) C^T a].

In particular scalar loop energy is even in a. The source Hessian at zero is

    -D²_a log Z_ℓ(a,0)|_0 = (1/2) C E_w[M(X)^(-1)] C^T.

For ℓ>3/2 we obtain the graph-size-uniform Loewner inequalities

    M_0^(-1) <= E_w[M(X)^(-1)] <= [ℓ/(ℓ-3/2)] M_0^(-1).

Proof: the tilted density is positive and integrable, and gamma integration by parts in edge e gives

    E_w X_e = 1-(1/(2ℓ)) E_w λ_e(X),

where λ_e(X)=X_e (C_e^T/z_e) M(X)^(-1) C_e is the random cycle leverage and lies in [0,1] (a diagonal element of an orthogonal projection). Thus E_w M(X)<=M_0 and convexity of matrix inversion gives the lower bound. For the upper bound use the score derivative, giving

    (ℓ-1) E_w(1/X_e)=ℓ+(1/2) E_w(λ_e(X)/X_e)
    => E_w(1/X_e)<=ℓ/(ℓ-3/2).

The relevant boundary terms and moments are finite for ℓ>3/2 by the earlier product bounds. With U as above, the inverse of the positive compression obeys (U^T diag(X) U)^(-1)<=U^T diag(1/X) U (the Schur complement inequality). Averaging proves the upper bound.

Multiplying by C and C^T yields the exact all-graph curvature-source estimate

    K/2 <= -D²_a log Z_ℓ(a,0)|_0 <= [ℓ/(ℓ-3/2)] K/2.

This is qualitatively stronger than control of the global determinant ratio. Even with cycle rank growing arbitrarily faster than ℓ, the normalized source susceptibility converges in relative quadratic-form norm at O(1/ℓ) uniformly in graph size, conductance values, and choice of a. The unweighted n-cycle realizes the exact relative susceptibility nℓ/(nℓ-3/2); in a chain of triangles each independent block has this value with n=3 regardless of the chain length. The global partition error remains extensive. Numerical checks through ℓ=256 confirm all eigenvalue inequalities in whitened cycle variables (five graph types).

### A genuinely mixed non-Gaussian phase at finite depth

Let v=-W^(1/2) B^T L^(-1) j and d=P W^(1/2) a. Here v is a cut vector and d a cycle vector in the m-dimensional whitened edge space, hence v·d=0. The constrained Fourier integral has independent variable x in the cycle space and shifted momentum W^(-1/2)k=Ux+v. Its source phase beyond the Ward phase derives from exp(-i x^T U^T W^(1/2)a). Gaussian completion followed by the quartic Laplace correction yields

    log [Z_ℓ(a,j)/Z_ℓ(0,0)]
      = log [Z_∞(a,j)/Z_∞(0,0)]
        +(1/(2ℓ)) sum_e [c_e^4+3 p_e c_e^2] + O(ℓ^-2),
    c=v-i d/2.

For fixed real source a,j, the limiting amplitude is nonzero, so the local logarithm branch is well defined at large ℓ. The expansion follows from the same dominated-region argument as section 2 (fixed shift v and bounded complex Fourier phase). The imaginary correction is generally nonzero even after subtracting the prescribed gauge phase. It is a mixed, gauge-invariant phase generated by retaining reciprocal charge and circulation records rather than separately fitting their covariance. Under j -> -j the whole generating function conjugates. A magnitude-only response or the j=0 scalar loop response cannot read this phase.

For an explicit weighted triangle with z=(1,3,5), a=(1/3,1/5,-1/2), j=(1/4,-1/7) and the orientation from increasing vertex labels, the exact first imaginary coefficient is -1067722909/92146044480 = -0.0115872897. At ℓ=256 the scaled measured residual phase is -0.0115798035 after removing the Gaussian Ward phase. Equal-weight and weighted K4 controls also give nonzero rational corrections. Direct real-space convolution integration and independent constrained Fourier cycle integration agree through 2.1e-12 for six controls, and the exact finite Ward and reversal identities hold through 2.3e-16 for all 15 test cases. This is an actual complex generating-function phase, but not a proven Berry phase or physical CP violation. The Fourier probe and the shift coupling used to read it are supplied.

## 4. Why these reciprocal source identities do not yet give Einstein or Maxwell curvature

At unit edge weights K is the ordinary transverse projector. On a periodic cubic lattice, use the oriented Fourier gradient components d_i=exp(i k_i)-1, q=|d|². For each nonzero Fourier momentum,

    K=P_T=I-dd^†/q,
    D_2^† D_2=q P_T,

where D_2 is the discrete plaquette curl (three plaquette directions). The generated loop source energy is a^† P_T a/4. Ordinary local Maxwell magnetic energy at the same units and field identification would be ||D_2 a||²/4. Their ratio on each transverse nonzero mode is precisely 1/q and diverges as wave number vanishes in the growing-volume interpretation. Equivalently the generated energy is an inverse-Laplacian form in curl curvature, not a local two-derivative plaquette term. The harmonic modes have their own zero-momentum block; this comparison excludes k=0. The ratio at the smallest wave vector on a length 128 torus is 415.0949 (history transverse coefficient 0.25; local plaquette coefficient 0.00060227). All 18 Fourier checks and exact ring holonomy controls through length 64 pass. No physical time or electric canonical conjugate has been introduced by the history integral.

This distinguishes two possible interpretations sharply:
* If a is a gauge connection, the generated loop-source energy is a nonlocal transverse stiffness, not the desired Maxwell magnetic term.
* If a is instead an independently measured divergence-free flux/current record, the same energy can look like a local intensity on that subspace.

There is a concrete **dual local repair** of the second interpretation at quadratic order. Supply oriented elementary plaquettes with coboundary D_2 satisfying D_2 B^T=0 and a plaquette register β. Choose the coexact offset

    a=W^(-1) D_2^T β.

Then BW a=0 exactly, so K a=W a. The mixed Gaussian charge phase vanishes for this source, which is independent of the cut sector. The *same* normalized history law now gives the local magnetic functional

    -log Z_∞(a,0)/Z_∞(0,0) = β^T D_2 W^(-1) D_2^T β/4.

At finite depth, pullback of the rigorous susceptibility estimate gives

    D_2 W^(-1)D_2^T/2 <= χ_β <= [ℓ/(ℓ-3/2)] D_2 W^(-1)D_2^T/2,

uniformly over arbitrary graph size and positive conductances. On a three-dimensional oriented cubic lattice β can be viewed as a dual link field (plaquettes correspond to dual links); its gradient redundancy is β -> β+D_3^T ξ since D_3 D_2=0. The Fourier eigenvalues in the transverse sector are q/4, exactly the local plaquette target rather than the previous 1/4. The same 18 periodic Fourier controls verify this dual magnetic coefficient, and three weighted K4 finite-depth Hessian calculations confirm the pullback bound. Thus placement of the source on coexact rather than direct connection coordinates is an explicit possible way to restore local derivative stiffness without replacing the microscopic history kernel. The plaquette geometry, W^(-1) conversion, interpretation of β as a dual gauge connection, its compactness and conjugate electric dynamics are all still supplied. At finite depth the higher-order terms need not be a strictly local plaquette action. This result does not establish a propagating compact Maxwell field, but it supplies a source-selection criterion and a uniform quadratic approximation.

Likewise the positive scalar history measure is not a Lorentzian action. Its orientation-even loop term has no linear signed spatial-curvature response. A normalized probability model's Fisher information, being a covariance, is positive semidefinite; the gravitational affine determinant Hessian is an indefinite response of a *different* functional. The prior volume-response work already explicitly required the affine connection, reciprocal comparison pairing, sign and normalization, and the scalar-curvature potential. The new joint source formula fixes a calibrated Gaussian reciprocal **readout** relation but not the relative coefficient of ADM kinetic energy and Einstein curvature. Analytic continuation, signed/noncommuting exchanges, microscopic constraints or a new geometry-parent law are still needed. The finite-depth anisotropic correction adds a specific test for any such law.

## 5. Verification and prior literature

The two standalone replay entry points require Python 3, NumPy, SciPy and SymPy. Run

    python serial_dual.py
    python joint_sources.py

Each writes frozen same-name JSON in place. Server checks completed. The first includes the six exact weighted projection calculations, all 28 native optical theta cases, 25 independent Fourier quadratures, 9 exact seven-cycle gamma controls, 30 growing triangle-chain ratio controls and five finite-depth Hessian comparisons. The second includes three exact rational source coefficient calculations, 15 constrained Fourier cases, six independent direct-convolution checks, 18 periodic-lattice gradient/curl and coexact dual controls, three weighted-cell coexact source Hessian bounds and six ring holonomy checks.

Repository archaeology: searched tracked Markdown/TeX for gamma mixtures, Edgeworth corrections, cycle leverage, Symanzik, Fisher/DeWitt and log conductance. The closest prior result was the explicitly affine volume-Hessian construction in `analysis/rocky_toe_replays/volume_mass_response_20261231/gravity.md`, along with the earlier reciprocal graph-history and latest serial-subdivision limit. Those establish the target but do not provide these all-size determinant/susceptibility bounds, finite-depth correction coefficients or the joint source phase. The fixed-Core CLT normalization is credited to the previous packet. The finite graph formula and Cauchy-Binet are standard mathematics; see F. Brown, *Generalised Graph Laplacians and Canonical Feynman Integrals with Kinematics*, https://doi.org/10.1007/s00220-023-04879-3. For transfer-current spanning-tree probabilities and determinantal edge correlations, see R. Lyons and Y. Peres, *Probability on Trees and Networks*, chapter 4, https://www.stat.berkeley.edu/~aldous/206-SNET/Papers/lyons_peres.pdf. The obstruction to simply treating a positive Euclidean gravitational history as a Lorentzian action is consistent with Gibbons, Hawking and Perry's original conformal-factor analysis, https://doi.org/10.1016/0550-3213(78)90161-X. These references motivate and contextualize the calculation; no novelty claim is made for their standard ingredients.

The new theorem applies to the supplied scalar Laplace primitive and serial subdivision of a fixed core. It does not autonomously generate that core, a signed gravitational loop response, finite-resolution Einstein constraints, Newton's constant, a physical clock, a compact-gauge photon or a completed theory of everything.
