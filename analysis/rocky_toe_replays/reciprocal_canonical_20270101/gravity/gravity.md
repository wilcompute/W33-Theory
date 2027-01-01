# Reciprocal Hopf cotangent reduction and exact nonlinear diagonal-sector gravity closure

Continuation of Life 0.183: the spin-3/2 pair-disagreement Clifford constraint supplies the exact normalized ADM primal/dual null cones and its pure-spinor second Hopf map realizes the normalized dual sphere. The two major missing steps were a canonical phase space rather than a mere spectrum/cone, and an actual curvature-carrying constraint bracket. This packet supplies an exact conditional classical realization and a nonlinear continuum restricted-sector closure test.

## 1. Why the single spinor state alone cannot be canonical shape phase space

The normalized pure spinor modulo phase is CP3, real dimension6, with its quantum projective symplectic form. The Hopf momentum bilinears r_A map down to S4, with CP1 fiber. The quantum Poisson bracket of two r_A is proportional to the expectation of their commutator, a Spin5 bivector. It is not a function of r alone. For explicit equivalent Clifford matrices Γ=(σx⊗I,σy⊗I,σz⊗σx,σz⊗σy,σz⊗σz), pure states |00⟩ and |11⟩ both have r=(0,0,0,0,1) but their expectations of −i[Γ1,Γ2] are +2 and −2. Hence this bracket does not descend to the momentum sphere. Also S4 admits no symplectic form (H²(S4)=0). One needs additional conjugate degrees of freedom, not another interpretation of the same pure state.

## 2. An input/output pair with opposite orientation gives exactly a cotangent phase space

Take two **unprojectivized** complex four-component reciprocal amplitudes ξ_+,ξ_− with opposite Hilbert symplectic potentials. This is a supplied realization of an input/output orientation pair, not two ordinary independently normalized pure states:

    θ = Im(ξ_+†dξ_+−ξ_−†dξ_−).

Set z=(ξ_++ξ_−)/√2, π=√2 i(ξ_+−ξ_−). Direct substitution gives

    θ = Re(π† dz)−(1/2)d Re(z†π).

Up to an exact differential this is the canonical cotangent one-form on T*R8. Identify R8 with H², using the complex structure given by right multiplication by i (for this convention the Hopf momentum is invariant under global complex phase). Separate normalization and phase quotients of both spinors are NOT preserved by the required cotangent-lift action; the verifier produces an explicit counterexample. Consequently amplitude scale and relative reference phase must be supplied or relationally derived in a future quantum realization. The argument does not identify a pair of CP3 states with T*R8.

## 3. Hopf reduction yields five exact canonical momentum/shape pairs

For z=(u,v)∈H²∖{0} define

    p=H(z)=(2 u v̄, |u|²−|v|²) ∈ R5∖{0},
    R=|z|²,   |p|²=R².

This is the homogeneous extension of the second Hopf map. Simultaneous right multiplication by unit quaternion h leaves p invariant. Let J be the 5×8 real Jacobian and T be the 8×3 matrix of vertical generators z i,z j,z k. The code proves polynomial identities exactly:

    J Jᵀ=4R I5,   J T=0,   Tᵀ T=R I3,
    JᵀJ/4+TTᵀ=R I8.

These give an explicit horizontal/vertical decomposition. The right SU2 cotangent-lift moment map is μ_a=π·(z e_a). Its canonical brackets are {μ_a,μ_b}=−2 ε_abc μ_c (right-action sign). Restricting μ=0 enforces horizontal covector and makes the three constraints first-class. Quotient by the free right SU2 action for z≠0. Then

    x = J π/(4R),   π=Jᵀx on μ=0,
    π·dz = x·dp.

The quotient is T*(R5∖{0}), ten real dimensions. The resulting canonical *momentum* p and conjugate *shape coordinate* q=−x have {q_A,p_B}=δ_AB (the one-form x·dp differs from p·dq by an exact differential). For example {p_i,x_j}=δ_ij and all {x_i,x_j} vanish on μ=0. The verifier proves this directly: the ten x-bracket coefficient vectors are vertical, so their contraction with horizontal π vanishes. Away from μ=0 these brackets are nonzero and proportional to the moment map (a Yang-monopole connection). The north-pole coefficients are computed exactly. Thus SU2 charge must be reduced, or an additional twisted symplectic sector retained; neither is automatically absent.

This is the standard cotangent-bundle reduction principle (Marsden, https://doi.org/10.1017/CBO9780511624001.004); reduction of 8D mechanics via the second Hopf map to 5D Yang-monopole systems has prior art (e.g. https://arxiv.org/abs/0902.2682 and https://arxiv.org/abs/0905.3461). The project-specific identification is with the actual three-spin error-deficit dual ADM cone and the reciprocal input/output amplitude pair.

There is also a precise parametrized local reconstruction. Introduce a radial log-volume coordinate α, momentum Pα. The flat-frame kinetic null constraint from the previous packet is

    C=|p|²−Pα²/6=0.

On either sign branch Pα=±√6|p|, fix α as relational clock. The deparametrized shape phase space has dimension 10, exactly matching the Hopf cotangent quotient above. This excludes p=0 and the degenerate clock center. It is conditional on supplying the volume clock and identifying conjugate shapes, not a derivation of the native orientation-selection or full clock dynamics.

## 4. Nonlinear metric coordinates: necessary moving-frame correction

The five independent traceless log-metric coordinates S form a global chart of positive determinant-one metrics. Write g=exp(α I+S). Differentiating the matrix exponential gives the exact relation

    X=g^(−1/2) dg g^(−1/2)=dα I + E_S(dS),
    E_S= sinh(ad_S/2)/(ad_S/2).

For real symmetric S the operator E_S is positive self-adjoint on real traceless symmetric tensors; in the eigenbasis of S it multiplies offdiagonal entries by sinh((s_i−s_j)/2)/((s_i−s_j)/2), and diagonal ones by1. Thus the true canonical momentum p_S conjugate to S and local orthonormal-frame momentum π_f obey

    p_S=E_Sᵀ π_f.
    C_g=||E_S^(−T)p_S||²−Pα²/6.

This is the exact nonlinear ADM inverse-supermetric in log coordinates up to the overall lapse/volume normalization. A canonical reduced Hopf p can be identified with p_S, but then the frame spinor momentum is E_S^(−T)p. Equating the Hopf p directly with the frame momentum everywhere would be wrong: E_S is not a Jacobian of globally flat coordinates. Expanding E_S=I+ad_S²/24+..., its coframe curl at first order is [S,[U,V]]/8, nonzero for symmetric matrices that do not commute. Our exact explicit witness uses S=U=diag(1,−1,0) and V with offdiagonal12=offdiagonal21=1. The code checks 50 independent full non-diagonal matrix-exponential Frechet derivatives and canonical trace pairings. This covariant completion is mathematical, not a proof that the microscopic spinor transport dynamically supplies the moving-frame metric or its connection.

## 5. Exact nonlinear curvature selection in a genuine continuum restricted sector

Now use a diagonal 3D spatial metric depending on one spatial coordinate x:

    ds² = e^(2a(x)) dx² + e^(2b(x))dy² + e^(2c(x))dz².

The canonical momenta are (P_a,P_b,P_c) with P_i=2 g_ii π^ii (no sum). This is a consistent sector to test the one-dimensional hypersurface algebra; it does not represent the full non-diagonal 3D field. From the ADM inverse kinetic coefficient established by local dual cone and canonical coordinates,

    H_K=e^(−a−b−c) [Σ P_i²/4−(ΣP_i)²/8].
    D=P_a a′+P_b b′+P_c c′−P_a′.

The D formula follows from the usual x-diffeomorphism action: a transforms by δa=v a′+v′ (metric density), while b,c transform as scalars, δb=v b′ and δc=v c′; momenta transform as densities. This is the supplied natural continuum canonical spatial-diffeomorphism requirement, not an exact microscopic move algebra.

Start without choosing R. For the local parity-even two-x-derivative potential with constant coefficients and the natural prefactor (no further scale fields), take

    V=e^(−a+b+c)[A b″+B c″+C b′²+D_c c′²+E b′c′+
                        F a′b′+G a′c′+H a″+I a′²].

Also allow any ultralocal cosmological term Λ e^(a+b+c). The bracket of two H_K terms is ultralocal and cancels under antisymmetric smearing; so is the cosmological contribution. V with V has zero bracket. For W=N M′−M N′ the canonical mixed bracket gives, after integrating by parts on a periodic x circle,

    {H[N],H[M]}=∫ W Σ_i [v_i V_(q_i′)−v_i ∂_x V_(q_i″)+(∂_x v_i) V_(q_i″)] dx,
    v_i=∂H_K/∂P_i.

The verifier forms all coefficients symbolically as polynomials in independent jets a′,b′,c′,P_i,P_i′. Require equality with k D[e^(−2a) W], k a constant not assigned beforehand. Solving the full linear coefficient system has a unique family

    A=B=C=D_c=E=2k,  F=G=−2k,  H=I=0.

Therefore the surviving potential is exactly

    V=2k e^(−a+b+c)[b″+c″+b′²+c′²+b′c′−a′(b′+c′)]
     = −k √g R.

Independent calculation of all Christoffel symbols and Ricci contractions from this actual nonlinear metric verifies the curvature formula. Exact jet variations under the diffeomorphism generator verify V is a density, as H_K is by its density weights, so the remaining canonical identities are the usual {D[v],H[N]}=H[vN′] and {D[v],D[w]}=D[vw′−wv′]. The complete restricted nonlinear hypersurface algebra closes. Neither the magnitude of k nor Λ is fixed: one chooses physical clock normalization and Lorentzian k>0. The result is a restricted Hojman–Kuchař–Teitelboim-style reconstruction (general foundational work https://doi.org/10.1016/0003-4916(76)90112-3) linked here to the earlier actual spinor cone and explicit canonicalization. It is not a proof of unrestricted uniqueness or discretized gravity.

## 6. Reciprocal scalar and Maxwell fields share the same cone by closure

Include a canonical scalar φ,Pφ with supplied Hamiltonian density Pφ²/(2√g)+v²√g g^xx φ′²/2+√g V(φ). The product of its P and φ′ derivatives gives v² g^xx Pφφ′. Its constraint bracket is v² Dφ[g^xx W].

For transverse gauge fields A_y,A_z and electric momenta P_y,P_z, restrict the longitudinal Gauss sector and take electric density U g_AA P_A²/(2√g) and magnetic density K√g g^xx g^AA (A_A′)²/2. Their corresponding derivative product is UK g^xx P_A A_A′. Hence electromagnetic bracket UK DEM[g^xx W]. All metric-local cross terms cancel under antisymmetric lapse smearing, since matter terms contain no metric momenta or metric derivatives and their metric variation is local. Consequently closure on one total momentum constraint forces

    v²=UK=k.

Thus scalar, transverse photon and gravitational deformation speeds agree in this model if the continuum symmetry closes. This does not derive U and K separately, the absolute speed of light, or an actual compact interacting continuum photon pole. It provides a candidate criterion compatible with past compact photon tests.

The code additionally evaluates the original functional variational derivatives (not the reduced polynomial bracket) on nonlinear periodic metric/momentum fields, nonconstant lapses, scalar, Maxwell, and potential terms at resolutions32,64,128. Spectral differentiation compares the separated gravity, matter and cross brackets against the independently calculated total momentum constraint. This is a continuum numerical replay of the exact restricted identity, not an exact finite-lattice constraint implementation.

## Replay and scope

OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python gravity.py

Standalone SymPy, NumPy, SciPy. Exact identities include the homogeneous Hopf Jacobian and horizontal projector, non-Abelian moment-map brackets, all ten covector bracket verticality identities, pair one-form, single-state bracket counterexample, log-frame leading nonintegrability, full coefficient system for curvature and spatial covariance, direct Christoffel curvature and scalar/Maxwell bracket products. Numeric tests: 200 quaternion gauge/trace configurations, 50 nonlinear full-matrix frame derivatives, three nonlinear periodic field resolutions. The proof of the radial cone is inherited from the preceding actual spin-3/2 disagreement packet, while its canonical realization here requires opposite oriented *unprojectivized* amplitudes and zero SU2 moment-map quotient. We have a conditional local canonical kinetic structure and exact restricted continuum curvature/diffeomorphism closure, but not a native finite-lattice action, unrestricted 3D closure, derivation of Newton or cosmological constants, microscopic clock synchronization or an experimentally validated TOE.
