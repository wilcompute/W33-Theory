# General affine-matter Ward obstruction and an exactly flat but stressed stationary star

The previous sourced 5–1 star used four scalar gradients proportional to four Cartesian basis vectors. Here the interior matter variation remains exact, but the fixed boundary scalar data are arbitrary. Since a 4-simplex has five affinely independent vertices, arbitrary scalar Dirichlet data there are necessarily restrictions of affine functions. Constant offsets do not enter energy. Let F_i=v_iᵀP for a real 4×r gradient matrix P; T=PPᵀ≥0, n_i=v_i/√(2/5). On flat subdivisions the scalar minimizer is xᵀP, with matter action M0=V0 tr(T)/2. These are physical scalar stress controls on actual Gram stiffness blocks, not subtractions calibrated to vertex position.

Differentiating the actual inverse Gram and volume at fixed physical scalar values, as before, gives the exact transverse source

 M_c(x,0)=Σ_i a_i/λ_i,
 a_i=(4/5)V0[(tr T)/2−n_iᵀTn_i].

Indeed the inverse Gram rank-one derivative contracts the gradient covariance along the barycentric normal, while the volume derivative gives half its trace. The child's volume λ_i V0 and center shape gradient (∇λ_i)/λ_i yield the displayed factor. Exact scalar elimination makes the matter envelope derivative equal the partial derivative at its solved values. This identity therefore includes the scalar response, rather than freezing its center value off shell.

## No full gauge restoration by choosing affine sources

For nonzero T the five normals are a tight frame, Σ n_i n_iᵀ=(5/4)1, so Σ a_i=V0 tr(T)>0. At least one a_j≠0. The leading relaxed metric effective action is σS0+kM0−σk² M_c²/(2Hcc)+O(k³), with earlier Hcc=P_power/(2√5∏λ_i). For a complete displacement gauge symmetry at order k² on the whole interior, M_c²/Hcc would have to be constant in x. Instead along λ_j→0 with the other four held in fixed positive proportions, Hcc~const/λ_j, M_c~a_j/λ_j, and their quotient diverges as 1/λ_j. Therefore no nonzero choice of arbitrary affine gradient covariance T≥0 can restore this entire gauge leaf at leading order. The small-k expansion is at each fixed interior x; the proof does not interchange a uniform k-limit with a degenerate face. Constancy on the open interior would already contradict that coefficient's divergent boundary behavior. This excludes restoring the tested gauge freedom via any finite set of relaxed free massless vertex scalars with such fixed boundary data, not general matter counterterms, extended geometric variables or perfect actions.

At the centroid M_c>0 and Hcc is stationary. For centroid stationarity of the relaxed gauge coordinates to leading order it is necessary that all a_i equal, since ∂_x M_c=−25 Σ a_i ∂_x λ_i and the four independent lambda variations span the zero-sum subspace. Whenever they do equal, the previous isotropic Ward lift remains, with k scaled by tr(T)/4. Merely anisotropic matter that is centroid-stationary cannot remove that lift. This is a useful exact generalization beyond the previous stress choice.

## A stronger counterexample: nonzero stress can be invisible to ALL inner edge equations

Choose a single scalar gradient P=n_4, |P|=1. Then the bracket factors in a_i are (7/16,7/16,7/16,7/16,−1/2), since n_i·n_4=−1/4 for i≠4. At barycentric weights λ_4=1/15 and λ_(others)=7/30,

 Σ a_i/λ_i ∝7/(1−λ_4)−1/(2λ_4)=0.

At c=0, S_Regge is stationary in every direction; M_x=0 identically throughout the flat family and at this special point M_c=0 too. Thus *all five original inner length equations and the scalar equation hold exactly for every k*, despite nonzero scalar stress T−tr(T)1/2 with eigenvalues (1/2,−1/2,−1/2,−1/2), and positive matter energy V0/2=√5/192. This is not a physical flat continuum Einstein solution. It demonstrates that this small finite star's variational metric directions can miss a real anisotropic stress, while boundary momenta may still feel it.

The flat blind locus M_c=0 is locally a smooth hypersurface: at this explicit point w=∂_x M_c is nonzero (norm 2.84105403). Its three tangent directions are exact stationary degeneracies at any k; the fourth is coupled to radial metric variation. In x,c coordinates, the relaxed matter-plus-gravity Hessian is exactly

 [0_(4×4), k w; k wᵀ, d], d=σHcc+kM_cc.

For d≠0, radial relaxation gives **−k² wwᵀ/d**, rank one, not four restored first-class gauge modes. The full Hessian has rank two for every nonzero k even if d=0; the three-dimensional accidental stationary degeneracy does not recover a full four-dimensional vertex-displacement symmetry. At k=1 with σ=−1 the effective lifted eigenvalue is +.0209034133, predicted from the independent mixed derivative and radial stiffness; numerical .0209034174. Deficit 3.55e−15, original inner gradient 7.4e−15, and exact scalar energy .01164618738. The geometric blindness and Hessian rank structure are analytic; numerical eigensolver small residuals are not claimed as extra exact eigenvalues.

## Context and replay
The script checks the exact envelope formula for 180 random affine/near-face controls across 1,2,4 fields, both signs of action in the blind stationary test at k=.01,.1,1, and compares actual Hessians to the rank-one Schur formula. Run OPENBLAS_NUM_THREADS=1 python gravity.py. Previous exact-sourced Regge packet read; parallel Pass 13159 ([58f8ec0](https://github.com/wilcompute/W33-Theory/commit/58f8ec0eaaf7d5bee67427079e25aaf8b4e6cc67)) reports walker phase-kickback and binding-energy weighting, which does not establish tensor stress matching or resolve this blindness. The new result makes a precise discriminator for any native extension: it must detect directional stress, not merely match a scalar energy readout or stationary curvature averaged over one star. Relevant primary sources [scalar Regge coupling](https://arxiv.org/abs/hep-th/9308099), [Bahr–Dittrich broken constraints](https://arxiv.org/abs/0905.1670). No native exchange-to-Regge coupling, HDA closure, physical amplitude or actual continuum gravitational-mass prediction asserted.
